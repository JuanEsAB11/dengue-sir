# Testigo · Encargo 02, pregunta P2: dengue, altitud y temperatura

Fecha: 2026-12-15 · De: subagente `testigo` (no participó en la búsqueda) · Para: JuanEs
Revisado: las diez fuentes de P2 en `bibliografia/referencias.bib`, sus fichas y lo que dice de ellas
`docs/ESTADO_DEL_ARTE.md`

## Veredicto

Las diez existen y ninguna está inventada. No encontré cifras mal copiadas en las fichas. Lo que falla es
lo que falta: avisos, salvedades y datos que cambian cómo se usa cada fuente.

| Clave | Veredicto | Lo que más pesa |
|-|-|-|
| `watts2017elevation` | Con correcciones | Colombia, por sí sola, no cumple el criterio del 1 % a 2000 m |
| `rodriguez2019opportunities` | Se puede creer | Solo entran municipios con 200 casos o más; falta decirlo |
| `vasquez2019factores` | Se puede creer (solo el resumen) | Los cortes siguen sin conocerse |
| `marcelo2023spatial` | Con correcciones | El signo se aclara en parte; la fuente también da el corte de 2000 m |
| `ruiz2016presencia` | Con correcciones (**importantes**) | El texto completo está abierto: muy pocos casos por encima de 1800 m |
| `ortega2024climate` | Con correcciones | Las figuras dan el lado frío de la curva, que es el que importa en la montaña |
| `pena2017temperature` | Se puede creer (solo el resumen) | No hay texto completo en HTML |
| `mordecai2017detecting` | Con correcciones | Tiene una corrección publicada en 2022 que la ficha no menciona |
| `huber2018seasonal` | Con correcciones | Los 17,9 °C de Medellín no parecen de la ciudad |
| `ramirez2023gaussian` | Con correcciones | AIC y BIC no compararon contra el modelo de solo temperatura |

## 1. Comprobado, y cómo

### Para todas
- **DOI:** los nueve responden en doi.org y redirigen a la dirección del trabajo en su revista. No abrí las de
  eLife (pide un control) ni MDPI; ahí me baso en Crossref y Europe PMC. La tesis no tiene DOI.
- **Datos de publicación:** comparé autores, año, título, revista, volumen, número y páginas con
  Crossref, campo por campo. De Ruiz-López y Peña-García, Crossref solo da la página inicial; la final la tomé
  de la página de la revista. Coinciden, salvo la forma de los nombres de Ramírez-Soto (R5). La tesis
  coincide con los metadatos del repositorio.
- **Correcciones y retractaciones:** Crossref solo registra una, la de Mordecai. En las cinco páginas de
  PLOS tampoco vi otra. Los avisos de «nueva versión» de Mordecai y Huber son la versión final de 2017 y 2018.
- **Texto leído:** XML completo de Europe PMC para Watts, Rodriguez-Barraquer, Marceló-Díaz, Ortega-Lenis,
  Mordecai, Huber y Ramírez-Soto; HTML de SciELO para Ruiz-López; solo el resumen para Vásquez y Peña-García.

### `watts2017elevation`
- 16 países; franjas 0-1000, quince de 100 m y más de 2500, hasta 8800 m; límite previo del mosquito
  entre 1700 y 2100 m; criterio del 1 %; 1960 en métodos y 1968 en la tabla 2.
- Colombia: 115 registros, 78 bajo 1000 m y 11 (9,57 %) sobre 2000 m. Total: 29 de 2702 (1,07 %).
- «Elevation itself has no known direct effect on virus transmission»: correcto.

### `rodriguez2019opportunities`
- Tabla 2 completa: −0,005 (−0,003 a −0,006), R² 0,21; ajustado −0,007 (−0,008 a −0,006); temperatura
  0,006 (0,004 a 0,007), R² 0,19; 35 % de la variación. Todo coincide.
- La incidencia reciente no se correlacionó con ninguna de las dos: R² de 0,01 y 0,01.
- 28 departamentos, 211 municipios, 2007-2012, MCMC con RStan, 20 años: coinciden.

### `vasquez2019factores`
- 74,7 % en tres provincias; 60 a 89 % según el rango; 14 % por °C de temperatura mínima; 2010-2015;
  regresión lineal múltiple y binomial negativa; director y programa: coinciden con el resumen.

