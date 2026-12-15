
Este documento elaborado personalmente contiene los fundamentos extraídos de la guía - Harness del repositorio del curso. Es una epítome de lo que yo consideré relevante para construir el proyecto de la materia de métodos numéricos

>[!info] Definición
>Un **Harness** es un programa que comprende todo el sistema, entorno y conjunto de reglas que se le surte a un modelo de lenguaje para permitirle actuar, tener registro del contexto y trabajar de forma fiable sobre un proyecto. El Harness entonces, otorga el espacio de trabajo que le concede permisos para realizar cosas en el mundo real.

La guía introduce a **Antigravity**, una plataforma de desarrollo de software impulsada por agentes de IA que planifican, escriben, prueban y corrigen código de forma autónoma o asistida. Mi plan, para no quedarme limitado por la expiración del plan gratuito de créditos, es utilizar **Claude code** pues tengo el plan pro de Claude pagado.

Por lo anterior, hay pautas que todavía no me quedan claras para seguir gradualmente junto al avance del proyecto. Esas pautas buscaré que sean completadas por el asistente de IA que esté leyendo esto. Por lo pronto, me remitiré a asentar lo que vea neurálgico previo a la preparación del Harness.

# 1. Reglas del proyecto: AGENTS.md
---
La intención de `AGENTS.md` es fijar en la carpeta del proyecto un archivo que conste de las reglas permanentes que habilitan al agente de cómo puede y no puede proceder sobre el mismo. Esto, servirá para que el agente no las olvide; lo haremos corto, pero asegurando que se sigan estrictamente las reglas siguientes:

- **Nada se inventa:** Datos, cifras, referencias, etc. Todo lo que no está confirmado con certeza se escribe *por confirmar*.
- **Las cifras deben salir de los archivos:** Cada número debe generarlo un script y guardarlo en una carpeta `resultados/`. Al reportarlo, el agente debe decir si lo recalculó, lo leyó o no pudo.
- **Los datos reales, fuera de git:** Los crudos no se deben editar y tampoco se suben. Un documento dirá cómo volver a bajarlos.
- **Los secretos van fuera del repositorio:** Bajo ninguna circunstancia el agente lee o imprime llaves.
- **El último clic es del auditor (yo):** Publicar, enviar, instalar fuera del entorno y hacer un push espera mi palabra antes de consumarse.

# 2. El Encargo
---
Un encargo es el primer mensaje de una sesión, y buscamos que tenga el siguiente esqueleto:

- **Para qué sirve**
- **Qué leer primero**
- **Reglas**
- **Pasos**
- **Lo que no puede tocar**
- **Cuándo está hecho el encargo**
- **Qué entrega y en qué ruta**

## 2.1. Ejemplo de encargo

El siguiente es el esquema de un ejemplo de encargo para un proyecto inventado para esta guía:
### Encargo · Limpieza y línea base 

Fecha: 2026-12-01 · De: equipo Arriendos · Para: el agente 

### Para qué sirve 

Dejar la tabla pública de arriendos lista para modelar, y una línea base contra la que se compare cualquier modelo posterior del proyecto final. 

### Lee primero

1. `AGENTS.md` 
2. `docs/TORRE_DE_CONTROL.md` 
3. `docs/DATOS.md` (fuente, fecha de descarga y diccionario de columnas) 
4. Las primeras 20 filas de `datos/crudos/arriendos.csv`. No cargues el archivo entero. 
   
### Reglas

1. Valen todas las de `AGENTS.md`. 
2. Ninguna fila se elimina sin contarla: cada filtro anota cuántas entran y cuántas salen. 
3. El conjunto de prueba se separa una sola vez, con la semilla 2026. 
4. Si una ruta o una columna de este encargo no existe, no la supongas: para y pregunta. 

### Pasos 

