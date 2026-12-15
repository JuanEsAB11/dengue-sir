# Testigo · Encargo 02, pregunta P3: máxima verosimilitud en modelos epidémicos

Fecha: 2026-12-15 · De: subagente `testigo` (no participó en la búsqueda) · Para: JuanEs
Revisado: ocho fuentes de P3 en `bibliografia/referencias.bib`, sus fichas y lo que dice de ellas
`docs/ESTADO_DEL_ARTE.md`. (`case2023accurately` y `carabali2021assessing` ya estaban revisadas.)

## Veredicto

Las ocho existen y ninguna está inventada. No encontré cifras mal copiadas. Hay cuatro afirmaciones que
la fuente no dice o dice de otra manera (P1, K1, K2 y Z1). Lo demás son omisiones, y tres cambian decisiones.

| Clave | Veredicto | Lo que más pesa |
|-|-|-|
| `stocks2020model` | Con correcciones | La tabla 2 está bien. Falta decir que γ se fijó y que los casos se inflaron antes de ajustar |
| `park2020note` | Con correcciones | Con γ fijo y el momento equivocado, los intervalos casi nunca aciertan |
| `kao2018unidentifiability` | Con correcciones | η fue 0,2. La ficha nombra mal un parámetro y cita un «Monte Carlo» que el resumen no trae |
| `king2015avoidable` | Con correcciones (**importantes**) | Un modelo sin azar falla también con casos sin acumular |
| `bergstrom2025identifiability` | Con correcciones | El teorema se mantiene en la revista; su ejemplo numérico está mal |
| `raue2009profile` | Datos de publicación, sí; **contenido sin comprobar** | La revista bloquea la lectura automática; solo leí el resumen |
| `piazzola2021note` | Con correcciones | Dos resultados son de otro artículo, no suyos |
| `romero2014evaluation` | Con correcciones (**importantes**) | El texto completo está abierto: ya se sabe qué lugares son |

## 1. Comprobado, y cómo

### Para todas
- **DOI:** los ocho responden en doi.org y redirigen al trabajo en su revista.
- **Datos de publicación:** comparé autores, año, título, revista, volumen, número y páginas del `.bib` y de la
  ficha con Crossref, campo por campo. Coinciden los ocho.
- **Correcciones y retractaciones:** Crossref no registra ninguna para las ocho. Europe PMC tampoco en las cinco
  que respondieron (Park, Kao, King, Bergström y Raue).
- **Texto leído:** HTML de PMC para Stocks, Kao y King; HTML de la revista y de la versión 1 del preprint para
  Bergström; ar5iv para Park y Piazzola; HTML de SciELO para Romero; solo el resumen para Raue.
- **Ecuaciones y figuras en imagen:** abrí las de Stocks y King, la figura 1 de King y la miniatura de la figura 2 de Park.
- **Cálculos míos:** integré el SIR de Bergström con un RK4 propio, recalculé el R₀ de Kao, los AIC de Stocks, la
  tabla 2 de Romero y la media y varianza de la binomial negativa. Están fuera del repositorio.

### `stocks2020model`
Tabla 2 completa. Las tres filas de la ficha están bien asignadas; falta la tercera de esta tabla:

| Modelo | Qué es | Verosimilitud (log) | AIC | Cubre | Solo transmisión | R₀ (IC 95 %) |
|-|-|-|-|-|-|-|
| DtSt | Ecuaciones + Poisson | −371 713 | 743 436 | 8,8 % | no aplica | 1,065 (1,065 a 1,066) |
| DtSt+ | Ecuaciones + binomial negativa | −10 383,05 | 20 778,1 | 96,2 % | no aplica | 1,052 (1,021 a 1,083) |
| StSt+ | Azar demográfico + binomial negativa | −10 201,64 | 20 415,28 | 90,6 % | 28,9 % | 1,000 (0,981 a 1,031) |
| St+St+ | Azar extra en la transmisión + binomial negativa | −10 060,19 | 20 134,38 | 96,5 % | 93,7 % | 1,004 (0,986 a 1,027) |

