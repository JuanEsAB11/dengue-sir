# Reporte · Encargo 02: revisión bibliográfica

Fecha: 2026-12-15 · De: Claude Code · Para: JuanEs
Encargo: `docs/encargos/2026-12-15_bibliografia.md`

## Qué se hizo

Seis búsquedas, una por una, con el subagente `bibliografo`. La síntesis está en
`docs/ESTADO_DEL_ARTE.md` y los destinos en `docs/DESTINOS.md`. Ninguno de los dos decide.

| Pregunta | Fichas |
|-|-|
| P1. Modelos de dengue en Colombia | 6 |
| P2. Altitud y temperatura | 10 |
| P3. Máxima verosimilitud | 10 |
| P4. Optimización bayesiana | 10 |
| P5. Destinos sin cobro | 10 |
| P6. Congreso | 1 |
| **Total** | **47** |

## Lo principal

1. **El resumen del congreso se envía a más tardar el 5 de febrero de 2027.**
2. **Un preprint cierra la revista Biomédica**, y arXiv normalmente no acepta investigación de pregrado.
3. No encontramos ningún trabajo que estime β, γ o R₀ por zonas de altitud en Colombia.
4. Con solo casos notificados no se pueden separar el contagio, la fracción notificada y la inmunidad
   previa. Al menos una tiene que venir de otra fuente. Si se supone S(0) = N, se estima el número
   efectivo, no R₀.

## Qué se comprobó

- Las 47 claves están en `INDICE.md`, en `referencias.bib` y en `fichas/` (con un script).
- Todas las fichas dicen qué se verificó y llevan la fecha.
- Todas las claves citadas en los dos documentos de síntesis tienen ficha, y todas las fichas
  aparecen en uno de los dos (con un script).
- Segunda lectura independiente de la página: las referencias de `becerra2026stochastic`,
  `medina2017difusion`, `catano2023disturbances` y `lizarralde2020sensitivity`; las cifras de
  `catano2023disturbances`; la regla de preprints y el cobro de Biomédica; el cobro de la Revista
  Colombiana de Estadística; y las fechas del congreso.

## Revisión del testigo

El subagente `testigo`, que no participó en la búsqueda, cotejó las 47 fuentes con su página o texto
original, por tandas. Todas existen y ninguna figura como retractada. La mayoría necesitó correcciones,
ya aplicadas. Informes en `docs/encargos/`: `2026-12-15_bibliografia_TESTIGO.md` (cinco al azar), y los
terminados en `_P1`, `_P2`, `_P3` (con fórmulas transcritas), `_P4` y `_P5P6`. El testigo no revisó
cómo quedaron los textos después de corregirlos.

## Qué no se pudo comprobar

- El contenido de `raue2009profile`, `becerra2026stochastic` y `medina2017difusion`: solo se leyó el
  resumen.
- El texto de revista de `chen2024practical` y `karami2025comparative`: se leyó el preprint.
- Lo que solo está en PDF, suplementos o figuras. La lista por fuente está en cada informe del testigo.
- De cuatro fuentes solo se leyó el resumen; están marcadas con (R) en `ESTADO_DEL_ARTE.md`.

## Por confirmar

**Fuentes sin ficha**

- Arias y otros (2018), Cali, DOI 10.17230/ingciencia.14.28.3: no abrió.
- Lizarralde-Bejarano y otros (2017), Bello, DOI 10.1016/j.apm.2016.11.022: no abrió.
- Kache y otros (2024), preprint de medRxiv, 1120 municipios y gradiente de altitud: no abrió. Parece
  muy pertinente.
- Earn, Park y Bolker (2024), DOI 10.1007/s11538-024-01326-9, tutorial para ajustar ecuaciones
  diferenciales a casos: solo en PDF.
- Karami y otros (2026), arXiv:2606.08475, Poisson y binomial negativa en un SIR: solo en PDF.
- Sarti y otros (2016), DOI 10.1016/j.ijid.2016.01.015, subregistro: no se abrió.
- Gutmann y Corander (2016), JMLR 17(125): solo se leyó el resumen.

**Datos dudosos dentro de las fichas**

- `carabali2021assessing`: las cifras de dengue no cuadran entre sí.
- `marcelo2023spatial`: da dos signos para la altitud, de dos modelos distintos, y no los concilia.
- `huber2018seasonal`: el resultado de Medellín no se usa; su temperatura parece de Rionegro.
- Padilla y otros (2012), citado en `ruiz2016presencia`: abrir el original por los casos sobre 1800 m.
- `raue2009profile`: su contenido no se pudo cotejar; la revista pide un control antirrobots.
- `lizarralde2020sensitivity`: su R₀ menor que 1 se debe a una población inicial de mosquitos en el tope; no usarlo.
- `lopez2019forecasts`: su R₀ no es fiable y su DOI no abre; se cita con el enlace de la revista.

**Destinos y congreso:** las listas están en `docs/DESTINOS.md`.

## Lo que conviene que abras tú

1. Raue y otros (2009), fórmulas 7, 8 y 10: https://doi.org/10.1093/bioinformatics/btp358
2. La tesis de Vásquez, por los cortes de altitud: https://repositorio.unal.edu.co/handle/unal/76319
3. Earn, Park y Bolker (2024), por el método.

## Qué espera tu decisión

- Las decisiones 1, 4, 6, 7, 8 y 10 ya tienen su sección en `docs/ESTADO_DEL_ARTE.md`, y la 13 en
  `docs/DESTINOS.md`.
- El commit.

## Incidencias

- A los subagentes se les negó tres veces el permiso para escribir fichas. El mensaje no decía la
  causa. Nadie rodeó la negativa: se paró y se pidió permiso. De P1 quedaron tres fuentes sin ficha,
  por decisión de JuanEs.
- El PDF de una tesis se descargó sin querer, fuera del repositorio. El bibliógrafo dijo que no lo leyó.
- La fecha límite de resúmenes se corrigió en `AGENTS.md` con autorización de JuanEs.
- Al testigo se le bloqueó un comando que incluía `rm`; no se ejecutó ni se borró nada.
- No se instaló nada ni se aceptaron términos.
