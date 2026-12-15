# Testigo · Encargo 02, pregunta P4: optimización bayesiana y comparación de métodos

Fecha: 2026-12-15 · De: subagente `testigo` (no participó en la búsqueda) · Para: JuanEs
Revisado: nueve fuentes de P4 en `bibliografia/referencias.bib`, sus fichas y lo que dice de ellas
`docs/ESTADO_DEL_ARTE.md`. (`raponi2024budgets` ya estaba revisada.)

## Veredicto

Las nueve existen y ninguna está inventada. Las cifras que pude cotejar están bien copiadas. Los problemas son otros:
tres «preprints» ya salieron en revista, una ecuación está cruzada, una frase sobre Poisson es falsa y dos resultados
que usa la decisión 10 se leen distinto con su contexto.

| Clave | Veredicto | Lo que más pesa |
|-|-|-|
| `acerbi2017practical` | Con correcciones | Recomiendan BADS para verosimilitudes ruidosas o irregulares. «Iguala o supera» vale solo en los problemas reales |
| `niu2024graybox` | Con correcciones (**importantes**) | Ya salió en revista, con otras ecuaciones. La ficha cruza x₁ y x₂ |
| `chen2024practical` | Con correcciones (**importantes**) | Ya salió en revista. Sí probó Poisson y binomial negativa. Sus buenos resultados exigen conocer S(0) |
| `karami2025comparative` | Con correcciones (**importantes**) | Ya salió en revista. El β = 10,09 es real, pero es un mínimo falso, con β buscado entre 0 y 25 |
| `hunter2025multimethod` | Con correcciones (**importantes**) | Su tabla solo apoya a medias que MCMC se acerque más a los parámetros |
| `reiker2021emulator` | Con correcciones | Cifras bien. La comparación es contra un resultado publicado antes, no una prueba en igualdad |
| `frazier2018tutorial` | **Se puede creer** | Nada que cambiar |
| `villaverde2019benchmarking` | Se puede creer, con un matiz | Los arranques múltiples que funcionan usan gradiente |
| `langmuller2025gaussian` | Se puede creer, con añadidos | El factor 25 sirve para la decisión 8 y no está en el estado del arte |

**La afirmación general se sostiene.** En estas nueve fuentes no hay una comparación directa entre optimización bayesiana y
optimizadores clásicos en un SIR o SEIR. Lo más cercano: Niu (SIQR, solo versiones bayesianas entre sí), Acerbi (con clásicos, sin
epidemias) y Reiker (algoritmo genético, modelo de individuos). Chen, Karami, Hunter y Villaverde no nombran la optimización bayesiana.

## 1. Comprobado, y cómo

### Para todas
- **DOI y enlaces:** los nueve DOI del `.bib` responden en doi.org y llevan al trabajo.
- **Datos de publicación:** comparé autores, año, título, revista, volumen, número y páginas del `.bib` y de la ficha con Crossref
  (Hunter, Reiker, Villaverde y Langmüller), arXiv (Niu, Chen, Karami y Frazier) y NeurIPS (Acerbi). Coinciden, salvo lo de la sección 2.
- **Correcciones y retractaciones:** ninguna en Crossref ni en OpenAlex. Langmüller tiene un registro de «New version» (2026-01-06) que
  apunta a su mismo DOI; no es una corrección.
- **Texto leído:** XML de Europe PMC para Hunter, Reiker, Villaverde, Langmüller y la versión de revista de Niu; HTML de arXiv v1 para Niu,
  Chen y Karami (con su suplemento); ar5iv para Acerbi (con apéndices) y Frazier.
- **Cálculos míos**, fuera del repositorio: el SEIR de Karami integrado y ajustado con SciPy (semilla 2026), y un conteo sobre las tablas 5 a 7 de Hunter.

### Cifras que coinciden
- **Acerbi:** 0,1 a 10 s; 0,03 a 0,15 s en BADS; unos 8 s en `bayesopt`; 500 y 200 evaluaciones por parámetro; 50 corridas; 6 a 13 parámetros;
  hasta unas 15 variables; seis estudios; el fallo de `fmincon` por integración gruesa.