- Los cuatro AIC cuadran con 2k − 2·log L, con k = 5, 6, 6 y 7.
- Las fracciones de 4,3, 19,0, 6,3 y 24,1 %, la cita en inglés, Wilks, `traj.match` y los contagios semanales: coinciden.
- **Dos rarezas de la fuente, no de la ficha:** en StSt+, β₂ = 0,266 queda fuera de su intervalo (0,267 a 0,289); en
  St+St+, θ = 0,111 queda fuera del suyo (0,114 a 0,127). No conviene citar esos dos valores.

### `park2020note`
- Ecuaciones, cinco parámetros estimados (R₀, 1/γ, ρ, θ, i₀), S(0) = 1 − i₀, N = 100 000 conocida, ρ = 0,5, θ = 10,
  y la frase contra los modelos sin azar: coinciden.

### `kao2018unidentifiability`
- 32 semanas, Kaohsiung 2010, κh = 1546,74, R₀ de 1,30 y 1,33, fijar al menos cuatro de seis, Nelder-Mead, Python 2.7.10: coinciden.

### `king2015avoidable`
- 99 % nominal frente a cerca del 25 %, NegBin(ρ·H, 1/k), paso de 0,01 semanas, perfiles al 99 y 95 %: coinciden.

### `bergstrom2025identifiability`
- 10 000 personas, 40 % notificado, 30 % inmune, 100 brotes, i₀ = 0,001, γ conocida: coinciden en las dos versiones.
- **El teorema 1 y su corolario son los mismos en la versión 1 y en la revista.** Cambian la redacción, las cifras de
  la tabla 2 (que la ficha no cita) y que la revista agrega un programa (Julia) que confirma el resultado.

### `piazzola2021note`
- Ecuaciones, I/K, r y K·β recuperables, K = 2 frente a 3, 20 arranques, `fminsearch`, `ode45`, perfil con ji cuadrado de un grado: coinciden.

### `romero2014evaluation`
- Todas las cifras de la ficha coinciden con el resumen y con el texto.

### Dudas de las fichas que quedan resueltas

| Ficha | Duda | Respuesta | Dónde |
|-|-|-|-|
| Stocks | Tabla 2, ecuaciones y AIC | Arriba y en la sección 4 | Tabla 2; ecuaciones 3.3 a 3.8 |
| Stocks | Varianza de la binomial negativa | μ + θμ² | Sección 3.2 |
| King | ¿La varianza crece con k o con 1/k? | **Con k:** ρH + kρ²H². Con k = 0 queda Poisson | Sección 5(b) |
| King | Cobertura sin acumular | Cerca de 45, 82 y 84 % con k = 0, 0,2 y 0,5 (leído en la gráfica) | Figura 1d |
| Kao | η = 0,2 o 0,1 | **0,2.** El texto dice 0,1 y la tabla 1 dice 0,2, pero el código publicado usa 0,2 y solo así me sale el R₀ de 1,30 | `dengue_model.py` del repositorio que cita el artículo |
| Kao | Condiciones iniciales humanas | I(0) = casos de la primera semana ajustada/κh; E(0) = el doble; S(0) = el resto | `dengue_run.py` |
| Kao | Integrador | `odeint` de SciPy | `dengue_model.py` |
| Bergström | ¿β(1 − π)/γ queda determinado? | **Sí, con γ conocida.** El artículo lo llama R_E y lo define así; que quede determinado se sigue del teorema | Sección 2.3 y teorema 1 |
| Bergström | ¿Cambia en la revista? | No | Teorema 1 |
| Piazzola | Qué ventana termina antes del pico | **T = 20.** Está al revés el texto, no las figuras. Con I(0) = 0,01 calculo el pico en t = 29 | Ejemplo 8, figuras 9 y 10 |
| Romero | ¿Clínica o laboratorio? | Clínica: «regardless of whether there was confirmation of infection by laboratory tests» | Métodos |
| Romero | Qué departamentos | Ver R1 | Tabla 1 |

## 2. No coincide

### Gravedad alta

