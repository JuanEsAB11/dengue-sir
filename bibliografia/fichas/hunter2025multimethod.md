# hunter2025multimethod

**Referencia.** Hunter, E., y Duggan, J. (2025). A multi-method study evaluating the inference of compartmental model parameters from a generative agent-based model. *Infectious Disease Modelling*, 11(1), 218-240.

- DOI: 10.1016/j.idm.2025.10.002
- Enlace abierto: https://pmc.ncbi.nlm.nih.gov/articles/PMC12593580/ (2026-12-15)
- Tipo: artículo de revista. Salió en línea en octubre de 2025; el número es de marzo de 2026.
- **Qué se verificó:** texto en HTML, mediante el extracto automático de la herramienta. No se leyó el suplemento.

## Resumen propio

- **Pregunta:** qué método recupera mejor los parámetros de un modelo de compartimentos cuando los datos vienen de un modelo de agentes más complejo.
- **Región y periodo:** datos simulados de sarampión en Tramore, Irlanda.
- **Datos:** nueve escenarios de vacunación y aislamiento, con 50 simulaciones cada uno.
- **Modelo:** SEIR con vacunados (SVEIR), determinista.
- **Ecuaciones:** por confirmar en el PDF.
- **Estimación:** Nelder-Mead con remuestreo, frente a MCMC hamiltoniano.
- **Altitud o temperatura:** no aparecen en lo leído.
- **Hallazgo principal:** Nelder-Mead ajusta un poco mejor la curva; según los autores, MCMC se acerca más a los parámetros verdaderos. Su tabla lo apoya en el número de reproducción, no en β, y en el escenario base los dos empatan en el periodo. MCMC suele dar intervalos más estrechos, que no contienen el valor verdadero. La diferencia es modesta.

## Datos para las decisiones de la torre

- **Optimización o inferencia:** compara optimización clásica con inferencia bayesiana. **No usa optimización bayesiana.**
- **Qué función se optimiza:** la suma de errores al cuadrado en Nelder-Mead. En MCMC, la densidad conjunta; su verosimilitud no aparece en lo leído.
- **Número de parámetros e intervalos:** dos: β de 0,125 a 2,5 y γ de 0,1 a 1 (periodo infeccioso de 1 a 10 días).
- **Costo de cada evaluación y tiempos:** no los dice lo leído.
- **Número de evaluaciones:** no lo dice. Nelder-Mead, máximo 700 iteraciones y 100 remuestreos por simulación. MCMC, cuatro cadenas de 1.000 iteraciones de calentamiento y 1.000 de muestreo.
- **Qué resultó (extracto automático):**

  | Medida | Nelder-Mead | MCMC |
  |---|---|---|
  | Error escalado (MASE), todos los escenarios | 0,66 a 1,09 | 1,11 a 1,97 |
  | Periodo infeccioso, sin vacunación ni aislamiento, en días | 6,11 (1,00 a 10,00) | 9,92 (9,63 a 10,00) |
  | Número de reproducción, mismo escenario | 4,11 (2,50 a 5,58) | 5,84 (5,73 a 5,89) |

  En ese escenario el valor verdadero de R₀ es 12: ninguno de los dos intervalos lo contiene.
- **Ruido en el objetivo:** los datos vienen de un modelo con azar; el modelo que se ajusta es determinista.
- **Programa:** paquete FME de R (`modFit`) y Stan.
- **Intervalos para los parámetros:** sí, por remuestreo de residuos y por las muestras de la cadena.
- **Limitaciones declaradas:** un solo valor inicial, que es el verdadero (β = 1,5 y γ = 1/8), aunque Nelder-Mead depende de él; límites escogidos conociendo el modelo de agentes; notificación completa; una sola enfermedad.

## Dudas

- Cotejar la tabla con el PDF.
- Deducción mía: un intervalo estrecho que no contiene el valor verdadero no indica más acierto. Aquí el modelo ajustado es distinto del que generó los datos.

## Por qué sirve

Estima justo β y γ, con límites explícitos, y compara un optimizador clásico con MCMC. Advierte que el resultado de Nelder-Mead depende del punto de arranque.

Revisada por el testigo el 2026-12-15: `docs/encargos/2026-12-15_bibliografia_TESTIGO_P4.md`.