- **Niu:** toda la tabla I, 9 puntos iniciales, 50 iteraciones, cinco corridas. La versión de revista repite los mismos números (tabla 3).
- **Chen:** ruidos de 5 y 30 %, límites de β, γ, σ y E(0), diez arranques, 200 estimaciones, t-walk con dos cadenas, y el resultado de F.
- **Karami:** β = 10,09 frente a 0,5; ρ = 0,03 y 1; cobertura de 0 %; 60 arranques; 50.000 y 400.000 iteraciones.
- **Hunter:** los dos rangos de MASE, 6,11 y 9,92 días, 4,11 y 5,84, con sus intervalos; R₀ = 12; límites; 700, 100 y 4 × 1.000.
- **Reiker:** 63,7, 58,3 y 59,6; 23 parámetros; unas 130.000 simulaciones; 1.000 puntos iniciales; 12 y 7 días; 13 de 23.
- **Frazier:** menos de 20 variables, minutos u horas, unos pocos cientos. La cita en inglés es literal.
- **Villaverde:** 36 a 383 parámetros, siete problemas, 100 arranques, diez corridas, 450 días, y los dos factores de 2.
- **Langmüller:** factor 25, 173 municipios, 1.186, 737 y 449 epidemias, 25.000 combinaciones, 0,53, 0,458 y 1,02.

### Dudas de las fichas que quedan resueltas

| Ficha | Duda | Respuesta | Dónde |
|-|-|-|-|
| Acerbi | Umbral de 0,1 s | Es un «por ejemplo» para un tiempo propio de hasta el 75 % | Conclusión |
| Acerbi | ¿BADS o `bayesopt` ganan? | `bayesopt` va mal en todos los problemas reales, «often at the level of random search» | Sección 4.3 |
| Niu | KG-CF y KG-FN | Gradiente de conocimiento con función compuesta, y con red de funciones. Las dos usan la estructura del modelo | Sección IV |
| Niu | Fechas | Del 1 de junio de 2020 al 1 de junio de 2021, 365 datos de infectados presentes | Sección V |
| Niu | Sistema completo | Sección 4 de este archivo | Ecuación 1 |
| Karami | ¿Dónde está 10,09? | Tabla S3, 90 días, intervalo de 9,94 a 11,7. El texto habla de 60 arranques | Suplemento y sección 7 |
| Karami | ¿Se contradice sobre el pico? | No: el resumen habla del pico **simulado**. Ver K2 | Tabla final |
| Hunter | Número definitivo | Volumen 11, número 1, páginas 218 a 240, **marzo de 2026**; en línea, octubre de 2025 | Crossref |
| Hunter | R₀ verdadero | 12 sin vacunación. Con vacunación usan 6,18 y 2,69 | Tabla 7 |
| Reiker | ¿10 u 11 objetivos? | Once funciones de pérdida, «corresponding to the 10 fitting objectives» | Métodos |
| Reiker | Iteraciones | Proceso gaussiano: 30, la mejor hacia la 20 o 21. Mezcla: 23, la mejor en la 10 | Figura 2 |
| Villaverde | ¿Resuelven la mayoría? | Sí: «solved most considered benchmark problems». La excepción es B3 | Conclusión |
| Villaverde | Factor del logaritmo | «at least by a factor of 2», en promedio. En dos problemas fue imprescindible | Sección 3.4 |
| Langmüller | ¿Altitud o temperatura? | **Ninguna relación.** Esas palabras no aparecen en el texto. Solo asocian la infectividad con la actividad económica | Resultados |

## 2. No coincide

### Gravedad alta

**K1. `karami2025comparative`: el β = 10,09 es un fallo de búsqueda con límites muy amplios. Así contado, dice menos de lo que parece.**
- β, γ y κ se buscaron entre 0 y 25, con valores verdaderos de 0,5, 0,25 y 1. También γ salió mal: 5,91.
- El cociente casi se salva: 10,09 / 5,91 = **1,71**, frente a un R₀ verdadero de 2 (cálculo mío).
- **No es el mejor ajuste posible.** Simulé los mismos datos con mi propio ruido: con β fijo en 10,09 el error mínimo es de 59 casos por
  día; el óptimo tiene 4,5 y da β = 0,51. Los autores también lo atribuyen a «convergence issues».
- **Es fácil caer ahí:** en mi prueba, solo 2 de 60 arranques al azar llegaron al óptimo, y 4 de 60 con parámetros en logaritmo. Son
  cuatro parámetros; con los dos de un SIR no lo probé.
- **El método bayesiano también falla.** En la segunda simulación (β = 0,375, 90 días) da 19,22 y 8,86; mínimos cuadrados da 0,40 (tabla S6).