1. Escribe `scripts/01_limpiar.py`: lee el crudo, corrige tipos, trata faltantes y duplicados, y guarda `datos/procesados/arriendos_limpio.csv` y `resultados/01_limpieza.json` con el conteo de filas de cada filtro. 
2. Escribe `scripts/02_linea_base.py`: separa 80/20 y evalúa dos líneas base para `canon_mensual`: la mediana del entrenamiento, y una regresión lineal con `area_m2` y `estrato`. 
3. Guarda el error absoluto medio de las dos, en entrenamiento y en prueba, en `resultados/02_linea_base.json`, y la figura de observado contra predicho en `resultados/02_linea_base.png`. 

### Qué no puedes tocar

- `datos/crudos/` (solo lectura), `docs/REGLA_DE_DECISION.md` y `cuadernos/`.
- No instales nada que no esté en `requirements.txt` sin preguntar. Sin `git push`. 
### Para y avísame cuando

- Termines el paso 1. Muéstrame el conteo y las reglas de limpieza, y sigue cuando yo escriba «aprobada». 

### Está hecho cuando

- [ ] `python scripts/01_limpiar.py` y `python scripts/02_linea_base.py` corren sin errores desde una terminal nueva.
- [ ] En `01_limpieza.json`, las filas que entran son las que salen más las descartadas.
- [ ] Correr dos veces produce el mismo `02_linea_base.json`.
- [ ] Abriste la figura, y los ejes tienen nombre y unidades que se leen. 

### Qué entregas y dónde

- Los dos scripts, los dos `.json` y la figura, en las rutas de arriba.
- `docs/encargos/2026-12-01_limpieza_y_linea_base_REPORTE.md` con: qué hiciste, de qué archivo sale cada cifra, qué no pudiste comprobar y qué espera decisión nuestra.
- La torre actualizada y una entrada nueva en la bitácora.


Guardaremos cada encargo en `docs/encargos/`, con la fecha en el nombre. Teniendo el encargo disponible en el disco, el primer mensaje de la sesión es una sola línea:

`Ejecuta el encargo docs/encargo/2026-12-01_limpieza_y_linea_base.md`

Este hábito tiene ciertas ventajas, entre ellas:

- El encargo queda en git junto al trabajo que produjo.
- El reporte puede citarse, y el encargo siguiente pude decir algo como *sigue al del 1 de diciembre, valen las mismas reglas*.

# 3. La torre de control en markdown
---
El trabajar con una agente supone una serie de complicaciones: Primero, el agente olvida todo entre una conversación y la siguiente. Dos sesiones no se comunican enteramente entre sí, aunque estén trabajando sobre la misma carpeta. Las decisiones propias se quedan en un chat que no se vuelve a abrir.

La torre de control será un archivo markdown dentro de la carpeta del proyecto que solventa esas complicaciones. Guarda el estado para cuando se abra una sesión nueva; es decir, sirve de canal entre sesiones que no se ven y anota las decisiones con las palabras de quién las tomó, de modo que quedan como una autorización por escrito.

## 3.1. Cómo es el archivo

El archivo tendrá dos mitades separadas por una línea. Arriba está el **tablero**, que articula el estado del proyecto hoy y reescribe cada vez que algo se cambia. Abajo en la segunda mitad va la **bitácora**, que comenta cómo se llegó hasta ahí.

>[!abstract] Reglas de escritura
>La torre funciona por sus reglas, que irán escritas en el propio archivo para que el agente las lea.
>1. **El tablero va arriba y dice el presenta.** Se reescribe cada vez que algo cambia, para quien llegue lea primero el estado de la actualidad.
>2. **La bitácora solo se añade.** Nadie edita ni borra una entrada. Una corrección es una entrada nueva que cita la anterior.
>3. **Cada entrada lleva fecha, hora, autor y tipo.** El tipo refiere a una de las siguientes seis palabras: `HECHO`, `RESULTADO`, `DECISIÓN`, `BLOQUEO`, `PREGUNTA` o `AVISO`. El cuerpo irá en pocas líneas qué pasó, cuál es la evidencia y el qué se necesita.
>4. **Las decisiones se copian con comillas.** En el momento de aprobar algo, el agente debe anotarlo como `DESICIÓN` con mis palabras literales.
>5. **Sobre una decisión que está abierta nadie avanza.** El agente la apunta y sigue con otra cosa.

