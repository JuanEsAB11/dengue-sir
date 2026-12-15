# villaverde2019benchmarking

**Referencia.** Villaverde, A. F., Fröhlich, F., Weindl, D., Hasenauer, J., y Banga, J. R. (2019). Benchmarking optimization methods for parameter estimation in large kinetic models. *Bioinformatics*, 35(5), 830-838.

- DOI: 10.1093/bioinformatics/bty736
- Enlace abierto: https://pmc.ncbi.nlm.nih.gov/articles/PMC6394396 (2026-12-15)
- Tipo: artículo de revista. Salió en línea en agosto de 2018; el número es de marzo de 2019.
- **Qué se verificó:** texto en HTML, mediante el extracto automático de la herramienta. No se leyó el suplemento.

## Resumen propio

- **Pregunta:** qué optimizador conviene para estimar muchos parámetros en modelos de ecuaciones diferenciales.
- **Región y periodo:** no aplica (biología celular).
- **Datos:** siete problemas publicados, unos con datos reales y otros simulados.
- **Modelo:** ecuaciones diferenciales de reacciones químicas en células. No son epidémicos.
- **Estimación:** mínimos cuadrados con pesos y máxima verosimilitud con errores normales.
- **Altitud o temperatura:** no aplica.
- **Hallazgo principal:** los arranques múltiples resuelven la mayoría de los problemas. Una búsqueda global combinada con un método local de gradiente es unas dos veces más eficiente.

## Datos para las decisiones de la torre

- **Optimización o inferencia:** optimización clásica. **No menciona la optimización bayesiana**, según el extracto.
- **Qué función se optimiza:** mínimos cuadrados con pesos, o la log-verosimilitud normal con signo negativo. Recuerdan que son equivalentes si se conocen las desviaciones.
- **Número de parámetros e intervalos:** de 36 a 383. En varios problemas, de una décima parte a diez veces el valor de referencia; en otros, más amplios.
- **Costo de cada evaluación:** no se anotó. El estudio completo tomó unos 450 días de procesador.
- **Número de evaluaciones:** 100 arranques por problema en el método de arranques múltiples. Los demás se limitaron por tiempo de cálculo, con diez corridas.
- **Con qué se comparó:** arranques múltiples, búsqueda dispersa (eSS), enjambre de partículas y métodos locales con y sin gradiente.
- **Qué resultó:**
  - La búsqueda dispersa con `fmincon`, gradiente por sensibilidades adjuntas y parámetros en logaritmo fue la única que resolvió los siete problemas; la misma con otro método de gradiente falló en uno.
  - Trabajar con el logaritmo de los parámetros al menos duplica la eficiencia.
  - Los métodos locales con gradiente superan en general al que no lo usa.
- **Ruido en el objetivo:** hay ruido en los datos de varios problemas; los modelos son deterministas.
- **Programa:** MATLAB, con AMICI para integrar y MEIGO para la búsqueda.
- **Intervalos para los parámetros:** no los da, según lo leído; los rangos de arriba son límites de búsqueda.
- **Limitaciones declaradas:** la ventaja del doble puede depender de los problemas escogidos; no estudiaron cómo influye el tamaño del problema.

## Dudas

- Cotejar con el PDF los factores de mejora.

## Por qué sirve

Muestra qué logran los optimizadores clásicos en ecuaciones diferenciales, con problemas mucho mayores que el nuestro. Dos ideas se pueden trasladar: arranques múltiples y parámetros en logaritmo. Que valgan igual con dos a seis parámetros no lo prueba este trabajo.

Revisada por el testigo el 2026-12-15: `docs/encargos/2026-12-15_bibliografia_TESTIGO_P4.md`.