Cambios:
- `bibliografia/fichas/karami2025comparative.md`. Donde dice «Simulación, 90 días: mínimos cuadrados da β = 10,09, cuando el verdadero es 0,5.», poner «Simulación 1, 90 días: mínimos cuadrados da β = 10,09 y γ = 5,91, cuando los verdaderos son 0,5 y 0,25, con límites de 0 a 25 y 60 arranques (tabla S3). Es un mínimo falso. β/γ da 1,71, frente a 2. En la simulación 2 es el bayesiano el que falla: β = 19,22 y 8,86, frente a 0,375 (tabla S6)».
- `docs/ESTADO_DEL_ARTE.md`. Donde dice «con un valor verdadero de 0,5.», poner «con un valor verdadero de 0,5, aun con 60 arranques: buscaban β entre 0 y 25 y cayeron en un mínimo falso. En otra simulación del mismo trabajo el que falló fue el método bayesiano (β = 19,22 frente a 0,375).».

**C1. `chen2024practical`: sí probó Poisson y binomial negativa (decisión 8).**
- «We compared the normal, Poisson, negative binomial, and log-normal noise structures [23] and did not find fundamental differences among
  the results.»
- Es el ruido del remuestreo, no la verosimilitud, y no muestran los números. No prueba que la elección dé igual con casos semanales.

Cambios:
- `bibliografia/fichas/chen2024practical.md`. Donde dice «No usa Poisson ni binomial negativa.», poner «La verosimilitud no usa Poisson ni binomial negativa. En el ruido del remuestreo sí compararon normal, Poisson, binomial negativa y log-normal, y dicen no hallar diferencias de fondo, sin mostrar los números.».
- `docs/ESTADO_DEL_ARTE.md`. Donde dice «advierten, además, que un modelo sin azar carga todo el error a la notificación.», poner «advierten, además, que un modelo sin azar carga todo el error a la notificación. `chen2024practical` cambió el ruido del remuestreo entre normal, Poisson y binomial negativa y no halló diferencias de fondo, pero no muestra los números.».

**C2. `chen2024practical`: los buenos resultados del SEIR exigen conocer S(0) (decisión 15).**
- «Todos los métodos son aceptables» vale con S(0) fijo en su valor **verdadero**.
- Con S(0) libre entre 5.000 y 9.000, y datos posteriores al pico, ninguno acierta: «the 25-75% percentile of every estimator does not even
  include the exact value for σ». Eso incluye a MCMC. La curva de casos, en cambio, se predice casi igual de bien.

Cambios:
- `bibliografia/fichas/chen2024practical.md`. Donde dice «SEIR: con datos que pasan del pico, todos los métodos son aceptables.», poner «SEIR: con datos que pasan del pico y S(0) fijo en su valor verdadero, todos los métodos son aceptables. Con S(0) libre en un intervalo, ninguno, ni MCMC, deja el σ verdadero en su rango central del 50 %.».
- `docs/ESTADO_DEL_ARTE.md`. Donde dice «`lizarralde2020sensitivity` los susceptibles iniciales resultan difíciles de identificar.», poner «`lizarralde2020sensitivity` los susceptibles iniciales resultan difíciles de identificar. En `chen2024practical`, dejar libre S(0) en un SEIR empeora los demás parámetros con los cuatro métodos, aun con datos posteriores al pico.».

**H1. `hunter2025multimethod`: que MCMC se acerque más a los parámetros lo dicen los autores, pero su tabla solo lo apoya a medias.**
Sin vacunación ni aislamiento, el caso más limpio:

| | Verdadero | Nelder-Mead | MCMC | Más cerca |
|-|-|-|-|-|
| β | 1,5 | 0,70 (0,54 a 2,50) | 0,59 (0,59 a 0,60) | Nelder-Mead |
| Periodo infeccioso, días | 8 | 6,11 (1,00 a 10,00) | 9,92 (9,63 a 10,00) | Casi empate: error de 1,89 y 1,92 |
| R₀ | 12 | 4,11 (2,50 a 5,58) | 5,84 (5,73 a 5,89) | MCMC |

- En los nueve escenarios (conteo mío con las medianas): MCMC gana 6 en periodo y 6 en número de reproducción; Nelder-Mead gana 6 en β.
- Los intervalos de Nelder-Mead para β y el periodo sí contienen el valor verdadero, pero ocupan casi todo el rango permitido. Los de MCMC no lo contienen.
- **Nelder-Mead arrancó en los valores verdaderos** (β = 1,5 y γ = 1/8), y aun así se alejó. Los dos métodos fallan porque el SEIR no es el modelo que
  generó los datos, no por el optimizador (deducción).

