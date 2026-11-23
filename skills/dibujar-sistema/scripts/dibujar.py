#!/usr/bin/env python3
"""Dibuja un sistema como diagrama hecho a mano a partir de un JSON.

Solo usa la librería estándar de Python. Genera:
  diagrama.svg   estático
  diagrama.html  animado: el dibujo se arma paso a paso (clic para repetir)
  diagrama.png   opcional con --png (usa Chrome o Chromium en modo headless)

Uso:
  python3 dibujar.py spec.json --salida carpeta/ [--formato horizontal|vertical|cuadrado] [--png]

Formato del JSON:
{
  "titulo": "Cómo funciona X",
  "subtitulo": "opcional",
  "pasos":   [{"id": "a", "nombre": "Entrada", "nota": "qué pasa aquí"}, ...],
  "extras":  [{"id": "e", "nombre": "Base de datos", "nota": "opcional"}],
  "conexiones": [{"de": "e", "a": "a", "texto": "opcional"}],
  "notas":   ["nota al pie opcional"]
}
"""
import argparse
import html
import json
import math
import os
import random
import shutil
import subprocess
import sys
import textwrap

FORMATOS = {
    "horizontal": (1920, 1080, 4),
    "vertical": (1080, 1920, 2),
    "cuadrado": (1080, 1080, 3),
}
TINTA = "#1a1a1a"
GRIS = "#6b6b6b"
PAPEL = "#fbfaf7"
FUENTES = (
    "@import url('https://fonts.googleapis.com/css2?"
    "family=Architects+Daughter&family=Caveat:wght@500;700&display=swap');"
)
LETRA_CAJA = "'Architects Daughter', 'Comic Sans MS', cursive"
LETRA_NOTA = "'Caveat', 'Comic Sans MS', cursive"


class Lienzo:
    def __init__(self, rng, acento, animado):
        self.rng = rng
        self.acento = acento
        self.animado = animado
        self.partes = []

    def _anim(self, paso, tipo):
        if not self.animado or paso is None:
            return ""
        return f' class="{tipo}" style="animation-delay:{paso * 0.7:.2f}s"'

    def trazo(self, d, paso, color=TINTA, ancho=2.4, punteado=False, opacidad=1.0):
        extra = ' stroke-dasharray="10 8"' if punteado else ""
        anim = "" if punteado else self._anim(paso, "trazo")
        if punteado and self.animado and paso is not None:
            anim = self._anim(paso, "texto")
        largo = ' pathLength="1"' if (self.animado and not punteado) else ""
        self.partes.append(
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{ancho}" '
            f'stroke-linecap="round" stroke-linejoin="round" opacity="{opacidad}"'
            f"{extra}{largo}{anim}/>"
        )

    def texto(self, x, y, contenido, paso, tam=30, letra=LETRA_CAJA, color=TINTA,
              ancla="middle", peso="normal"):
        self.partes.append(
            f'<text x="{x:.1f}" y="{y:.1f}" font-family="{letra}" font-size="{tam}" '
            f'font-weight="{peso}" fill="{color}" text-anchor="{ancla}"'
            f"{self._anim(paso, 'texto')}>{html.escape(contenido)}</text>"
        )

    # Líneas con temblor de mano: curva cúbica con puntos de control desplazados.
    def linea(self, x1, y1, x2, y2, amp=2.5):
        r = self.rng
        dx, dy = x2 - x1, y2 - y1
        largo = math.hypot(dx, dy) or 1
        nx, ny = -dy / largo, dx / largo
        c1 = (x1 + dx * 0.33 + nx * r.uniform(-amp, amp), y1 + dy * 0.33 + ny * r.uniform(-amp, amp))
        c2 = (x1 + dx * 0.66 + nx * r.uniform(-amp, amp), y1 + dy * 0.66 + ny * r.uniform(-amp, amp))
        j = lambda: r.uniform(-amp / 2, amp / 2)
        return (f"M {x1 + j():.1f} {y1 + j():.1f} C {c1[0]:.1f} {c1[1]:.1f} "
                f"{c2[0]:.1f} {c2[1]:.1f} {x2 + j():.1f} {y2 + j():.1f}")

    def caja(self, x, y, w, h, paso, punteado=False, color=TINTA):
        s = 5  # sobresale en las esquinas, como dibujado a mano
        lados = [
            (x - s, y, x + w + s, y), (x + w, y - s, x + w, y + h + s),
            (x + w + s, y + h, x - s, y + h), (x, y + h + s, x, y - s),
        ]
        for pasada in (1.0, 0.45):
            for lado in lados:
                self.trazo(self.linea(*lado), paso, color=color, punteado=punteado,
                           opacidad=pasada, ancho=2.4 if pasada == 1.0 else 1.6)

    def flecha(self, p0, c1, c2, p3, paso, color=TINTA, punteado=False):
        d = (f"M {p0[0]:.1f} {p0[1]:.1f} C {c1[0]:.1f} {c1[1]:.1f} "
             f"{c2[0]:.1f} {c2[1]:.1f} {p3[0]:.1f} {p3[1]:.1f}")
        self.trazo(d, paso, color=color, ancho=2.6, punteado=punteado)
        ang = math.atan2(p3[1] - c2[1], p3[0] - c2[0])
        for giro in (2.6, -2.6):
            x = p3[0] + 18 * math.cos(ang + giro)
            y = p3[1] + 18 * math.sin(ang + giro)
            self.trazo(self.linea(p3[0], p3[1], x, y, amp=1), paso, color=color, ancho=2.6)


