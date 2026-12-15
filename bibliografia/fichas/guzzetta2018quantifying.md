# guzzetta2018quantifying

**Referencia.** Guzzetta, G., Marques-Toledo, C. A., Rosà, R., Teixeira, M., y Merler, S. (2018). Quantifying the spatial spread of dengue in a non-endemic Brazilian metropolis via transmission chain reconstruction. *Nature Communications*, 9(1), 2837.

- DOI: 10.1038/s41467-018-05230-4
- Enlaces (2026-12-15): texto completo en XML, servicio público de Europe PMC, https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6053439/fullTextXML; datos bibliográficos en https://ideas.repec.org/a/nat/natcom/v9y2018i1d10.1038_s41467-018-05230-4.html
- Tipo: artículo de revista.
- **Qué se verificó:** texto en XML, leído mediante el extracto automático de la herramienta, en dos consultas. No se leyeron las figuras ni el suplemento. La página de la revista redirige a un servicio de autorización y no se siguió.

## Resumen propio

- **Pregunta:** a qué distancia y con qué ritmo se propaga el dengue dentro de una ciudad sin transmisión permanente.
- **Región y periodo:** Porto Alegre, Brasil; notificaciones de diciembre de 2012 a octubre de 2016.
- **Datos:** 3413 casos notificados con ubicación, 646 de ellos confirmados en laboratorio, y 935 trampas de mosquitos revisadas cada semana.
- **Modelo:** reconstrucción probabilística de quién contagió a quién, según fechas y distancias.
- **Estimación:** bayesiana, por MCMC. Los dos parámetros de la distribución gamma del tiempo entre contagios se estiman con los demás, con previas uniformes.
- **Altitud o temperatura:** no da temperaturas en números. Dice que la ciudad es más fría que la mayor parte de Brasil.
- **Hallazgo principal:** la mayoría de los contagios ocurre a menos de 500 m (70,4 %).

## Datos para la decisión 17 (valor de γ)

- **Qué mide:** tiempo entre contagios sucesivos de una cadena (contagio a contagio). No es periodo infeccioso humano.
- **Qué incluye, según los autores:** incubación en la persona y en el mosquito, duración de la infecciosidad humana y vida del mosquito.
- **Media:** 17,3 días (IC 95 %: 16,7 a 18,0), en el texto de resultados. Equivale a γ = 7/17,3 = 0,40 por semana (conversión propia).
- **El intervalo es la duda sobre la media**, no la dispersión entre contagios. La dispersión, la forma y la tasa de la gamma no están en el texto principal: por confirmar en el suplemento.
- **Sensibilidad (texto de resultados):** 17,7 días con solo casos confirmados y 16,9 días con una muestra del 60 % de los casos.
- **Comparación que hacen los autores:** 15 a 19 días en un trabajo de Sanches y Massad (2016), que no se abrió.
- **Temperaturas de 1000 a 2000 m en Colombia:** no se puede decir. El artículo no da la temperatura a la que corresponde el valor.

## Dudas

- Solo se observan fechas de síntomas y ubicaciones. El núcleo del modelo usa la fecha de contagio, y en lo leído no se explica cómo se pasa de una a otra.
- Supone que las infecciones sin síntomas contagian mucho menos. Los casos no notificados pueden alargar el intervalo aparente (deducción). Con datos simulados, los autores recuperan el tiempo entre contagios con un error menor del 15 % si se notifica al menos la mitad.

## Por qué sirve

Es el único valor encontrado que se estimó a partir de cadenas de casos reales en Sudamérica, con su intervalo. No depende de una fórmula de temperatura.

Revisada por el testigo el 2026-12-15: `docs/encargos/2026-12-15_gamma_TESTIGO.md`.
