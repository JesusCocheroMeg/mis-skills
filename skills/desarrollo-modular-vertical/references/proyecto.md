# Nivel de proyecto: DoD, alcance global, plataforma y revisión de PR

Se lee en los escenarios **K** (arrancar proyecto) y **L** (revisar PR), y al diseñar (D) o
cerrar (I) para consultar los cuidados del alcance global.

---

## K. Preguntas para arrancar el proyecto

Antes de preguntar: si no hay repo o carpeta `docs/`, preguntá primero dónde vivirá la
documentación (en el repo del código o en un centro, ver skill `centro-de-proyecto`).

Se hacen de a pocas, en el registro con que habla el usuario (tú o vos), con la herramienta de
preguntas si existe y, si no, en el chat. Lo que el usuario ya dijo no se pregunta de nuevo: se
confirma en una línea. Se recomienda una opción solo en preguntas técnicas (DoD, cuidados, plataforma); el
alcance de negocio lo decide el usuario sin recomendación. Las respuestas llenan los tres
archivos; nada se inventa.

**Alcance final** (llena `docs/alcance-global.md`):

1. ¿Qué tendrá que hacer el producto completo, aunque hoy entregues solo una parte?
2. ¿Para cuándo es la primera entrega (el MVP) y qué entra en ella? Ayudá a recortarla a lo
   mínimo que ya le sirve a alguien; lo que sale va a la tabla de capacidades futuras, no se pierde.
3. Recorré con el usuario esta lista y marcá cuáles podrían llegar algún día:
   - Varios idiomas o países (textos, monedas, fechas, zonas horarias)
   - Varias empresas o clientes en la misma instalación (multi-tenant)
   - Muchos más usuarios o datos (escala)
   - App móvil o trabajo sin conexión
   - Integraciones con otros sistemas (API pública, webhooks, MCP)
   - IA sobre los datos (asistente, búsqueda por significado)
   - Requisitos legales o de auditoría (datos personales, retención, trazabilidad)
   - Cambio de proveedor (nube, base, IA, pagos)
4. Para cada una marcada: ¿qué cuidado barato evita rehacer después? (ver ejemplos abajo).

**Definition of Done** (llena `docs/definition-of-done.md`):

5. ¿Quién aprueba los PR? ¿Hay carpetas que solo puede aprobar una persona?
6. ¿Qué tipos de cambio vas a distinguir? Proponé los cuatro de la DoD base y ajustalos.
7. ¿Qué se le exige a cada tipo? Partí de la DoD base y preguntá qué sobra o qué falta
   (cobertura mínima, prueba de punta a punta, captura de pantalla, aprobación de diseño…).
8. ¿Dónde viven los repos (GitHub, GitLab, otro)? Define la plantilla de PR y los checks.

**Plataforma** (llena `docs/plataforma.md`; se recomienda opción en todas, son técnicas):

9. Stack: lenguaje, framework, base de datos, nube, IA si aplica. Para cada pieza, el porqué en
   una línea, contrastado con el alcance global (que escale hasta donde se quiere llegar sin
   rehacerse). Si ya hay código, se documenta lo que hay y solo se pregunta lo que falta.
10. Pruebas: framework de unitarias y de punta a punta, y cobertura mínima si se quiere una. Si
    hay pantallas web, recomendá **Playwright** para punta a punta (ver «Pruebas de punta a punta»).
11. CI/CD: ¿qué ambientes habrá (desarrollo, pruebas, producción)? ¿Qué dispara cada despliegue
    (merge a `main`, etiqueta, aprobación manual en el pipeline)? ¿Cómo se revierte?
12. Métricas de uso: ¿con qué herramienta? (proponé una que respete el cambio de proveedor y los
    datos personales). Eventos base: usuarios activos por día/semana, inicio de sesión y uso de
    cada función. ¿Quién mira el tablero y cada cuánto?

### Pruebas de punta a punta (E2E)

Las unitarias prueban una función suelta; las de punta a punta en el navegador abren la app y
recorren un flujo como lo haría una persona. Atrapan lo que las unitarias no ven: una pantalla que
no carga, un botón que no hace nada, un permiso que no bloquea.

- **Cuándo:** todo proyecto con pantallas web, desde la vertical que entrega la primera pantalla
  (si las primeras verticales son solo backend, se instala ahí y no antes). Sin pantallas web no
  hay E2E de navegador, pero puede haber otra de punta a punta: una CLI se prueba ejecutando el
  binario y revisando su salida; una API, llamándola de afuera contra una base real.
- **Herramienta recomendada: Playwright Test** (Apache 2.0, de Microsoft). Chromium, Firefox y
  WebKit con el mismo código; antes de cada acción espera a que el elemento esté listo y las
  aserciones se reintentan solas, lo que reduce las pruebas que fallan «a veces»; reparte la suite
  en workers y en máquinas del CI sin servicio externo. Alternativa: Cypress (Chromium y Firefox,
  WebKit experimental; su paralelo entre máquinas pasa por Cypress Cloud, con plan gratis y cuota).