### `marcelo2023spatial`
- 3023 casos de 2012 a 2018; 180 de 246 en Patía; 18 de 104 veredas; 536 a 3264 m; cabecera a 910 m;
  media del Cauca, 1693 m; 25 a 27 °C y mínima de 15 a 19 °C: coinciden.
- Los cuatro coeficientes y el intervalo de −0,03802 a −0,006483 están bien copiados.

### `ruiz2016presencia`
- 21 ovitrampas, 367 adultos, 1882 a 2659 m, siete a 2302 m, doce a 1984 m, serotipo 2: coinciden.
- El dato de Bogotá de la ficha también: estaciones a 2625 m, 27 larvas y una hembra adulta (CDC).

### `ortega2024climate`
- 170 977 casos; 1,40 (1,17 a 1,67) a 26 °C; por debajo de 1 desde 27,5 °C; media de 22,6 °C; 35 % en el
  resumen y 40 % en la discusión; 42 y 43 municipios; una sola estación de ajuste: coinciden.

### `pena2017temperature`
- 20 ciudades, 2012-2015, siete variables, Spearman y LOESS, más de 28 °C de media y 32 °C de máxima: coinciden.

### `mordecai2017detecting`
- 29,1 (28,4 a 29,8), 17,8 (14,6 a 21,2) y 34,6 °C (34,1 a 35,6). Con 8 °C de variación diaria: 28,5, 13,5 y 34,2 °C.
- Fórmula de R₀, las dos funciones, JAGS, semanas 52 de 2013 a 47 de 2015: coinciden.

### `huber2018seasonal`
- Las siete ecuaciones, los 24 números de la tabla 1, T(t), 5,9 y 5,0 días, dos mosquitos por persona, y
  las temperaturas y proporciones de las cinco ciudades colombianas: coinciden.

### `ramirez2023gaussian`
- Las cinco ecuaciones, el factor gaussiano, los errores normales, la evolución diferencial, Nv = 2·Nh,
  650 casos, las altitudes de Comas y Lurigancho y los 16 a 27 °C: coinciden.

### Dudas de las fichas que quedan resueltas

| Ficha | Duda | Respuesta | Dónde |
|-|-|-|-|
| Mordecai | ¿EFD, pEA y MDR van arriba o abajo? | **Arriba.** La ficha escogió bien | Ecuación 1 |
| Huber | ¿μ = 1/lf? | **Sí**, pero solo entre T0 y Tm (ver H2) | «Life history traits»; Mordecai: «lf = 1/μ» |
| Huber | Fórmula de K(T) | Ver H3 | Ecuación 8 |
| Huber | Temperatura de Medellín | 17,9 está bien copiado, pero no parece de la ciudad (ver H1) | Tabla 3 |
| Ramírez-Soto | ¿Qué es «x»? | **El tiempo**, no la temperatura: u da «the peak in the number of cases» y σ, «the duration of the epidemic». La unidad no se dice; serían semanas (deducción) | Conclusión y sección 3.3.2 |
| Ramírez-Soto | γ = 1 | Sigue **sin unidad** en el artículo. Todo el trabajo es semanal, así que sería 1 por semana (deducción) | Tabla 1 y sección 2.1 |
| Ramírez-Soto | ¿Fracciones divididas otra vez por Nh? | **Sí, así está publicado.** Es una incoherencia de la fuente | Ecuaciones 2 a 8 |
| Ramírez-Soto | Varianza 1/y | **Sí:** «i.e., 1/yk», con yk la media de casos de ese mes | Ecuación 14 |
| Marceló-Díaz | Signo de la altitud | Son dos modelos distintos (ver M1) | Secciones 2.3.2 y 3.2, tabla 2 |
| Rodriguez-Barraquer | Unidades de la fuerza de infección | **Por año**, sumando los cuatro serotipos | Resultados; «total FOI (4λ(t))» |
| Ortega-Lenis | Rango de temperaturas | La curva va de unos 16,5 a 30,5 °C (leído en la gráfica) | Figura 3 |
| Vásquez | ¿Altitud por rangos? | **Sí** en un modelo: «El estratificado […] de acuerdo al rango altitudinal». Del continuo, el resumen solo nombra urbanización y temperatura mínima | Resumen |
| Ruiz-López | Fechas y temperaturas | El artículo **no las da**. Solo dice que las trampas estuvieron ocho días y que la cría fue a 26 °C | Métodos |