**B1. Suponer que toda la población es susceptible no da R₀, y la comparación entre zonas se mezcla con la inmunidad.**
Se sigue del teorema de Bergström (deducción mía, comprobada con el RK4).
- Con solo casos y γ conocida se conocen dos cantidades: β(1 − π) y p(1 − π).
- Si se fija S(0) = N, el ajuste da R_E = β(1 − π)/γ y lo llama R₀. Con los datos del artículo sale 1,33 en vez de 1,9.
- Si la zona baja tiene más inmunes que la alta, su «R₀» sale más bajo aunque el mosquito transmita más.
- Si se fija p en un valor equivocado y se estima π, la curva es idéntica y R₀ queda multiplicado por el mismo error:
  con p = 0,6 en vez de 0,4, R₀ pasa de 1,9 a 2,85. R_E no cambia.

Cambios:
- Ficha de Bergström, «Dudas». Donde dice «Es una deducción de esta ficha, no una frase leída en el artículo: revisarla.»,
  poner «El artículo define R_E = β(1 − π)/γ; que quede determinado con γ conocida se sigue del teorema 1. También queda
  determinado p(1 − π). Suponer π = 0 da R_E, no R₀».
- `ESTADO_DEL_ARTE.md`, decisión 5. Donde dice «Si los hay, β y R₀ no quedan determinados sin otro dato
  (`bergstrom2025identifiability`).», poner «Si los hay y se supone S(0) = N, lo que se estima es el número efectivo
  β(1 − π)/γ, no R₀ (`bergstrom2025identifiability`)».
- `ESTADO_DEL_ARTE.md`, «Cuatro riesgos», punto 1: agregar «Lo mismo pasa con la inmunidad previa: si cambia entre zonas
  y se supone igual, la diferencia aparece como transmisión».

**G1. `king2015avoidable`: el modelo sin azar falla también con casos semanales sin acumular.**
- La ficha y la tabla solo culpan a los casos acumulados. La figura 1d muestra que, con casos sin acumular y binomial
  negativa, los intervalos del 99 % aciertan cerca del 45, 82 y 84 % de las veces. Los datos venían de un modelo con azar.
- Es exactamente lo que haría este proyecto: ecuaciones diferenciales, casos semanales y perfil de verosimilitud.
- Los autores dicen que ajustar modelos sin azar «can no longer be justified on pragmatic grounds».
- A favor: R₀ salió casi sin sesgo («little evidence for bias»).

Cambios:
- Ficha, «Dudas». Donde dice «La cobertura con casos sin acumular está solo en la figura 1d: por confirmar.», poner «Con
  casos sin acumular, los intervalos del 99 % del modelo sin azar aciertan cerca del 45, 82 y 84 % (k = 0, 0,2 y 0,5;
  leído en la figura 1d). R₀ sale casi sin sesgo».
- `ESTADO_DEL_ARTE.md`, fila de King. Donde dice «Ajustar a casos acumulados da una seguridad falsa», poner «Ajustar un
  modelo sin azar da intervalos demasiado estrechos: mucho con casos acumulados, y también con casos semanales».

**R1. `romero2014evaluation`: el texto completo está abierto en HTML y dice dónde se midió.**
Está en SciELO: http://www.scielo.br/j/rsp/a/hyZZRbZNswfCjRTTvpbMCXF/?lang=en
- **Lugares (tabla 1):** Bucaramanga, Cali, Girardot, Villavicencio, Neiva, Cartagena, Valledupar, Ibagué, Cúcuta, Riohacha
  y cuatro municipios del Magdalena. No hay ninguno de Caldas, Risaralda, Quindío ni Antioquia.
- **No da la sensibilidad por lugar**, solo el tamaño de la muestra de cada uno.
- **Son ciudades bajas.** La fuente no da altitudes; que yo sepa, ninguna pasa de unos 1300 m (por confirmar). El 13,2 %
  no dice nada de la zona alta.
- **Se escogieron las instituciones que más casos notificaban.** En las demás podría notificarse menos (deducción).
- **Dato extra:** en Ibagué, entre 1995 y 1997, la sensibilidad fue del 11,0 % (Camacho et al., 2004, citado allí; sin abrir).
- **Errores de la fuente:** dice que de los 1382 compatibles se notificaron 210, pero su tabla 2 da 159; los otros 51 no
  eran dengue. El 13,2 % está ponderado; sin ponderar sería 11,5 % (cálculo mío).

