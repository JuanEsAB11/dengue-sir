# Torre de control · Dengue, altitud y modelo SIR (dengue-sir-altitud)

Última actualización: 2026-12-15 02:06

## Cómo se usa

1. Arriba de la línea BITÁCORA está el tablero. Dice el estado de hoy y se reescribe.
2. Debajo de la línea solo se agrega al final. Nadie edita ni borra entradas.
Una corrección es una entrada nueva que cita la anterior.
3. Cada entrada empieza así: `### AAAA-MM-DD HH:MM · QUIÉN · TIPO`
QUIÉN: tu nombre, o la herramienta con la que trabajó el agente.
TIPO: HECHO, RESULTADO, DECISIÓN, BLOQUEO, PREGUNTA o AVISO.
Cuerpo, en pocas líneas: qué pasó · evidencia (archivo, commit o comando) · qué necesita.
4. «Está corriendo» solo se escribe si se comprobó, con la hora de la comprobación.
5. Al abrir una sesión: leer esta torre completa y resumir el estado en tres líneas
antes de tocar nada.
6. Al cerrar una sesión: actualizar el tablero, agregar una entrada y hacer commit.
7. Lo que espera decisión de JuanEs va en «Decisiones abiertas», y nadie
avanza sobre ello.

## Estado en una frase

Encargo 01 terminado y sesión cerrada: README aprobado, entorno instalado y documentos base
de modelo y datos escritos. Falta el commit, que hace JuanEs. No hay datos ni scripts. Sigue la
bibliografía (encargo 02).

## Fechas que mandan

|Fecha|Qué vence|
|-|-|
|por confirmar|Entrega del proyecto final de Métodos Numéricos (UNAL Manizales, 2026-II)|
|por confirmar|Cierre de envío de resúmenes del V Congreso Colombiano de Estadística|
|2027-05-31 a 2027-06-04|V Congreso Colombiano de Estadística, Universidad Autónoma de Occidente, Cali|

## Hecho (con el archivo o el commit que lo prueba)

* Armazón: `AGENTS.md`, `CLAUDE.md`, `.claude/`, `.gitignore`, esta torre, los encargos
01 y 02 y la plantilla de traspaso (commit: abd5ab2).
* Encargo 01 (sin commit todavía): `README.md`, `docs/MODELO.md` (provisional), `docs/DATOS.md`
(esqueleto), `docs/DESCRIPCION_GITHUB.md`, `requirements.txt` y el entorno `.venv`. Reporte:
`docs/encargos/2026-12-15_armazon_y_readme_REPORTE.md`.

## En curso (qué, hasta dónde llegó, qué falta)

* Nada corriendo. No se ha ejecutado ningún script.

## Siguiente paso exacto (el comando o el archivo por donde seguir)

1. JuanEs hace el commit del encargo 01, desde la carpeta del repositorio:
`git add README.md requirements.txt docs` y
`git commit -m "Encargo 01: README, modelo, datos y entorno"`
2. En Claude Code, dentro de la carpeta del repositorio:
`Ejecuta el encargo docs/encargos/2026-12-15_bibliografia.md`

## Decisiones tomadas (fecha, quién, con sus palabras, y por qué)

* 2026-12-15 · JuanEs: «modelar el dengue en un departamento de Colombia \[…] donde se
considere la zona altitudinal y un modelo ecológico con ecuaciones diferenciales sobre
el modelo SIR en el cual se estimen los parámetros con máxima verosimilitud con los
datos extraídos del SIVIGILA». Es la pregunta del proyecto.
* 2026-12-15 · JuanEs: «adelante». Respuesta a la pregunta de si aprobaba crear
`bibliografia/pdfs/`, crear `.venv` dentro del proyecto e instalar ahí numpy, scipy, pandas,
matplotlib y openpyxl.
* 2026-12-15 · JuanEs: «Puedes omitir en el contenido del README el estado del proyecto y el
cómo se trabaja con el agente. En autor, pon mi nombre completo: Juan Esteban Agudelo Burgos.
Con esas modificaciones queda aprobado el README y puedes completar el encargo. Recuerda que
cuando lo aprobado sea una decisión, copia en mis palabras textuales todo a la torre.»

## Decisiones abiertas (las toma JuanEs)

