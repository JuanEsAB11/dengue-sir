# ortega2024climate

**Referencia.** Ortega-Lenis, D., Arango-Londoño, D., Hernández, F., y Moraga, P. (2024). Effects of climate variability on the spatio-temporal distribution of Dengue in Valle del Cauca, Colombia, from 2001 to 2019. *PLoS ONE*, 19(10), e0311607.

- DOI: 10.1371/journal.pone.0311607
- Enlace abierto: https://pmc.ncbi.nlm.nih.gov/articles/PMC11460706/ (2026-12-15)
- Tipo: artículo de revista.
- **Qué se verificó:** texto completo en HTML, leído mediante el extracto automático de la herramienta. Las cifras de riesgo se volvieron a consultar y salieron como cita literal.

## Resumen propio

- **Pregunta:** cómo influyen la temperatura, la lluvia y la humedad en el riesgo de dengue, y con cuánto retraso.
- **Región y periodo:** municipios del Valle del Cauca. Datos de 2000 a 2019; el modelo usa de 2001 a 2019.
- **Datos:** 170 977 casos del SIVIGILA, por municipio y mes; clima de ERA5 (Copernicus), alrededor de cada cabecera.
- **Modelo:** estadístico, binomial negativo, con población como referencia, efectos espaciales y de época del año, y relaciones no lineales con retraso de 0 a 6 meses. No tiene ecuaciones de transmisión.
- **Estimación:** bayesiana aproximada (INLA, en R).
- **Altitud o temperatura:** la temperatura es la variable principal. La altitud no entra en el modelo.
- **Hallazgo principal:** el riesgo sube con la temperatura hasta un máximo a 26 °C y luego baja.

## Datos para las decisiones de la torre

- **Departamentos o lugares:** Valle del Cauca.
- **Rango de altitudes:** no lo da. Cita un solo valor, 1561 m, para el área de estudio.
- **Cortes de altitud y justificación:** ninguno.
- **Temperatura asociada:** media general de 22,6 °C, que sirve de referencia. Buenaventura pasa de 29 °C casi todo el año y Calima ronda los 23 °C.
- **Medida de dengue:** casos mensuales notificados, expresados como riesgo relativo.
- **Relación entre temperatura y riesgo:** máximo de 1,40 (IC 95 %: 1,17 a 1,67) a 26 °C, con retraso de 0 a 2 meses; por debajo de 1 desde 27,5 °C. Es una curva ajustada, en °C, sin fórmula cerrada. La curva va de unos 16,5 a 30,5 °C. Sumando todos los retrasos, el máximo está cerca de 25 °C (1,26), y el riesgo baja a alrededor de 0,75 a 22 °C, 0,35 a 20 °C y 0,1 a 18 °C (leído a ojo en la figura 3).
- **¿Compara parámetros entre zonas?** Compara riesgo entre municipios, no β, γ ni R₀, ni zonas de altitud.
- **Periodo:** 2001 a 2019.

## Dudas

- Revisada por el testigo y corregida el 2026-12-15.
- El aumento del riesgo es de 35 % en el resumen y de 40 % en la discusión. El 1,40 de los resultados coincide con el segundo.
- Habla de 42 municipios en casi todo el texto y de 43 en la descripción del modelo.
- Las temperaturas se corrigieron con una sola estación, de Cali, y los autores admiten que eso pudo inflarlas en algunos municipios. Cotejar antes de usar los 26 y 27,5 °C como límites.

## Por qué sirve

Muestra, con casos del SIVIGILA de un departamento andino, que el efecto de la temperatura no es una recta. También indica que el Valle del Cauca tiene muchos casos en una serie larga, aunque no dice cómo se reparten por altitud.