Cambios:
- `bibliografia/fichas/hunter2025multimethod.md`. Donde dice «MCMC se acerca más a los parámetros verdaderos y suele dar intervalos más estrechos.», poner «según los autores, MCMC se acerca más a los parámetros verdaderos. Su tabla lo apoya en el número de reproducción, no en β, y en el escenario base los dos empatan en el periodo. MCMC suele dar intervalos más estrechos, que no contienen el valor verdadero.».
- `bibliografia/fichas/hunter2025multimethod.md`. Donde dice «un solo valor inicial, aunque Nelder-Mead depende de él;», poner «un solo valor inicial, que es el verdadero (β = 1,5 y γ = 1/8), aunque Nelder-Mead depende de él;».
- `docs/ESTADO_DEL_ARTE.md`. Donde dice «Nelder-Mead ajusta mejor la curva; MCMC se acerca más a los parámetros |», poner «Nelder-Mead ajusta mejor la curva; MCMC se acerca más a R₀, pero no a β. Ninguno recupera el R₀ verdadero |».

**N1. `niu2024graybox`: ya está publicado, con otras ecuaciones, y la ficha cruza dos parámetros.**
- Niu, P., Yoon, B.-J., y Qian, X. (2026). Epidemiological model calibration via graybox Bayesian optimization. *Infectious Disease
  Modelling*, 11(2), 737-750. DOI 10.1016/j.idm.2025.12.012, abierto en PMC12804364.
- En el preprint, «λ(t,x) = x₁I(t), β(t,x) = x₂I(t)», y λ es el paso a cuarentena. La ficha dice lo contrario.
- **La revista corrigió el modelo:** β = x₂·I/N, λ = x₁ constante y γ verdadero de 0,1 en vez de 0,2. Hay que citar esa versión.
- También hay una ponencia con título parecido (IEEE BHI 2024, DOI 10.1109/bhi62660.2024.10913555), que no leí.

Cambios:
- `bibliografia/fichas/niu2024graybox.md`. Donde dice «contagio según x₁·I, paso a cuarentena según x₂·I, y tasas constantes x₃ y x₄. El sistema completo: por confirmar en el PDF.», poner «en la versión de revista, contagio con β = x₂·I/N, paso a cuarentena con tasa constante x₁, y salidas x₃ (cuarentena) y x₄ (infecciosos). El preprint usaba β = x₂·I y λ = x₁·I.».
- `bibliografia/fichas/niu2024graybox.md`. Donde dice «Tipo: **preprint**. La página no nombra revista ni congreso.», poner «Tipo: artículo de revista: *Infectious Disease Modelling*, 11(2), 737-750, junio de 2026, DOI 10.1016/j.idm.2025.12.012. Tiene un preprint de 2024 (arXiv:2412.07193) con otras ecuaciones.».
- `bibliografia/referencias.bib`, entrada `niu2024graybox`: pasar a `@article` con esos datos y `year = {2026}`.
- `docs/ESTADO_DEL_ARTE.md`. Donde dice «| `niu2024graybox` (P) | 2024 |», poner «| `niu2024graybox` | 2026 |».

### Gravedad media

**C3. `chen2024practical`: ya está publicado.** Chen, Q.-Y., Rapti, Z., Drossinos, Y., Cuevas-Maraver, J., Kevrekidis, G. A., y Kevrekidis, P. G. (2026).
*Proceedings of the Royal Society A*, 482(2348), 20251080. DOI 10.1098/rspa.2025.1080, en línea el 21 de octubre de 2026. El resumen dice lo
mismo; el texto de la revista no lo pude leer.
- `bibliografia/fichas/chen2024practical.md`. Donde dice «Tipo: **preprint**. La página no nombra revista.», poner «Tipo: artículo de revista, leído en su preprint (arXiv v1, 2024): *Proceedings of the Royal Society A*, 482(2348), 20251080, 2026, DOI 10.1098/rspa.2025.1080. Cotejar las cifras con la versión publicada.».
- `bibliografia/referencias.bib`, entrada `chen2024practical`: pasar a `@article` con esos datos y `year = {2026}`.
- `docs/ESTADO_DEL_ARTE.md`. Donde dice «| `chen2024practical` (P) | 2024 |», poner «| `chen2024practical` (leído el preprint) | 2026 |».