## 2. No coincide

### Gravedad alta

**Z1. `ruiz2016presencia`: el texto completo está abierto en HTML y cambia lo que se concluye.**
Está en SciELO: http://www.scielo.org.co/scielo.php?script=sci_arttext&pid=S0120-41572016000200017
- **Casi no hay casos arriba.** Cita a Padilla et al.: de 628.016 casos del SIVIGILA entre 1999 y 2010, «2.801 casos
  se presentaron en 53 municipios ubicados por encima de los 1.800 msnm». Es el 0,45 % del país
  (división mía). Una zona alta que empiece en 1800 o 2000 m podría no tener casos para ajustar un SIR.
  Es un dato de segunda mano: hay que abrir a Padilla antes de citarlo.
- **No son doce mosquitos infectados.** El virus salió «en dos grupos (12 individuos)». Se analizaron
  juntos, así que se sabe que había al menos uno infectado por grupo (deducción).
- **No se capturaron adultos en el campo.** Se recogieron huevos y se criaron en laboratorio a 26 °C. Los
  siete de 2302 m salieron de una sola trampa.
- **Los autores no descartan que fuera casual:** piden más estudios «para descartar que la presencia […]
  no haya sido una infestación accidental».

Cambios:
- Ficha, «Qué se verificó». Donde dice «solo el resumen, en la página de la revista; las altitudes y los
  conteos salieron como cita literal. El texto completo no se abrió.», poner «texto completo en HTML, en SciELO» y el enlace.
- Ficha, «Medida del vector». Donde dice «doce ejemplares positivos para dengue serotipo 2 a 1984 m»,
  poner «dos grupos de mosquitos (12 en total) positivos para dengue serotipo 2 a 1984 m, criados en
  laboratorio a partir de huevos».
- Ficha, agregar: «De 628 016 casos del SIVIGILA (1999-2010), 2801 fueron en municipios por encima de
  1800 m (Padilla et al., citado allí; por confirmar en el original)».
- `.bib`: quitar `note = {Verificado solo el resumen}`.
- `ESTADO_DEL_ARTE.md`, fila de P2: quitar «(R)» y cambiar «Mosquito hasta 2302 m; infectado a 1984 m» por
  «Mosquito hasta 2302 m; virus en dos grupos de mosquitos a 1984 m; 0,45 % de los casos del país sobre 1800 m (dato citado)».
- `ESTADO_DEL_ARTE.md`, decisión 7, «Un SIR por zona, en contra»: agregar ese 0,45 %.

### Gravedad media

**W1. `watts2017elevation`: el umbral de 2000 m no vale igual para Colombia.**
- El criterio era «approximately 1% or less» de los registros de dengue. En Colombia es 9,57 %, el valor
  más alto de los 16 países. La ficha da la cifra, pero no dice que así se incumple el criterio.
- De esos 11 registros, cinco están por encima de 2500 m y seis entre 2000 y 2300 m (tabla 2). Los cinco
  podrían ser casos de Bogotá contagiados en otro lugar (deducción; la fuente no lo aclara).
- Cambio en `ESTADO_DEL_ARTE.md`: donde dice «Propone 2000 m como umbral, para zika», poner «Propone
  2000 m como umbral, para zika; en Colombia el 9,6 % de los registros de dengue está por encima».

**M1. `marcelo2023spatial`: el signo ya se puede explicar, pero no arreglar.**
- +0,0197 y 45,185 vienen de una regresión de Poisson corriente, hecha en ArcGIS Pro como paso previo.
- −0,02165 y −3,194 vienen del modelo bayesiano con efecto de vecindad, que es el principal y el que
  respalda la discusión («elevation is negatively associated»).
- La ecuación 1 usa x/10, así que el coeficiente es por cada 10 m: cerca de 2 % menos riesgo (cálculo mío).
- Aun así no conviene citar la magnitud. La sección 3.2 dice del modelo bayesiano que los casos están
  «positively and spatially influenced by altitude», en contra de su propia tabla. Y admite «lack of
  convergence in the case of α2», la temperatura mínima. Altitud y temperatura mínima suelen ir muy unidas,
  lo que puede volver inestables los dos signos (deducción).
