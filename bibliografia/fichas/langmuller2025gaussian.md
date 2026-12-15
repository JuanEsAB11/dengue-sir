# langmuller2025gaussian

**Referencia.** Langmüller, A. M., Chandrasekher, K. A., Haller, B. C., Champer, S. E., Murdock, C. C., y Messer, P. W. (2025). Gaussian process emulation for exploring complex infectious disease models. *PLoS Computational Biology*, 21(12), e1013849.

- DOI: 10.1371/journal.pcbi.1013849
- Enlace abierto: https://pmc.ncbi.nlm.nih.gov/articles/PMC12774377/ (2026-12-15)
- Tipo: artículo de revista. Tiene un preprint anterior en medRxiv, que no se abrió.
- **Qué se verificó:** texto en HTML, en dos lecturas, mediante el extracto automático de la herramienta. No se leyeron los suplementos S1 y S2, donde está el detalle del modelo y de los datos.

## Resumen propio

- **Pregunta:** si un proceso gaussiano puede reemplazar a un modelo de individuos costoso para explorar qué parámetros mandan en un brote.
- **Región y periodo:** municipios de Colombia, de 2007 a 2019.
- **Datos:** casos semanales de dengue de OpenDengue, multiplicados por 25 para corregir el subregistro y los casos sin síntomas, igual en todos los municipios. Solo municipios de 30.000 habitantes o más y con incidencia máxima de al menos 0,1 %. 173 municipios con al menos tres brotes y 1.186 epidemias; 737 para calibrar y 449 para probar.
- **Modelo:** simula personas una por una, con azar (susceptibles, expuestos, infecciosos y recuperados). No incluye mosquitos. No es de ecuaciones diferenciales.
- **Estimación:** búsqueda sobre valores ya fijados, con el proceso gaussiano en lugar del modelo.
- **Altitud o temperatura:** no son variables del modelo; la estacionalidad es una onda en el tiempo.
- **Hallazgo principal:** la infectividad y la movilidad medias son las que más pesan. Algunos municipios salen siempre con infectividad más alta, y muchos coinciden con focos de dengue ya descritos.

## Datos para las decisiones de la torre

- **Optimización o inferencia:** **ninguna de las dos en sentido estricto.** Usa un proceso gaussiano para imitar el modelo, pero no para buscar el óptimo. Añade puntos donde el imitador es menos seguro, con el fin de mejorarlo.
- **Qué función se optimiza:** el error cuadrático (RMSE) de la incidencia máxima de cada epidemia. No ajusta la curva semanal ni usa verosimilitud.
- **Número de parámetros e intervalos:** ocho de entrada, entre ellos infectividad (0 a 0,03), periodo infeccioso (4 a 6 días) y movilidad (1 a 5 visitas al día). Más un factor de escala (0 a 0,1). La infectividad se ajusta por municipio y los demás son comunes.
- **Costo de cada evaluación:** el tiempo de una simulación no aparece en lo leído. Estiman que 100.000 predicciones del imitador equivalen a unos 10 millones de simulaciones, varios cientos de horas de procesador. El imitador hace unas 100.000 predicciones por segundo.
- **Número de evaluaciones:** de 5.000 a 20.000 puntos de entrenamiento, con 100 simulaciones cada uno. La calibración probó 25.000 combinaciones y 50 valores de infectividad.
- **Con qué se comparó y qué resultó:** con una regresión lineal mixta, que predice de forma parecida en los datos de prueba (correlación de Spearman 0,53, frente a 0,458 del proceso gaussiano).
- **Ruido en el objetivo:** sí, el modelo tiene azar; hacen 100 simulaciones por punto.
- **Validación:** separa epidemias para calibrar y para probar. Es el único trabajo de esta pregunta donde se anotó una separación así con dengue.
- **Programa:** GPyTorch (Python), con código público; el modelo está en C++.
- **Intervalos para los parámetros:** no se encontraron. Muchas combinaciones distintas ajustan casi igual de bien.
- **Limitaciones declaradas:** sin mosquitos ni serotipos; toda la población empieza susceptible; el ajuste a los datos de Colombia es pobre (RMSE normalizado de 1,02); el subregistro puede confundirse con la actividad económica.

## Dudas

- Cotejar con el PDF el factor 25, los conteos de epidemias y las correlaciones.

## Por qué sirve

Usa dengue de Colombia por municipio y procesos gaussianos, pero para imitar un modelo lento. Un SIR con RK4 ya es barato, así que ese motivo no se traslada (deducción mía). Sirve también para P1 como antecedente, aunque no responde a su criterio de modelo con ecuaciones.

Revisada por el testigo el 2026-12-15: `docs/encargos/2026-12-15_bibliografia_TESTIGO_P4.md`.
