# Estado del arte

Encargo: `docs/encargos/2026-12-15_bibliografia.md` · Escrito: 2026-12-15

Este documento expone lo que dice la literatura y **no decide**: las decisiones son de JuanEs. Cada
clave tiene su ficha en `bibliografia/fichas/`. Los destinos de publicación y el congreso (once
fichas más) están en `docs/DESTINOS.md`.

## Cómo leerlo

- **Las cifras no están listas para citar.** Casi todo se leyó en la versión web, con una herramienta
  que resume y que deforma ecuaciones. Antes de pasar una cifra o ecuación al manuscrito o a
  `docs/MODELO.md` hay que cotejarla con el PDF.
- **«No encontramos» no es «no existe».** Cada pregunta tuvo un tope de diez fuentes y búsquedas
  acotadas.
- **(R)** indica que solo se leyó el resumen. **(P)** indica preprint o tesis.
- Las frases marcadas «deducción» son de quien escribe, no de una fuente.

## Lo que no encontramos

1. Un trabajo que estime β, γ o R₀ por zonas de altitud en Colombia.
2. Un modelo de dengue en Colombia que declare máxima verosimilitud. Los que nombran su método usan
   mínimos cuadrados o descenso de gradiente. (Mínimos cuadrados equivale a máxima verosimilitud con
   errores normales de varianza constante. De `becerra2026stochastic` y `medina2017difusion` no se
   conoce el método.)
3. Una comparación directa entre optimización bayesiana y optimizadores clásicos en un SIR o SEIR.
4. Una fuente que diga qué departamento tiene casos suficientes en más de una zona de altitud.

## Tabla de fuentes

### P1. Modelos de dengue ajustados a casos en Colombia

| Clave | Año | Región | Modelo | Datos | Estimación | Altitud | Hallazgo |
|-|-|-|-|-|-|-|-|
| `ospina2023mobility` | 2023 | Caldas | SIR-SI con movilidad | casos anuales por municipio | descenso de gradiente | no (temperatura) | Ya calibrado, reproduce cómo se repartieron los casos de 2015; aislar toda la red los aumenta 2,36 %, y aislar solo La Dorada los reduce cerca de 2,5 % |
| `becerra2026stochastic` (R) | 2026 | Valle del Cauca | SIR-SI con azar, por edad | SIVIGILA, 2013-2023 | por confirmar | no lo dice | Los dos grupos de edad siguen patrones distintos |
| `medina2017difusion` (R) | 2017 | Neiva, Huila | tres ecuaciones | infectados, 2013 a mayo de 2017 | no lo dice | no lo dice | Usa Runge-Kutta de orden 4; el resumen no da cifras |
| `lizarralde2020sensitivity` | 2020 | Bello, Antioquia | SEIR-SEI, tres versiones | casos semanales acumulados | mínimos cuadrados, 1000 arranques | no | Con solo casos, los autores prefieren la versión más simple; γ queda en el tope de su intervalo |
| `catano2023disturbances` | 2023 | Bello, Antioquia | SEIR-SEI con pulsos | SIVIGILA semanal, 2009-2014 | mínimos cuadrados, muchos arranques | no | Añadir un pulso lleva γ de 0,328 a 1,69 por semana |
| `lopez2019forecasts` | 2019 | Colombia | ARIMA, y susceptibles e infectados solo humanos | INS semanal, 2009-2017 | mínimos cuadrados | no | Ajusta a casos pronosticados; su R₀ no es fiable (parte de un 11 % de infectados) |

### P2. Dengue, altitud y temperatura