- **Qué se prueba, en este orden:**
  1. **Humo:** una prueba por pantalla, con el rol y los datos que la pueden abrir. Comprueba algo
     propio de esa pantalla (su título o su contenido principal, no un título que comparten todas,
     para no dar por buena una redirección al login o una pantalla vacía) y falla si hay
     excepciones de la página (`pageerror`) o errores de consola (`console` de tipo `error`).
  2. **Permisos:** las pantallas que un rol no puede abrir lo bloquean.
  3. **Flujos principales:** los que, si se rompen, paran el negocio (entrar, crear lo principal,
     aprobar, exportar). Pocos y completos; el detalle de cada regla va en unitarias.
- **Cómo se monta (Playwright Test):** carpeta `e2e/` junto a la app y un puerto propio, para no
  chocar con la app que el usuario tiene corriendo. `webServer` en la configuración levanta la app
  y espera a que responda su URL: en local, el servidor de desarrollo; en el CI, un paso previo
  compila y `webServer` **sirve** ese build (un comando que solo compila y termina no sirve). Se
  activan `trace`, `screenshot` y `video` al fallar (vienen apagados por defecto) y un job aparte
  del CI sube el informe cuando algo falla. Los elementos se buscan por rol y nombre (`getByRole`),
  como los lee un lector de pantalla, no por clases CSS: así un cambio de diseño no rompe las
  pruebas. Con otra herramienta, se aplica la misma idea con sus equivalentes.
- **Regla:** cada pantalla nueva entra en la prueba de humo, y se ajusta cuando cambia lo que esa
  prueba verifica. Todo cambio o regresión visible en un flujo principal tiene una prueba que lo
  cubre en el mismo PR (casilla de la DoD); si una prueba existente ya lo cubre, basta citarla.
- **La IA también la usa** para comprobar en el navegador lo que construyó antes de decir que
  terminó.

Al terminar: los tres archivos escritos, y una **propuesta** (no instalada) de automatización:
plantilla de PR con las casillas por tipo, checks de CI (pruebas, tipos, lint, commits) y reglas
por carpeta (por ejemplo: si cambió el núcleo y ningún archivo de prueba, falla), **pipeline de
despliegue por ambiente** (CD), protección de rama y dueños por carpeta. Se instala solo con
aprobación.

---

## Plantilla: `docs/plataforma.md`

```md
# Plataforma — <proyecto>

**Acordada:** <fecha> · Cambiar una pieza del stack es una decisión del usuario.

## Stack

| Pieza | Elegida | Por qué | Escala hasta |
|-------|---------|---------|--------------|
| Backend | <…> | <una línea> | <qué del alcance global soporta sin rehacerse> |
| Frontend | <…> | | |
| Base de datos | <…> | | |
| Nube / hosting | <…> | | |

## Pruebas

- Unitarias: <framework> · Punta a punta: <framework, p. ej. Playwright> · Cobertura mínima: <n % o «no se exige»>
- Punta a punta: carpeta <e2e/>, puerto <n>, comando <…>; humo de todas las pantallas + flujos principales (o «No aplica: sin pantallas web» y cuál otra prueba de punta a punta hay)
- Se ejecutan en el CI en cada PR; un PR con pruebas en rojo no se fusiona.

## Despliegue (CI/CD)

| Ambiente | Se despliega cuando | Aprobación | Cómo se revierte |
|----------|---------------------|------------|------------------|
| Pruebas | merge a `main` | automática | redesplegar la versión anterior desde el pipeline |
| Producción | <etiqueta / aprobación en el pipeline> | <persona> | <…> |

Nada se despliega a mano. Secretos solo en el gestor de secretos del pipeline o de la nube.

## Métricas de uso

**Herramienta:** <…> · **Tablero:** <enlace> · **Lo revisa:** <persona, cada cuánto>

| Evento | Cuándo se emite | Propiedades (sin datos personales) |
|--------|-----------------|------------------------------------|
| `sesion_iniciada` | al entrar un usuario | `tenant`, `rol` |
| `<modulo>.<accion>` | al usar una función | <…> |

Nombres en `modulo.accion`, en minúsculas. Cada vertical que agrega una función agrega su fila.
```

---

## Plantilla: `docs/alcance-global.md`

```md
# Alcance global — <proyecto>

**Primera entrega:** <fecha y qué entra> · **Acordado:** <fecha>

El producto se entrega por partes pero se diseña para el alcance completo. Lo de esta tabla
**no se construye** hasta que entre a una versión; sus cuidados se cumplen desde hoy.

| ID | Capacidad futura | Cuándo podría llegar | Cuidados desde hoy | Estado |
|----|------------------|----------------------|--------------------|--------|
| G1 | Varios idiomas | después de la v1 | Ningún texto de pantalla escrito en el código: todo sale de un archivo de traducciones; fechas y monedas con `Intl`; nunca armar frases concatenando textos | Acordado |
| G2 | Varias empresas | v1 | `tenant_id` en todas las tablas y primero en los índices; ninguna consulta sin filtro de empresa | Acordado |
| G3 | Escala | cuando el monitoreo lo pida | App sin estado; lo pesado detrás de una cola con interfaz propia; lecturas pesadas por su propia conexión | Acordado |
| G4 | Cambios de base sin dolor | siempre | Migraciones solo aditivas (agregar, copiar, cambiar el código, después borrar); nunca renombrar o borrar una columna en el mismo paso en que deja de usarse | Acordado |

Estados: Propuesto · Acordado · En una versión · Descartado.
```

