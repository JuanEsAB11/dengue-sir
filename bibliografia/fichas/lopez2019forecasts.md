# lopez2019forecasts

**Referencia.** López-Montenegro, L. E., Pulecio-Montoya, A. M., y Marcillo-Hernández, G. A. (2019). Dengue Cases in Colombia: Mathematical Forecasts for 2018–2022. *MEDICC Review*, 21(2-3), 38-45.

- DOI: 10.37757/MR2019.V21.N2-3.8. **No funciona:** doi.org y Crossref responden 404 (comprobado el 2026-12-15). Está bien copiado, así que se cita con el enlace de la revista.
- **Enlace para citar:** https://mediccreview.org/dengue-cases-in-colombia-mathematical-forecasts-for-2018-2022/ (2026-12-15)
- Otros enlaces abiertos (2026-12-15): https://repositorio.umariana.edu.co/handle/20.500.14112/29006?show=full (autores, año, título y resumen) y el registro de Europe PMC, PMID 31373583 (revista, volumen, páginas y DOI)
- Tipo: artículo de revista.
- **Qué se verificó:** primero, solo el resumen. Después de la revisión del testigo, el texto en la página de la revista; las ecuaciones son imágenes y las leyó el testigo. Corregida el 2026-12-15.
- **Por cotejar con el PDF:** las ecuaciones y el valor inicial, que en la página son imágenes.

## Resumen propio

- **Pregunta:** cuántos casos de dengue se esperan en Colombia entre 2018 y 2022.
- **Región y periodo:** Colombia, total nacional; datos de 2009 a 2017.
- **Datos:** casos por semana epidemiológica del Instituto Nacional de Salud.
- **Modelo:** primero un modelo de series de tiempo (ARIMA) para pronosticar; después, un modelo de ecuaciones diferenciales ajustado al pronóstico de 2019, el año con más casos esperados. Solo tiene susceptibles e infectados humanos, en fracciones de la población.
- **Ecuaciones:** p' = μ(1 − p) − B·p·q; q' = B·p·q − (μ + θ)·q, con p los susceptibles, q los infectados, B la «capacidad vectorial» y θ la recuperación.
- **Estimación:** mínimos cuadrados no lineales.
- **Altitud o temperatura:** no lo dice el resumen.
- **Hallazgo principal:** el R₀ estimado supera 1 en los cuatro trimestres de 2019, y de ahí los autores concluyen que el dengue persistiría ese año.

## Datos para las decisiones de la torre

- **Forma de la incidencia:** B·p·q, es decir, βSI con fracciones de la población. B ocupa el lugar de β.
- **Qué es N:** el total vale 1; trabaja con fracciones.
- **Incluye mosquito:** no como compartimento. Su efecto queda dentro de B.
- **Qué se compara con los casos:** el modelo se ajusta a casos **pronosticados** para 2019, no a casos observados. Los compara con la fracción de infectados, q.
- **Condiciones iniciales:** q(1) = 0,1099, tomado de los 1099 casos de la semana 1. Ver «Dudas».
- **Unidad de tiempo:** semana. Los parámetros se estiman por trimestre.
- **Lugar y periodo:** Colombia; parámetros para 2019.
- **Método de estimación:** mínimos cuadrados no lineales. No es máxima verosimilitud.
- **Valores por trimestre de 2019** (la capacidad vectorial B hace de β):

  | | 1 | 2 | 3 | 4 |
  |---|---|---|---|---|
  | Capacidad vectorial | 0,1720 | 0,1705 | 0,1204 | 0,2147 |
  | Tasa de recuperación (γ) | 0,0992 | 0,0838 | 0,1177 | 0,1535 |
  | R₀ | 1,73 | 2,03 | 1,02 | 1,40 |

## Dudas

- **Su R₀ no conviene ni como orden de magnitud** (deducción). Normaliza los casos por 10 000 y 1099 casos quedan como 0,1099: el 11 % de la población infectada al empezar. Además, describe un pronóstico, no un brote observado.
- Los R₀ de la tabla coinciden con B/(μ + θ), con μ = 1/3848 por semana (recalculado), lo que respalda la lectura de las ecuaciones.
- Si θ es por semana, 0,0992 equivale a unas diez semanas de infección, demasiado para dengue (deducción).

## Por qué sirve

Es un antecedente colombiano de modelo solo en humanos, con βSI en fracciones y datos semanales del INS. Sirve por su forma, no por sus valores.
