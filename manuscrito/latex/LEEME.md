# El artículo en LaTeX

| Archivo | Qué es |
|-|-|
| `article_en.tex` | El artículo en inglés, para la Revista Colombiana de Estadística |
| `article_en_blind.tex` | El mismo texto sin nombre ni afiliación, para los evaluadores |
| `article_es.tex` | La versión en español |
| `articulo.sty` | El estilo. Propio: **no es la plantilla oficial `revcoles`**, que la revista recomienda y pide al aceptar el artículo |
| `article_*.pdf` | Los tres artículos ya compilados, de 13 páginas cada uno |
| `referencias.bib`, `figuras/` | Las 16 fuentes citadas y las figuras en los dos idiomas |

**Compilar.** En este computador, desde esta carpeta: `../../.venv/tectonic/tectonic.exe article_en.tex` (Tectonic 0.17.0, solo dentro de `.venv`).
En Overleaf: subir esta carpeta completa y escoger el archivo principal. En un computador con LaTeX:
`pdflatex article_en`, `bibtex article_en`, `pdflatex article_en` dos veces.

**Comprobar las cifras:** `python scripts/16_revisar_manuscrito.py`. **Volver a dibujar las figuras:** `python scripts/17_figuras_articulo.py`.

Un cambio de contenido se hace en las dos lenguas. La revista solo considera artículos en inglés y pide el correo del autor, que falta agregar en
`\nota{...}`: <https://revistas.unal.edu.co/public/journals/28/public/InformationAuthors.pdf>.