## 3.2. Abrir y cerrar una sesión

Al abrir, la primera orden será leer la torre de control. El agente la lee completa y reporta en tres líneas dónde está el proyecto antes de tocar nada.  Al cerrar, el agente debe actualizar el tablero, agregar su entrada a la bitácora y yo como supervisor realizar el commit. Se lo pediremos así:

`Cierra la sesión: actualiza el tablero de la torre, agrega la entrada de bitácora con su evidencia y dime que quedó sin comprobar. No hagas push.`


## 3.3. Ejemplo de torre

### Torre de control · Arriendos (proyecto final) 

Última actualización: 2026-12-03 21:40 

### Cómo se usa 

(las siete reglas de la plantilla, sin cambios) 

### Estado en una frase 

Tabla limpia y línea base listas; falta fijar la regla de decisión antes de probar modelos. 

### Fechas que mandan 

| Fecha      | Qué vence                  |
| ---------- | -------------------------- |
| 2026-12-12 | Entrega del proyecto final |

### Hecho (con el archivo o el commit que lo prueba)

- Limpieza: `scripts/01_limpiar.py` y `resultados/01_limpieza.json` (commit a41c9e2)
- Línea base: `scripts/02_linea_base.py` y `resultados/02_linea_base.json` (commit 7be03d5) 

### En curso (qué, hasta dónde llegó, qué falta)

- Nada corriendo. Comprobado el 2026-12-03 a las 21:38. 

### Siguiente paso exacto (el comando o el archivo por donde seguir) 

Escribir `docs/REGLA_DE_DECISION.md` y hacerle commit antes de correr un modelo nuevo. 
### Decisiones tomadas (fecha, quién, con sus palabras, y por qué)

- 2026-12-02 · Laura: «Las filas sin área se descartan y se cuentan». Son pocas, y el área es la variable principal. 

### Decisiones abiertas (las toman Laura y Andrés)

- ¿Se modela el canon o su logaritmo? 
### Lo que no sirvió (para no repetirlo)

- Leer el CSV con el separador por defecto. Venía con punto y coma y cargaba una columna. 

## Cómo correr (comandos; variables de entorno sin sus valores)

python scripts/01_limpiar.py 
python scripts/02_linea_base.py

---------------- BITÁCORA (solo agregar al final) 
#### 2026-12-01 19:10 · Andrés · DECISIÓN 
«Aprobada la limpieza como está en el conteo.» Evidencia: `resultados/01_limpieza.json`. 
#### 2026-12-02 20:05 · Antigravity · RESULTADO 
Línea base lista. Error absoluto medio en prueba: mediana, 412.000 pesos; regresión lineal, 298.000 pesos. Evidencia: `resultados/02_linea_base.json`, recalculado al correr el script dos veces. Necesita: que una persona mire `resultados/02_linea_base.png`.
#### 2026-12-03 21:15 · Antigravity · AVISO 
Se acabó la cuota en el paso 2 del encargo de modelos. No quedó nada corriendo (comprobado a las 21:14). Lo escrito hasta ahí está en el commit c09d1f4. 
#### 2026-12-03 21:40 · Laura, con Codex · HECHO 
Retomé desde esta torre. Leí `AGENTS.md` y el encargo, y actualicé el tablero. Evidencia: commit e5f7a10. Necesita: la decisión abierta sobre el logaritmo.


# 4. Traspaso y relevo
---

>[!info] Definición
>El **traspaso** es la nota que deja una sesión para la siguiente. La torre comunica el estado del proyecto y el traspaso dice además cómo quedó el trabajo de hoy.

El traspaso lo redacta el agente y yo le doy revisión. Se pide en la siguiente manera:

`Prepara el traspaso para otra sesión con la plantilla docs/traspasos/TRASPASO.md. Guárdalo en docs/traspasos/ con la fecha de hoy. Donde tengas una cifra, pon el archivo.`


