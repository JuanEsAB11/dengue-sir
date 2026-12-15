# aldstadt2012space

**Referencia.** Aldstadt, J., Yoon, I.-K., Tannitisupawong, D., Jarman, R. G., Thomas, S. J., Gibbons, R. V., Uppapong, A., Iamsirithaworn, S., Rothman, A. L., Scott, T. W., y Endy, T. (2012). Space-time analysis of hospitalised dengue patients in rural Thailand reveals important temporal intervals in the pattern of dengue virus transmission. *Tropical Medicine & International Health*, 17(9), 1076-1085.

- DOI: 10.1111/j.1365-3156.2012.03040.x
- Enlaces (2026-12-15): resumen en https://digitalcommons.uri.edu/cmb_facpubs/372; volumen, páginas y año en https://api.crossref.org/works/10.1111/j.1365-3156.2012.03040.x
- Tipo: artículo de revista.
- **Qué se verificó:** el bibliógrafo, el resumen; el testigo, el manuscrito completo en https://pmc.ncbi.nlm.nih.gov/articles/PMC4099473/ (2026-12-15).

## Resumen propio

- **Pregunta:** a qué distancia en el tiempo y en el espacio aparecen agrupados los casos de dengue.
- **Región y periodo:** Kamphaeng Phet, zona rural de Tailandia, de enero de 2009 a mayo de 2011.
- **Datos:** 262 pacientes hospitalizados con dengue confirmado en laboratorio y vivienda ubicada por GPS.
- **Modelo:** ninguno de transmisión. Es un método basado en la prueba de Knox, que busca los intervalos de tiempo en los que los casos quedan más juntos en el espacio.
- **Estimación:** no aplica.
- **Altitud o temperatura:** no lo dice el resumen.
- **Hallazgo principal:** el agrupamiento más fuerte aparece a los 15 a 17 días.

## Datos para la decisión 17 (valor de γ)

- **Qué mide:** intervalo serial, es decir, de enfermedad a enfermedad entre casos sucesivos. No es el tiempo de contagio a contagio ni el periodo infeccioso.
- **Valor:** 15 a 17 días como intervalo serial más probable (resumen). Equivale a γ entre 7/17 = 0,41 y 7/15 = 0,47 por semana (conversión propia).
- **No es una media ni un intervalo de confianza:** es la ventana con el agrupamiento más fuerte, más parecida a una moda. El artículo no da media ni dispersión.
- **Otros intervalos con agrupamiento:** de 2 a 5 días. A menos de 200 m de un caso, el riesgo siguió alto hasta los 32 a 34 días.
- **Qué incluye:** al ser observado entre casos, incluye de hecho el paso completo por el mosquito (deducción).
- **Temperaturas de 1000 a 2000 m en Colombia:** el artículo no da la temperatura del lugar.

## Dudas

- La fecha es la de inicio de síntomas. El valor sale de solo 14 pares de casos a menos de 500 m, con muy pocos pares en la época fresca. El mismo método dio 18 a 19 días en Puerto Rico, según los autores.
- No se sabe quién contagió a quién: el valor se infiere de la cercanía entre casos.

## Por qué sirve

Da un valor observado que no depende de un modelo de transmisión ni de una fórmula de temperatura. Otros trabajos, como `siraj2017temperature`, lo usan para comprobar sus cálculos.

Revisada por el testigo el 2026-12-15: `docs/encargos/2026-12-15_gamma_TESTIGO.md`.
