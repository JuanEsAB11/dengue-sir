# kao2018unidentifiability

**Referencia.** Kao, Y.-H., y Eisenberg, M. C. (2018). Practical unidentifiability of a simple vector-borne disease model: Implications for parameter estimation and intervention assessment. *Epidemics*, 25, 89-100.

- DOI: 10.1016/j.epidem.2018.05.010
- Enlace abierto: https://pmc.ncbi.nlm.nih.gov/articles/PMC6264791/ (2026-12-15)
- Tipo: artículo de revista.
- **Qué se verificó:** texto en HTML, salvo el último cuarto de la página (unos 36 000 de 136 000 caracteres), leído mediante el extracto automático de la herramienta. Las ecuaciones salen dañadas en esa lectura.

## Resumen propio

- **Pregunta:** si los parámetros de un modelo sencillo de dengue con mosquito se pueden recuperar a partir de series de casos, con o sin datos de mosquitos.
- **Región y periodo:** Kaohsiung, Taiwán, 2010. El brote duró 32 semanas.
- **Datos:** casos semanales de dengue, y series simuladas de humanos y mosquitos.
- **Modelo:** SEIR en humanos, con mosquito y su fase acuática.
- **Ecuaciones:** contagio humano dividido por N (βmh·Sh·Im/N). Las demás, por confirmar en el PDF.
- **Estimación:** máxima verosimilitud con errores normales, que equivale a mínimos cuadrados.
- **Altitud o temperatura:** no; deja fuera el clima a propósito.
- **Hallazgo principal:** en teoría los parámetros se pueden recuperar, pero en la práctica no. R₀ sí se mantiene casi constante aunque cambien los parámetros sueltos.

## Datos para las decisiones de la torre

- **Distribución de los casos y verosimilitud:** errores normales. No usa Poisson ni binomial negativa.
- **Fracción notificada:** solo puede estimar κh, que es la fracción notificada multiplicada por la población en riesgo (1546,74 en el mejor ajuste). No separa los dos factores ni usa información extra para hacerlo.
- **Qué se compara con los casos:** los casos nuevos de cada semana: κh·α·Eh (paso de expuesto a infeccioso) sumado a lo largo de la semana.
- **Qué es N:** la población en riesgo, escondida dentro de κh. No da su valor.
- **Condiciones iniciales:** las del mosquito salen del equilibrio. Las humanas no aparecen en lo leído.
- **Qué no se puede separar:**
  - las dos tasas de contagio (mosquito a humano y humano a mosquito), que actúan casi como un producto;
  - la tasa de puesta de huevos y la mortalidad de la fase acuática (reescaladas), muy ligadas entre sí;
  - la fracción notificada y la población en riesgo.
  - Añadir datos de mosquitos casi no ayudó. Hubo que fijar al menos cuatro de los seis parámetros.
- **Intervalos:** perfil de verosimilitud: fija un parámetro, reajusta los demás y compara con un umbral del 95 % de la ji cuadrado. También 300 series simuladas con ruido, solo para el caso con datos humanos.
- **Optimizador:** Nelder-Mead, en Python 2.7.10. Puntos de arranque: no aparecen en lo leído.
- **Integrador:** no aparece en lo leído.

## Dudas

- El texto dice η = 0,1 y la tabla 1 dice 0,2; el código publicado usa 0,2.
- Fijó μ = 0, α = 0,14, γ = 0,1 y η = 0,2 por día. Que R₀ se mantenga depende de esos valores fijos.
- Revisada por el testigo y corregida el 2026-12-15; fórmulas en `docs/encargos/2026-12-15_bibliografia_TESTIGO_P3.md`.
- Dos juegos de parámetros con ajuste parecido dan R₀ de 1,30 y 1,33, pero predicen cosas muy distintas al simular una intervención.

## Por qué sirve

Es dengue, casos semanales y máxima verosimilitud. Advierte que un modelo con mosquito (decisión 6) trae más parámetros de los que los casos permiten estimar, y que R₀ es más firme que β y γ por separado.