- Cambio en la ficha, «Dudas»: donde dice «Puede que el primero venga de un modelo con una sola variable,
  pero el artículo no lo concilia, según el extracto.», poner «El primero viene de una regresión de Poisson
  previa, sin efecto espacial; el segundo, del modelo bayesiano principal. El artículo no los concilia y
  advierte problemas de convergencia en el coeficiente de la temperatura mínima».
- Cambio en la ficha: quitar «al parecer» de «al parecer, por cada 10 m».

**M2. `marcelo2023spatial` da dos cortes, no uno.** La discusión usa las franjas de Caldas-Lang: bajo
1000 m, cálido; de 1000 a 2000 m, templado, «between 17.5 °C and 24 °C»; sobre 2000 m, frío.
- Ficha, «Cortes de altitud»: agregar esas tres franjas con sus temperaturas.
- `ESTADO_DEL_ARTE.md`, «Cortes de altitud que aparecen»: donde dice «2000 m (`watts2017elevation`, para
  zika)», poner «2000 m (`watts2017elevation`, para zika, y `marcelo2023spatial`, por clima)».

**O1. `ortega2024climate`: falta el lado frío de la curva.** La ficha y el estado del arte solo dan el
máximo. En la figura 3, que suma todos los retrasos, el riesgo relativo es de alrededor de 0,1 a 18 °C,
0,35 a 20 °C y 0,75 a 22 °C (leído a ojo). Son casos de un departamento andino y el resultado más útil
de esta fuente para la pregunta del proyecto.
- El máximo de esa misma figura está cerca de 25 °C, con 1,26. Los 26 °C y 1,40 son de un retraso de 0 a 2
  meses. El riesgo baja de 1 hacia los 27 °C.
- Cambio en la ficha: donde dice «Rango de temperaturas con datos: por confirmar.», poner «La curva va de
  unos 16,5 a 30,5 °C. Sumando todos los retrasos, el máximo está cerca de 25 °C (1,26) y a 20 °C el riesgo
  es de alrededor de 0,35 (leído en la figura 3)».
- Cambio en `ESTADO_DEL_ARTE.md`, decisión 7: donde dice «26 °C en el Valle del Cauca», poner «25 a 26 °C
  en el Valle del Cauca».

**O2. Años mal puestos en `ESTADO_DEL_ARTE.md`.** Dice «170 977 casos en 2001-2019». La fuente dice «Between 2000
and 2019». Cambiar por «170 977 casos en 2000-2019». La ficha lo tiene bien.

**D1. `mordecai2017detecting` tiene una corrección publicada.** DOI 10.1371/journal.pntd.0010514, del 2 de
junio de 2022. Dice: «S1 Text contains errors in SOM1 Figs L and M and the second paragraph of the
Supplementary Results section». No toca el texto principal ni las temperaturas de la ficha. Importa porque
la ficha remite a los suplementos para los parámetros.
- Agregar a la ficha: «Corrección publicada en 2022 (10.1371/journal.pntd.0010514): cambia el suplemento
  S1. Usar la versión corregida».
- Agregar al `.bib`: `note = {Con correcci{\'o}n del suplemento S1: 10.1371/journal.pntd.0010514}`.

**D2. El límite frío baja mucho cuando la temperatura varía en el día.** `ESTADO_DEL_ARTE.md` solo da
17,8 °C, que vale para temperatura constante. Con 8 °C de variación diaria el límite es 13,5 °C. La ficha
lo dice; el estado del arte no, y es la zona que importa.
- Decisión 7: donde dice «17,8 °C, con intervalo de 14,6 a 21,2 (`mordecai2017detecting`)», poner «17,8 °C a
  temperatura constante, con intervalo de 14,6 a 21,2, y 13,5 °C si varía 8 °C en el día (`mordecai2017detecting`)».
- Fila de P2: a «se anula bajo 17,8 y sobre 34,6 °C» agregarle «a temperatura constante».

