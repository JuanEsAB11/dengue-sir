# ¿Difiere la transmisión del dengue entre zonas de altitud? Alcance y límites de un modelo SIR ajustado a un brote en Caldas, Colombia

**Does dengue transmission differ between altitude zones? Scope and limits of an SIR model fitted to an outbreak in Caldas, Colombia**

Juan Esteban Agudelo Burgos
Universidad Nacional de Colombia, sede Manizales

<!-- Borrador 1, 2026-12-16. Las citas [@clave] remiten a bibliografia/referencias.bib. Las cifras las coteja scripts/16_revisar_manuscrito.py. -->

## Resumen

Se estudia si los parámetros de transmisión del dengue difieren entre dos zonas de altitud de Caldas, Colombia. Se ajustó un modelo SIR por zona a los casos semanales del brote de marzo a diciembre de 2024, por máxima verosimilitud penalizada con distribución binomial negativa. La elección del brote, los criterios de validez y las comparaciones se fijaron por escrito antes de descargar los casos. El número de reproducción efectivo inicial fue 1,58 (IC 95 %: 1,34 a 1,97) en la zona media (1000 a 2000 m) y 1,19 (1,07 a 1,33) en la baja (menos de 1000 m). La comparación principal señaló una diferencia, pero esta no se mantuvo al cambiar el umbral que delimita el brote y dependía de sus últimas semanas. Los dos ajustes convergieron y cumplieron el criterio de validez, aunque sus residuos tenían una autocorrelación alta: el modelo no reproduce la forma del brote. En simulaciones, ese criterio aceptó todos los brotes de dos olas, que un SIR no puede generar. Con estos datos y este modelo no se puede afirmar que la transmisión difiera entre las zonas, ni que sea igual. La convergencia y la cobertura no bastan para validar un modelo epidémico con dispersión libre.

**Palabras clave:** dengue; modelo SIR; máxima verosimilitud penalizada; binomial negativa; bondad de ajuste; altitud.

## Abstract

We study whether dengue transmission parameters differ between two altitude zones of Caldas, Colombia. One SIR model per zone was fitted to weekly cases from the March to December 2024 outbreak, by penalized maximum likelihood with a negative binomial distribution. Outbreak selection, validity criteria and comparisons were set in writing before the case data were downloaded. The initial effective reproduction number was 1.58 (95% CI: 1.34 to 1.97) in the middle zone (1000 to 2000 m) and 1.19 (1.07 to 1.33) in the low zone (below 1000 m). The main comparison indicated a difference, but it did not hold when the threshold delimiting the outbreak was changed, and it depended on the final weeks. Both fits converged and met the validity criterion, yet their residuals were highly autocorrelated: the model does not reproduce the shape of the outbreak. In simulations, that criterion accepted every two-wave outbreak, which an SIR model cannot generate. With these data and this model we cannot claim that transmission differs between the zones, nor that it is the same. Convergence and coverage are not enough to validate an epidemic model with free dispersion.

**Keywords:** dengue; SIR model; penalized maximum likelihood; negative binomial; goodness of fit; altitude.

## 1. Introducción

El dengue se transmite por mosquitos del género *Aedes*, y su transmisión depende de la temperatura: tiene un máximo en temperaturas cálidas y se anula en los extremos frío y caliente [@mordecai2017detecting]. La altitud suele usarse como sustituto de la temperatura, sin que se le conozca un efecto directo [@watts2017elevation]. En Colombia, la fuerza de infección estimada en 211 municipios baja con la altitud [@rodriguez2019opportunities].

Caldas permite estudiar esa relación en poco espacio, porque las cabeceras de sus 27 municipios están entre 194 y 2845 m. Ya existe un modelo del departamento, con movilidad entre municipios y temperatura, calibrado con casos anuales [@ospina2023mobility]. En una búsqueda acotada no encontramos trabajos que estimaran los parámetros de un modelo epidémico por zonas de altitud en Colombia a partir de la curva semanal de casos.

