---
name: guion-tecnico
description: >-
  Úsala cuando Jesús pida un guion técnico: genera dos versiones de la misma idea, (1) el video escena
  por escena, con personajes, lo que aparece en pantalla (plano, texto, gráficos, b-roll), lo que
  dice cada uno, lo que pasa (acción) y el audio, y (2) el carrusel para LinkedIn lámina por lámina
  (texto exacto, visual y animación opcional). Solo genera los guiones; no busca ideas, no hace
  calendario ni diseña las láminas (eso es contenido-redes / documentos-para-compartir). Ante
  menciones de «guion técnico», «guion con escenas», «desglose de escenas», «guion para grabar»,
  «qué aparece en cada toma», «storyboard en texto», «carrusel», «láminas» o «versión para LinkedIn».
---

# Guion técnico

Convierte una idea (o un guion literario ya escrito) en **dos versiones** de la misma historia:

1. **Video** (TikTok/Reels/Shorts): guion técnico listo para grabar y editar; cada escena dice quién
   sale, qué se ve, qué se dice, qué pasa y qué suena.
2. **Carrusel para LinkedIn**: láminas que se suben como documento PDF (se pasan deslizando). Es el
   formato que mejor funciona allá para este tipo de contenido: se lee sin sonido, a su ritmo, y cada
   deslizada cuenta como interacción. El video vertical también puede ir a LinkedIn, pero el
   carrusel es la versión principal para esa red.

Por defecto se hacen las dos. Si Jesús pide solo una («solo el video», «solo el carrusel»), se hace
esa.

## Antes de escribir

1. **Fuente.** Si Jesús da una idea suelta, búscala primero en `ideas/`, `guiones/`, `historias/` y
   `bitacora.md` del repo `contenido-dev`. Si hay un guion literario en `guiones/`, se parte de él
   (no se reescribe el mensaje, se desglosa).
2. **Reglas de marca y privacidad:** lee `marca.md`. Tono cercano en español de Colombia, frases
   cortas para decir en voz alta, cierre con el impacto. Sin nombres de clientes, empresas,
   compañeros ni productos privados; sin código, capturas ni URLs internas. Nada inventado: si un
   dato no está en la fuente, se marca `[CONFIRMAR]`.
3. **Pregunta solo lo que falte** y cambie el guion (máximo 3, en una sola pregunta): duración y red
   (por defecto 45–60 s vertical 9:16 para TikTok/Reels/Shorts), formato (cámara a cara, sketch con
   personajes, voz en off sobre pantalla, mixto) y quién actúa los personajes (por defecto Jesús hace
   todos). Si ya se sabe, no preguntes.
4. **Orden de trabajo (no saltar pasos; Jesús aprueba cada uno):**
   1. **Texto de lo que se explica:** prosa corrida, sin personajes, sin «quién dice qué» ni escenas.
      Jesús lo valida, a veces pegándolo en otra IA.
   2. **Guion técnico** (esta skill), a partir del texto aprobado.
   3. **Boceto en video** (Remotion), solo con el guion técnico aprobado.
   Si Jesús pide directo el guion técnico y no hay texto aprobado, entrega primero el texto.

## Personajes

- Lista cada personaje con: nombre en el guion, quién lo interpreta, cómo se distingue a cámara
  (ropa, gorra, lado del plano, color de texto) y su rol en la historia.
- Personajes típicos: **Jesús** (narrador), **Cliente**, **Jefe/PM**, **Compañero dev**, **La IA**
  (voz o texto en pantalla), **El bug** (personificado). Nunca con el nombre real de una persona.
- Si Jesús interpreta varios, cada uno necesita una marca visual fija para que se entienda el corte.

## Formato de salida

Archivo `guiones/AAAA-MM-DD-<slug>-tecnico.md` en `contenido-dev` (fecha de hoy). Estructura:

```markdown
# <Título del video> — guion técnico
Fuente: <archivo o «idea de Jesús»> · Red: <...> · Formato: 9:16 · Duración objetivo: <...> · Formato de grabación: <...>

## Personajes
| Personaje | Lo interpreta | Cómo se reconoce | Rol |
|---|---|---|---|

## Locaciones y recursos
- Locaciones: <escritorio, pantalla del computador, ...>
- Recursos a preparar: <gráficos, textos, b-roll, capturas rehechas, música, SFX, assets en video/public/...>

## Escenas

### Escena 1 — <nombre corto> (0:00–0:04)
- **Plano:** <primer plano / medio / pantalla / detalle / cenital> · <cámara fija o movimiento>
- **Personajes:** <quién sale>
- **En pantalla:** <qué se ve: texto grande exacto entre «», gráfico, b-roll, subtítulo destacado>
- **Diálogo:**
  - JESÚS: «<texto exacto a decir>»
  - CLIENTE (voz en off): «<...>»
- **Acción:** <lo que pasa: gesto, entrada, el bug aparece, la tarjeta cae en la caja...>
- **Audio:** <música (tono), SFX, silencio>
- **Transición:** <corte seco / zoom / swipe / match cut>

### Escena 2 — ...

## Resumen de rodaje
| # | Tiempo | Plano | Personajes | Diálogo (inicio) | En pantalla |
|---|---|---|---|---|---|

## Checklist del video
- [ ] Gancho en los primeros 3 s, con texto en pantalla.
- [ ] Cada escena dura entre 2 y 8 s; duración total dentro del objetivo (~2,5 palabras por segundo).
- [ ] Cada personaje se distingue a simple vista.
- [ ] Todo diálogo es decible en voz alta y suena a Jesús.
- [ ] Cierre con el impacto (cifra si existe) y conecta con el gancho.
- [ ] Privacidad: nada de clientes, empresas, código ni capturas reales.
- [ ] Datos sin fuente marcados `[CONFIRMAR]`.

---

# Versión carrusel (LinkedIn)
Formato: documento PDF · 1080×1350 (4:5) · <N> láminas (7–10) · Animación: <ninguna / GIF o video corto en la portada>

## Láminas

### Lámina 1 — Portada (gancho)
- **Texto:** «<gancho exacto, máx. 10 palabras>»
- **Subtexto:** «<promesa corta: qué se lleva quien deslice>»
- **Visual:** <foto de Jesús / ilustración / ícono / gráfico propio>
- **Animación (opcional):** <qué se mueve si esta lámina se publica también como GIF/video corto>
- **Nota de diseño:** <colores, qué resaltar, flecha «desliza →»>

### Lámina 2 — ...
(Mismo esquema. Una idea por lámina, máx. ~25 palabras.)

### Lámina final — Cierre
- **Texto:** «<impacto o lección en una frase>»
- **Pregunta para comentarios:** «<pregunta abierta que invite a contar su experiencia>»
- **Visual:** foto de perfil + nombre del canal

## Texto de la publicación
<3–6 líneas en primera persona: arranca con el gancho, cuenta el caso en 2 frases, cierra con la
pregunta. 3–5 hashtags.>

## Checklist del carrusel
- [ ] La portada se entiende sola y da ganas de deslizar.
- [ ] Una idea por lámina; ninguna pasa de ~25 palabras.
- [ ] Sigue el mismo arco que el video (gancho → problema → error → solución → impacto).
- [ ] La comparación del video aparece también aquí (traducida a imagen).
- [ ] Cierra con impacto + pregunta, sin vender servicios.
- [ ] Privacidad y `[CONFIRMAR]` igual que en el video.
```