Cambios:
- Ficha, «Qué se verificó». Donde dice «solo el resumen, en la página de la revista, leído mediante el extracto automático
  de la herramienta.», poner «texto completo en HTML, en SciELO», y cambiar el enlace.
- Ficha, «Región y periodo». Donde dice «El resumen no nombra los departamentos.», poner la lista de lugares.
- Ficha, «Por departamento». Donde dice «el resumen no lo dice.», poner «no lo da; solo da el tamaño de la muestra».
- `.bib`: quitar `note = {Verificado solo el resumen}` y cambiar la `url` por la de SciELO.
- `ESTADO_DEL_ARTE.md`, fila de P3: quitar «(R)» y cambiar «11 departamentos de Colombia» por «10 ciudades y 4 municipios
  del Magdalena, Colombia».
- `ESTADO_DEL_ARTE.md`, decisión 8, «Fijarla, a favor»: después de «(13,2 %)» agregar «, medido en ciudades bajas».

### Gravedad media

**S1. `stocks2020model`: los casos se inflaron antes de ajustar, y eso perjudica a Poisson.**
- El texto dice «simply scale up the available data with the inferred under-reporting factors». Dividir por 0,043 a 0,241
  multiplica la varianza relativa a la media entre 4 y 23 veces. Unos casos Poisson dejarían de serlo (deducción).
- La ventaja de la binomial negativa es enorme y seguramente se mantiene, pero 8,8 % y 96,2 % no miden solo la distribución.
- Para el proyecto: la fracción va en la media (ρ·H), como en King y Park. No se multiplican los casos.
- Ficha, «Fracción notificada»: agregar «Multiplica los datos antes de ajustar, lo que por sí solo aumenta la dispersión».
- `ESTADO_DEL_ARTE.md`, decisión 8. Donde dice «dio intervalos engañosamente estrechos.», poner «dio intervalos
  engañosamente estrechos, aunque allí los casos se habían multiplicado antes de ajustar».

**S2. `stocks2020model`: la ficha no dice qué se fijó.**
- Fijó **γ = 1 por semana**, la pérdida de inmunidad (un año), la demografía y los valores iniciales. Estimó β₁, β₂, β₃, la
  amplitud y la fase de la estacionalidad, y las dispersiones. El intervalo estrecho de R₀ depende de ese γ fijo.
- Ficha, «Condiciones iniciales». Donde dice «por confirmar (suplemento, apéndice C).», poner «fijas; γ también se fija, en
  1 por semana. El detalle está en el apéndice C, sin leer».
- Ficha, «Ecuaciones». Donde dice «por confirmar; son imágenes en la página.», poner las de la sección 4.

**P1. `park2020note`: el sesgo es pequeño, pero los intervalos pueden fallar casi siempre.**
- Con 1/γ fijo y el momento equivocado, la cobertura del intervalo del 95 % es cercana a **cero** (figura 2B, leída en la
  miniatura). Con 1/γ estimado baja a cerca del 85 % en un caso y se mantiene en el otro.
- El «menos del 5 %» es solo para R₀ = 2 y reportes cada décima parte del periodo infeccioso. Con datos semanales el
  intervalo sería de cerca de un periodo entero: no está probado.
- **La ficha dice de más:** «crece con R₀». Los autores solo lo esperan («We expect»); no lo simularon.
- Ficha, «Hallazgo principal». Donde dice «En sus ejemplos el sesgo es menor del 5 % y crece con R₀.», poner «En sus
  ejemplos, con R₀ = 2, el sesgo es menor del 5 %; los autores esperan que crezca con R₀».
- `ESTADO_DEL_ARTE.md`, decisión 14. Donde dice «equivocarse sesga R₀ menos del 5 %.», poner «equivocarse sesga R₀ menos del
  5 % (con R₀ = 2), pero si además se fija γ los intervalos casi nunca contienen el valor verdadero».

**P2. `park2020note`: falta la regla que decide entre I(t) y los contagios nuevos.**
- «We expect the dynamics of incidence and prevalence to be similar only when the reporting time step is similar to the
  disease generation time». Es decir, se parecen solo si el intervalo de reporte se parece al tiempo entre contagios.