**H1. `huber2018seasonal`: los 17,9 °C de Medellín parecen del aeropuerto de Rionegro.**
- Con los registros horarios de 2016 (archivo METAR de la Universidad Estatal de Iowa) calculé la media:
  Rionegro, a 2137 m, 17,4 °C. El aeropuerto de la ciudad, a 1499 m, 24,3 °C, pero solo con horas de día,
  así que esa media está inflada. Bogotá (14,4) y Cali (24,2) sí se parecen a las de Huber (14,7 y 25,1).
- Para Bello, a 1450 m, otro artículo da 22,2 °C (PMC4962275).
- El artículo no nombra la estación: es una deducción, pero fuerte. La aptitud casi nula de Medellín
  (0,0025) no debe usarse. En el mismo artículo, Belo Horizonte, con 21,9 °C y algo más de variación, da 0,59.
- Cambio en la ficha, «Dudas»: donde dice «(apreciación del bibliógrafo, sin cotejar con otra fuente)»,
  poner «(coincide con el aeropuerto de Rionegro, a 2137 m, y no con la ciudad; deducción)», y agregar «No usar el resultado de Medellín».

**H2. `huber2018seasonal`: «Fuera del intervalo entre T0 y Tm valen cero» no sirve para la mortalidad.** Con
lf = 0, μ = 1/lf sería una división por cero. La fuente dice: «We set the mortality rate at temperatures
outside the critical thermal minimum and maximum to 24 days⁻¹».
- Cambio en la ficha: donde dice «Relación entre μ y lf: la mortalidad μ no está en la tabla. Lo natural es
  μ = 1/lf, pero es una deducción: por confirmar.», poner «Relación entre μ y lf: μ = 1/lf entre T0 y Tm.
  Fuera de ese intervalo, μ = 24 por día».

**H3. `huber2018seasonal`: la fórmula de K(T) sí se puede leer.** Con F = EFD·pEA·MDR·μ⁻¹ evaluada en T0:
K(T) = [(F − μ(T0)) / F]·Nm·exp(−EA·(T − T0)² / (κB·(T + 273)·(T0 + 273))). T0 = 29 °C, EA = 0,5,
κB = 8,617·10⁻⁵ eV/K y Nm es la capacidad máxima. Aquí T0 es la temperatura de referencia, no la mínima de la tabla 1.
- Cambio en la ficha: poner esa fórmula donde dice «La fórmula completa no se pudo leer: por confirmar en el PDF».

**R1. `ramirez2023gaussian`: AIC y BIC no comparan contra «solo temperatura».**
- Los cuatro modelos de las tablas 3 y 6 llevan el factor gaussiano; cambia qué parámetros se estiman. La
  comparación con el modelo sin ese factor es solo una gráfica (figura 6, para 2017; leí su descripción, no la imagen).
- En Puente Piedra ganó el modelo 3, no el más completo: «model 3 actually fit the data better».
- Cambio en la ficha, «Hallazgo principal»: donde dice «el modelo con el factor gaussiano ajusta mejor que
  el de solo temperatura», poner «en una gráfica de 2017, el modelo con factor gaussiano sigue los casos
  mejor que el de solo temperatura; AIC y BIC solo comparan cuatro variantes con factor gaussiano».
- Cambio en `ESTADO_DEL_ARTE.md`: donde dice «El factor gaussiano ajusta mejor que la temperatura sola», poner
  «El factor gaussiano mejora el ajuste según una gráfica de 2017, sin medida numérica».

**R2. `ramirez2023gaussian`: muy pocos datos para tantos parámetros (deducción mía).** De los AIC y BIC
publicados se despeja n = 10 puntos por ajuste. También sale que el modelo 4 cuenta tres parámetros,
aunque estima cuatro: falta Nh. No conviene imitarlo sin revisar eso. Agregarlo a «Dudas», marcado como deducción.

**B1. `rodriguez2019opportunities`: falta un filtro que afecta la comparación.** Solo entraron municipios con
200 casos o más, y los excluidos «had, on average, lower FOI». Si los municipios altos tienen pocos casos,
quedan menos representados (deducción).
- Cambio en la ficha: donde dice «En Colombia, 211 municipios de 28 departamentos», poner «En Colombia, 28
  departamentos y, aparte, 211 municipios con al menos 200 casos».

### Gravedad baja