**K3. `karami2025comparative`: ya está publicado.** *Statistical Methods in Medical Research*, 35(1), 21-39, enero de 2026 (en línea el 25 de octubre de
2025). DOI 10.1177/09622802251387451. El resumen dice lo mismo; el texto de la revista no lo pude leer.
- `bibliografia/fichas/karami2025comparative.md`. Donde dice «Tipo: **preprint**. La página no nombra revista.», poner «Tipo: artículo de revista, leído en su preprint (arXiv v1): *Statistical Methods in Medical Research*, 35(1), 21-39, DOI 10.1177/09622802251387451. Cotejar las cifras con la versión publicada.».
- `bibliografia/referencias.bib`, entrada `karami2025comparative`: pasar a `@article` con esos datos.
- `docs/ESTADO_DEL_ARTE.md`. Donde dice «| `karami2025comparative` (P) | 2025 |», poner «| `karami2025comparative` (leído el preprint) | 2025 |».

**Índice, para las tres:**
- `bibliografia/INDICE.md`. Donde dice «niu2024graybox · 2024 (preprint)», poner «niu2024graybox · 2026».
- `bibliografia/INDICE.md`. Donde dice «chen2024practical · 2024 (preprint)», poner «chen2024practical · 2026 (leído el preprint)».
- `bibliografia/INDICE.md`. Donde dice «karami2025comparative · 2025 (preprint)», poner «karami2025comparative · 2025 (leído el preprint)».

**K2. `karami2025comparative`: el acierto en el pico es solo de los datos simulados.**
- Tabla final, fase de pico: mínimos cuadrados gana en las dos simulaciones y en Cumberland; el bayesiano, en San Francisco, Bombay y Suiza. Después del
  pico se invierte: gana el bayesiano en lo simulado y mínimos cuadrados en los dos brotes reales evaluados.
- `bibliografia/fichas/karami2025comparative.md`. Donde dice «Mínimos cuadrados suele acertar más en el valor central, sobre todo en el pico y después.», poner «Mínimos cuadrados suele acertar más en el valor central, sobre todo en el pico de los datos simulados y después del pico en los brotes reales.».
- `bibliografia/fichas/karami2025comparative.md`. Donde dice «El resumen dice que mínimos cuadrados va bien en el pico, y la tabla de datos históricos favorece al bayesiano en esa fase: leer el PDF antes de citar.», poner «Resuelta: el resumen habla del pico simulado. En los brotes reales, el bayesiano gana el pico en tres de cuatro.».

**K4. `karami2025comparative`: la fracción ρ salta con el método y con la fecha de corte (decisión 8).**

| San Francisco, ρ | Bayesiano, uniforme | Bayesiano, normal | Mínimos cuadrados |
|-|-|-|-|
| 25 días | 0,74 | 0,01 | 0,01 |
| 30 días | 0,03 | 0,03 | 1 (0,39 a 1) |

- Y eso con N y las condiciones iniciales fijas. El valor 1 es el tope del intervalo.
- `bibliografia/fichas/karami2025comparative.md`. Donde dice «San Francisco, 30 días: la fracción ρ es 0,03 con el método bayesiano y 1 con mínimos cuadrados.», poner «San Francisco, 30 días: la fracción ρ es 0,03 con el método bayesiano y 1, el tope, con mínimos cuadrados. Con 25 días, 0,74 o 0,01 según la distribución previa, y 0,01 (tabla S9).».
- `docs/ESTADO_DEL_ARTE.md`. Donde dice «(`bergstrom2025identifiability`) ni de la población en riesgo (`kao2018unidentifiability`).», poner «(`bergstrom2025identifiability`) ni de la población en riesgo (`kao2018unidentifiability`). En `karami2025comparative`, con N conocida y datos hasta el pico, pasa de 0,01 a 1 al agregar cinco días.».
- `bibliografia/fichas/karami2025comparative.md`. Donde dice «Intervalos: por confirmar.», poner «Intervalos: β, γ y κ de 0 a 25 en las simulaciones; β y κ de 0 a 2 y γ de 0 a 1 en la influenza; de 0 a 10 en Bombay; β de 0 a 4 en Suiza; ρ siempre de 0 a 1. N y las condiciones iniciales son fijas.».

**L1. `langmuller2025gaussian`: el factor 25 es un antecedente colombiano para la decisión 8 y no está en el estado del arte.**
- Multiplicar por 25 equivale a suponer que se notifica el **4 %** de las infecciones (deducción), para «potential under-reporting and asymptomatic
  cases». Es igual en todos los municipios, y los autores reconocen que eso puede sesgar. No lo estiman: citan dos fuentes.