| Clave | Año | Región | Modelo | Datos | Estimación | Altitud | Hallazgo |
|-|-|-|-|-|-|-|-|
| `watts2017elevation` | 2017 | 16 países de América | ninguno | registros de dengue y mapa del mosquito | conteo por franjas | sí | Propone 2000 m como umbral, para zika; en Colombia el 9,6 % de los registros de dengue está por encima |
| `rodriguez2019opportunities` | 2019 | 211 municipios de Colombia | fuerza de infección por edad | casos por edad, 2007-2012 | bayesiana (MCMC) | sí, continua | La fuerza de infección baja con la altitud; la incidencia reciente no se correlacionó |
| `vasquez2019factores` (R, P) | 2019 | Cundinamarca | regresión | casos, 2010-2015 | lineal y binomial negativa | sí, por rangos | El riesgo baja entre 60 y 89 % según el rango; faltan los cortes |
| `marcelo2023spatial` | 2023 | Cauca (Patía) | Poisson espacial | casos por vereda | bayesiana | sí | Sitúa la mayor transmisión bajo 1000 m; se contradice en el signo de la altitud |
| `ruiz2016presencia` | 2016 | Antioquia | ninguno | trampas de mosquitos | ninguna | sí | Mosquito hasta 2302 m; virus en dos grupos de mosquitos a 1984 m; 0,45 % de los casos del país sobre 1800 m (dato citado) |
| `ortega2024climate` | 2024 | Valle del Cauca | binomial negativo espacial | SIVIGILA mensual, 2001-2019 | bayesiana (INLA) | no (temperatura) | Riesgo máximo a 25 o 26 °C; a 20 °C, cerca de 0,35; baja de 1 desde 27,5 °C |
| `pena2017temperature` (R) | 2017 | 20 ciudades de Colombia | correlación | INS, 2012-2015 | Spearman y LOESS | no (temperatura) | En las ciudades más calientes, más temperatura va con menos dengue |
| `mordecai2017detecting` | 2017 | América | R₀ según temperatura | laboratorio y casos por país | bayesiana (MCMC) | no (temperatura) | Máximo a 29,1 °C; se anula bajo 17,8 y sobre 34,6 °C, a temperatura constante |
| `huber2018seasonal` | 2018 | 20 ciudades del mundo | SEI-SEIR con temperatura | temperaturas de 2016 | ninguna con casos | no (temperatura) | Da las funciones de temperatura con parámetros y unidades |
| `ramirez2023gaussian` | 2023 | Lima, Perú | SIR-SI con factor gaussiano | casos semanales | máxima verosimilitud, errores normales | no (temperatura) | El factor gaussiano mejora el ajuste según una gráfica de 2017, sin medida numérica |

### P3. Máxima verosimilitud en modelos epidémicos

| Clave | Año | Región | Modelo | Datos | Estimación | Altitud | Hallazgo |
|-|-|-|-|-|-|-|-|
| `stocks2020model` | 2020 | Alemania | SIRS, con y sin azar | rotavirus, semanal | máxima verosimilitud, Poisson y binomial negativa | no | Con Poisson, el intervalo del 95 % cubre el 8,8 % de los datos; con binomial negativa, el 96,2 % |
| `park2020note` (leído el preprint) | 2020 | ninguna | SIR | simulados | error binomial negativo | no | Suponer mal cuándo se notifica un caso sesga R₀ |
| `kao2018unidentifiability` | 2018 | Kaohsiung, Taiwán | SEIR con mosquito | dengue, semanal | máxima verosimilitud, errores normales | no | Los parámetros no se separan en la práctica; R₀ sí se mantiene |
| `king2015avoidable` | 2015 | África occidental | SEIR, con y sin azar | ébola, semanal | máxima verosimilitud, binomial negativa | no | Ajustar un modelo sin azar da intervalos demasiado estrechos: mucho con casos acumulados, y también con casos semanales |
| `bergstrom2025identifiability` | 2026 | ninguna | SIR con notificación e inmunidad | simulados | sin verosimilitud | no | Con solo casos no se separan contagio, notificación e inmunidad previa |
| `raue2009profile` | 2009 | no aplica | ecuaciones en general | biología celular | máxima verosimilitud, errores normales | no | El perfil de verosimilitud muestra qué parámetros se pueden estimar |
| `piazzola2021note` (leído el preprint) | 2021 | ninguna | SIR con subregistro | simulados | máxima verosimilitud, errores normales | no | Si los datos paran antes del pico, el subregistro se estima mal |
| `carabali2021assessing` | 2021 | Cali, Medellín, Villavicencio | ninguno | SIVIGILA y centros de salud | captura y recaptura | no | La notificación cambia entre ciudades, años y centros de salud |
| `case2023accurately` | 2023 | ninguna | SIR en fracciones | simulados | bayesiana, Poisson | no | Antes del pico solo se conoce la velocidad de crecimiento |
| `romero2014evaluation` | 2014 | 10 ciudades y 4 municipios del Magdalena, Colombia | ninguno | historias clínicas, 2013 | sensibilidad | no | Se notificó el 13,2 % de los casos compatibles atendidos |