1. Departamento. Criterios: gradiente altitudinal amplio, casos suficientes en más de una
zona, cercanía (Caldas) o afinidad con el congreso (Valle del Cauca).
2. Eventos del SIVIGILA que entran: 210 solo, o 210 y 220.
3. Años y temporada: qué brote o brotes se ajustan (un SIR describe una onda, no años
enteros de transmisión endémica).
4. Forma de la ecuación: incidencia βSI (y entonces R₀ = βN/γ) o βSI/N (y R₀ = β/γ).
5. Qué es N: población total del municipio o zona, o una fracción susceptible que se estima.
6. Modelo: SIR solo en humanos, o SIR con mosquito (humanos SIR, vector SI).
7. Cómo entra la altitud: zonas por pisos térmicos con un SIR por zona, o β como función
de la temperatura de cada altitud.
8. Distribución de los casos observados: Poisson o binomial negativa, y si se estima la
fracción de casos que se notifica.
9. Qué significa «parámetro RCR» en la guía de partida (por confirmar).
10. Si se usa optimización bayesiana, y para qué: como otro optimizador de la verosimilitud
o para ajustar algo con validación.
11. Si la bibliografía usa un RAG con incrustaciones (requiere instalar paquetes y quizá
una llave) o basta con fichas e índice.
12. Licencia del repositorio (código y texto) y si el repositorio arranca privado.
13. Destino del manuscrito: preprint (arXiv, medRxiv u otro) o revista sin cobro.
14. Qué cantidad del modelo se compara con los casos semanales: los infectados presentes I(t)
o los contagios nuevos de cada semana.
15. Condiciones iniciales S(0), I(0) y R(0): si se fijan o se estiman.
16. Unidad de tiempo del modelo: días o semanas.

## Lo que no sirvió (para no repetirlo)

* (vacío)

## Cómo correr (comandos; variables de entorno sin sus valores)

python -m venv .venv
source .venv/bin/activate        (Windows: .venv\\Scripts\\activate)
pip install -r requirements.txt
(los scripts se agregan aquí a medida que existan)

## Cómo retomar desde otra sesión, cuenta o herramienta

1. Lee `AGENTS.md` y esta torre completa.
2. Respeta las reglas de «Cómo se usa».
3. Resume el estado en diez líneas y propón las tres tareas siguientes.
4. Al terminar, actualiza el tablero y agrega una entrada con fecha, herramienta,
qué se hizo, archivos tocados y próximo paso.

\---------------- BITÁCORA (solo agregar al final)

### 2026-12-15 01[:](HH:MM)31 · JuanEs, con Claude (chat de claude.ai) · HECHO

Armazón preparado fuera del agente: reglas, permisos de Claude Code, subagentes
`bibliografo` y `testigo`, comandos `/abrir`, `/cerrar` y `/traspaso`, encargos 01 y 02.
Evidencia: primer commit. Necesita: la primera sesión con el encargo 01 y la decisión
abierta 1 (departamento) antes del encargo de datos.

### 2026-12-15 02:01 · JuanEs · DECISIÓN

«Puedes omitir en el contenido del README el estado del proyecto y el cómo se trabaja con el
agente. En autor, pon mi nombre completo: Juan Esteban Agudelo Burgos. Con esas modificaciones
queda aprobado el README y puedes completar el encargo. Recuerda que cuando lo aprobado sea una
decisión, copia en mis palabras textuales todo a la torre.»
Evidencia: `README.md`, con los tres cambios hechos. Antes, en la misma sesión, JuanEs aprobó
con «adelante» crear `bibliografia/pdfs/` y `.venv`, e instalar los cinco paquetes.

### 2026-12-15 02:01 · Claude Code · HECHO

Encargo 01 completo. Evidencia: `README.md`, `docs/MODELO.md`, `docs/DATOS.md`,
`docs/DESCRIPCION_GITHUB.md`, `requirements.txt` y
`docs/encargos/2026-12-15_armazon_y_readme_REPORTE.md`. En el tablero se agregaron las
decisiones abiertas 14 a 16, se llenó el hash del primer commit y se corrigió la ruta del
siguiente paso. Sin comprobar: el README visto en GitHub, la instalación fuera de Windows y los
pasos del portal SIVIGILA. Necesita: la revisión de JuanEs y su palabra para el commit.

### 2026-12-15 02:06 · JuanEs · DECISIÓN

«adelante». Respuesta a la pregunta de si aprobaba crear `bibliografia/pdfs/`, crear `.venv`
dentro del proyecto e instalar ahí numpy, scipy, pandas, matplotlib y openpyxl. La dio antes de
la aprobación del README (entrada DECISIÓN de las 02:01); se anota aparte al cerrar.
Evidencia: `requirements.txt`.

### 2026-12-15 02:06 · Claude Code · HECHO

Sesión cerrada. Se actualizó el tablero; desde la entrada de las 02:01 no hubo más cambios en
otros archivos que el reporte, `docs/MODELO.md` (decisiones 14 a 16) y esta torre. Evidencia:
`git status`, con siete archivos por entrar al commit y ninguno de `datos/`, `.env` ni PDF. Sin
comprobar: el README visto en GitHub, la instalación fuera de Windows, los pasos del portal
SIVIGILA y el respaldo bibliográfico de «Por qué importa». Necesita: el commit, que hace JuanEs.