- Además, solo entran municipios de al menos 30.000 habitantes y con incidencia máxima de 0,1 % o más. Deja fuera a los pequeños.
- `docs/ESTADO_DEL_ARTE.md`. Donde dice «cuyas cifras de dengue no cuadran entre sí.», poner «cuyas cifras de dengue no cuadran entre sí. `langmuller2025gaussian` multiplica los casos por 25 en todos los municipios, es decir, supone que se notifica el 4 % de las infecciones, incluidas las asintomáticas.».
- `bibliografia/fichas/langmuller2025gaussian.md`. Donde dice «multiplicados por 25 para corregir el subregistro.», poner «multiplicados por 25 para corregir el subregistro y los casos sin síntomas, igual en todos los municipios. Solo municipios de 30.000 habitantes o más y con incidencia máxima de al menos 0,1 %.».

**A1. `acerbi2017practical`: faltan condiciones que pesan en la decisión 10.**
- La recomendación completa es para «a noisy or jagged log likelihood landscape». Un SIR determinista con RK4 fino debería dar una superficie lisa (deducción).
- En las funciones de prueba sin ruido, BADS **comparte** el primer lugar con `fmincon` y CMA-ES. Solo en los problemas reales «iguala o supera».
- `docs/ESTADO_DEL_ARTE.md`. Donde dice «BADS iguala o supera a los clásicos; la versión corriente queda cerca del azar», poner «En problemas reales, BADS iguala o supera a los clásicos; la versión corriente queda cerca del azar».
- `docs/ESTADO_DEL_ARTE.md`. Donde dice «está pensada para evaluaciones caras: desde 0,1 s (`acerbi2017practical`) o», poner «está pensada para evaluaciones caras: desde 0,1 s y con una verosimilitud ruidosa o irregular (`acerbi2017practical`), o».
- `bibliografia/fichas/acerbi2017practical.md`. Donde dice «Recomiendan el método hasta unas 15 variables. Pide límites finitos; sus valores no se anotaron.», poner «Recomiendan el método hasta unas 15 variables y para verosimilitudes ruidosas o irregulares. Pide unos límites «plausibles» finitos; los límites duros pueden ser infinitos.».

**A2. `acerbi2017practical`: existe en Python.** La ficha solo nombra MATLAB y el proyecto usa Python. PyBADS: Singh y Acerbi (2024), *Journal of Open Source
Software*, 9(94), 5694, DOI 10.21105/joss.05694. Su página repite las mismas condiciones: superficie irregular y más de 0,1 s por evaluación.
- `bibliografia/fichas/acerbi2017practical.md`. Donde dice «BADS, paquete gratuito para MATLAB.», poner «BADS, paquete gratuito para MATLAB. Hay versión en Python, PyBADS (DOI 10.21105/joss.05694).».

**N2. `niu2024graybox`: con COVID-19 no se probó si la estructura ayuda.**
- Las dos filas de la tabla I, KG-CF y KG-FN, usan la estructura. Las versiones de caja cerrada (EI y KG) no se corrieron con datos reales.
- `bibliografia/fichas/niu2024graybox.md`. Donde dice «Con COVID-19 la ventaja no es uniforme.», poner «Con COVID-19 solo se compararon dos versiones que usan la estructura, y ninguna gana siempre.».
- `docs/ESTADO_DEL_ARTE.md`. Donde dice «`niu2024graybox` muestra que es viable en un modelo epidémico.», poner «`niu2024graybox` muestra que es viable en un modelo epidémico, sobre todo en versiones que usan la estructura del modelo; las corrientes ajustan peor.».

**N3. `niu2024graybox`: estima N e I(0), que son las decisiones 5 y 15.**
- Con COVID-19, I(0) va de 0,1 a 10 veces el primer dato y N de 10 a 1.000 veces, porque «the true total population […] is much smaller than the
  population of each country». Compara I(t) con los infectados presentes.
- `bibliografia/fichas/niu2024graybox.md`. Donde dice «Con COVID-19 se suman otros, con límites ligados al número inicial de infectados.», poner «Con COVID-19 se suman I(0), de 0,1 a 10 veces el primer dato, y N, de 10 a 1.000 veces, porque consideran que la población expuesta es mucho menor que la del país.».