- Ficha, «Qué se compara con los casos»: agregar esa regla. `ESTADO_DEL_ARTE.md`, decisión 14, «Infectados presentes»: igual.

**P3. `park2020note`: estimar ρ funcionó porque se suponía que no había inmunes.**
- S(0) = 1 − i₀ equivale a π = 0. Por el corolario de Bergström, eso permite conocer ρ (deducción).
- `ESTADO_DEL_ARTE.md`, decisión 8. Donde dice «lo hace con datos simulados, conociendo N.», poner «lo hace con datos
  simulados, conociendo N y sin inmunidad previa».

**D1. La dispersión no significa lo mismo en Park.**
- En King (k) y Stocks (θ), más grande es más variación. Park usa θ = 10 sin definirla; lo razonable es la convención
  contraria, varianza μ + μ²/θ (deducción). Mezclarlas invierte el sentido del parámetro.
- Ficha de Park, «Distribución de los casos». Donde dice «No escribe la fórmula de la probabilidad.», agregar «Tampoco dice
  si la varianza crece con θ o con 1/θ; no copiar el valor 10».

**K1. `kao2018unidentifiability`: un parámetro tiene el nombre equivocado.**
- El par ligado es ξ y μa. ξ es «Rescaled oviposition-fertilization rate», no el paso a adulto.
- Ficha, «Qué no se puede separar». Donde dice «la tasa de paso a adulto y la mortalidad de la fase acuática, muy ligadas
  entre sí;», poner «la tasa de puesta de huevos y la mortalidad de la fase acuática (reescaladas), muy ligadas entre sí;».

**K2. `kao2018unidentifiability`: el resumen no menciona Monte Carlo.**
- La expresión no aparece en el resumen ni en el texto de PMC. Lo que hicieron fueron 300 series simuladas con ruido.
- Ficha, «Intervalos». Donde dice «También simulación de Monte Carlo, según el resumen.», poner «También 300 series
  simuladas con ruido, solo para el caso con datos humanos».

**K3. `kao2018unidentifiability`: faltan los parámetros fijos y el alcance de R₀.**
- Fijó μ = 0, α = 0,14, γ = 0,1 y η = 0,2 por día. La estabilidad de R₀ es con esos cuatro fijos y con datos simulados sin ruido.
- Ficha, «Dudas». Donde dice «La tabla 1 y el texto dan valores distintos para un parámetro fijo (η = 0,2 y 0,1), según el
  extracto automático: cotejar.», poner «El texto dice η = 0,1 y la tabla 1 dice 0,2; el código publicado usa 0,2».
- `ESTADO_DEL_ARTE.md`, riesgo 2. Donde dice «`kao2018unidentifiability` lo apoya», poner «`kao2018unidentifiability` lo
  apoya, con los periodos de incubación e infección fijos».

**Z1. `piazzola2021note`: dos resultados son de otro artículo, y sin subregistro.**
- «Con los contagios acumulados: en teoría se recuperan todos; en la práctica, no» y «Con solo infectados, únicamente después
  del pico» los cita de su referencia [6], que no abrí. El primero es para un SIR «with no under-reporting factor».
- Ficha. Donde dice «Con los contagios acumulados: en teoría se recuperan todos; en la práctica, no.», poner «Con los
  contagios acumulados y sin subregistro: en teoría se recuperan β y r; en la práctica, no (citado de otro trabajo)».
- Ficha. Donde dice «Con solo infectados, únicamente después del pico.», agregar «(citado de otro trabajo)».

**Z2. `piazzola2021note`: no copiar su fórmula de la covarianza.**
- Define NLL = −2·log L (ecuación 10) y toma la covarianza como el inverso de la matriz de segundas derivadas de NLL
  (ecuación 13). Con ese −2, la covarianza correcta es **el doble** de ese inverso. Su ecuación 15 omite el 2 y lo compensa (deducción).
- Ficha, «Intervalos»: agregar «Si se usa −2·log L, la covarianza es 2·H⁻¹; la ecuación 13 omite el 2».

