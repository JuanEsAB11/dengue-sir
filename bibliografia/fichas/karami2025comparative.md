# karami2025comparative

**Referencia.** Karami, H., Luo, R., Sanaei, P., y Chowell, G. (2025). Comparative study of Bayesian and Frequentist methods for epidemic forecasting: Insights from simulated and historical data. arXiv:2509.05846.

- DOI: 10.48550/arXiv.2509.05846 (el que asigna arXiv)
- Enlaces abiertos: https://arxiv.org/abs/2509.05846 (datos de la referencia) y https://arxiv.org/html/2509.05846v1 (texto) (2026-12-15)
- Tipo: artículo de revista, leído en su preprint (arXiv v1): *Statistical Methods in Medical Research*, 35(1), 21-39, DOI 10.1177/09622802251387451. Cotejar las cifras con la versión publicada.
- **Qué se verificó:** texto en HTML, en dos lecturas, mediante el extracto automático de la herramienta.

## Resumen propio

- **Pregunta:** qué pronostica mejor una epidemia, el ajuste por mínimos cuadrados o la inferencia bayesiana, con el mismo modelo y los mismos supuestos de error.
- **Región y periodo:** datos simulados, e influenza de 1918 en San Francisco y Cumberland, peste en Bombay (1896-1897) y COVID-19 en Suiza.
- **Datos:** series de casos o de muertes, según el brote.
- **Modelo:** SEIR, SEIRD y SEIUR (con contagios no notificados), en ecuaciones diferenciales.
- **Ecuaciones:** por confirmar en el PDF.
- **Estimación:** mínimos cuadrados no lineales con remuestreo, frente a MCMC con Stan.
- **Altitud o temperatura:** no aparecen en lo leído.
- **Hallazgo principal:** ningún método gana siempre. Mínimos cuadrados suele acertar más en el valor central, sobre todo en el pico de los datos simulados y después del pico en los brotes reales. El bayesiano va mejor antes del pico y describe mejor la incertidumbre.

## Datos para las decisiones de la torre

- **Optimización o inferencia:** compara optimización clásica con inferencia bayesiana por MCMC. **No usa optimización bayesiana.**
- **Qué función se optimiza:** la suma de errores al cuadrado; en el lado bayesiano, verosimilitud normal. Deducción mía: con errores normales de varianza constante, ambas tienen el mismo óptimo, así que la comparación vale como máxima verosimilitud normal. No usa Poisson ni binomial negativa.
- **Número de parámetros e intervalos:** cuatro en SEIR y SEIRD (β, γ, κ y ρ), dos en SEIUR (β y ρ). Intervalos: β, γ y κ de 0 a 25 en las simulaciones; β y κ de 0 a 2 y γ de 0 a 1 en la influenza; de 0 a 10 en Bombay; β de 0 a 4 en Suiza; ρ siempre de 0 a 1. N y las condiciones iniciales son fijas.
- **Costo de cada evaluación:** no lo dice lo leído.
- **Número de evaluaciones:** no lo dice. Hasta 60 arranques en mínimos cuadrados. En MCMC, el texto habla de hasta 50.000 iteraciones en la mayoría de los casos y una tabla del suplemento llega a 400.000.
- **Qué resultó, en ejemplos:**
  - Simulación 1, 90 días: mínimos cuadrados da β = 10,09 y γ = 5,91, cuando los verdaderos son 0,5 y 0,25, con límites de 0 a 25 y 60 arranques (tabla S3). Es un mínimo falso. β/γ da 1,71, frente a 2. En la simulación 2 es el bayesiano el que falla: β = 19,22 y 8,86, frente a 0,375 (tabla S6)
  - San Francisco, 30 días: la fracción ρ es 0,03 con el método bayesiano y 1, el tope, con mínimos cuadrados. Con 25 días, 0,74 o 0,01 según la distribución previa, y 0,01 (tabla S9).
  - Cerca del pico, los intervalos del 95 % de mínimos cuadrados cubren a veces el 0 % de los datos.
- **Ruido en el objetivo:** los datos tienen error; el modelo es determinista.
- **Programa:** QuantDiffForecast (MATLAB) y BayesianFitForecast (R con Stan). El algoritmo de optimización no se nombra en lo leído.
- **Intervalos para los parámetros:** sí, por remuestreo y por las muestras de la cadena.
- **Limitaciones declaradas:** un solo tipo de error (normal); una sola implementación de cada enfoque; sesgo persistente en mínimos cuadrados, que atribuyen a problemas de convergencia y a una superficie de error con varios mínimos; poca exploración de las distribuciones previas.

## Dudas

- Resuelta: el resumen habla del pico simulado. En los brotes reales, el bayesiano gana el pico en tres de cuatro.
- Cotejar las cifras de los ejemplos: vienen del extracto automático.

## Por qué sirve

Compara los dos enfoques con modelos de dos a cuatro parámetros y brotes reales. Los casos en que β y la fracción notificada se disparan muestran lo que puede pasar al optimizar aun con muchos arranques.

Revisada por el testigo el 2026-12-15: `docs/encargos/2026-12-15_bibliografia_TESTIGO_P4.md`.
