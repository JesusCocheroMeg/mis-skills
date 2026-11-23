---
name: dibujar-sistema
description: "Dibuja cómo funciona un sistema o proyecto como un diagrama hecho a mano (cajas numeradas, flechas y notas cortas en lenguaje simple), animado paso a paso en HTML y exportable a SVG y PNG. Usar después de una sesión larga construyendo con un agente, o al apuntarlo a un proyecto o carpeta, cuando se pida entender, explicar, dibujar, mapear o resumir visualmente qué se construyó, qué pasa y en qué orden, o explicárselo a alguien no técnico."
---

# Dibujar sistema

Cuando construyes con IA es fácil terminar con algo que funciona sin entender cómo funciona. Este skill revisa el sistema, ordena lo que pasa y lo devuelve como un dibujo simple: el flujo principal numerado, las piezas de apoyo y una nota corta por paso.

Funciona igual en Claude Code y en Codex. El script solo usa la librería estándar de Python 3 (no necesita instalar nada); el PNG es opcional y usa Chrome o Chromium si están instalados.

## Paso 1: qué se dibuja

Define el alcance antes de explorar:
- **Una sesión:** lo que se construyó en la conversación actual. Se reconstruye desde el historial: qué se pidió, qué archivos se crearon o cambiaron y en qué orden se conectan.
- **Un proyecto o carpeta:** la ruta que indique el usuario.
- **Una parte:** un flujo concreto (por ejemplo "el onboarding" o "cómo se publica un video").

Si no está claro, pregunta una sola vez. Pregunta también para quién es (para ti, para un compañero técnico o para alguien no técnico) porque cambia el lenguaje de las notas.

## Paso 2: explorar

Lee lo justo para entender el recorrido, sin abrir todo:
1. README, AGENTS.md, CLAUDE.md o equivalentes.
2. Puntos de entrada: `main`, rutas, comandos, scripts, `package.json`, `pyproject.toml`, configuración de servicios externos.
3. Sigue el camino de un caso real de punta a punta: qué entra, qué lo procesa, dónde se guarda y qué sale.

**No inventar piezas.** Todo lo que aparece en el dibujo tiene que existir en el código, la configuración o la sesión. Si algo no está claro, ponlo en la nota con "(por confirmar)".

## Paso 3: resumir en un mapa

Escribe un JSON con esta forma:

    {
      "titulo": "Cómo funciona el onboarding",
      "subtitulo": "opcional, una línea",
      "pasos": [
        {"id": "form", "nombre": "Formulario", "nota": "el usuario deja su email"},
        {"id": "auth", "nombre": "Auth", "nota": "crea la cuenta y manda el link"}
      ],
      "extras": [
        {"id": "db", "nombre": "Base de datos", "nota": "guarda usuarios"}
      ],
      "conexiones": [
        {"de": "db", "a": "auth", "texto": "lee"}
      ],
      "notas": ["opcional: una aclaración al pie"]
    }

Reglas para que se entienda de un vistazo:
- **`pasos`** es el flujo principal **en orden**: entre 3 y 8. Si hay más, agrupa.
- **`nombre`**: 1 a 3 palabras. **`nota`**: qué pasa ahí, máximo unos 60 caracteres, sin jerga si es para alguien no técnico.
- **`extras`**: piezas que apoyan pero no son un paso (bases de datos, configuración, servicios). Máximo 4.
- **`conexiones`**: solo las que importan. Las de una pieza de apoyo a un paso se dibujan como etiqueta ("lee → 02") para no cruzar el dibujo.

## Paso 4: dibujar

    python3 <ruta-del-skill>/scripts/dibujar.py mapa.json --salida <carpeta> [--formato horizontal|vertical|cuadrado] [--png]

- `horizontal` (1920x1080) para pantalla o documentos; `vertical` (1080x1920) para reels y TikTok; `cuadrado` (1080x1080) para posts.
- `--acento "#hex"` cambia el color de los números; `--semilla N` cambia el temblor del trazo.
- Genera `diagrama.svg` (estático), `diagrama.html` (se dibuja paso a paso; clic para repetir) y `diagrama.png` con `--png`.
- Guarda el JSON junto a los archivos generados para poder editarlo y redibujar.
- Las letras manuscritas (Architects Daughter y Caveat) se cargan de Google Fonts; sin internet usa una letra de respaldo.

Dónde guardar: donde diga el usuario. Si no dice nada, en una carpeta temporal, y se lo dices con la ruta para abrirlo.

## Paso 5: revisar con el usuario

Abre el PNG o el HTML, míralo y corrige antes de entregar: textos que se salen de la caja, notas demasiado largas o pasos que en realidad son dos. Después explica en 3 o 4 frases lo que muestra el dibujo y pregunta si falta o sobra algo. Ajustar el JSON y volver a correr el script es barato.