def ajustar(texto, ancho, maximo):
    """Tamaño de letra para que el texto quepa en `ancho` (aprox. 0,55 em por carácter)."""
    return max(16, min(maximo, int(ancho / (max(len(texto), 1) * 0.55))))


def borde(caja, hacia):
    """Punto donde la recta del centro de la caja hacia `hacia` corta su borde."""
    x, y, w, h = caja
    cx, cy = x + w / 2, y + h / 2
    dx, dy = hacia[0] - cx, hacia[1] - cy
    if dx == 0 and dy == 0:
        return cx, cy
    t = min((w / 2) / abs(dx) if dx else math.inf, (h / 2) / abs(dy) if dy else math.inf)
    return cx + dx * t, cy + dy * t


def dibujar(spec, formato, acento, animado, semilla):
    W, H, cols = FORMATOS[formato]
    rng = random.Random(semilla)
    lz = Lienzo(rng, acento, animado)
    m = 80
    pasos = spec.get("pasos", [])
    extras = spec.get("extras", [])
    notas = spec.get("notas", [])
    if not pasos:
        sys.exit("El JSON necesita al menos un elemento en 'pasos'.")

    # Título
    titulo = spec.get("titulo", "Cómo funciona")
    lz.texto(m, m + 30, titulo, 0, tam=ajustar(titulo, W - 2 * m, 58), ancla="start", peso="bold")
    arriba = m + 70
    if spec.get("subtitulo"):
        lz.texto(m, m + 80, spec["subtitulo"], 0, tam=34, letra=LETRA_NOTA, color=GRIS, ancla="start")
        arriba = m + 110
    lz.trazo(lz.linea(m, arriba + 10, m + 260, arriba + 10, amp=1.5), 0, color=acento, ancho=4)

    alto_notas = 44 * len(notas) + (20 if notas else 0)
    alto_extras = 260 if extras else 0
    abajo = H - m - alto_notas - alto_extras
    arriba += 40

    cols = min(cols, len(pasos))
    filas = math.ceil(len(pasos) / cols)
    celda_w = (W - 2 * m) / cols
    celda_h = (abajo - arriba) / filas
    caja_w = min(celda_w * 0.7, 360)
    caja_h = min(110, celda_h * 0.45)
    chars = max(14, int(caja_w / 11.5))

    cajas = {}
    total = len(pasos)
    for i, p in enumerate(pasos):
        fila, col = divmod(i, cols)
        if fila % 2 == 1:
            col = cols - 1 - col
        cx = m + celda_w * (col + 0.5)
        y = arriba + celda_h * fila + celda_h * 0.18
        x = cx - caja_w / 2
        cajas[p["id"]] = (x, y, caja_w, caja_h)
        lz.texto(x - 4, y - 16, f"{i + 1:02d}", i + 1, tam=30, color=acento, ancla="start", peso="bold")
        lz.caja(x, y, caja_w, caja_h, i + 1)
        lz.texto(cx, y + caja_h / 2 + 11, p["nombre"], i + 1, tam=ajustar(p["nombre"], caja_w * 0.88, 32))
        for k, renglon in enumerate(textwrap.wrap(p.get("nota", ""), chars)[:3]):
            lz.texto(cx, y + caja_h + 40 + k * 32, renglon, i + 1, tam=30, letra=LETRA_NOTA, color=GRIS)

    # Flechas del flujo principal (en serpiente: los cambios de fila van por fuera)
    for i in range(total - 1):
        a, b = cajas[pasos[i]["id"]], cajas[pasos[i + 1]["id"]]
        fila_a, fila_b = i // cols, (i + 1) // cols
        if fila_a == fila_b:
            derecha = b[0] > a[0]
            y = a[1] + a[3] / 2
            x0 = a[0] + a[2] + 12 if derecha else a[0] - 12
            x3 = b[0] - 12 if derecha else b[0] + b[2] + 12
            lz.flecha((x0, y), (x0 + (x3 - x0) * 0.35, y - 10), (x0 + (x3 - x0) * 0.65, y + 8),
                      (x3, y), i + 1.6)
        else:
            lado_derecho = (fila_a % 2 == 0)
            if cols == 1:
                x = a[0] + a[2] / 2
                lz.flecha((x, a[1] + a[3] + 8), (x + 8, a[1] + a[3] + 30),
                          (x - 8, b[1] - 30), (x, b[1] - 10), i + 1.6)
                continue
            sx = 1 if lado_derecho else -1
            x0 = a[0] + a[2] + 12 if lado_derecho else a[0] - 12
            x3 = b[0] + b[2] + 12 if lado_derecho else b[0] - 12
            y0, y3 = a[1] + a[3] / 2, b[1] + b[3] / 2
            lz.flecha((x0, y0), (x0 + sx * 70, y0 + 20), (x3 + sx * 70, y3 - 20), (x3, y3), i + 1.6)

    # Piezas de apoyo. Su relación con el flujo va como etiqueta ("→ 02"), no como línea,
    # para que no cruce cajas ni notas.
    fin = total + 1
    numero = {p["id"]: f"{i + 1:02d}" for i, p in enumerate(pasos)}
    ids_extra = {e["id"] for e in extras}
    etiquetas = {}
    lineas = []
    for c in spec.get("conexiones", []):
        de, a = c.get("de"), c.get("a")
        if de in ids_extra and a in numero:
            etiquetas.setdefault(de, []).append((c.get("texto", ""), "→ " + numero[a]))
        elif a in ids_extra and de in numero:
            etiquetas.setdefault(a, []).append((c.get("texto", ""), "← " + numero[de]))
        else:
            lineas.append(c)
    if extras:
        y = abajo + 60
        lz.texto(m, y - 22, "apoyo", fin, tam=30, letra=LETRA_NOTA, color=GRIS, ancla="start")
        ancho = (W - 2 * m) / len(extras)
        ew = min(ancho * 0.75, 320)
        for j, e in enumerate(extras):
            cx = m + ancho * (j + 0.5)
            x = cx - ew / 2
            cajas[e["id"]] = (x, y, ew, 80)
            lz.caja(x, y, ew, 80, fin, punteado=True, color=GRIS)
            lz.texto(cx, y + 50, e["nombre"], fin, tam=ajustar(e["nombre"], ew * 0.88, 28))
            tags = "  ".join(f"{t} {n}".strip() for t, n in etiquetas.get(e["id"], []))
            if tags:
                lz.texto(x + ew, y - 12, tags, fin, tam=28, letra=LETRA_NOTA, color=lz.acento,
                         ancla="end", peso="bold")
            for k, renglon in enumerate(textwrap.wrap(e.get("nota", ""), max(12, int(ew / 11)))[:2]):
                lz.texto(cx, y + 118 + k * 30, renglon, fin, tam=28, letra=LETRA_NOTA, color=GRIS)

    # Conexiones extra
    for c in lineas:
        if c.get("de") not in cajas or c.get("a") not in cajas:
            print(f"Aviso: conexión ignorada, id desconocido: {c}", file=sys.stderr)
            continue
        a, b = cajas[c["de"]], cajas[c["a"]]
        ca = (a[0] + a[2] / 2, a[1] + a[3] / 2)
        cb = (b[0] + b[2] / 2, b[1] + b[3] / 2)
        p0, p3 = borde(a, cb), borde(b, ca)
        mx, my = (p0[0] + p3[0]) / 2, (p0[1] + p3[1]) / 2
        dx, dy = p3[0] - p0[0], p3[1] - p0[1]
        n = math.hypot(dx, dy) or 1
        curva = (-dy / n * 40, dx / n * 40)
        ctrl = (mx + curva[0], my + curva[1])
        lz.flecha(p0, ctrl, ctrl, p3, fin + 0.5, color=GRIS, punteado=True)
        if c.get("texto"):
            lz.texto(ctrl[0], ctrl[1] - 8, c["texto"], fin + 0.5, tam=28, letra=LETRA_NOTA, color=GRIS)

    for k, nota in enumerate(notas):
        lz.texto(m, H - m - alto_notas + 30 + k * 44, f"* {nota}", fin + 1, tam=32,
                 letra=LETRA_NOTA, color=GRIS, ancla="start")

    estilo = FUENTES
    if animado:
        estilo += (
            ".trazo{stroke-dasharray:1;stroke-dashoffset:1;animation:dibujar .7s ease-out forwards}"
            ".texto{opacity:0;animation:aparecer .5s ease-out forwards}"
            "@keyframes dibujar{to{stroke-dashoffset:0}}"
            "@keyframes aparecer{to{opacity:1}}"
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
        f"<style><![CDATA[{estilo}]]></style>"
        f'<rect width="{W}" height="{H}" fill="{PAPEL}"/>'
        + "".join(lz.partes)
        + "</svg>"
    ), (W, H)


