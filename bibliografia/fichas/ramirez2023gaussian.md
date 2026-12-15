# ramirez2023gaussian

**Referencia.** Ramírez-Soto, M. C., Bogado Machuca, J. V., Stalder, D. H., Champin, D., Mártinez-Fernández, M. G., y Schaerer, C. E. (2023). SIR-SI model with a Gaussian transmission rate: Understanding the dynamics of dengue outbreaks in Lima, Peru. *PLoS ONE*, 18(4), e0284263.

- DOI: 10.1371/journal.pone.0284263
- Enlace abierto: https://pmc.ncbi.nlm.nih.gov/articles/PMC10101463/ (2026-12-15)
- Tipo: artículo de revista.
- **Qué se verificó:** texto en HTML, salvo el último tramo de la página, el suplemento S1 y las figuras, leído mediante el extracto automático de la herramienta. Las ecuaciones están reescritas en notación corriente: cotejar con el PDF.

## Resumen propio

- **Pregunta:** si un SIR-SI con un factor gaussiano en el contagio describe mejor los brotes de dengue de Lima que uno que solo usa la temperatura.
- **Región y periodo:** tres distritos de Lima, Perú (Comas, Lurigancho y Puente Piedra), de 2017 a 2020 según los métodos.
- **Datos:** casos semanales del CDC Perú, 650 en los tres distritos, y temperatura semanal máxima, mínima y media.
- **Modelo:** SIR en humanos y SI en mosquitos.
- **Ecuaciones:** dSh/dt = −βvh·Sh·Iv/Nh; dIh/dt = βvh·Sh·Iv/Nh − γ·Ih; dRh/dt = γ·Ih; dSv/dt = −βhv·Sv·Ih/Nh − μ·Sv; dIv/dt = βhv·Sv·Ih/Nh − μ·Iv. Además, βvh = βex·b·bh y βhv = βex·b·bv, con βex = k·exp(−(x − u)²/(2σ²)).
- **Estimación:** máxima verosimilitud con errores normales, minimizada por evolución diferencial (SciPy). Compara modelos con AIC y BIC. Estima k, u, σ y Nh.
- **Altitud o temperatura:** la picadura b, las probabilidades bh y bv y la mortalidad μ dependen de la temperatura. La altitud solo describe dos distritos.
- **Hallazgo principal:** en una gráfica de 2017, el modelo con factor gaussiano sigue los casos mejor que el de solo temperatura. AIC y BIC solo comparan cuatro variantes, todas con factor gaussiano. Capta el inicio y el final de los brotes, pero se queda corto en el pico.

## Datos para las decisiones de la torre

- **Departamentos o lugares:** Lima, en la costa. No es evidencia andina.
- **Rango de altitudes:** Comas, de 150 a 811 m; Lurigancho, 850 m. Puente Piedra, no lo dice.
- **Cortes de altitud y justificación:** ninguno.
- **Temperatura asociada:** media semanal de Lima entre unos 16 y 27 °C.
- **Medida de dengue:** casos semanales notificados. Solo ajusta cuando la media mensual pasa de dos casos.
- **Función entre temperatura y transmisión:** las fórmulas de b, bh, bv y μ están en el suplemento S1 y en la figura 4, que no se leyeron. Fórmula, unidades y rango de validez: por confirmar. Tampoco se encontró si usan la temperatura media, la máxima o la mínima.
- **Forma de la incidencia:** dividida por Nh. Las condiciones iniciales vienen como fracciones (Ih = 1/Nh, Sh = 1 − Ih, Iv = 1/Nv), lo que no cuadra con dividir otra vez por Nh (ver «Dudas»).
- **Qué es N:** Nh se estima, porque la población expuesta se limita al radio de acción del mosquito. Nv = 2·Nh.
- **R₀:** en lo leído no hay un valor único; trabaja con un número de reproducción que cambia en el tiempo.
- **¿Compara parámetros entre zonas?** Ajusta k, u y σ por distrito y por año, pero no por altitud.
- **Periodo:** 2017 a 2020 en los métodos; la introducción dice 2016 a 2020 y el título de la tabla 2, 2016 a 2021.

## Dudas

- **La «x» de la función gaussiana no se define.** Es el tiempo y no la temperatura: el texto dice que u da el pico de casos y σ, la duración de la epidemia. La unidad no se dice; serían semanas (deducción).
- **γ = 1, fijo y sin unidades.** La tabla 1 lo llama periodo infeccioso y el texto, tasa de recuperación. Con datos semanales sería 1 por semana (deducción).
- La varianza del error es 1/y, con y la media mensual de casos (ecuación 14).
- Las condiciones iniciales en fracciones, divididas otra vez por Nh, están así en el artículo: es una incoherencia de la fuente.
- Muy pocos datos para tantos parámetros (deducción del testigo): de los AIC y BIC publicados salen unos 10 puntos por ajuste, y Nh no se contó como parámetro.
- Revisada por el testigo y corregida el 2026-12-15.

## Por qué sirve

Es lo más cercano en método: un modelo tipo SIR ajustado a casos semanales de dengue por máxima verosimilitud en un país andino. Supone errores normales, no Poisson ni binomial negativa, y deja ver el problema de estimar también la población expuesta. Puede servir además para P3.
