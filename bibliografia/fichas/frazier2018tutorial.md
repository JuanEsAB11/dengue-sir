# frazier2018tutorial

**Referencia.** Frazier, P. I. (2018). A Tutorial on Bayesian Optimization. arXiv:1807.02811.

- DOI: 10.48550/arXiv.1807.02811 (el que asigna arXiv)
- Enlaces abiertos: https://arxiv.org/abs/1807.02811v1 (datos de la referencia) y https://ar5iv.labs.arxiv.org/html/1807.02811 (texto) (2026-12-15)
- Tipo: **preprint**, tutorial. La página no nombra revista.
- **Qué se verificó:** texto en HTML casi completo, mediante el extracto automático de la herramienta. No se leyeron los últimos 9.000 caracteres, aproximadamente.

## Resumen propio

- **Pregunta:** qué es la optimización bayesiana, cómo funciona y para qué problemas está pensada.
- **Región, periodo y datos:** no aplica.
- **Modelo:** ninguno epidémico. Explica el proceso gaussiano que imita la función y las reglas para elegir el punto siguiente (mejora esperada, búsqueda por entropía y gradiente de conocimiento).
- **Estimación:** no aplica.
- **Altitud o temperatura:** no aplica.
- **Idea principal:** el método gasta cálculo en decidir dónde evaluar, y eso compensa cuando cada evaluación es cara.

## Datos para las decisiones de la torre

- **Optimización o inferencia:** optimización bayesiana.
- **Qué función se optimiza:** cualquiera que sea continua, costosa y de la que solo se observe el valor, sin derivadas.
- **Número de parámetros:** menos de 20, según el autor. Intervalos: la región de búsqueda debe ser sencilla de delimitar; detalle por confirmar.
- **Costo de cada evaluación:** minutos u horas.
- **Número de evaluaciones:** limitado, normalmente a unos pocos cientos. Empieza con puntos repartidos por la región; no se encontró cuántos recomienda.
- **Con qué se comparó:** no hace comparaciones propias con arranques múltiples ni con cuasi-Newton. Explica que los métodos con derivadas no se pueden aplicar directamente cuando estas no se observan.
- **Ruido en el objetivo:** lo admite; el supuesto habitual es ruido normal de varianza constante.
- **Programa:** lista varios, vigentes en 2018 (DiceOptim, GPyOpt, Spearmint y otros).
- **Intervalos para los parámetros:** no. El proceso gaussiano da incertidumbre sobre el valor de la función, que no es lo mismo que un intervalo para β o γ (esta distinción es mía).
- **Limitaciones declaradas:** muchas variables siguen siendo un problema abierto; se sabe poco de la velocidad de convergencia.

## Cita corta

Sobre el alcance del método: «best-suited for optimization over continuous domains of less than 20 dimensions».

## Dudas

- Ninguna sobre la referencia. La cita viene del extracto automático: cotejar antes de usarla.

## Por qué sirve

Es la referencia general para decir cuándo conviene el método. Por número de parámetros nuestro problema encaja; por costo de cada evaluación, no (deducción mía, porque el SIR con RK4 es muy barato).

Revisada por el testigo el 2026-12-15: `docs/encargos/2026-12-15_bibliografia_TESTIGO_P4.md`.