**C4. `chen2024practical` contradice una frase de la decisión 4.**
- Su modelo mayor está en número de personas y **no** divide por N: «The state variables are not normalized by the total population, therefore c₁, c₂ (the
  transmission rates) will be very small». Su SEIR también usa βSI, con un β = 0,45 que solo cuadra en fracciones (deducción).
- `docs/ESTADO_DEL_ARTE.md`. Donde dice «en las ecuaciones que se pudieron leer, todos los modelos escritos en número de personas», poner «en las ecuaciones que se pudieron leer, casi todos los modelos escritos en número de personas (la excepción es el modelo mayor de `chen2024practical`)».

**R1. `reiker2021emulator`: no es una competencia en igualdad de condiciones.** El 63,7 se toma de una publicación anterior; el algoritmo genético no se volvió a
correr, y en lo leído no está cuántas evaluaciones usó.
- `bibliografia/fichas/reiker2021emulator.md`. Donde dice «El tiempo del algoritmo genético no aparece en lo leído.», poner «El 63,7 viene de una publicación anterior: no se repitió con el mismo presupuesto, y su tiempo no aparece en lo leído.».
- `bibliografia/fichas/reiker2021emulator.md`. Donde dice «El extracto da números distintos de iteraciones en partes distintas del texto, y habla de 10 y de 11 objetivos: cotejar con el PDF.», poner «Resueltas: son once funciones de pérdida para diez objetivos. El proceso gaussiano hizo 30 iteraciones (la mejor, hacia la 20 o 21) y la mezcla 23 (la mejor, la 10).».

**V1. `villaverde2019benchmarking`: los arranques múltiples que funcionan usan gradiente.** La variante sin gradiente rindió menos, así que el resultado no respalda
arranques múltiples con Nelder-Mead, que no se probó.
- `docs/ESTADO_DEL_ARTE.md`. Donde dice «Los arranques múltiples resuelven la mayoría de los problemas |», poner «Los arranques múltiples, mejor con gradiente y parámetros en logaritmo, resuelven la mayoría de los problemas |».

**A3. `acerbi2017practical`: las páginas sí existen.** Los metadatos oficiales de NeurIPS dicen 1836 a 1846; OpenAlex, 1834 a 1844. Me quedaría con las oficiales.
- `bibliografia/referencias.bib`. Donde dice «Paginas del volumen por confirmar», poner «Paginas 1836-1846 segun NeurIPS; OpenAlex da 1834-1844».

### Gravedad baja

- **Hunter, fecha.** `bibliografia/referencias.bib`. Donde dice «Fecha del numero por confirmar», poner «Numero de marzo de 2026».
- **Hunter, ficha.** `bibliografia/fichas/hunter2025multimethod.md`. Donde dice «la fecha del número está por confirmar.», poner «el número es de marzo de 2026.».
- **Villaverde.** `bibliografia/fichas/villaverde2019benchmarking.md`. Donde dice «La búsqueda dispersa con un método local de gradiente y parámetros en logaritmo fue la única que resolvió los siete problemas.», poner «La búsqueda dispersa con `fmincon`, gradiente por sensibilidades adjuntas y parámetros en logaritmo fue la única que resolvió los siete problemas; la misma con otro método de gradiente falló en uno.».
- **Chen.** Los límites de la ficha son los del caso con S(0) fijo. Con S(0) libre: β de 0,3 a 0,7; γ y σ de 0,001 a 0,5; S(0) de 5.000 a 9.000; E(0) de 200 a 2.400.

### Entradas completas para `referencias.bib`
Reemplazan las tres `@misc` de las mismas claves:

```bibtex
@article{niu2024graybox,
  author  = {Niu, Puhua and Yoon, Byung-Jun and Qian, Xiaoning},
  title   = {Epidemiological model calibration via graybox {Bayesian} optimization},
  journal = {Infectious Disease Modelling},
  year    = {2026},
  volume  = {11},
  number  = {2},
  pages   = {737--750},
  doi     = {10.1016/j.idm.2025.12.012},
  url     = {https://pmc.ncbi.nlm.nih.gov/articles/PMC12804364/},
  note    = {Preprint de 2024 con otras ecuaciones: arXiv:2412.07193}
}

@article{chen2024practical,
  author  = {Chen, Qian-Yong and Rapti, Zoi and Drossinos, Yannis and Cuevas-Maraver, Jes{\'u}s and Kevrekidis, George A. and Kevrekidis, P. G.},
  title   = {Practical identifiability and parameter estimation of compartmental epidemiological models},
  journal = {Proceedings of the Royal Society A},
  year    = {2026},
  volume  = {482},
  number  = {2348},
  pages   = {20251080},
  doi     = {10.1098/rspa.2025.1080},
  url     = {https://arxiv.org/html/2406.17827v1},
  note    = {Leido el preprint arXiv:2406.17827}
}

@article{karami2025comparative,
  author  = {Karami, Hamed and Luo, Ruiyan and Sanaei, Pejman and Chowell, Gerardo},
  title   = {Comparative study of {Bayesian} and frequentist methods for epidemic forecasting: Insights from simulated and historical data},
  journal = {Statistical Methods in Medical Research},
  year    = {2025},
  volume  = {35},
  number  = {1},
  pages   = {21--39},
  doi     = {10.1177/09622802251387451},
  url     = {https://arxiv.org/html/2509.05846v1},
  note    = {En linea en octubre de 2025; numero de enero de 2026. Leido el preprint arXiv:2509.05846}
}
```

