# acerbi2017practical

**Referencia.** Acerbi, L., y Ma, W. J. (2017). Practical Bayesian Optimization for Model Fitting with Bayesian Adaptive Direct Search. *Advances in Neural Information Processing Systems 30* (NIPS 2017).

- DOI: 10.48550/arXiv.1705.04405 (el que asigna arXiv)
- Enlaces abiertos: https://arxiv.org/abs/1705.04405 (datos de la referencia) y https://ar5iv.labs.arxiv.org/html/1705.04405 (texto) (2026-12-15)
- Tipo: artículo de congreso, leído en su versión de arXiv (v2, noviembre de 2017). La página de arXiv dice que aparecerá en NIPS 2017; páginas del volumen: por confirmar.
- **Qué se verificó:** texto en HTML casi completo, mediante el extracto automático de la herramienta. No se leyeron los últimos 11.000 caracteres, aproximadamente.

## Resumen propio

- **Pregunta:** si la optimización bayesiana sirve como herramienta general para ajustar modelos por verosimilitud, y cómo hacerla rápida.
- **Región y periodo:** no aplica. No trata de epidemias, sino de modelos de conducta y neurociencia.
- **Datos:** funciones artificiales de prueba y problemas reales de ajuste tomados de seis estudios.
- **Modelo:** no propone uno; propone un optimizador, BADS.
- **Método:** BADS alterna dos pasos. En uno, un proceso gaussiano local sugiere el punto siguiente; en el otro, una búsqueda en malla sin modelo protege de los errores del primero.
- **Altitud o temperatura:** no aplica.
- **Hallazgo principal:** BADS iguala o supera a los demás optimizadores en los problemas reales, mientras que la optimización bayesiana corriente (`bayesopt` de MATLAB) queda cerca de la búsqueda al azar.

## Datos para las decisiones de la torre

- **Optimización o inferencia:** optimización bayesiana, combinada con búsqueda directa. No obtiene la distribución de los parámetros.
- **Qué función se optimiza:** la log-verosimilitud de los modelos, en los problemas reales.
- **Número de parámetros e intervalos:** de 6 a 13 en los problemas reales. Recomiendan el método hasta unas 15 variables y para verosimilitudes ruidosas o irregulares. Pide unos límites «plausibles» finitos; los límites duros pueden ser infinitos.
- **Costo de cada evaluación:** está pensado para modelos de 0,1 a 10 segundos por evaluación.
- **Tiempo propio del optimizador, por evaluación:** de 0,03 a 0,15 s en BADS y unos 8 s en `bayesopt`.
- **Número de evaluaciones:** 500 por cada parámetro sin ruido y 200 por cada parámetro con ruido; 50 corridas por función.
- **Con qué se comparó:** Nelder-Mead (`fminsearch`), la familia `fmincon` (usa gradientes), CMA-ES, algoritmo genético, enjambre de partículas, recocido simulado, búsqueda al azar y `bayesopt`, entre otros.
- **Qué resultó:**
  - Funciones artificiales sin ruido: BADS, `fmincon` y una variante de CMA-ES quedan arriba, según el presupuesto.
  - Funciones artificiales con ruido: gana BADS.
  - Problemas reales: BADS iguala o supera al resto, aun descontando su tiempo propio.
- **Ruido en el objetivo:** estudia los dos casos, con y sin ruido.
- **Detalle útil para un integrador propio:** atribuyen algunos malos resultados de `fmincon` a pequeñas oscilaciones de la log-verosimilitud causadas por una integración numérica gruesa.
- **Programa:** BADS, paquete gratuito para MATLAB. Hay versión en Python, PyBADS (DOI 10.21105/joss.05694).
- **Intervalos para los parámetros:** no los da, según lo leído.
- **Limitaciones declaradas:** empeora con muchas variables; es local, y por eso aconsejan acompañarlo de arranques múltiples; solo se probó con procesos gaussianos.

## Cita corta

Sobre cuándo conviene: «model evaluation ≳0.1 s» (conclusión, según el extracto).

## Dudas

- Cotejar con el PDF los tiempos por evaluación y los presupuestos: vienen del extracto automático.

## Por qué sirve

Es la fuente que pone un número al costo a partir del cual compensa la optimización bayesiana al ajustar por verosimilitud. Deducción mía: un SIR con RK4 que tarde mucho menos de 0,1 s queda por debajo de ese umbral; habría que medir el tiempo real.

Revisada por el testigo el 2026-12-15: `docs/encargos/2026-12-15_bibliografia_TESTIGO_P4.md`.