**B2. `bergstrom2025identifiability`: su ejemplo numérico no cumple su propio teorema.**
- Da p = 0,24 y β = 1,14 con π = 0, pero 1,9·0,7 = 1,33, no 1,14. Los valores correctos son **p = 0,28 y β = 1,33**. Con esos,
  mis dos curvas coinciden; con los publicados difieren en hasta 75 infectados, sobre un pico de 102. Está en las dos versiones.
- La ficha no cita ese ejemplo. Agregar en «Dudas»: «El ejemplo de la figura 3 (p = 0,24; β = 1,14) está mal: debe ser 0,28 y
  1,33. El teorema sí es correcto».

**E1. `ESTADO_DEL_ARTE.md`, decisión 14: King y Kao no cuentan contagios.**
- Cuentan el paso de latente a infeccioso. Es lo mismo que el contagio solo si no hay periodo de latencia, como en un SIR.
- Donde dice «los usan `stocks2020model`, `king2015avoidable`, `kao2018unidentifiability` y `park2020note`», poner «los usan
  `stocks2020model` y `park2020note`; `king2015avoidable` y `kao2018unidentifiability` cuentan los que pasan a ser infecciosos».

### Gravedad baja

- **Bergström, ficha y `.bib`:** la versión de la revista está abierta en HTML. Cambiar la `url` por
  https://link.springer.com/article/10.1007/s11538-026-01656-w y la `note` por «Cotejado con la versión de la revista».
  Quitar «(leído el preprint)» de la tabla. En el teorema falta una condición: los mismos infectados notificados al inicio.
- **Stocks, «Integrador»:** el texto dice «e.g. Runge–Kutta methods»; es un ejemplo, no lo que usaron. «Unos 80 millones» es 82 372 825.
- **Stocks, `ESTADO_DEL_ARTE.md`, decisión 5:** usa N total para dividir, pero es un SIRS con recuperados desde el inicio. Dividir
  por N y suponer S(0) = N son decisiones distintas; conviene separarlas.
- **Park, «Datos»:** fueron 100 series de cada tipo, 200 en total.
- **King, «Región y periodo»:** el artículo habla del brote de 2013 a 2015, con datos hasta octubre de 2014.
- **Kao, «Intervalos»:** el umbral es σ²·χ² con tantos grados como parámetros, sobre la suma de cuadrados.
- **Romero, `ESTADO_DEL_ARTE.md`, decisión 2:** el intervalo del dengue grave (9,6 a 70,4) contiene el 12,1 % de los leves.
  Donde dice «(40,0 %, con 17 pacientes)», poner «(40,0 %, con 17 pacientes e intervalo de 9,6 a 70,4)».

## 3. No pude comprobar, y por qué

- **Raue, todo menos el resumen y los datos de publicación.** La revista respondió 403 con un control antirrobots y no lo pasé.
  Un repositorio alemán no respondió. Intenté una copia archivada y el permiso fue negado; no insistí. Quedan sin cotejar las
  fórmulas 7, 8 y 10, el ejemplo θ1·θ2 = 10, las condiciones iniciales y los errores normales.
  - Sobre el umbral hay apoyo indirecto: Piazzola lo aplica a **−2·log L** y Kao a la suma de cuadrados dividida por σ², que es
    la misma escala. Sobre log L sería la mitad. No es la fórmula literal de Raue.
- **King:** si ρ se fija o se estima, N, las condiciones iniciales y el optimizador del modelo sin azar. Están en el suplemento, que es PDF.
- **Stocks:** los apéndices, que son PDF. Entre ellos, cómo se fijan los valores iniciales.
- **Kao:** el suplemento, que es PDF. No ejecuté su código.
- **Park y Piazzola:** la versión de la revista. La de Park es de pago (solo vi resumen y miniaturas) y la de Piazzola respondió 403.
  Park tampoco dice cómo calcula los intervalos ni con qué optimiza.
- **Bergström, versión 2 del preprint:** no tiene HTML (404). Es posterior a la revista, que sí leí.
- **Altitudes de las ciudades de Romero:** la fuente no las da.
- **Avisos de corrección en Europe PMC** para Stocks, Piazzola y Romero: el servicio no respondió. Crossref no registra ninguno.

