# Encargo · Armazón, README y descripción del repositorio
Fecha: 2026-12-15 · De: JuanEs · Para: el agente (Claude Code)
Guardar como: `docs/encargos/2026-12-15_armazon_y_readme.md`

## Para qué sirve
Dejar el repositorio listo para subirlo a GitHub: la estructura completa, un `README.md`
que explique el proyecto a un lector externo, la descripción corta del repositorio, y los
documentos base de datos y modelo, todavía sin datos y sin resultados.

## Lee primero
1. `AGENTS.md` (y `CLAUDE.md`)
2. `docs/TORRE_DE_CONTROL.md`
3. `docs/referencia/Guia_Harness.md`, sección «Idea de proyecto» (de ahí salen la
   pregunta, el modelo SIR y el congreso).

## Reglas
1. Valen todas las de `AGENTS.md`.
2. El README no lleva ninguna cifra sobre dengue (casos, incidencias, años de brote):
   todavía no hay datos ni bibliografía revisada. Donde haría falta una, escribe «por confirmar».
3. El departamento se escribe «por decidir». No escojas uno.
4. No escribas scripts de modelado ni de datos en este encargo.
5. No agregues insignias, enlaces ni licencias que no existan.
6. Si una ruta o un archivo de este encargo no existe, no lo supongas: para y pregunta.

## Pasos
1. Revisa la estructura del disco contra «Dónde está cada cosa» de `AGENTS.md`. Lista lo
   que falta (por ejemplo `datos/crudos/` y `datos/procesados/`, que git no trae).
   **Para aquí** y muéstrame la lista. Crea lo que falte cuando yo escriba «aprobada».
2. Escribe `requirements.txt` con los paquetes que hacen falta para empezar, sin versiones
   fijas todavía: numpy, scipy, pandas, matplotlib y openpyxl (el portal entrega Excel).
   **Para aquí** antes de instalar. Cuando yo apruebe, crea `.venv`, instala, y reescribe
   `requirements.txt` con las versiones exactas instaladas (`pip freeze` filtrado a esos
   paquetes y sus dependencias).
3. Escribe `docs/MODELO.md`: las ecuaciones (1), (2) y (3) de la guía, la definición de
   R₀, y una sección «Pendiente de decisión» que explique, sin resolverla, la diferencia
   entre la incidencia βSI y βSI/N y su efecto en R₀. Cita las decisiones abiertas 4 a 8
   de la torre.
4. Escribe `docs/DATOS.md` como esqueleto: fuente (portal SIVIGILA, enlace de `AGENTS.md`),
   códigos de evento, y secciones vacías marcadas «por confirmar» para fecha de descarga,
   años, licencia o condiciones de uso, diccionario de columnas, población (DANE) y
   altitud. Agrega la sección «Cómo bajar los datos» con los pasos manuales que haré yo,
   y la advertencia de que los microdatos son registros individuales de salud.
5. Escribe `README.md` con estas secciones: título provisional; una frase de qué es;
   pregunta de investigación; por qué importa (sin cifras); datos (fuente y aviso de que
   no están en el repositorio, enlace a `docs/DATOS.md`); modelo (resumen y enlace a
   `docs/MODELO.md`); métodos numéricos (RK4 propio contra `solve_ivp`, máxima
   verosimilitud con arranques múltiples, perfiles de verosimilitud); estructura de
   carpetas; cómo correr; estado del proyecto (enlace a la torre); cómo se trabaja con el
   agente (un párrafo sobre `AGENTS.md`, encargos, torre y traspasos); autor; licencia
   («por decidir»); y un aviso de que el proyecto está en curso.
6. Escribe `docs/DESCRIPCION_GITHUB.md` con: tres opciones de descripción corta en
   español (una línea cada una), la misma en inglés, y entre cinco y ocho temas
   (topics) en minúsculas con guiones.
7. Corre `git status` y comprueba que nada de `datos/`, ningún `.env` y ningún PDF
   quedaría en el commit.

## Qué no puedes tocar
- `AGENTS.md`, `CLAUDE.md`, `.claude/`, `.gitignore` y `docs/referencia/`.
- `docs/TORRE_DE_CONTROL.md`, salvo al cerrar (tablero y una entrada nueva al final).
- Si para avanzar necesitas cambiar algo de esta lista, no lo cambies: escríbelo como
  PREGUNTA en la bitácora y sigue con otra cosa.

## Para y avísame cuando
- Termines el paso 1 (lista de carpetas que faltan).
- Antes de instalar paquetes (paso 2).
- Termines el README, antes de cerrar: quiero leerlo.

## Está hecho cuando
- [x] Existen todas las carpetas de «Dónde está cada cosa».
- [x] `requirements.txt` tiene versiones exactas y `python -c "import numpy, scipy, pandas, matplotlib, openpyxl"`
      corre sin error con el Python de `.venv`.
- [x] `README.md`, `docs/MODELO.md`, `docs/DATOS.md` y `docs/DESCRIPCION_GITHUB.md` existen.
- [x] `grep -nE "[0-9]{3,}" README.md` no muestra cifras sobre dengue (solo años de
      fechas del congreso o del curso, si las hay).
- [x] `git status` no lista nada de `datos/`, ni `.env`, ni PDF.

## Qué entregas y dónde
- `requirements.txt`, `README.md`, `docs/MODELO.md`, `docs/DATOS.md`,
  `docs/DESCRIPCION_GITHUB.md`, en las rutas de arriba.
- Un reporte corto en `docs/encargos/2026-12-15_armazon_y_readme_REPORTE.md` con: qué
  hiciste, qué no pudiste comprobar y qué espera decisión mía.
- La torre actualizada y una entrada nueva en la bitácora.