def buscar_chrome():
    candidatos = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
    ]
    for nombre in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        ruta = shutil.which(nombre)
        if ruta:
            candidatos.append(ruta)
    return next((c for c in candidatos if os.path.exists(c)), None)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec", help="JSON con el sistema")
    ap.add_argument("--salida", default=".", help="carpeta de salida")
    ap.add_argument("--formato", choices=FORMATOS, default="horizontal")
    ap.add_argument("--acento", default="#E8590C", help="color de los números y el subrayado")
    ap.add_argument("--semilla", type=int, default=7, help="cambia el temblor del trazo")
    ap.add_argument("--png", action="store_true", help="exportar también PNG con Chrome headless")
    args = ap.parse_args()

    with open(args.spec, encoding="utf-8") as f:
        spec = json.load(f)
    os.makedirs(args.salida, exist_ok=True)

    estatico, (W, H) = dibujar(spec, args.formato, args.acento, False, args.semilla)
    animado, _ = dibujar(spec, args.formato, args.acento, True, args.semilla)

    svg_path = os.path.join(args.salida, "diagrama.svg")
    html_path = os.path.join(args.salida, "diagrama.html")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(estatico)
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(
            "<!doctype html><html lang=\"es\"><head><meta charset=\"utf-8\">"
            f"<title>{html.escape(spec.get('titulo', 'Diagrama'))}</title>"
            f"<style>html,body{{margin:0;height:100%;background:{PAPEL}}}"
            "#d{height:100vh;display:flex;align-items:center;justify-content:center}"
            "#d svg{max-width:100vw;max-height:100vh;width:auto;height:auto}</style></head>"
            f"<body><div id=\"d\" title=\"clic para repetir\">{animado}</div>"
            "<script>const d=document.getElementById('d');const s=d.innerHTML;"
            "d.addEventListener('click',()=>{d.innerHTML='';requestAnimationFrame(()=>d.innerHTML=s)});"
            "</script></body></html>"
        )
    print(f"SVG:  {os.path.abspath(svg_path)}")
    print(f"HTML: {os.path.abspath(html_path)}")

    if args.png:
        chrome = buscar_chrome()
        if not chrome:
            print("PNG omitido: no encontré Chrome ni Chromium.", file=sys.stderr)
            return
        png_path = os.path.abspath(os.path.join(args.salida, "diagrama.png"))
        subprocess.run(
            [chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
             f"--window-size={W},{H}", "--virtual-time-budget=4000",
             f"--screenshot={png_path}", "file://" + os.path.abspath(svg_path)],
            check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        print(f"PNG:  {png_path}" if os.path.exists(png_path) else "PNG falló (revisar Chrome).")


if __name__ == "__main__":
    main()
