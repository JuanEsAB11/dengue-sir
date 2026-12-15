# choo2026measuring

**Referencia.** Choo, E. L. W., Parag, K. V., Chow, J. Y., y Lim, J. T. (2026). Measuring real-time disease transmissibility with temperature-dependent generation intervals. *PLoS Computational Biology*, 22(1), e1013820.

- DOI: 10.1371/journal.pcbi.1013820
- Enlaces abiertos (2026-12-15): https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1013820 y, para la tabla 1 y las ecuaciones 1 y 2, el XML de Europe PMC, https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12854435/fullTextXML
- Tipo: artículo de revista, del 21 de enero de 2026.
- **Qué se verificó:** texto en HTML y tabla 1 en XML (solo los primeros 100 000 de 246 670 caracteres de ese XML), con el extracto automático de la herramienta. No se leyeron las figuras ni el suplemento S1.

## Resumen propio

- **Pregunta:** si conviene que el tiempo entre contagios cambie con la temperatura de cada día al estimar el número de reproducción en tiempo real.
- **Región y periodo:** casos de Singapur de 2012 a 2024; simulaciones con temperaturas de Singapur, del norte de Tailandia y dos series sintéticas.
- **Datos:** casos de dengue y temperatura media diaria.
- **Modelo:** ecuación de renovación: los casos de hoy salen de los anteriores, pesados por el tiempo entre contagios. Casos con distribución de Poisson.
- **Ecuación del intervalo:** w(T) = I_H + T_HM + I_M*(T) + T_MH, suma de cuatro etapas.
- **Estimación:** filtro bayesiano recursivo.
- **Altitud o temperatura:** la temperatura cambia la incubación en el mosquito. La altitud no aparece en lo leído.
- **Hallazgo principal:** con un intervalo que depende de la temperatura, los resultados coinciden más con un método que no necesita suponer ningún intervalo (75,0 % frente a 48,0 % del tiempo).

## Datos para la decisión 17 (valor de γ)

- **Qué mide:** el artículo lo llama tiempo entre contagios, pero lo aproxima con el intervalo serial (síntoma a síntoma).
- **Etapas (tabla 1, leída en el XML):**

  | Etapa | Distribución |
  |---|---|
  | Incubación intrínseca (humana) | Gamma(forma 16, tasa 2,7) |
  | De la persona al mosquito | exponencial(1) |
  | Incubación extrínseca, según la temperatura | La tabla dice Gamma(forma 4,3, tasa 7,9 − 0,21·T); el código usa tasa 1/(7,9 − 0,21·T), con media 4,3·(7,9 − 0,21·T) días y T en °C |
  | Incubación extrínseca, sin temperatura | exponencial(0,23) |
  | Del mosquito a la persona | exponencial(1) |

- **Espera hasta la picadura y vida del mosquito:** no son etapas aparte. Las dos etapas de paso duran en promedio un día cada una, mucho menos que la vida del mosquito en `siraj2017temperature`.
- **14,9 días en Singapur y 16,7 en el norte de Tailandia:** el artículo los llama medias, pero su código promedia la moda de cada día (`which.max`). El testigo los reprodujo así. Las medias, recalculadas por él, son de unos 16,7 y 18,9 días, o γ de 0,42 y 0,37 por semana. El rango de 13 a 18 días de Singapur también es de modas. Son valores calculados con etapas supuestas, no estimados con casos.
- **Dispersión:** da varianzas de 0,66 y 2,49. Parecen ser la variación de la media en el tiempo y no la dispersión entre contagios (deducción): no usarlas como dispersión.
- **Modas (texto):** 11,5 días a 33 °C y 8 días a 37 °C.
- **Valor fijo que usan para comparar:** 10 días, que es la moda; la media de esa distribución es de 12,3 días (cálculo del testigo).
- **Temperaturas:** Singapur, de 24,6 a 30,0 °C. Norte de Tailandia, de 18,0 a 29,0 °C (texto), con media de unos 25,4 °C (leída en la figura B del suplemento por el testigo).
- **Temperaturas de 1000 a 2000 m en Colombia:** el rango de Tailandia llega a 18,0 °C, pero solo publican el promedio de los 200 días. Con su código, el testigo obtiene medias de 22 días a 22 °C y 24 a 20 °C; arrastran la fórmula sin exponencial, así que no conviene usarlas solas.

## Dudas

- **La tabla 1 no puede leerse al pie de la letra.** Con tasa 7,9 − 0,21·T, la media 4,3/tasa sería de 1,6 días a 25 °C y de 2,7 a 30 °C: crecería con el calor, al revés de lo que dice el artículo. Resuelto por el testigo con el código de los autores: la tasa es el inverso, 1/(7,9 − 0,21·T), y la media, 4,3·(7,9 − 0,21·T): 11,4 días a 25 °C y 8,7 a 28 °C. No es la fórmula de `chan2012incubation`, cuya media es exp(7,9 − 0,21·T), y se aparta mucho de ella en el frío: 17,7 días frente a 62 a 18 °C.
- Las etapas sin temperatura suman en promedio unos 12 días, no los 10 que dice fijar (cálculo propio): los 10 son la moda.

## Por qué sirve

Calcula el tiempo entre contagios con temperaturas reales, de 18,0 a 30,0 °C, aunque publica modas y no medias, y muestra que fijar un intervalo equivocado sesga el número de reproducción. Con las mismas fuentes de incubación, obtiene valores mucho más cortos que Siraj por suponer un paso más rápido del mosquito a la persona (deducción).

Revisada por el testigo el 2026-12-15: `docs/encargos/2026-12-15_gamma_TESTIGO.md`.