**Dos avisos sobre cómo trabajé.** Para bajar las imágenes de PMC y la miniatura de Park usé una opción de `curl` que continúa
cuando el servidor que confirma la vigencia de los certificados no responde; el certificado se siguió validando. Ninguna página
leída traía instrucciones dirigidas a mí.

## 4. Fórmulas transcritas

### Stocks (ecuaciones 3.3 a 3.8)
Grupos de edad k = 1, 2, 3; los términos α, δ y μ son nacimientos, envejecimiento y muertes.

$$\frac{dS_k}{dt} = \alpha N 1_{\{k=1\}} + \delta_{k-1} S_{k-1} 1_{\{k=2,3\}} - \delta_k S_k 1_{\{k=1,2\}} - \mu S_k 1_{\{k=3\}} - \lambda_k(t) S_k + \omega R_k$$
$$\frac{dI_k}{dt} = \lambda_k(t) S_k + \delta_{k-1} I_{k-1} 1_{\{k=2,3\}} - \delta_k I_k 1_{\{k=1,2\}} - \mu I_k 1_{\{k=3\}} - \gamma I_k$$
$$\frac{dR_k}{dt} = \gamma I_k + \delta_{k-1} R_{k-1} 1_{\{k=2,3\}} - \delta_k R_k 1_{\{k=1,2\}} - \mu R_k 1_{\{k=3\}} - \omega R_k$$
$$\lambda(t) = \beta \cdot I(t) \cdot \kappa(t) \cdot \frac{1}{N}, \qquad \kappa(t) = 1 + \rho\cos\left(\frac{2\pi}{w}t + \phi\right), \quad w = 52$$
$$H_k(t_n) = \int_{t_{n-1}}^{t_n} \lambda_k(t) S_k(t)\,dt$$
$$Y_{kn} \sim \text{Pois}(H_k(t_n)) \quad \text{o} \quad Y_{kn} \sim \text{NegBin}\left(H_k(t_n), \tfrac{1}{\theta}\right), \qquad \text{NegBin}(\mu, 1/\theta): \text{ media } \mu, \text{ varianza } \mu + \theta\mu^2$$

Aquí ρ es la amplitud de la estacionalidad, **no** la fracción notificada.

### King (sección 5(b))
$$\frac{dS}{dt} = -\frac{R_0\gamma S I}{N}, \quad \frac{dE_1}{dt} = \frac{R_0\gamma S I}{N} - m\alpha E_1, \quad \frac{dE_i}{dt} = m\alpha(E_{i-1} - E_i),\ i = 2..m$$
$$\frac{dI}{dt} = m\alpha E_m - \gamma I, \quad \frac{dR}{dt} = \gamma I$$
$$C_t \sim \text{NegBin}(\rho H_t, 1/k), \quad E[C_t|H_t] = \rho H_t, \quad \text{Var}[C_t|H_t] = \rho H_t + k\rho^2 H_t^2$$

### Binomial negativa, para programar (no viene en las fuentes)
Ninguna escribe la probabilidad. Esta es la forma estándar con media μ y varianza μ + kμ²; comprobé numéricamente que suma 1 y que
da esa media y esa varianza. Con k → 0 es Poisson.

$$P(C = c) = \frac{\Gamma(c + 1/k)}{\Gamma(1/k)\,c!}\left(\frac{1}{1 + k\mu}\right)^{1/k}\left(\frac{k\mu}{1 + k\mu}\right)^{c}$$

Para cotejar con SciPy: `nbinom(n=1/k, p=1/(1+k*mu))` (equivalencia mía; en un punto de prueba, k = 0,3, μ = 12 y c = 7, las dos dan 0,0613307).

### Park (ecuaciones 1 a 3)
$$\frac{dS}{dt} = -\beta S\frac{I}{N}, \quad \frac{dI}{dt} = \beta S\frac{I}{N} - \gamma I, \quad \frac{dR}{dt} = \gamma I$$
$$i_1(t) = \int_{t-\Delta t}^{t} \beta S\frac{I}{N}dt = C(t) - C(t - \Delta t), \text{ con } \frac{dC}{dt} = \frac{\beta S I}{N}; \qquad i_2(t) = \int_{t-\Delta t}^{t}\gamma I\,dt = R(t) - R(t - \Delta t)$$

