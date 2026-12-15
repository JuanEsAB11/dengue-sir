# piazzola2021note

**Referencia.** Piazzola, C., Tamellini, L., y Tempone, R. (2021). A note on tools for prediction under uncertainty and identifiability of SIR-like dynamical systems for epidemiology. *Mathematical Biosciences*, 332, 108514.

- DOI: 10.1016/j.mbs.2020.108514
- Enlace abierto: https://ar5iv.labs.arxiv.org/html/2008.01400 (preprint, arXiv:2008.01400) y https://api.crossref.org/works/10.1016/j.mbs.2020.108514 (datos de la revista) (2026-12-15)
- Tipo: artículo de revista. Lo leído es el preprint de 2020.
- **Qué se verificó:** texto del preprint en HTML, en dos tramos, leído mediante el extracto automático de la herramienta. Los datos de la revista, en el registro de Crossref. La versión de la revista no se abrió.

## Resumen propio

- **Pregunta:** qué pasos seguir para estimar un SIR y predecir con él sin engañarse sobre lo que los datos permiten saber.
- **Región y periodo:** ninguno; datos simulados.
- **Modelo:** SIR y una versión con expuestos, muertes y cambio de β por cuarentena (SEIRD).
- **Ecuaciones:** S' = −(β/N)·I·S; I' = (β/N)·I·S − r·I; R' = r·I. Lo observado es I/K, con K el factor de subregistro.
- **Estimación:** máxima verosimilitud con errores normales, que equivale a mínimos cuadrados.
- **Altitud o temperatura:** no.
- **Hallazgo principal:** que un parámetro se pueda conocer en teoría no garantiza que se pueda con datos reales. El factor de subregistro es el punto débil si los datos terminan antes del pico.

## Datos para las decisiones de la torre

- **Distribución de los casos y verosimilitud:** errores normales independientes. No usa Poisson ni binomial negativa.
- **Fracción notificada:** la estudia como 1/K. Para recuperarla usa datos de infectados y también de recuperados, algo que el SIVIGILA no da por sí solo.
- **Qué se compara con los datos:** los infectados presentes y los recuperados, divididos por K. También analiza los contagios acumulados.
- **Qué es N:** la población total, conocida.
- **Condiciones iniciales:** fijas en los ejemplos que las mencionan.
- **Qué no se puede separar:**
  - Con solo los infectados presentes y K desconocido: se recuperan la tasa de recuperación r y el producto K·β, pero no K ni β.
  - Con los contagios acumulados y sin subregistro: en teoría se recuperan β y r; en la práctica, no (citado de otro trabajo).
  - Con infectados y recuperados, si los datos paran antes del pico: el ajuste prefiere K = 2 cuando el verdadero es 3, y las medidas de error no lo delatan.
  - Con K conocido y datos de infectados y recuperados, β y r sí se recuperan en todas las ventanas. Con solo infectados, únicamente después del pico (citado de otro trabajo).
- **Intervalos:** perfil de verosimilitud con umbral de la ji cuadrado de un grado de libertad. La aproximación de Fisher solo vale si los parámetros son identificables. Si se usa −2·log L, la covarianza es 2·H⁻¹; la ecuación 13 omite el 2 (deducción).
- **Optimizador y máximos locales:** Nelder-Mead (`fminsearch` de MATLAB). Recomienda repetir desde varios puntos de arranque. En el SEIRD, 20 arranques dieron ajustes casi iguales con parámetros muy distintos.
- **Integrador:** `ode45` de MATLAB en uno de los ejemplos.

## Dudas

- En el ejemplo 8, la ventana que termina antes del pico es T = 20; el texto lo dice al revés.
- Revisada por el testigo y corregida el 2026-12-15; fórmulas en `docs/encargos/2026-12-15_bibliografia_TESTIGO_P3.md`.

## Por qué sirve

Es un SIR de ecuaciones diferenciales, dividido por N, con factor de subregistro, Nelder-Mead y perfil de verosimilitud: casi el mismo procedimiento del proyecto, probado con datos de respuesta conocida.