### P4. Optimización bayesiana

| Clave | Año | Región | Modelo | Datos | Estimación | Altitud | Hallazgo |
|-|-|-|-|-|-|-|-|
| `acerbi2017practical` | 2017 | no aplica | modelos de conducta | reales y de prueba | optimización bayesiana (BADS) y clásicos | no | En problemas reales, BADS iguala o supera a los clásicos; la versión corriente queda cerca del azar |
| `niu2024graybox` | 2026 | EE. UU. y Reino Unido | SIQR | COVID-19 y simulados | optimización bayesiana | no | Viable con unas 50 iteraciones; no se compara con clásicos |
| `chen2024practical` (leído el preprint) | 2026 | ninguna | SEIR y otro mayor | simulados | máxima verosimilitud y MCMC | no | MCMC es más robusto; tener datos de después del pico pesa mucho |
| `raponi2024budgets` (leído el preprint) | 2025 | no aplica | funciones de prueba | de prueba | optimización bayesiana y clásicos | no | En un grupo de funciones de prueba (BBOB) la bayesiana nunca queda primera; en otro (Gym) gana con pocas evaluaciones |
| `karami2025comparative` (leído el preprint) | 2025 | varias | SEIR y variantes | históricos y simulados | mínimos cuadrados y MCMC | no | Ningún método gana siempre |
| `hunter2025multimethod` | 2025 | Irlanda | SEIR con vacunados | sarampión simulado | Nelder-Mead y MCMC | no | Nelder-Mead ajusta mejor la curva; MCMC se acerca más a R₀, pero no a β. Ninguno recupera el R₀ verdadero |
| `reiker2021emulator` | 2021 | por confirmar | modelo de individuos, malaria | varios | optimización bayesiana | no | Mejora al algoritmo genético anterior en un modelo muy lento |
| `frazier2018tutorial` (P) | 2018 | no aplica | tutorial | no aplica | optimización bayesiana | no | La reserva para evaluaciones de minutos u horas |
| `villaverde2019benchmarking` | 2019 | no aplica | ecuaciones, biología celular | reales y simulados | optimizadores clásicos | no | Los arranques múltiples, mejor con gradiente y parámetros en logaritmo, resuelven la mayoría de los problemas |
| `langmuller2025gaussian` | 2025 | 173 municipios de Colombia | modelo de individuos | dengue semanal, 2007-2019 | búsqueda con proceso gaussiano | no | Unos municipios salen siempre con más infectividad; no es optimización bayesiana |

## Qué dice la literatura para cada decisión abierta

La numeración es la de `docs/TORRE_DE_CONTROL.md`.

### 1. Departamento

| Departamento | Qué hay | Qué falta |
|-|-|-|
| Caldas | Un modelo por municipios con temperatura (`ospina2023mobility`); de 170 a 5400 m s. n. m. | Usa totales anuales, no la curva semanal. Solo unos 1033 casos en 2015 |
| Valle del Cauca | 170 977 casos en 2000-2019 (`ortega2024climate`) y un modelo reciente (`becerra2026stochastic`) | Ninguna fuente reparte los casos por altitud |
| Cundinamarca | La única comparación de riesgo por rangos de altitud dentro de un departamento (`vasquez2019factores`) | Los cortes están en el PDF, sin leer |
| Antioquia | Dos modelos de Bello y el virus en mosquitos a 1984 m (`ruiz2016presencia`) | Los modelos son de un solo municipio |
| Cauca | Mucho desnivel: Patía va de 536 a 3264 m (`marcelo2023spatial`) | Unos 3023 casos en varios años para todo el departamento |
| Huila | Un modelo de Neiva (`medina2017difusion`) | Solo se leyó el resumen |

Contar casos por municipio y semana en cada zona, con datos agregados, respondería lo que la
literatura no dice.

### 2. Eventos 210 y 220

Solo hay una pista: en `romero2014evaluation` el dengue grave se notificó más (40,0 %, con 17
pacientes e intervalo de 9,6 a 70,4) que el dengue sin signos de alarma (12,1 %). Sumar los dos eventos mezclaría fracciones de
notificación distintas.

