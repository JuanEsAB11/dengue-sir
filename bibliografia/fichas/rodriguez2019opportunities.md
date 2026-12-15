# rodriguez2019opportunities

**Referencia.** Rodriguez-Barraquer, I., Salje, H., y Cummings, D. A. (2019). Opportunities for improved surveillance and control of dengue from age-specific case data. *eLife*, 8, e45474.

- DOI: 10.7554/eLife.45474
- Enlace abierto: https://pmc.ncbi.nlm.nih.gov/articles/PMC6579519 (2026-12-15)
- Tipo: artículo de revista.
- **Qué se verificó:** texto en HTML, leído mediante el extracto automático de la herramienta, salvo el último tramo de la página. La tabla 2 hay que cotejarla con el PDF.

## Resumen propio

- **Pregunta:** qué se puede saber de la intensidad de transmisión del dengue a partir de la edad de los casos notificados.
- **Región y periodo:** varios países. En Colombia, 28 departamentos y, aparte, 211 municipios con al menos 200 casos, con datos de 2007 a 2012 según la tabla 1.
- **Datos:** casos por edad notificados al Instituto Nacional de Salud y censo del DANE.
- **Modelo:** fuerza de infección, es decir, la tasa a la que se contagian las personas susceptibles, deducida de la edad de los casos. No es un SIR ajustado a una curva semanal.
- **Estimación:** inferencia bayesiana por muestreo (MCMC, con RStan).
- **Altitud o temperatura:** se comparan con la fuerza de infección ya estimada de cada municipio.
- **Hallazgo principal:** en Colombia, la fuerza de infección baja con la altitud y sube con la temperatura media. La incidencia reciente, en cambio, no se correlacionó con ninguna de las dos.

## Datos para las decisiones de la torre

- **Departamentos o lugares:** 28 departamentos. Lo leído no lista los municipios.
- **Rango de altitudes:** no se encontró en lo leído: por confirmar.
- **Cortes de altitud:** ninguno. La altitud entra como variable continua, por cada 100 m.
- **Temperatura asociada:** media del municipio. Valores por municipio: por confirmar.
- **Medida de dengue:** fuerza de infección promedio de los últimos 20 años. Es por año, sumando los cuatro serotipos. Los municipios excluidos por tener pocos casos tenían, en promedio, menor fuerza de infección. Revisada por el testigo y corregida el 2026-12-15.
- **Relación con la altitud:** −0,005 por cada 100 m (IC 95 %: −0,006 a −0,003; R² = 0,21). Ajustada por densidad de población y precipitación, −0,007 (−0,008 a −0,006); ese modelo explica el 35 % de la variación.
- **Relación con la temperatura:** +0,006 por °C (0,004 a 0,007; R² = 0,19). Es lineal y descriptiva; no da un rango de validez.
- **¿Compara parámetros entre zonas?** Entre municipios, sí (fuerza de infección). No estima β, γ ni R₀ por zona de altitud.
- **Periodo:** 2007 a 2012.

## Por qué sirve

Es la evidencia más directa encontrada de que un parámetro de transmisión cambia con la altitud en Colombia, con datos del INS. Deja ver también que la incidencia sola puede no mostrar ese cambio.