# 5. Verificar
---
Verificar será la parte del trabajo que no se le delega entera al agente sino que coordinaré yo junto a la comprobación de él. La decisión de creer será mía pero justificada en los hábitos a continuación:

- **Correr de principio a fin, y primero en pequeño.** Antes de lanzar algo grande, siempre pedir una prueba con una muestra.
- **Cada cifra sale de un archivo.** El informe y el cuaderno final leen los números de `resultados/`, y nadie los copia a mano. A cada número que el agente reporte, hay que preguntarle cómo lo obtuvo. Respuestas que se toman como válidas son: "Se recalculó, se leyó de un resumen, o no se pudo". Lo que solamente se leyó no cuenta como comprobación, y si un número nuevo contradice a otro anterior, entonces se reporta tal cual y arriba del informe.
- **Mirar que las figuras generadas estén bien.**
- **Un segundo testigo.** De preferencia una conversación nueva que no participó, dándole los resultados y el encargo para juzgar su corrección. Empezamos diciéndole: *No participaste en generar esto.*
- **Decir lo que no se pudo comprobar.**


# 6. Lo propio de ciencia de datos
---
El agente trabaja en `scripts/`. El cuaderno final es sutil: importa los scripts, lee `resultados/` y muestra tablas y figuras con su explicación. Cuaderno que ejecutamos desde un servicio como Jupyter o Colab.

## 6.1. Semillas y entorno fijo

Un resultado que cambia cada vez que el cuaderno se corre es algo que no se puede verificar. Usaremos una sola semilla, escrita en `AGENTS.md`, y se la pasamos a todo lo que tenga azar: la partición, el modelo y el remuestreo. Una de las condiciones que daremos de terminado para el encargo es que correr dos veces produzca el mismo archivo.

El entrono también lo fijaremos. Guardamos las versiones en `requirements.txt` y escribimos en `AGENTS.md` cómo se crea y activa el entorno. 

## 6.2. Regla de decisión

Antes de correr un experimento, escribiremos cómo vamos a decidir. La versión que utilizamos para esto tendrá la forma siguiente:

>[!note] Ejemplo de regla de decisión
>##### Regla de decisión $\cdot$ fijada el 2026-12-04, antes de entrenar modelos nuevos
>- Métrica: error absoluto medio de `canon_mensual`, en pesos.
>- Datos: validación cruzada de 5 pliegues sobre el entrenamiento, semilla 2026.
>- Decisión: un modelo reemplaza a la regresión lineal si baja el error de validación en más del 5 %. Si ninguno lo logra, se entrega la regresión lineal.
>- El conjunto de prueba se mira una sola vez, al final, con el modelo ya escogido.
>- Lo que ya se vio antes de escribir esto: el error de las dos líneas base en prueba.
>- Cambios: se agregan abajo como enmienda con fecha. Lo de arriba no se edita.


# 7. Cómo corregir al agente

Cuando el agente se equivoca, le pedimos que se explique. Un buen ejemplo de corrección puede iniciar con la pregunta: ¿Qué necesitas para hacer lo que debes hacer?. Con dicha explicación uno puede dar cuenta si al encargo le faltaba un dato o si el agente supuso algo. 

Después de corregir, la corrección se vuelve una regla. Va a *Trampas que ya nos pasaron* en `AGENTS.md`, con la fecha, lo que pasó y lo que se hace ahora. Este es un ejemplo de trampas que pueden pasar:

| La trampa                                                                      | Lo que se arregló                                                                   |
| ------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------- |
| Dice que algo sigue corriendo y no lo comprobó.                                | "Está corriendo" solo va con comprobación y la hora.                                |
| Rellena con ceros donde falló un cálculo, y el fallo no se aprecia fácilmente. | Prohibido rellenar: deber parar, reportar y reanudar desde el checkpoint.           |
| Falla una fuente de datos y usa otra sin avisar.                               | Reportarlo de forma explícita en vez de reformar en silencio.                       |
| Parche tras parche                                                             | Detener los arreglos y recalcular desde cero.                                       |
| El encargo nombra rutas que no existen.                                        | Revisar el disco y preguntar antes de suponer.                                      |
| Afirma cosas sobre el entorno o sobre fechas sin mirarlas.                     | "Recalculada, leída o no puede" para cada afirmación a fin de detectar estas fugas. |
| Promete que termina pronto.                                                    | Pedir la hora de finalización y corregirla con lo que se mida.                      |
| Entrega figuras recargadas o con letra ilegible.                               | Abrir la figura y solicitar un rediseño.                                            |
| Un promedio sin su conteo, o una categoría mal clasificada.                    | Todo promedio debe reportarse con su número de casos; mirar el dato crudo.          |
| Una copia de respaldo que quedó incompleta.                                    | Abrir el respaldo y comprobar que sirve.                                            |

# Idea de proyecto
---

>[!info] Definición
>El **modelo SIR** es un modelo matemático sencillo usado en epidemiología para simular el cómo se propaga una enfermedad infecciosa en una población. Propuesto en 1927 por William Kermack y Anderson McKendrick. Este modelo escinde a la población en tres grupos:
>
>- **S (Susceptibles):** Personas sanas que no tienen inmunidad y presentan posibilidad de contagio.
>- **I (Infectados):** Personas que portan la enfermedad y tienen el potencial de transmitirla.
>- **R (Recuperados o Removidos):** Personas que ya pasaron la enfermedad y quedaron inmunes (o fallecieron), por lo que ya no contagian ni vuelven a infectarse en el modelo básico.
>  
>  La población total es $N = S + I + R$.

El modelo relaciona las variaciones de las tres poblaciones a través de la **tasa de infección** y el **periodo infeccioso promedio**. El número de individuos en cada compartimento deben ser números enteros, por supuesto; aunque, dado el gran tamaño de la población $N$, las variables $S$, $I$ y $R$ pueden ser tratadas como continuas. 

Su concepto de funcionamiento se estriba en que suponemos una función dependiente del tiempo $t$. Cada miembro de la población $N$ pertenece únicamente a uno de los tres grupos en un momento dado. Sin embargo, a medida que $t$ avanza, es posible que un miembro migre de un grupo a otro, pero solo en la dirección que especifica el esquema siguiente:

$$S \to I \to R$$

Por tanto, un miembro susceptible se puede contagiar (transición $S \to I$) y uno contagiado se puede recuperar (transición $I \to R$). Este movimiento se describe con ecuaciones diferenciales y los dos parámetros clave ya mentados:

- **Tasa de infección ($\beta$):** Mide qué tan rápido se contagian los susceptibles al entrar en contacto con infectados.
- **Tasa de recuperación ($\gamma$):** Mide qué tan rápido se trasladan del grupo de infectados a recuperados (el tiempo promedio de infección es $\frac{1}{\gamma}$).

*Nota:* Asumimos bajo este modelo que la recuperación proporciona inmunidad y no se regresa al grupo $S$. 

### Planteamiento

Sea $t$ la variable que indica el tiempo, y $S(t), I(t)$ y $R(t)$ el número de personas que hay en cada grupo en un momento $t$ determinado, respectivamente. Sea $N$ el tamaño de la población, es decir, 

$$S(t) + I(t) + R(t) = N, \ \ \ \ \text{para todo }t$$
El modelo SIR vienen dado por las siguientes ecuaciones diferenciales:

$$\begin{align} \frac{dS}{dt} &= - \beta SI \tag{1}  \\ 
\frac{dI}{dt} &= \beta SI - \gamma I \tag{2} \\
\frac{dR}{dt} &= \gamma I \tag{3} \end{align}$$

Donde $\beta$ es la *tasa de infección* y $\gamma$ la *tasa de recuperación* (de tal manera que el periodo medio de recuperación es $\frac{1}{\gamma}$).

**Observaciones:**

