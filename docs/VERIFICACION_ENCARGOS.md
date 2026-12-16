# Verificación de los seis encargos

Hecha por Claude Code el 2026-12-16, a pedido de JuanEs. No es una revisión independiente: los encargos los hizo la misma herramienta. Cada punto de
«Está hecho cuando» se volvió a comprobar.

| Encargo | Puntos | Se cumplen | Evidencia |
|-|-|-|-|
| 01 Armazón y README | 5 | 5 | Carpetas, archivos y paquetes comprobados. Ni `datos/`, ni `.env`, ni PDF en todo el historial de git. El punto «README sin cifras de dengue» valía antes de tener datos |
| 02 Bibliografía | 4 | 4 | 55 fichas, 55 entradas en el `.bib` y 55 en el índice: las mismas. Todas dicen qué se verificó y tienen DOI o enlace |
| 03 Método simulado | 5 | 5 | `replicar.py`: 9 de 9 muestras coinciden con diferencia cero |
| 04 γ y el orden | 5 | 5 | Lo mismo. `docs/GAMMA.md` pasó por el testigo |
| 05 Datos | 6 | **5** | `10_prueba_datos.py`: 25 de 25. 27 municipios sin vacíos. Ninguna tabla por municipio y semana en `resultados/`. Falta: condiciones de uso del INS |
| 06 Ajuste | 4 | 4 | El cuaderno `02_generacion` repite el ajuste y las comprobaciones, y coinciden. El testigo lo revisó |

## Vacíos que se cerraron hoy
- Las casillas de los encargos 01, 02, 03, 05 y 06 nunca se habían marcado.
- **Los cuadernos no existían.** Ya están: `01_experimentacion.ipynb` y `02_generacion.ipynb`.
- **No se había abierto la guía para autores de la Revista Colombiana de Estadística.** La ficha decía que acepta español; la guía dice que solo considera
  artículos en inglés. Corregido en la ficha y en `docs/DESTINOS.md`.
- Condiciones de uso del DANE: estaban por confirmar. Autoriza el uso citando la fuente; el artículo la cita.
- El artículo no decía con qué olas se probó el criterio de validez. Ya lo dice, y que unas olas más lentas serían más difíciles de detectar.
- El artículo ya se compiló con Tectonic, con autorización de JuanEs: tres PDF de 13 páginas, revisados a la vista.

## Vacíos que siguen abiertos
| Qué | Por qué sigue abierto |
|-|-|
| Condiciones de uso de los microdatos del INS (encargo 05) | JuanEs aplazó la consulta el 2026-12-16 |
| Cotejar con el PDF las fuentes citadas (encargo 02) | Casi todas se leyeron en la web, varias en preprint o sin suplementos. Solo `raue2009profile` se cotejó con el PDF |
| El límite del 10 % de infectados iniciales no está en `docs/MODELO.md` | La regla 11 pide la palabra de JuanEs. Está en la torre, en el programa y en el artículo |
| `docs/MODELO.md` dice que los valores de inmunidad previa «están por decidir» | Ya se decidieron (0, 30 y 50 %, en la regla). Mismo motivo |
| La regla dice «Fuente de la temperatura: por confirmar» | Ya se sabe: IDEAM (`docs/DATOS.md`). La regla está congelada y no se toca |
| La diferencia con el INS en 2016 (783 frente a 847 casos) | Sin explicación. El artículo lo dice; no afecta a 2024 |
| Decisiones 9 (parámetro «RCR») y 12 (licencia del repositorio), fecha y requisitos del curso | Son de JuanEs |