### 4. Forma de la ecuación

- **βSI/N:** en las ecuaciones que se pudieron leer, casi todos los modelos escritos en número de personas (la excepción es el modelo mayor de `chen2024practical`)
  dividen por un total (`ospina2023mobility`, `lizarralde2020sensitivity`, `catano2023disturbances`,
  `huber2018seasonal`, `ramirez2023gaussian`, `kao2018unidentifiability`, `park2020note`,
  `piazzola2021note`). Los dos de Bello dividen por el total de mosquitos en el contagio a humanos.
- **βSI:** aparece en `lopez2019forecasts` (Colombia) y `case2023accurately`, pero con fracciones de la
  población, donde el total es 1. Ahí R₀ = β/γ sí es correcto (deducción).
- Con N constante, ambas describen la misma curva (`docs/MODELO.md`). Cambia el valor de β y cómo se
  compara entre zonas.

### 5. Qué es N

- **Población total, a favor:** es un dato conocido y ahorra un parámetro. La usan `stocks2020model`
  y `piazzola2021note`.
- **Población total, en contra:** ignora a quienes ya son inmunes. Si los hay y se supone
  S(0) = N, lo que se estima es el número efectivo β(1 − π)/γ, con π la fracción inmune, y no R₀
  (`bergstrom2025identifiability`).
- **Fracción susceptible, a favor:** reconoce la inmunidad previa. `ramirez2023gaussian` estima la
  población expuesta, y `catano2023disturbances` lo hace de hecho: fija R(0) = 0 y estima S(0), y su
  población queda entre el 39 y el 88 % de la de Bello.
- **Fracción susceptible, en contra:** cuesta recuperarla: en `case2023accurately` es lo que peor se
  determina al variar los valores verdaderos, aunque en su ejemplo principal lo es β. Además, se mezcla
  con la fracción notificada (`kao2018unidentifiability`, `bergstrom2025identifiability`).

### 6. SIR solo en humanos o con mosquito

- **Con mosquito, a favor:** es lo habitual en dengue, y las funciones de temperatura se definen sobre
  el mosquito (`huber2018seasonal`).
- **Con mosquito, en contra:** trae más parámetros de los que permiten estimar los casos. En
  `kao2018unidentifiability` hubo que fijar al menos cuatro de seis, y añadir datos de mosquitos casi
  no ayudó. En `lizarralde2020sensitivity` el brote se explica por una población inicial de mosquitos en
  el tope de su intervalo, y R₀ sale menor que 1.
- **Solo humanos, a favor:** menos parámetros, y hay un antecedente colombiano (`lopez2019forecasts`). `lizarralde2020sensitivity` prefiere su versión más
  simple cuando solo hay casos, aunque esa versión aún incluye mosquitos adultos.
- **Solo humanos, en contra:** β reúne en un número todo lo que hace el mosquito, y así es más difícil
  decir por qué cambia (deducción).

### 7. Cómo entra la altitud

- **Un SIR por zona, a favor:** no supone una fórmula. Hay antecedentes de rangos de altitud en
  `vasquez2019factores` y cortes razonados en `watts2017elevation`.
- **Un SIR por zona, en contra:** los cortes son discutibles y cada zona necesita casos suficientes.
  Por encima de 1800 m hubo solo el 0,45 % de los casos del país entre 1999 y 2010 (Padilla y otros,
  citado en `ruiz2016presencia`; por confirmar en el original).
  En `rodriguez2019opportunities` la relación con la altitud se describe como continua. Además, la
  notificación cambia entre lugares (`carabali2021assessing`) y podría parecer un efecto de la altitud.
- **β según la temperatura, a favor:** hay funciones publicadas con parámetros y unidades
  (`huber2018seasonal`), y explica el mecanismo.