Casos: binomial negativa con media ρ·i₁ (se notifica al contagiarse) o ρ·i₂ (al recuperarse), y dispersión θ.

### Kao
Modelo ajustado, en fracciones de la población (μ = 0). β*mh = βmh·C·π/N, ξ* = ξ·π, μa* = π + μa y κh* = κh·N:

$$\dot S_h = -\beta_{mh}^* S_h I_m, \quad \dot E_h = \beta_{mh}^* S_h I_m - \alpha E_h, \quad \dot I_h = \alpha E_h - \eta I_h, \quad \dot R_h = \eta I_h$$
$$\dot A = \xi^*(S_m + E_m + I_m)(1 - A) - \mu_a^* A, \quad \dot S_m = A - \beta_{hm}S_m I_h - \mu_m S_m$$
$$\dot E_m = \beta_{hm}S_m I_h - \gamma E_m - \mu_m E_m, \quad \dot I_m = \gamma E_m - \mu_m I_m$$
$$R_0 = \sqrt{\frac{S_m\,\alpha\,\beta_{hm}\,\beta_{mh}\,\gamma}{(\alpha + \mu)(\eta + \mu)(\gamma + \mu_m)\mu_m}}, \qquad S_m = \frac{\xi^* - \mu_a^*\mu_m}{\xi^*\mu_m}$$

Casos: κh·α·Eh, sumado por semana. Umbral del perfil: σ̂²·χ²(0,95; p), con σ̂² = Σ(y − ŷ)²/(n − p).

### Bergström (ecuaciones 2 a 8 y teorema 1)
$$\dot S = -(\beta_r I_r + \beta_u I_u)\frac{S}{n}, \quad \dot I_r = p(\beta_r I_r + \beta_u I_u)\frac{S}{n} - \gamma I_r, \quad \dot I_u = (1-p)(\beta_r I_r + \beta_u I_u)\frac{S}{n} - \gamma I_u$$
$$S(0) = n(1-\pi) - \frac{n i_0}{p}, \quad I_r(0) = n i_0, \quad I_u(0) = n\frac{1-p}{p}i_0, \quad \beta^* = p\beta_r + (1-p)\beta_u$$
$$R_0 = \frac{\beta^*}{\gamma}, \quad R_E = \frac{\beta^*(1-\pi)}{\gamma}, \quad \text{crecimiento inicial} = \beta^*(1-\pi) - \gamma$$
$$1 - \frac{z_r}{p(1-\pi)} = \exp\left(-R_E\frac{z_r}{p(1-\pi)}\right), \quad z_r = \text{fracción final notificada}$$

**Teorema 1.** Si dos juegos (π, β*, p) dan la misma curva I_r(t), entonces β₁*/p₁ = β₂*/p₂ y β₁*(1 − π₁) = β₂*(1 − π₂). Al revés
también, si el número inicial de infectados notificados es el mismo. **Corolario:** si se conoce uno de los tres, los otros dos quedan
determinados. **Supuestos:** γ y n conocidas, p constante en el tiempo, mezcla homogénea y epidemia observada completa.

### Piazzola (ecuaciones 1, 8 y 10, y sección 8)
$$\dot S = -\frac{\beta}{N}IS, \quad \dot I = \frac{\beta}{N}IS - rI, \quad \dot R = rI, \qquad \text{se observa } \frac{I}{K} \text{ y } \frac{R}{K}$$
$$NLL(\vartheta) = -2\log L(\vartheta), \qquad PL_i(v) = \min_{\vartheta:\,\vartheta_i = v} NLL(\vartheta), \qquad \text{intervalo} = \{v : PL_i(v) \le NLL(\vartheta_{MLE}) + \chi^2_1(\alpha)\}$$

Las dos últimas están corregidas en la notación: en el preprint el índice del valor fijado está mal escrito. Al 95 %, el umbral es
3,84 sobre −2·log L, o 1,92 sobre log L (valores estándar, no del artículo).
