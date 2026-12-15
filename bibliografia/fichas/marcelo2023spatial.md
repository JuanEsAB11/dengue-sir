# marcelo2023spatial

**Referencia.** Marceló-Díaz, C., Lesmes, M. C., Santamaría, E., Salamanca, J. A., Fuya, P., Cadena, H., Muñoz-Laiton, P., y Morales, C. A. (2023). Spatial Analysis of Dengue Clusters at Department, Municipality and Local Scales in the Southwest of Colombia, 2014–2019. *Tropical Medicine and Infectious Disease*, 8(5), 262.

- DOI: 10.3390/tropicalmed8050262
- Enlace abierto: https://pmc.ncbi.nlm.nih.gov/articles/PMC10222113/ (2026-12-15)
- Tipo: artículo de revista.
- **Qué se verificó:** texto completo en HTML, leído mediante el extracto automático de la herramienta. Los coeficientes hay que cotejarlos con el PDF (ver «Dudas»).

## Resumen propio

- **Pregunta:** dónde se agrupa el dengue en el Cauca, y qué factores del ambiente lo explican dentro de un municipio.
- **Región y periodo:** departamento del Cauca y, en detalle, el municipio de Patía. El título dice 2014 a 2019; el total departamental que cita es de 2012 a 2018 y los casos de Patía son de 2015 a 2019.
- **Datos:** unos 3023 casos en el departamento; en Patía, 180 casos usados de 246.
- **Modelo:** estadístico y espacial, sin ecuaciones de transmisión: búsqueda de conglomerados y un modelo de Poisson con efecto de vecindad entre 104 veredas.
- **Estimación:** bayesiana jerárquica en la parte de Patía.
- **Altitud o temperatura:** altitud, temperatura mínima y precipitación como variables por vereda; el modelo final usa solo las dos primeras.
- **Hallazgo principal:** la altitud y la temperatura mínima pesaron más que la lluvia. Se espera probabilidad alta de dengue en 18 de las 104 veredas.

## Datos para las decisiones de la torre

- **Departamentos o lugares:** Cauca; Patía en detalle.
- **Rango de altitudes:** Patía va de 536 a 3264 m, con la cabecera a 910 m. La altitud media del Cauca es de 1693 m.
- **Cortes de altitud y justificación:** no define zonas en los métodos. La discusión usa las franjas climáticas de Caldas-Lang: bajo 1000 m, cálido, donde sitúa la mayor transmisión; de 1000 a 2000 m, templado (17,5 a 24 °C); sobre 2000 m, frío.
- **Temperatura asociada:** media de Patía entre 25 y 27 °C; mínima entre 15 y 19 °C.
- **Medida de dengue:** casos por vereda. Casos del Cauca por año, de 2014 a 2018: 378, 631, 803, 96 y 177 (para 2014 la fuente también da 376).
- **Coeficiente de la altitud:** −0,02165 (intervalo del 95 %: −0,03802 a −0,006483) en la tabla 2, en escala logarítmica y por cada 10 m. Ver «Dudas».
- **Función entre temperatura y transmisión:** no hay una función mecánica.
- **¿Compara parámetros entre zonas?** Compara riesgo entre veredas, no β, γ ni R₀.
- **Periodo:** el artículo usa varios; ver arriba.

## Dudas

- **El signo de la altitud se contradice.** La sección 3.2 da +0,0197 y dice que la altitud influye de forma positiva; la tabla 2 y la discusión dan −0,02165. El primero viene de una regresión de Poisson previa, sin efecto espacial; el segundo, del modelo bayesiano principal. El artículo no los concilia y advierte problemas de convergencia en el coeficiente de la temperatura mínima.
- **La temperatura mínima también choca:** 45,185 en el texto y −3,194 en la tabla 2.
- Revisada por el testigo y corregida el 2026-12-15.
- No citar signo ni magnitud de ninguno de los dos sin revisar el PDF.

## Por qué sirve

Ofrece un departamento andino con mucho desnivel y un corte de 1000 m ligado a una clasificación climática. Los 3023 casos en varios años ayudan a juzgar si el Cauca tiene datos suficientes.