Ajustar un modelo de este tipo tiene dificultades conocidas. Con solo casos notificados no se pueden separar la transmisión, la notificación y la inmunidad previa [@bergstrom2025identifiability]. En dengue, los parámetros se confunden entre sí en la práctica [@kao2018unidentifiability], y en un municipio colombiano la tasa de recuperación quedó en el tope de su intervalo de búsqueda [@lizarralde2020sensitivity]. Además, los modelos sin azar dan intervalos demasiado estrechos [@king2015avoidable]. A esto se suma la libertad del analista: qué brote se usa, dónde empieza y termina, y qué se llama «diferencia».

Este trabajo tiene dos propósitos. El primero es comparar la transmisión entre las zonas baja y media de Caldas con una regla de decisión escrita antes de descargar los casos. El segundo es examinar, con brotes simulados y con el brote real, si los criterios de convergencia y cobertura detectan un modelo que no describe los datos.

## 2. Datos

### 2.1 Casos

Se usaron los casos de dengue (evento 210) y dengue grave (evento 220) notificados al Sistema Nacional de Vigilancia en Salud Pública (SIVIGILA) de 2007 a 2025, descargados del portal del Instituto Nacional de Salud el 15 de diciembre de 2026 (https://portalsivigila.ins.gov.co/Paginas/Buscador.aspx). Se contaron los casos probables y confirmados, y se excluyeron los descartados y los errores de digitación. Cada caso se asignó al municipio de ocurrencia y a la semana epidemiológica de inicio de síntomas. El análisis usa solo casos agregados por zona y semana: 10 776 en total.

Hay tres salvedades. Primera, 542 registros de Caldas no indican el municipio y no se pudieron asignar a una zona; 523 son de 2007 a 2010 y ninguno de 2024. Segunda, en 2013 las fechas de inicio de síntomas no eran creíbles, y solo en ese año se usó la semana que trae el archivo. Tercera, los conteos coinciden con los informes anuales del Instituto en 2019, 2022 y 2024, pero en 2016 son menores (783 frente a 847), sin explicación conocida. Las tres afectan sobre todo a años distintos del brote analizado.

### 2.2 Zonas, población y temperatura

Cada municipio se asignó a una zona por la altitud de su cabecera, leída en un modelo digital de elevación (Copernicus GLO-90). La población es la de las proyecciones del DANE. La temperatura se estimó con una recta entre temperatura y altitud, ajustada a 49 estaciones del IDEAM (normales de 1991 a 2020), y se promedió con el peso de la población.

**Tabla 1.** Zonas de altitud de Caldas.

| Zona | Altitud de la cabecera | Municipios | Población en 2024 | Temperatura media estimada | Casos en el brote |
|-|-|-|-|-|-|
| Baja | menos de 1000 m | 4 | 101 870 | 27,6 °C | 358 |
| Media | 1000 a 2000 m | 19 | 434 723 | 19,5 °C | 1971 |
| Alta | más de 2000 m | 4 | 513 533 | 16,7 °C | 166 |

La zona alta se describe y no se ajusta. Se decidió antes de ver los casos: a su temperatura la transmisión local es dudosa, y no se encontraron tiempos entre contagios publicados por debajo de 22 °C.

## 3. Métodos

### 3.1 Modelo

En cada zona, por separado, se usa un modelo SIR con población constante $N$:

$$\frac{dS}{dt} = -\beta\frac{SI}{N}, \qquad \frac{dI}{dt} = \beta\frac{SI}{N} - \gamma I, \qquad \frac{dR}{dt} = \gamma I, \tag{1}$$

con $R(0)=0$ y $S(0)=N-I(0)$. El tiempo se mide en semanas. En este modelo $T = 7/\gamma$ es el tiempo medio, en días, entre un contagio y el siguiente. En dengue ese tiempo incluye el paso por el mosquito, de modo que no equivale al periodo infeccioso humano.

El ajuste supone que casi toda la población es susceptible al comienzo. Si una fracción $\pi$ ya era inmune, $\beta/\gamma$ no estima $R_0$ sino el número de reproducción efectivo inicial, $R_e(0) = R_0(1-\pi)$. Por eso se reporta $R_e(0)$, y $R_0$ solo en escenarios de $\pi$. La velocidad de crecimiento inicial es

$$r = \gamma\,(R_e(0)-1). \tag{2}$$

### 3.2 Integración numérica

El sistema (1) se integra con un método de Runge-Kutta de cuarto orden programado para este trabajo, con paso $h = 1/16$ de semana. Se comparó con `solve_ivp` de SciPy (tolerancia relativa de $10^{-12}$) para siete tamaños de paso y tres valores de $R_e(0)$: 1,2, 1,5 y 2,0.

### 3.3 Observación y estimación

Sea $C_w$ el número de casos de la semana $w$ y $x_w = S(w-1)-S(w)$ los contagios nuevos del modelo. Se supone

$$C_w \sim \text{BinNeg}(\mu_w, k), \qquad \mu_w = \rho\,x_w, \qquad \text{Var}(C_w) = \mu_w + k\mu_w^2, \tag{3}$$

donde $\rho$ reúne la notificación y la inmunidad previa. La binomial negativa admite más variación que la Poisson, que en otro trabajo dio intervalos demasiado estrechos [@stocks2020model].

Los casos informan muy poco sobre $\gamma$. Por eso se usa información previa en cada zona, $\ln T \sim \text{Normal}(m, s^2)$, y se minimiza

$$Q = -2\log L(\beta,\gamma,\rho,k,I(0)) + \left(\frac{\ln T - m}{s}\right)^2. \tag{4}$$

Es, por tanto, máxima verosimilitud penalizada: solo $\gamma$ lleva información previa. El 95 % de esa información está entre 13 y 23 días en la zona baja (centro 17,3) y entre 18 y 45 en la media (centro 28,5). Son rangos propuestos por este trabajo, no valores publicados. Se apoyan en una media estimada con casos en Porto Alegre [@guzzetta2018quantifying] y en tiempos que se alargan con el frío [@siraj2017temperature; @choo2026measuring]. A la temperatura de la zona media hubo que extrapolar. Se fijaron antes de ver los casos.

La minimización usa L-BFGS-B desde 50 puntos de partida por zona, con semilla fija; los arranques múltiples resuelven la mayoría de los problemas de este tipo [@villaverde2019benchmarking]. $I(0)$ puede llegar al 10 % de la población. Los intervalos del 95 % salen del perfil de $Q$ [@raue2009profile]: reúnen los valores cuyo mínimo, al ajustar los demás parámetros, sube 3,84 o menos.

### 3.4 Regla de decisión fijada de antemano

La regla se escribió y quedó registrada con fecha en el control de versiones del proyecto antes de descargar los casos. No se registró en un sitio externo.

- **Brote.** Se suma la serie de las zonas baja y media y se suaviza con una media de 5 semanas. Un brote va desde que la serie está por debajo del 20 % del pico, antes de él, hasta que vuelve a estarlo después. Debe tener un pico interior en cada zona, 100 casos o más en cada una, 104 semanas o menos, y no caer entre marzo de 2020 y diciembre de 2021. Si varios cumplen, se elige aquel en que la zona con menos casos tiene más.
- **Ajuste válido.** Al menos 5 de los 50 arranques llegan a menos de 0,1 del mejor $Q$, ningún parámetro queda en el borde, y al menos el 90 % de las semanas cae en el rango del 95 % del modelo.
- **Diferencia entre zonas.** Se mide cuánto sube la suma de $Q$ al obligar a las zonas a tener el mismo valor ($\Delta Q$). Hay diferencia si $\Delta Q > 3,84$ para $R_e(0)$ y si $\Delta Q > 6,63$ para $r$. El segundo límite es más alto porque con 3,84 las simulaciones daban de 8 a 9 % de diferencias falsas.
- **Firmeza.** Una diferencia es firme solo si se mantiene, en el mismo sentido, al delimitar el brote en el 10 % y en el 30 % del pico.

También se fijaron otras comprobaciones: Poisson en vez de binomial negativa, un mismo $\gamma$ en las dos zonas (12, 17,3, 23 y 30 días) y escenarios de inmunidad previa de 0, 30 y 50 %.

Dos detalles no estaban en la regla escrita y se resolvieron en el programa antes de la descarga: el límite de $I(0)$, y que un pico menor pegado a uno mayor se trata como parte del brote mayor. El segundo influyó. Sin él se habría elegido una ventana más larga, de septiembre de 2023 a julio de 2025, que contiene varias olas.

### 3.5 Evaluación con brotes simulados

Se simularon brotes del tamaño del real (1971 y 358 casos) en 36 combinaciones de parámetros, con 100 pares de zonas por combinación. En estas simulaciones se usaron 10 puntos de partida en lugar de 50, para reducir el cálculo. Se midió la frecuencia con que los intervalos contienen el valor verdadero y con que se declaran diferencias falsas. Aparte, se ajustó el modelo a brotes formados por dos olas iguales, separadas 10 o 18 semanas, que un SIR no puede generar, para ver si el criterio de validez los rechaza.

Antes del ajuste real, pero después de ver las curvas de casos, se añadió una medida que no forma parte de la regla: la autocorrelación de primer orden de los residuos de Pearson. Se llama alta si supera el percentil 95 de los brotes simulados de una ola: 0,174 en la zona media y 0,158 en la baja.

### 3.6 Análisis posteriores

Después de conocer el resultado se hicieron tres análisis, que se presentan como exploratorios: la influencia de las primeras y últimas semanas, simulaciones con tiempos entre contagios alejados del centro de la información previa, y simulaciones de zonas que transmiten igual pero en olas distintas (200 pares por caso).

## 4. Resultados

### 4.1 Comprobaciones numéricas y simulaciones

El error del integrador disminuye con una pendiente de 3,91 a 3,96 en escala logarítmica, cerca del orden 4 esperado. Con $h = 1/16$ el error relativo máximo de los contagios semanales fue de $2{,}5\times10^{-6}$ en las pruebas. Con los parámetros estimados del brote real fue de $7{,}2\times10^{-11}$.

En los brotes simulados de una ola, los intervalos contienen el valor verdadero de $R_e(0)$ en el 97,1 % de los casos en la zona media y en el 99,4 % en la baja. Para $r$ son 93,7 % y 94,6 %. En 7 de las 36 combinaciones alguna cobertura quedó entre 86 y 89 %. La frecuencia de diferencias falsas llegó como máximo a 5 % para $r$ y a 16 % para $R_e(0)$.

El criterio de validez **aceptó el 100 % de los brotes simulados de dos olas**. La dispersión $k$ crece y ensancha el rango del modelo hasta cubrir las dos. La autocorrelación de los residuos sí los distingue, aunque no siempre: con olas separadas 18 semanas fue alta entre el 49 y el 100 % de las veces, y con 10 semanas, entre el 18 y el 49 %.

### 4.2 Brote elegido

De 24 brotes, 2 cumplieron la regla. Se eligió el del 3 de marzo al 8 de diciembre de 2024 (41 semanas), con 358 casos en la zona baja y 1971 en la media (figura 1). El otro, de 2009 a 2010, tuvo 332 y 1027.

![Figura 1](../resultados/casos_por_zona.png)

**Figura 1.** Casos de dengue por semana de inicio de síntomas en las tres zonas. La franja marca el brote elegido. Cada panel tiene su propia escala.

### 4.3 Ajuste y comparación principal

Los dos ajustes convergieron y cumplieron el criterio de validez (tabla 2, figura 2). Igualar $R_e(0)$ entre las zonas sube $Q$ en 8,32 (límite 3,84), e igualar $r$, en 9,64 (límite 6,63). Según la regla, el brote creció más rápido en la zona media.

**Tabla 2.** Parámetros estimados, con intervalo del 95 %.

| | Zona media | Zona baja |
|-|-|-|
| $R_e(0)$ | 1,58 (1,34 a 1,97) | 1,19 (1,07 a 1,33) |
| $r$, por semana | 0,153 (0,124 a 0,181) | 0,077 (0,031 a 0,116) |
| $T$, días (depende de la información previa) | 26,5 | 17,4 |
| $\rho$ | 0,0077 | 0,0126 |
| $k$ | 0,091 | 0,057 |
| Arranques que coinciden, de 50 | 49 | 50 |
| Semanas dentro del rango del 95 % | 92,7 % | 97,6 % |
| Autocorrelación de los residuos (límite) | 0,619 (0,174) | 0,451 (0,158) |

La autocorrelación supera de lejos los límites y también el valor máximo de los 3563 pares simulados de una ola (0,461 y 0,421). En la zona media los casos suben hasta mayo, bajan y vuelven a subir hasta septiembre, mientras que el modelo pone un solo máximo el 30 de junio, entre los dos. El modelo no reproduce la forma del brote.

![Figura 2](../resultados/ajuste_2024.png)

**Figura 2.** Arriba, casos notificados, curva esperada y rango del 95 % del modelo. Abajo, residuos de Pearson. Las rachas de residuos del mismo signo muestran que el modelo no sigue la forma del brote.

### 4.4 La diferencia no es firme

Con el umbral del 30 % la diferencia desaparece en las dos cantidades (tabla 3). Según la regla, la diferencia **no es firme**.

**Tabla 3.** Comprobaciones fijadas de antemano. Los límites de $\Delta Q$ son 3,84 para $R_e(0)$ y 6,63 para $r$.

| Variante | $R_e(0)$ media | $R_e(0)$ baja | $\Delta Q$ por $R_e(0)$ | $r$ media | $r$ baja | $\Delta Q$ por $r$ |
|-|-|-|-|-|-|-|
| Principal, umbral del 20 % | 1,58 | 1,19 | 8,32 | 0,153 | 0,077 | 9,64 |
| Umbral del 10 % | 1,97 | 1,05 | 50,70 | 0,168 | 0,022 | 95,40 |
| Umbral del 30 % | 1,48 | 1,26 | 2,45 | 0,121 | 0,106 | 0,34 |
| Poisson (no válido en la zona media) | 1,42 | 1,20 | 4,56 | 0,131 | 0,079 | 8,96 |
| $T$ = 12 días en las dos zonas | 1,25 | 1,12 | 9,12 | | | |
| $T$ = 17,3 días | 1,36 | 1,19 | 8,71 | | | |
| $T$ = 23 días | 1,50 | 1,27 | 8,30 | | | |
| $T$ = 30 días | 1,66 | 1,37 | 7,90 | | | |

El umbral del 10 % sí conserva la diferencia, pero su ventana reúne tres subidas en la zona baja y no es un apoyo independiente. Con Poisson, solo el 56 % de las semanas de la zona media cae en el rango. Con un mismo $\gamma$ el orden se mantiene.

Si ya era inmune el 30 % de la población, $R_0$ sería 2,25 (1,92 a 2,81) en la zona media y 1,70 (1,53 a 1,90) en la baja. Con el 50 %, 3,15 (2,68 a 3,94) y 2,38 (2,15 a 2,66). Son escenarios, no estimaciones.

### 4.5 Análisis exploratorios

**Últimas semanas.** Quitar solo la última semana baja $\Delta Q$ de $r$ de 9,64 a 5,82, por debajo del límite. Sin las cuatro últimas queda en 0,76, y el de $R_e(0)$, en 3,20. Quitar la primera casi no cambia el resultado (8,38 y 7,82). En esas cuatro semanas la zona baja tuvo 6, 5, 9 y 11 casos, lo que podría ser el comienzo de otra ola.

**Información previa.** Cuando el tiempo verdadero entre contagios de la zona baja es de 13 o 23 días, y no de 17,3, el intervalo de $R_e(0)$ contiene el valor verdadero solo entre el 65 y el 78 % de las veces. Las diferencias falsas de $R_e(0)$ llegan al 80 % en el peor caso (40 días en la media y 13 en la baja). La cobertura de $r$ se mantiene entre 90 y 97 %.

**Varias olas.** En zonas simuladas que transmiten igual, con dos olas en la media y una en la baja, la regla declaró distinta velocidad en el 100 % de los pares; con dos olas en cada zona, en el 93 %. Casi todos los ajustes fueron válidos. En esas simulaciones salió más rápida la zona baja, al contrario que en 2024. No explican el resultado observado, pero muestran que la comparación no es fiable cuando el modelo no describe el brote.

## 5. Discusión

Con estos datos y este modelo no se puede afirmar que la transmisión del dengue difiera entre las zonas baja y media de Caldas en 2024. Tampoco que sea igual. La comparación principal señala una diferencia, pero depende de dónde se corta el brote, y el modelo del que sale no describe su forma.

La dirección del resultado principal llama la atención. La zona media, más fresca, aparece con mayor transmisión, al contrario de lo que sugiere la relación entre altitud y fuerza de infección [@rodriguez2019opportunities]. No le damos una interpretación biológica, porque la diferencia no es firme. Aun si lo fuera, podría deberse a otras causas. Una es una mayor inmunidad previa en la zona baja, que acumula más casos en relación con su población (4130 casos desde 2007, frente a 5973 en una zona cuatro veces más poblada). Otra es la notificación, que cambia entre ciudades y años en Colombia [@carabali2021assessing]. Otra más, la mezcla de brotes de varios municipios en una sola curva.

La lección metodológica es más general. Los dos ajustes cumplen criterios que suelen darse por suficientes: casi todos los arranques coinciden, ningún parámetro queda en el borde y más del 90 % de las semanas cae en el rango. Pero con dispersión libre la cobertura es una prueba débil: la falta de ajuste se carga a $k$, el rango se ensancha y el criterio se cumple. La autocorrelación de los residuos es fácil de calcular y aquí mostró el problema, aunque no detecta todos los casos. Recomendamos reportarla, con un límite obtenido por simulación, y mostrar los residuos en el tiempo.

Fijar la regla de antemano también fue útil. Si solo se hubiera reportado el umbral del 20 %, la conclusión habría sido otra. La regla no evitó todos los problemas: su criterio de validez resultó insuficiente y no preveía los picos pegados. Pero obligó a reportar la comprobación que contradice el resultado principal.

### Limitaciones

- El modelo solo explica la bajada de un brote por el agotamiento de susceptibles. No incluye clima, control del mosquito ni llegada de casos. Si nadie era inmune, los valores de $\rho$ implican cerca de 255 000 contagios en la zona media (59 % de la población) y 28 000 en la baja (28 %). Son una consecuencia del modelo, no una estimación fiable.
- $\beta$ resume todo lo que hace el mosquito, y cada zona se trata como una población bien mezclada.
- Se supone que el contagio y el inicio de síntomas ocurren en la misma semana. Suponer mal cuándo se observa un caso puede sesgar el número de reproducción [@park2020note].
- El valor de $R_e(0)$ depende de la información previa sobre $\gamma$, que en la zona media es una extrapolación.
- El modelo no tiene azar en la transmisión, y además no describe bien el brote. Por las dos razones es de esperar que los intervalos sean más estrechos de lo debido.
- Se suman dengue y dengue grave, que pueden notificarse en proporciones distintas.
- Hay un solo brote y dos zonas. No se puede atribuir nada a la altitud ni extender el resultado a otros brotes o departamentos.

Un trabajo posterior podría comparar, sobre este y otros brotes, modelos que admitan varias olas o cambios de la transmisión en el tiempo, y tratar los municipios por separado. Tendría que fijar su propia regla, que incluya desde el comienzo una prueba de la forma del brote.

## 6. Conclusiones

1. En el brote de 2024 en Caldas, la diferencia de transmisión estimada entre las zonas media y baja no es firme: desaparece al delimitar el brote en el 30 % del pico y depende de sus últimas semanas.
2. Un SIR de una sola ola no describe la forma del brote en ninguna de las dos zonas, aunque los ajustes convergen y cumplen el criterio de cobertura.
3. Con una distribución binomial negativa de dispersión libre, el criterio de cobertura no detectó los brotes simulados de dos olas. Conviene acompañarlo de la autocorrelación de los residuos.

## Disponibilidad de datos y código

El código, las tablas agregadas y la regla de decisión están en el repositorio del proyecto (enlace y licencia por confirmar). Los registros individuales no se redistribuyen: se descargan del portal del Instituto Nacional de Salud.

## Consideraciones éticas

Se usaron datos secundarios que el portal describe como depurados y sin identificación personal. El análisis se hizo solo con conteos agregados. Requisito de aval de un comité de ética: por confirmar con la revista.

## Uso de inteligencia artificial

El código, las simulaciones y la redacción se hicieron con ayuda de Claude Code (Anthropic), bajo la dirección del autor, que tomó las decisiones del estudio y responde por el contenido. Una segunda revisión, también hecha con esa herramienta, repitió los ajustes principales con código independiente. La forma de esta declaración se ajustará a la política de la revista.

## Referencias

Las fuentes citadas están en `bibliografia/referencias.bib`. La lista se genera al preparar el formato final.