- **β según la temperatura, en contra:**
  - El límite frío es muy incierto: 17,8 °C a temperatura constante, con intervalo de 14,6 a 21,2, y
    13,5 °C si varía 8 °C en el día (`mordecai2017detecting`).
    Es justo la zona que importa en la montaña.
  - El máximo no coincide entre fuentes: 29,1 °C en `mordecai2017detecting` y 25 a 26 °C en el Valle del
    Cauca (`ortega2024climate`), que miden cosas distintas.
  - La tasa de picadura que usa `ospina2023mobility` se midió entre 21 y 32 °C; por debajo es una
    extensión. Su fórmula impresa tiene una errata (ver la ficha).
  - Esas funciones son de parámetros del mosquito. Pasarlas a la β de un SIR solo en humanos exige un
    supuesto más (deducción).

**Cortes de altitud que aparecen:** 1000 m (`marcelo2023spatial`, y primera franja de
`watts2017elevation`), 2000 m (`watts2017elevation`, para zika, y `marcelo2023spatial`, por clima) y presencia del mosquito hasta 2302 m
(`ruiz2016presencia`). Los de `vasquez2019factores` están por confirmar.

### 8. Distribución de los casos y fracción notificada

**Distribución**

- **Poisson, a favor:** es la primera opción natural para conteos y tiene un parámetro menos.
- **Poisson, en contra:** en `stocks2020model` dio intervalos engañosamente estrechos,
  aunque allí los casos se habían multiplicado antes de ajustar.
- **Binomial negativa, a favor:** admite más variación que la media. La usan `king2015avoidable`,
  `park2020note` y `stocks2020model`.
- **Binomial negativa, en contra:** agrega un parámetro. `king2015avoidable` y `park2020note`
  advierten, además, que un modelo sin azar carga todo el error a la notificación. `chen2024practical` cambió el ruido del remuestreo entre normal, Poisson y binomial negativa y no halló diferencias de fondo, pero no muestra los números.

**Fracción notificada**

- **Estimarla, a favor:** `park2020note` lo hace con datos simulados, conociendo N y sin inmunidad
  previa.
- **Estimarla, en contra:** con solo casos no se separa de la inmunidad previa
  (`bergstrom2025identifiability`) ni de la población en riesgo (`kao2018unidentifiability`). En `karami2025comparative`, con N conocida y datos hasta el pico, pasa de 0,01 a 1 al agregar cinco días.
- **Fijarla, a favor:** lo hace `stocks2020model`. Para Colombia hay valores en
  `romero2014evaluation` (13,2 %, medido en ciudades bajas) y `carabali2021assessing`, cuyas cifras de dengue no cuadran entre sí. `langmuller2025gaussian` multiplica los casos por 25 en todos los municipios, es decir, supone que se notifica el 4 % de las infecciones, incluidas las asintomáticas.
- **Fijarla, en contra:** cambia por ciudad, año, gravedad y centro de salud: en Cali, 70,1 % en una
  institución subsidiada y 20,7 % en una contributiva (`carabali2021assessing`). Los valores colombianos son sobre
  pacientes atendidos, no sobre todos los contagios.

### 10. Optimización bayesiana

- **No usarla, a favor:** está pensada para evaluaciones caras: desde 0,1 s y con una verosimilitud ruidosa o irregular (`acerbi2017practical`), o
  de minutos a horas (`frazier2018tutorial`). Los arranques múltiples resuelven la mayoría de los
  problemas en `villaverde2019benchmarking`.
- **No usarla, en contra:** los clásicos también fallan. `hunter2025multimethod` recuerda que
  Nelder-Mead depende del arranque, y en `karami2025comparative` los mínimos cuadrados dieron β = 10,09
  con un valor verdadero de 0,5, aun con 60 arranques: buscaban β entre 0 y 25 y cayeron en un mínimo falso. En otra simulación del mismo trabajo el que falló fue el método bayesiano (β = 19,22 frente a 0,375).
- **Como otro optimizador, a favor:** BADS rinde bien con 6 a 13 parámetros (`acerbi2017practical`) y
  `niu2024graybox` muestra que es viable en un modelo epidémico, sobre todo en versiones que usan la estructura del modelo; las corrientes ajustan peor.
- **Como otro optimizador, en contra:** la versión corriente quedó cerca del azar
  (`acerbi2017practical`), y en lo leído ninguna fuente obtiene intervalos con ella.
- **Para ajustar algo con validación:** solo hay apoyo indirecto (`reiker2021emulator`, un modelo muy
  lento). Ninguna fuente leída la usa así en un modelo epidémico.