## Reglas de escritura

- **Diálogo exacto**, no resumido: lo que se va a decir palabra por palabra, con el nombre del
  personaje en MAYÚSCULAS. Voz en off se indica `(voz en off)`; texto que «habla» la IA, `(texto en
  pantalla)`.
- **En pantalla** describe lo que el editor debe poner: textos entre «» tal cual, posición si
  importa (arriba/centro/abajo) y si es gráfico propio, b-roll o grabación de pantalla rehecha.
- **Acción** en presente y concreta: lo que hace la persona o el elemento visual, no intenciones.
- Tiempos acumulados en cada escena (`0:04–0:09`) y que sumen la duración objetivo. Calcula con
  ~2,5 palabras por segundo de diálogo más las pausas de acción.
- Una idea por video. Si no cabe en la duración, propone qué escena quitar.
- Si el video se arma en Remotion (`contenido-dev/video/`), en «Recursos» nombra qué componentes o
  assets existentes sirven (revisa `video/src/` y `video/public/`) y cuáles habría que crear. No los
  programes: esta skill solo escribe el guion.

## Reglas del carrusel

- **No es el video copiado en láminas.** Misma historia y mismo gancho, pero escrita para leerse:
  frases más cortas, sin muletillas habladas, y los diálogos del sketch se convierten en viñetas o
  burbujas de chat («Cliente: …» / «Yo: …»).
- **Tono LinkedIn:** un poco más reflexivo que en TikTok, pero igual de cercano. Prioriza la lección
  aplicable para negocios y para quien programa.
- **Animación:** LinkedIn no anima las láminas dentro del PDF. Si una idea gana mucho moviéndose
  (p. ej. la portada o un gráfico que se arma), márcala en «Animación (opcional)» para publicarla
  aparte como GIF o video corto; el resto queda estático.
- Reutiliza los gráficos del video (mismos colores y textos) para que las dos versiones se
  reconozcan como la misma pieza.

## Validación técnica obligatoria

Todo lo que esta skill entrega (el texto de lo que se explica, el guion técnico y el carrusel) pasa
por la skill `revision-tecnica` **antes** de mostrárselo a Jesús, aunque no la pida. No es opcional.

1. Extrae cada afirmación técnica (lo dicho, lo que muestra un gráfico o una etiqueta, lo que promete
   la comparación y la regla del cierre) y pásala por la tabla de trampas de `revision-tecnica`.
2. **Definiciones:** cada concepto que se define se contrasta con una fuente primaria u oficial
   (documentación del proveedor, estándar, guía de referencia) con WebSearch o leyendo la página.
   Ojo con los absolutos dentro de la definición («siempre», «el mismo camino», «hasta cumplirlo»,
   «solo», «nunca»): son el error más común.
3. **Casos:** «caso real» solo si pasó. Di qué hizo Jesús de verdad (propuso, construyó, vio) y no
   lo infles. Si es ilustrativo, «por ejemplo».
4. Corrige antes de entregar y agrega al final del archivo una sección `## Validación técnica` con:
   veredicto (`Publicable` / `Publicable con cambios` / `No publicable`), lo que se corrigió, las
   fuentes consultadas y lo que quedó sin verificar (`[CONFIRMAR]`).
5. Si después cambia el texto, vuelve a validar las frases cambiadas.

## Validación en HTML

Si Jesús pide verlo para validar, genera además `guiones/AAAA-MM-DD-<slug>-tecnico.html`: la idea,
los `[CONFIRMAR]` pendientes, el video (personajes, recursos, escenas, resumen de rodaje) y el
carrusel (cada lámina como una tarjeta 4:5 con su texto), con tema claro/oscuro y legible en el
celular. Ábrelo con `open`.

## Al terminar

Muestra en el chat el resumen de la validación técnica (veredicto, qué se corrigió y qué falta por
confirmar), la tabla de personajes, el resumen de rodaje, la lista de láminas (número + texto
principal) y la ruta del archivo. No hagas
commit salvo que Jesús lo pida (en inglés, Conventional Commits: `docs: add technical script for ...`).