Un cuidado es **barato**: se cumple escribiendo el código de otra forma, no construyendo otra
cosa. Si cumplirlo cuesta trabajo real, es una decisión para el usuario.

---

## Plantilla: `docs/definition-of-done.md` (DoD base)

```md
# Definition of Done — <proyecto>

**Acordada:** <fecha> · **Aprueba los PR:** <persona> · **Dueños por carpeta:** <carpeta → persona>

Un PR se aprueba cuando cumple todas las casillas de **su tipo**. El tipo se decide por lo que
toca, no por lo que dice el título.

## Tipos

| Tipo | Se reconoce por | Ejemplos |
|------|-----------------|----------|
| Trivial | Cumple las cuatro condiciones del ajuste trivial; no toca lógica | Un texto, un color, un error de tipeo |
| Arreglo | Corrige un comportamiento sin agregar uno nuevo | `fix:` |
| Función | Agrega o cambia comportamiento; suele cerrar una vertical | `feat:` |
| Sensible | Toca esquema o migraciones, permisos, autenticación, datos personales, dependencias nuevas o infraestructura | Cualquier prefijo |

Si un PR cae en dos tipos, se le exige el más estricto. Si no hay documentación del módulo para
comprobar las condiciones del ajuste trivial, el PR no es trivial: es un arreglo.

## Casillas por tipo

| Casilla | Trivial | Arreglo | Función | Sensible |
|---------|:-------:|:-------:|:-------:|:--------:|
| Checks automáticos en verde (pruebas, tipos, lint, commits) | ✓ | ✓ | ✓ | ✓ |
| Prueba que habría detectado el error | | ✓ | | |
| Prueba de cada función nueva o cambiada, incluido el camino que falla | | | ✓ | ✓ |
| Documentación actualizada en el mismo PR (vertical, tabla de estado, guía de uso) | | si cambia algo visible | ✓ | ✓ |
| Decisiones nuevas registradas (hay decisión cuando el cambio altera algo que un documento afirma, como un tope, el esquema o un contrato, o elige entre alternativas) | | | ✓ | ✓ |
| Cuidados del alcance global respetados | ✓ | ✓ | ✓ | ✓ |
| Seguridad: entradas validadas, permisos en el servidor, sin secretos en el código o los logs | | ✓ | ✓ | ✓ |
| Prueba de permisos y de aislamiento de datos | | | si toca datos | si toca datos o permisos |
| Prueba de punta a punta: pantalla nueva en la de humo; cambio o regresión visible en un flujo principal, cubierto por una prueba nueva o una existente citada | | si el error se veía en un flujo principal | si agrega una pantalla o cambia un flujo principal | si agrega una pantalla o cambia un flujo principal |
| Evento de uso emitido y registrado en `plataforma.md` | | | ✓ | si agrega una función |
| Se despliega por el pipeline, sin pasos a mano | | | | si toca infraestructura |
| Migración aditiva y reversible | | | | si hay migración |
| Aprobación del dueño de la carpeta | | | | ✓ |
```

---

## L. Informe de revisión de PR

El informe tiene estas partes, en este orden:

```md
## Revisión · <título o rama del PR>

**Tipo:** <Trivial | Arreglo | Función | Sensible> — <evidencia: archivos tocados, líneas, prefijo>
**DoD usada:** <docs/definition-of-done.md | DoD base de la skill (el proyecto no tiene una)>
**Veredicto:** <Aprobar | Aprobar con observaciones | Pedir cambios>

| Casilla | Resultado | Evidencia |
|---------|-----------|-----------|
| <casilla del tipo> | Cumple / No cumple / Sin verificar | <archivo:línea, salida del comando o del CI> |

### Lo que bloquea
<Cada «No cumple», con qué hacer para cumplirlo. Si no hay, «nada».>

### Documentación contra código
<Para cada documento que el cambio debía tocar: qué dice y qué hace el código. Contradicciones
primero. Si todo coincide, decilo.>

### Alcance global
<Los cuidados que el diff toca y si los cumple. Si no toca ninguno, decilo.>

### Observaciones
<Lo que no bloquea: mejoras, deuda que deja, algo para el roadmap.>
```

**Casillas que no aplican:** si el proyecto no tiene `docs/alcance-global.md`, esa casilla queda
«No aplica» (no bloquea ni baja el veredicto) y la recomendación de hacer el Escenario K va en
Observaciones. La falta de la línea en `verticals/ajustes-menores.md` de un PR trivial es una
observación, no un bloqueo.

**Veredicto:** «Pedir cambios» si alguna casilla de su tipo es «No cumple» o la documentación
contradice el código. «Aprobar con observaciones» si todo cumple pero hay «Sin verificar» que el
usuario puede comprobar o notas que no bloquean. «Aprobar» solo con todas las casillas en «Cumple».