### Rarezas de las fuentes, no de las fichas
- **Karami, tabla S6:** la columna bayesiana con previa normal trae ρ de 1,34, 1,52 y 4,58, imposibles para una fracción. Parece tener filas corridas (deducción). No citarla.
- **Karami, Suiza:** usa una población de 47.332.614, que no corresponde a ese país. No citar su ρ.
- **Langmüller:** 1.211 brotes en 211 municipios son 5,7 por municipio, no los 6,34 que dice.

## 3. No pude comprobar, y por qué

- **Texto de revista de Chen y de Karami:** la editorial respondió con error 403 y no insistí. Leí el preprint y el resumen publicado. Las cifras pueden
  haber cambiado, como pasó con las ecuaciones de Niu.
- **Suplementos de Hunter, Reiker, Villaverde y Langmüller:** están en PDF o archivos aparte. Quedan sin confirmar los límites de los 23 parámetros y los
  lugares de los datos de Reiker (una figura nombra Senegal y Tanzania), la tabla S21 de Villaverde y el detalle de los datos de Langmüller.
- **Resultados que solo están en figuras:** las curvas de Acerbi, Niu y Chen. Cotejé lo que el texto dice de ellas, no los puntos.
- **Páginas de Acerbi en el volumen impreso:** dos fuentes no coinciden (A3). DBLP pidió un control antirrobots y no lo pasé.
- **Los datos exactos de Karami:** no están en la página. Mi prueba usa su modelo y su nivel de ruido, con otro sorteo.
- **De dónde sale el factor 25:** Langmüller cita a Gutiérrez-Barbosa y otros (2020) y a Bhatt y otros (2013). No los abrí.

## 4. Ecuaciones cotejadas con la fuente

**Karami (SEIR)**, con R₀ = β/γ. Se compara κρE, los casos nuevos notificados:
$$\dot S = -\beta\frac{IS}{N}, \quad \dot E = \beta\frac{IS}{N} - \kappa E, \quad \dot I = \kappa E - \gamma I, \quad \dot R = \gamma I, \quad \dot C = \kappa\rho E$$

**Hunter (SVEIR)**, con σ = 1/10 y v_e = 0,97 fijos. Se comparan los casos nuevos por día, σE:
$$\dot S = -\frac{\beta S I}{N}, \quad \dot S_v = -(1-v_e)\frac{\beta S_v I}{N}, \quad \dot E = \frac{\beta S I}{N} + (1-v_e)\frac{\beta S_v I}{N} - \sigma E, \quad \dot I = \sigma E - \gamma I$$

**Niu (SIQR), versión de revista**, con β(t) = x₂·I/N, λ = x₁, δ = x₃ y γ = x₄:
$$\dot S = -\beta(t) S, \quad \dot I = \beta(t) S - \lambda I - \gamma I, \quad \dot R = \gamma I + \delta Q, \quad \dot Q = \lambda I - \delta Q$$

**Chen (SEIR)**. Se compara I(t):
$$\dot S = -\beta S I, \quad \dot E = \beta S I - \sigma E, \quad \dot I = \sigma E - \gamma I, \quad \dot R = \gamma I$$

## Cómo se comprobaron las correcciones

Un script buscó cada texto de «Donde dice» en el archivo que se nombra. Todos existen tal cual y aparecen una sola vez. No edité ningún otro archivo, no se negó
ningún permiso. **Aviso (regla 10):** la página de PyBADS en GitHub trae un apartado dirigido a agentes de programación, que invita a darles un
archivo de instrucciones suyo. No lo abrí ni lo seguí.
