# case2023accurately

**Referencia.** Case, B. K. M., Young, J.-G., y Hébert-Dufresne, L. (2023). Accurately summarizing an outbreak using epidemiological models takes time. *Royal Society Open Science*, 10(9), 230634.

- DOI: 10.1098/rsos.230634
- Enlace abierto: https://pmc.ncbi.nlm.nih.gov/articles/PMC10523082/ (2026-12-15)
- Tipo: artículo de revista.
- **Qué se verificó:** texto en HTML, leído mediante el extracto automático de la herramienta. Las figuras no se leyeron.

## Resumen propio

- **Pregunta:** en qué momento de un brote se puede saber algo firme sobre β, la tasa de recuperación, los susceptibles iniciales y las cantidades que salen de ellos.
- **Región y periodo:** ninguno; datos simulados, con ventanas de hasta 30 días.
- **Modelo:** SIR en fracciones de la población.
- **Ecuaciones:** dS/dt = −β·S·I; dI/dt = β·S·I − α·I; dR/dt = α·I. Aquí α es la tasa de recuperación (la γ de este proyecto).
- **Estimación:** **bayesiana** por muestreo, no máxima verosimilitud. La verosimilitud es de Poisson.
- **Altitud o temperatura:** no.
- **Hallazgo principal:** la altura y la fecha del pico y la velocidad inicial de crecimiento se aprenden pronto. R₀ y el tamaño final del brote suelen quedar mal determinados.

## Datos para las decisiones de la torre

- **Distribución de los casos y verosimilitud:** Poisson independiente en cada día: y(t) ~ Poisson(η·I(t)). No menciona la binomial negativa.
- **Fracción notificada:** la tasa de detección η se supone conocida (1000). No se estima.
- **Qué se compara con los casos:** los infectados presentes, I(t). Los autores reconocen que los datos reales pueden ser casos nuevos por día o acumulados, y recogen la advertencia de otros autores sobre las conclusiones del SIR cuando solo hay datos de infectados presentes.
- **Qué es N:** no aparece; trabaja con fracciones.
- **Condiciones iniciales:** I(0) = 0,01, conocida. S(0) se estima; el valor verdadero es 0,6.
- **Qué no se puede separar:**
  - Antes del pico solo se fija la velocidad inicial de crecimiento, β·S(0) − α. Muchas combinaciones de β, S(0) y α dan lo mismo.
  - Cerca del pico, β sigue mal determinada.
  - Después del pico se aprende poco a poco la tasa de recuperación.
  - Al variar los valores verdaderos, S(0) es lo que peor se recupera cerca del pico. En el ejemplo principal, en cambio, lo peor determinado es **β**.
- **Intervalos:** no usa intervalos como medida principal, sino cuánto cambia la probabilidad de un valor después de ver los datos.
- **Optimizador, máximos locales e integrador:** el integrador no aparece en lo leído. Usa el paquete MarginalDivergence.jl de Julia.

## Dudas

- Su resultado sobre R₀ parece ir en contra de `kao2018unidentifiability`, donde R₀ se mantiene firme. No es la misma prueba: aquí S(0) es desconocida y los datos pueden terminar antes o después del pico.

## Por qué sirve

Muestra qué cuesta estimar la fracción susceptible junto con β y γ (decisiones 5 y 15), y que la ventana de datos debería pasar del pico. Da además un ejemplo escrito de verosimilitud de Poisson sobre I(t), una de las dos opciones de la decisión 14.