- **B2.** Ficha de Rodriguez-Barraquer: donde dice «Unidades exactas: por confirmar en el PDF», poner «por año,
  sumando los cuatro serotipos».
- **V1.** Ficha de Vásquez: quitar «es una deducción del bibliógrafo, por confirmar en el PDF» para el modelo por
  rangos, que el resumen confirma. Falta decir que la urbanización también pesó: 17 % más riesgo por cada 1 %.
- **M3.** Ficha de Marceló-Díaz: la precipitación se probó, pero el modelo final usa solo altitud y
  temperatura mínima. Faltan los casos por año del Cauca, útiles para la decisión 1: 378, 631, 803, 96 y 177
  de 2014 a 2018. La fuente se contradice en 2014 (378 y 376).
- **H4.** La proporción de Bogotá, 0,0001, es la misma fracción infectada con la que empieza la simulación.
  Significa que no hubo contagio, no que hubo un poco.
- **H5.** Para «b», la tabla 1 de Huber dice «Probability of mosquito infectiousness» y el texto, «probability of
  human infection per bite». La ficha recoge solo la primera.
- **R3.** Los 650 casos de Ramírez-Soto suman la tabla 2 desde 2015, aunque el texto dice 2016-2020.
- **R4.** La figura 4 de Ramírez-Soto sí muestra b, bh, bv y μ, en °C, de 5 a 45. Su escala es rara: b llega a
  3,5 y μ va en milésimas, cuando las curvas de Huber dan unas 0,34 picaduras y 0,03 muertes por día. No copiar
  esos valores (deducción).
- **R5.** `.bib` de Ramírez-Soto: usa iniciales. Crossref da Max Carlos, Juan Vicente Bogado, Diego H., Denisse,
  Maria G. y Christian E., y registra como apellido «Machuca», no «Bogado Machuca». Podría ser un error del registro.
- **R6.** `ESTADO_DEL_ARTE.md`, decisión 16: a la lista de «Semanas» le falta `ramirez2023gaussian`.
- **Z2.** El botón HTML de la página de *Biomédica* de Ruiz-López abre otro artículo, sobre garrapatas, y la
  lista de referencias también es de ese. Es un error de la revista. El enlace del `.bib` sirve para el resumen.
- **W2.** Watts se contradice: en métodos exige terreno a 1500 m y en resultados dice 1000 m. La ficha usa el primero.

## 3. No pude comprobar, y por qué

- **Cortes de altitud de Vásquez:** el repositorio solo ofrece el PDF, y el encargo prohíbe descargarlo.
- **Texto completo de Peña-García:** la revista solo da el resumen y un PDF. ScienceDirect respondió 403. Siguen sin
  saberse las 20 ciudades, sus altitudes y los coeficientes.
- **Rango de altitudes de Rodriguez-Barraquer:** estaría en la figura 2. La página de eLife pide ejecutar un
  control del navegador y no lo pasé.
- **Suplementos en PDF:** los de Mordecai, el apéndice de Huber y el S1 de Ramírez-Soto. Por eso no sé qué cambia
  por dentro la corrección de Mordecai, ni las fórmulas de b, bh, bv y μ de Ramírez-Soto.
- **Qué temperatura usa Ramírez-Soto en esas fórmulas** (media, máxima o mínima): el texto no lo dice.
- **Estación de Medellín en Huber:** el artículo no la nombra. Lo de Rionegro es deducción.
- **Padilla et al. (2012):** no abrí el libro; su cifra es la que cita Ruiz-López.
- **Figuras:** abrí las figuras 3 y 4 de Ortega-Lenis, las 4 y 10 de Ramírez-Soto y el cuadro 1 de Ruiz-López. La
  figura 10 llega sin letras en los ejes. No revisé las demás.
- **Enlaces de PMC:** los siete responden, pero en cinco salió un control antirrobots y no lo pasé. El texto lo
  leí en Europe PMC, que tiene el mismo identificador.

No se corrigió nada. Las páginas se guardaron en la carpeta temporal, fuera del repositorio. No se negó
ningún permiso y no vi instrucciones dirigidas al agente en lo que leí. Los pasos de scripts, semilla y
ecuaciones de `docs/MODELO.md` no aplican a este encargo.
