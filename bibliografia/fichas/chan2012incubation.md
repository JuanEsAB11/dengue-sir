# chan2012incubation

**Referencia.** Chan, M., y Johansson, M. A. (2012). The Incubation Periods of Dengue Viruses. *PLoS ONE*, 7(11), e50972.

- DOI: 10.1371/journal.pone.0050972
- Enlace abierto: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0050972 (2026-12-15)
- Tipo: artículo de revista.
- **Qué se verificó:** texto completo en HTML, leído mediante el extracto automático de la herramienta. Las ecuaciones 1 y 2 y las tablas 1 a 3, con los coeficientes, son imágenes y no se leyeron.

## Resumen propio

- **Pregunta:** cuánto duran las dos incubaciones del dengue, la de la persona y la del mosquito, y cuánto varían.
- **Región y periodo:** revisión de estudios publicados. Los del mosquito son de 1905 a 1987; los de personas, de 1903 a 2011.
- **Datos:** 146 observaciones en mosquitos, de 8 estudios (140 de *Aedes aegypti* y 6 de *Aedes albopictus*), y 204 en personas, de 35 estudios.
- **Modelo:** modelos de tiempo hasta un evento: exponencial, Weibull, gamma y lognormal. Los del mosquito incluyen la temperatura; todos, un efecto propio de cada estudio.
- **Estimación:** bayesiana, por MCMC. Comparación por DIC.
- **Altitud o temperatura:** la temperatura entra como covariable. La altitud no aparece en lo leído.
- **Hallazgo principal:** el lognormal es el que mejor describe la incubación en el mosquito, que se acorta mucho con el calor.

## Datos para la decisión 17 (valor de γ)

- **Incubación extrínseca (en el mosquito):** desde que el mosquito pica a una persona con virus hasta que puede contagiar. No incluye la espera hasta la siguiente picadura.

  | Temperatura | Media (IC 95 %) | Intervalo central del 95 % |
  |---|---|---|
  | 25 °C | 15 días (10 a 20) | 5 a 33 días |
  | 30 °C | 6,5 días (4,8 a 8,8) | 2,4 a 15 días |

  Son del modelo lognormal (texto de resultados). A 30 °C, la media va de 4,7 días (Weibull) a 6,5 (lognormal).

- **Incubación intrínseca (en la persona):** desde el contagio hasta los síntomas. Media de 5,9 días; intervalo central del 95 %, de 3,4 a 10 días (lognormal), con las 153 observaciones de los 8 estudios anteriores a 1940. No es el periodo infeccioso.
- **Temperaturas medidas:** de 16,4 a 35,0 °C, con mediana de 26,5 °C. En 92 de las 146 observaciones la temperatura no se midió: se tomó de promedios climáticos.
- **Temperaturas de 1000 a 2000 m en Colombia:** entran en el rango de los datos, pero el texto no publica medias por debajo de 25 °C. Tjaden y otros (2013, DOI 10.1371/journal.pntd.0002207, abierto el 2026-12-15 y sin ficha) advierten que los experimentos por debajo de 20 °C son muy escasos.

### Fórmula, confirmada por el testigo con las tablas 1 y 2

`siraj2017temperature` toma de aquí un lognormal con escala e^(2,9 − 0,08·T) y forma 4,9. La lectura que reproduce las medias publicadas es que esa expresión es la media del **logaritmo** del tiempo y que 4,9 es la precisión (el inverso de la varianza):

media en días = exp( e^(2,9 − 0,08·T) + 1/(2·4,9) )

La versión gamma de la tabla 2 tiene media exp(7,9 − 0,21·T). `choo2026measuring` toma esos coeficientes, pero sin la exponencial, así que sus tiempos no son los de esta fuente.

Recalculado con un script por el testigo, con los coeficientes redondeados de la tabla 2. La diferencia con lo publicado es por ese redondeo: con 2,893 y −0,0774 salen 15 y 6,5 días, y la columna lognormal sería de 98, 39, 15, 8,7 y 6,5 días. Por debajo de 25 °C, tómese como extrapolación muy incierta. La última columna usa la función de Brière de la tabla de `huber2018seasonal`, como 1/PDR.

| T (°C) | Lognormal (días) | Gamma (días) | Brière, 1/PDR (días) |
|---|---|---|---|
| 18 | 82 | 62 | 21,6 |
| 21 | 33 | 33 | 13,9 |
| 25 | 13 (publicado: 15) | 14 | 9,2 |
| 28 | 7,7 | 7,5 | 7,3 |
| 30 | 5,8 (publicado: 6,5) | 5,0 | 6,5 |

Las fórmulas coinciden cerca de 28 a 30 °C y se separan mucho por debajo de 25 °C.

## Dudas

- A 18 °C la fórmula da una incubación mucho más larga que la vida normal de un mosquito: pocos llegarían a contagiar. El tiempo entre contagios que sí ocurren sería más corto que lo que sugiere esa media (deducción).
- Temperatura constante o promedio: los autores dicen que es una simplificación.
- Sin los datos censurados por la derecha, el efecto de la temperatura baja a la mitad (−0,04 en vez de −0,08, tabla 2): unos 22 días a 20 °C en vez de 43 (cálculo del testigo). Los autores prefieren el modelo con todos los datos.

## Por qué sirve

Es la fuente primaria de la incubación en el mosquito según la temperatura, usada por los trabajos de tiempo entre contagios. Muestra que la diferencia entre 25 y 30 °C ya es de más del doble.

Revisada por el testigo el 2026-12-15: `docs/encargos/2026-12-15_gamma_TESTIGO.md`.