1. El contacto entre personas susceptibles e infectadas causará el contagio de algunos miembros de $S$. Dado que el riesgo de contagio depende solo del contacto entre miembros de los grupos $S$ e $I$, la hipótesis del modelo SIR es que sus encuentros son proporcionales al producto de $S$ por $I$. Además, la tasa de infección debe multiplicarse por dicho producto para calcular la velocidad de cambio del grupo susceptible.
   
2. Dado que en el proceso de transición $S \to I$ el número de personas susceptibles disminuye y el de personas infectadas aumenta, la tasa de infección se toma negativa en la ecuación $(1)$ y positiva, en cambio, para la ecuación $(2)$.
   
3. Por otra parte, quienes se curen o fallezcan pasarán $I \to R$. Para calcular cuántas personas lo hacen tenemos la tasa de recuperación $\gamma$, que ha de multiplicarse por el número de personas infectadas. Este término aparece negativo en la ecuación $(2)$ porque reduce el número de personas infectadas y aparece positivo en $(3)$ porque hace aumentar el número de recuperados o removidos.

### Soluciones de la ecuación

No es posible calcular la solución exacta de las ecuaciones, pero esto no representa problema alguno. Las herramientas matemáticas no permiten determinar algunas propiedades cualitativas de las soluciones. 

Se observa que el comportamiento de las soluciones depende del número $R_0$ que se define como $R_0 = \frac{\beta}{\gamma}$, llamado **tasa básica de reproducción** que indica cuántas personas contagia en promedio un infectado al inicio del brote. Si $R_0 > 1$, la enfermedad tiende a propagarse. En caso contrario, si $R_0 < 1$, el brote se frena. 


### Elaboración

Vamos con base a los puntos anteriores construir el harness para Claude Code, con el objetivo de modelar el dengue en un departamento de Colombia (el más interesante y con necesidad de realizar el estudio) donde se considere la zona altitudinal y un modelo ecológico con ecuaciones diferenciales sobre el ==🟢modelo SIR== en el cual se estimen los parámetros con máxima verosimilitud con los datos extraídos del SIVIGILA. Le pediremos al asistente en el Harness que despliegue un subagente que opere una búsqueda profunda para encontrar bibliografía de lo que se ha hecho (puede ser aplicando un RAG) y con el potencial de publicar un manuscrito que se haga sobre el proyecto (preprint) en ARXIV o en alguna revista que no cobre APC, con la aptitud de presentarlo en el 5to congreso Colombiano de estadística de 2027:

>[!info] 5to congreso Colombiano de estadística (presentación)

Estimado(a) colega:

La Sociedad Colombiana de Estadística (SCE) se complace en anunciar el **V Congreso Colombiano de Estadística**, que se llevará a cabo del **31 de mayo al 4 de junio de 2027 en Santiago de Cali**. El evento reunirá a la comunidad estadística nacional, a profesionales de otras disciplinas interesados en la estadística, así como a invitados y participantes internacionales.

La sede del Congreso será la Universidad Autónoma de Occidente, que recibirá a los participantes en su Facultad de Ingeniería y Ciencias Básicas.

El Congreso se desarrollará en torno a nueve temáticas, seleccionadas por los Comités Científico y Organizador por su actualidad, pertinencia e importancia para el desarrollo de la disciplina en los ámbitos nacional e internacional:

- Ciencia de Datos e Inteligencia Artificial
- Estadística para Ciencias de la Salud
- Estadística Bayesiana
- Análisis Multivariado
- Series de Tiempo
- Estadística Espacio-Temporal
- Muestreo
- Educación Estadística
- Estadística Industrial y de Negocios

El programa científico incluirá cursillos, conferencias magistrales, una conferencia inaugural y una de clausura, sesiones temáticas, ponencias cortas, una sesión de pósteres y un foro sobre un tema de relevancia para la estadística.

Le preguntaremos además al agente si en el contorno dado por máxima verosimilitud se pude hacer optimización bayesiana para un ajuste de parámetros (como el parámetro RCR que es importante considerar) que realmente no regule la curva del SIR sino que reduzca el error de los contagios.