# niu2024graybox

**Referencia.** Niu, P., Yoon, B.-J., y Qian, X. (2024). Epidemiological Model Calibration via Graybox Bayesian Optimization. arXiv:2412.07193.

- DOI: 10.48550/arXiv.2412.07193 (el que asigna arXiv)
- Enlaces abiertos: https://arxiv.org/abs/2412.07193v1 (datos de la referencia) y https://arxiv.org/html/2412.07193v1 (texto) (2026-12-15)
- Tipo: artículo de revista: *Infectious Disease Modelling*, 11(2), 737-750, junio de 2026, DOI 10.1016/j.idm.2025.12.012. Tiene un preprint de 2024 (arXiv:2412.07193) con otras ecuaciones.
- **Qué se verificó:** texto en HTML, mediante el extracto automático de la herramienta. Los resultados con datos simulados están en figuras y no se leyeron.

## Resumen propio

- **Pregunta:** si conviene que la optimización bayesiana aproveche la estructura del modelo de compartimentos, en vez de tratarlo como una caja cerrada.
- **Región y periodo:** datos simulados, y COVID-19 en Estados Unidos y Reino Unido. Fechas: por confirmar.
- **Datos:** series simuladas con ruido y con un compartimento sin observar; casos reales de COVID-19.
- **Modelo:** SIQR (susceptibles, infecciosos, en cuarentena y recuperados), en ecuaciones diferenciales.
- **Ecuaciones:** en la versión de revista, contagio con β = x₂·I/N, paso a cuarentena con tasa constante x₁, y salidas x₃ (cuarentena) y x₄ (infecciosos). El preprint usaba β = x₂·I y λ = x₁·I.
- **Estimación:** optimización bayesiana con procesos gaussianos, en varias versiones.
- **Altitud o temperatura:** no aparecen en lo leído.
- **Hallazgo principal:** con datos simulados, las versiones que usan la estructura del modelo superan a las que no la usan. Con COVID-19 solo se compararon dos versiones que usan la estructura, y ninguna gana siempre.

## Datos para las decisiones de la torre

- **Optimización o inferencia:** optimización bayesiana. No da la distribución de los parámetros.
- **Qué función se optimiza:** el error cuadrático medio, con signo negativo. No es una verosimilitud de conteos.
- **Número de parámetros e intervalos:** cuatro en la simulación, con puntos iniciales en [0, 1]. Con COVID-19 se suman I(0), de 0,1 a 10 veces el primer dato, y N, de 10 a 1.000 veces, porque consideran que la población expuesta es mucho menor que la del país.
- **Costo de cada evaluación:** lo llaman costoso, pero no dan tiempos.
- **Número de evaluaciones:** 9 puntos iniciales al azar (el doble de los parámetros más uno) y hasta unas 50 iteraciones.
- **Con qué se comparó:** solo con otras versiones de optimización bayesiana (mejora esperada y gradiente de conocimiento). **No la comparan con Nelder-Mead, ni con métodos de gradiente, ni con MCMC.**
- **Qué resultó (tabla I, menor error, media ± desviación de cinco corridas):**

  | Datos | KG-CF | KG-FN |
  |---|---|---|
  | Estados Unidos (×10⁶) | 11,3087 ± 2,6014 | 8,0117 ± 0,5123 |
  | Reino Unido (×10⁴) | 44,6875 ± 4,1894 | 45,0617 ± 3,6110 |

- **Ruido en el objetivo:** suponen ruido normal en las observaciones. El modelo es determinista.
- **Programa:** BoTorch (Python), con código público.
- **Intervalos para los parámetros:** no los da; la dispersión es entre corridas.
- **Limitaciones declaradas:** la función que elige el punto siguiente es difícil de optimizar y su cálculo es inestable; el SIQR es poco flexible y solo produce una ola; los modelos de agentes quedan pendientes.

## Dudas

- Qué significa exactamente cada sigla (KG-CF y KG-FN) y las cifras de la tabla I: cotejar con el PDF.

## Por qué sirve

Es el caso más cercano que se encontró: optimización bayesiana sobre un modelo epidémico de ecuaciones diferenciales con pocos parámetros. Muestra que se puede hacer con decenas de evaluaciones, pero no que sea mejor que un optimizador clásico.

Revisada por el testigo el 2026-12-15: `docs/encargos/2026-12-15_bibliografia_TESTIGO_P4.md`.