Falta un dato propio: cuánto tarda una evaluación del SIR con RK4.

### 14. Qué se compara con los casos

- **Contagios nuevos de la semana, a favor:** los usan `stocks2020model` y `park2020note`, que insiste
  en que no equivalen a I(t). `king2015avoidable` y `kao2018unidentifiability` cuentan los que pasan a
  ser infecciosos, que en un SIR sin latencia es lo mismo.
- **Contagios nuevos, en contra:** hay que suponer cuándo se notifica el caso. En `park2020note`,
  equivocarse sesga R₀ menos del 5 % (con R₀ = 2), pero si además se fija γ los intervalos casi nunca
  contienen el valor verdadero.
- **Infectados presentes I(t), a favor:** es más simple. Lo usan `catano2023disturbances`,
  `lopez2019forecasts` (en fracciones),
  `case2023accurately` y `piazzola2021note`. Se parece a los contagios nuevos solo si el intervalo de
  reporte es similar al tiempo entre contagios (`park2020note`).
- **I(t), en contra:** `case2023accurately` recoge la advertencia de otros autores contra las conclusiones
  basadas solo en ese dato.
- **Casos acumulados:** `king2015avoidable` los desaconseja; `lizarralde2020sensitivity` los usa, y acumula los
  que pasan a ser infecciosos porque el dato semanal son casos nuevos, no infectados presentes. En esto
  se aparta de `catano2023disturbances`, que trabaja con el mismo municipio.

### 15. Condiciones iniciales

- **Fijarlas, a favor:** menos parámetros. `catano2023disturbances` fija los infectados y recuperados
  iniciales; `case2023accurately` fija los infectados.
- **Fijarlas, en contra:** los susceptibles iniciales suelen ser desconocidos.
- **Estimarlas, a favor:** `park2020note` estima los infectados iniciales y
  `lizarralde2020sensitivity`, casi todas.
- **Estimarlas, en contra:** antes del pico solo se conoce β·S(0) − γ (`case2023accurately`), y en
  `lizarralde2020sensitivity` los susceptibles iniciales resultan difíciles de identificar. En `chen2024practical`, dejar libre S(0) en un SEIR empeora los demás parámetros con los cuatro métodos, aun con datos posteriores al pico.

### 16. Días o semanas

- **Semanas:** `lizarralde2020sensitivity`, `catano2023disturbances`, `lopez2019forecasts` y
  `ramirez2023gaussian`, igual que los datos del SIVIGILA.
- **Días:** `ospina2023mobility` y `huber2018seasonal`, la unidad en que suelen darse el periodo
  infeccioso y las tasas del mosquito.

No se encontró una comparación entre las dos.

### Decisiones sin apoyo en esta búsqueda

La 3 (años y temporada), la 9 (parámetro RCR), la 11 (RAG) y la 12 (licencia). Para la 3 hay una sola
pista: los datos deberían pasar del pico del brote (`case2023accurately`, `chen2024practical`,
`piazzola2021note`). La 13 está en `docs/DESTINOS.md`.

## Cinco riesgos para la pregunta del proyecto

1. **Notificación y altitud se pueden confundir.** Si la fracción notificada cambia entre zonas y se
   supone igual, la diferencia puede aparecer como transmisión. Lo mismo pasa con la inmunidad previa:
   lo que se compararía entre zonas es el número efectivo, no R₀.
2. **R₀ podría ser más firme que β y γ por separado**, pero las fuentes no coinciden:
   `kao2018unidentifiability` lo apoya, con los periodos de incubación e infección fijos, y `case2023accurately` encuentra R₀ mal determinado. Son pruebas
   distintas.
3. **γ puede irse al borde de su intervalo.** Pasó en `lizarralde2020sensitivity`, y en
   `catano2023disturbances` se multiplicó por cinco con un solo pulso.
4. **La zona alta puede quedarse sin casos.** Si el 0,45 % citado se confirma, un corte en 1800 o
   2000 m dejaría muy pocos datos para ajustar un SIR.
5. **Los intervalos pueden salir demasiado estrechos.** Es una limitación de los modelos sin azar, aun
   con binomial negativa y casos semanales (`king2015avoidable`). Habrá que reconocerla en el texto.
