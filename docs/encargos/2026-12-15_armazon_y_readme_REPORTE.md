# Reporte · Armazón, README y descripción del repositorio

Fecha: 2026-12-15 · De: Claude Code · Para: JuanEs
Encargo: `docs/encargos/2026-12-15_armazon_y_readme.md`

## Qué hice

- **Carpetas:** creé `bibliografia/pdfs/`, la única que faltaba. Git la ignora.
- **Entorno:** creé `.venv` con Python 3.13.3 e instalé numpy, scipy, pandas, matplotlib y
  openpyxl. `requirements.txt` tiene las versiones exactas de esos paquetes y sus dependencias.
- **`docs/MODELO.md`:** ecuaciones (1) a (3) y R₀ de la guía, y la diferencia entre βSI y βSI/N,
  sin resolverla. Es provisional.
- **`docs/DATOS.md`:** esqueleto con fuentes, códigos de evento, advertencia y pasos de descarga.
- **`README.md`:** aprobado por JuanEs con cambios. Por su decisión no lleva las secciones
  «estado del proyecto» y «cómo se trabaja con el agente», que el encargo pedía.
- **`docs/DESCRIPCION_GITHUB.md`:** tres descripciones en español, tres en inglés y ocho temas.
- **Torre:** tablero al día, decisiones abiertas 14 a 16 y dos entradas en la bitácora.

## Qué comprobé, corriéndolo

- Existen todas las carpetas de «Dónde está cada cosa».
- Los cinco paquetes se importan sin error con el Python de `.venv`.
- `pip install --dry-run -r requirements.txt` no pide nada nuevo.
- `grep -nE "[0-9]{3,}" README.md` no muestra cifras sobre dengue.
- Los enlaces internos del README apuntan a archivos que existen.
- `git status` no lista nada de `datos/`, ni `.env`, ni PDF.
- De los archivos que ya estaban en git, solo cambió `docs/TORRE_DE_CONTROL.md`.

## Qué no pude comprobar

- Cómo se ve el README en GitHub.
- Si `requirements.txt` se instala en Linux, en Mac o con otra versión de Python.
- Los pasos de descarga del portal SIVIGILA: no abrí el portal. Los nombres de los filtros, el
  formato de los archivos y las condiciones de uso siguen por confirmar.
- La hipótesis de «Por qué importa» en el README: no tiene respaldo bibliográfico todavía.

## Qué espera decisión de JuanEs

- El commit de este encargo. No hice commit ni push.
- Qué descripción corta usar en GitHub.
- La licencia y si el repositorio arranca privado (decisión abierta 12).
- Las decisiones abiertas nuevas 14, 15 y 16: cantidad que se compara con los casos,
  condiciones iniciales y unidad de tiempo.
- Las decisiones 4 a 8, antes de programar el modelo. El encargo 02 (bibliografía) reúne
  información para las decisiones 1, 4, 6, 7, 8 y 10.
