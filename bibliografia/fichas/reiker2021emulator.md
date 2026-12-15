# reiker2021emulator

**Referencia.** Reiker, T., Golumbeanu, M., Shattock, A., Burgert, L., Smith, T. A., Filippi, S., Cameron, E., y Penny, M. A. (2021). Emulator-based Bayesian optimization for efficient multi-objective calibration of an individual-based model of malaria. *Nature Communications*, 12, 7212.

- DOI: 10.1038/s41467-021-27486-z
- Enlace abierto: https://pmc.ncbi.nlm.nih.gov/articles/PMC8664949/ (2026-12-15)
- Tipo: artículo de revista.
- **Qué se verificó:** texto en HTML casi completo, mediante el extracto automático de la herramienta. No se leyeron los últimos 8.000 caracteres, aproximadamente, ni el suplemento.

## Resumen propio

- **Pregunta:** si la optimización bayesiana puede calibrar un modelo de malaria muy costoso mejor que el algoritmo genético usado antes.
- **Región y periodo:** por confirmar; usa los mismos datos de calibraciones anteriores del modelo.
- **Datos:** varios conjuntos epidemiológicos reunidos en once objetivos.
- **Modelo:** OpenMalaria, que simula personas una por una y con azar. No es de ecuaciones diferenciales.
- **Estimación:** optimización bayesiana con dos sustitutos del modelo: un proceso gaussiano, y una mezcla de varios métodos de aprendizaje con un proceso gaussiano encima.
- **Altitud o temperatura:** no aparecen en lo leído.
- **Hallazgo principal:** los dos sustitutos logran un ajuste algo mejor que el del algoritmo genético anterior.

## Datos para las decisiones de la torre

- **Optimización o inferencia:** optimización bayesiana. Los valores previos de los parámetros solo sirven para escoger dónde buscar.
- **Qué función se optimiza:** una suma con pesos de once pérdidas; unas son sumas de cuadrados y otras, log-verosimilitudes con signo negativo.
- **Número de parámetros e intervalos:** 23. Los límites están en el suplemento: por confirmar.
- **Costo de cada evaluación:** el tiempo por simulación no aparece en lo leído. El total fue de unos 12 días con el proceso gaussiano y unos 7 con la mezcla.
- **Número de evaluaciones:** unas 130.000 simulaciones en total, con 1.000 puntos iniciales.
- **Con qué se comparó y qué resultó (menor es mejor):**

  | Método | Pérdida final |
  |---|---|
  | Algoritmo genético anterior | 63,7 |
  | Proceso gaussiano | 58,3 |
  | Mezcla de métodos | 59,6 |

  El 63,7 viene de una publicación anterior: no se repitió con el mismo presupuesto, y su tiempo no aparece en lo leído. Con MCMC solo hay una discusión, sin números.
- **Ruido en el objetivo:** sí, porque el modelo tiene azar; el proceso gaussiano admite que el ruido cambie de un punto a otro.
- **Programa:** R, con los paquetes hetGP y mlr.
- **Intervalos para los parámetros:** no los reportan.
- **Limitaciones declaradas:** no probaron que el óptimo sea global; la memoria y el tiempo del proceso gaussiano crecen muy rápido con los puntos; los pesos de los objetivos son subjetivos; en una prueba con datos simulados recuperaron 13 de los 23 parámetros.

## Dudas

- Resueltas: son once funciones de pérdida para diez objetivos. El proceso gaussiano hizo 30 iteraciones (la mejor, hacia la 20 o 21) y la mezcla 23 (la mejor, la 10).

## Por qué sirve

Es el ejemplo revisado más sólido de optimización bayesiana en un modelo de una enfermedad transmitida por mosquitos. Su situación es la opuesta a la nuestra: modelo costoso, con azar y con 23 parámetros.

Revisada por el testigo el 2026-12-15: `docs/encargos/2026-12-15_bibliografia_TESTIGO_P4.md`.
