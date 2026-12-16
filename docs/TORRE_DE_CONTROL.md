# Torre de control · Dengue, altitud y modelo SIR (dengue-sir-altitud)

Última actualización: 2026-12-16 09:22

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

Modelo, regla y programas están decididos y probados (encargos 01 a 05). Los casos de Caldas de 2007 a 2025 están contados, y la regla eligió el
brote de marzo a diciembre de 2024. El modelo ya se ajustó y el testigo lo revisó (encargo 06, terminado): la diferencia entre zonas no es firme, y el SIR de una ola no sigue la
forma del brote.

## Fechas que mandan

|Fecha|Qué vence|
|-|-|
|por confirmar|Entrega del proyecto final de Métodos Numéricos (UNAL Manizales, 2026-II)|
|2027-02-05|Cierre de envío de resúmenes del V Congreso Colombiano de Estadística|
|2027-02-22|Respuesta de aceptación de resúmenes|
|2027-03-15|Inscripción de quien presenta, y fin del pronto pago|
|2027-03-22|Artículo en extenso para las memorias (opcional)|
|2027-05-31 a 2027-06-04|V Congreso Colombiano de Estadística, Universidad Autónoma de Occidente, Cali|

## Hecho (con el archivo o el commit que lo prueba)

* Armazón: `AGENTS.md`, `CLAUDE.md`, `.claude/`, `.gitignore`, esta torre, los encargos
01 y 02 y la plantilla de traspaso (commit: abd5ab2).
* Encargo 01 (commit: 774b44b): `README.md`, `docs/MODELO.md` (provisional), `docs/DATOS.md`
(esqueleto), `docs/DESCRIPCION_GITHUB.md`, `requirements.txt` y el entorno `.venv`. Reporte:
`docs/encargos/2026-12-15_armazon_y_readme_REPORTE.md`.
* Encargo 02 (commit: 880ff30): `bibliografia/` (plan, índice, `.bib` y 47 fichas),
`docs/ESTADO_DEL_ARTE.md` y `docs/DESTINOS.md`. Reporte:
`docs/encargos/2026-12-15_bibliografia_REPORTE.md`.

## En curso (qué, hasta dónde llegó, qué falta)

* Nada corriendo. Los seis encargos están hechos, con un punto abierto del 05 (`docs/VERIFICACION_ENCARGOS.md`).

## Siguiente paso exacto (el comando o el archivo por donde seguir)

1. JuanEs lee el artículo (`manuscrito/latex/article_es.pdf` y `article_en.pdf`) y da el correo para la versión en inglés.
2. JuanEs decide los vacíos de `docs/VERIFICACION_ENCARGOS.md`.
3. JuanEs revisa el resumen del congreso (`manuscrito/resumen_congreso.md`): vence el 2027-02-05.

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
* 2026-12-15 · JuanEs: «Apruebo la calidad de P1, podemos prescindir de las tres fichas pendientes y
ahora continúa con P2».
* 2026-12-15 · JuanEs: «Elijo para empezar hacer el estudio en Caldas». Cierra la decisión 1.
* 2026-12-15 · JuanEs: «Acepto las decisones como están en la tabla. Igualmente el número reproductivo
efectivo Rt requiere el cálculo del R0 y hacerlo así nos da más cobertura en la interpretación». Cierra
las decisiones 2 a 8. La tabla aceptada: (2) eventos 210 y 220 sumados, guardados por separado; (3) fijar
la regla antes y elegir el brote al ver los conteos, el mismo en todas las zonas, con subida, pico y
bajada; (4) βSI/N, con R₀ = β/γ; (5) N es la población total de la zona, con S(0) ≈ N, y el resultado es el
número efectivo; (6) SIR solo en humanos; (7) un SIR por zona: menos de 1000 m, de 1000 a 2000 m y más de
2000 m, y la zona alta solo se ajusta si tiene casos suficientes; (8) binomial negativa, estimando la
fracción notificada, con Poisson como comparación.
* 2026-12-15 · JuanEs: «Acepto las tres decisiones y autorizo actualizar AGENTS.md». Cierra las decisiones
14, 15 y 16: (14) se comparan los contagios nuevos de cada semana; (15) se estima I(0), con R(0) = 0 y
S(0) = N − I(0); (16) semanas, con pasos más cortos dentro de cada una.
* 2026-12-15 · JuanEs: «apruebo el paso de 1/16, sigue hasta la parada 2». Paso del RK4: 1/16 de semana.
* 2026-12-15 · JuanEs: «apruebo γ fijo, sigue con los pasos 4 a 6». El análisis principal usa γ fijo, igual en
todas las zonas. Su valor queda por decidir tras consultar la literatura (decisión 17).
* 2026-12-15 · JuanEs: «acepto el mínimo de 100, cambia MODELO.md y escribe el encargo 04». Cierra las decisiones
18 (una zona se ajusta si su brote tiene al menos 100 casos) y 19 (`docs/MODELO.md` dice que γ va fijo).
* 2026-12-15 · JuanEs: «Pon a prueba el encargo dejando el parámetro gamma fijo y sino buscamos en lo posible
estimarlo para un trabajo de alcance más completo». Aprueba el encargo 04 y pide un plan para estimar γ si fijarlo
no basta (parte C).
* 2026-12-15 · JuanEs: «apruebo 17,3 días, corre la parte B hasta la parada 2». Cierra la decisión 17: 1/γ = 17,3
días (γ = 0,40 por semana) en todas las zonas, con 12, 23 y 30 días en la tabla de sensibilidad.
* 2026-12-15 · JuanEs: «apruebo la parte C con esos rangos y criterios». Un γ por zona con información previa: cálida, 17,3
días (95 % entre 13 y 23); fresca, 23 días (95 % entre 15 y 35). Criterios en el encargo 04.
* 2026-12-15 · JuanEs: «apruebo, cambia MODELO.md con un γ por zona». El análisis principal usa un γ por zona con
información previa y la velocidad de crecimiento; los 17,3 días comunes (decisión 17) pasan a ser de apoyo.
* 2026-12-15 · JuanEs: «apruebo la regla como está, dame los comandos del commit». Aprueba `docs/REGLA_DE_DECISION.md`
completa, incluidos los puntos marcados con (P).
* 2026-12-15 · JuanEs: «apruebo el encargo 05, empieza la parte A».
* 2026-12-15 · JuanEs: «apruebo los rangos, no ajustes la alta y repite la prueba». Información previa de γ: zona baja, de 13 a
23 días; zona media, de 18 a 45. La zona alta se describe sin ajustar.

* 2026-12-15 · JuanEs: «apruebo las tres decisiones». Parada 2 del encargo 05: (1) los infectados iniciales pueden llegar al 10 % de la
población, porque con el límite de 1000 el intervalo acertaba el 72 %; (2) cuentan los casos probables y confirmados, sin descartados ni
errores de digitación, como hace el INS; (3) se acepta que el archivo traiga el número del certificado de defunción, sin usarlo.

* 2026-12-15 · JuanEs: «apruebo usar la columna semana solo para 2013». En ese archivo la fecha de inicio de síntomas no es creíble: en la
mitad de los registros es posterior a la notificación. Cambia cómo se aplica el punto 1.5 de `docs/REGLA_DE_DECISION.md` en ese año. Se
decidió después de ver los totales por año y antes de ver las curvas o los brotes; el manuscrito debe decirlo.

* 2026-12-15 · JuanEs: «apruebo el brote de 2024 y mantener la interpretación». El brote va del 2024-03-03 al 2024-12-08. Un pico pegado a uno
mayor es parte de él: se fijó antes de descargar los casos, y sin eso ganaría una ventana de septiembre de 2023 a julio de 2025. El
manuscrito debe decirlo.

* 2026-12-16 · JuanEs: «apruebo el dato adicional, corre el ajuste real». El dato es la autocorrelación de los residuos, con límites 0,174 (zona
media) y 0,158 (baja), fijados antes del ajuste real. No cambia la regla.

* 2026-12-16 · JuanEs: «apruebo la conclusión, lanza al testigo». Conclusión: con estos datos y este modelo no se puede afirmar que la transmisión
del dengue fuera distinta entre las zonas baja y media de Caldas en 2024. Tampoco que fuera igual.

* 2026-12-16 · JuanEs: «por el momento olvida por completo el mensaje al INS, lo importante es lo demás y el manuscrito final con potencial de
publicarlo». La consulta al INS queda aplazada; el borrador sigue en `manuscrito/mensaje_ins.md`.

* 2026-12-16 · JuanEs: «deja así el manuscrito sin análisis posterior [...] producir los notebooks de experimentación y generación [...] La versión
final del manuscrito elaborado debe estar escrita en LATEX y verse lo más profesional posible con la apariencia de un artículo que se publicaría en la
revista objetivo [...] En autores no va mi docente (solo yo) hasta nueva confirmación». Claude Code lo entendió así: no se analiza el brote de 2009 a
2010, y la revista objetivo es la Revista Colombiana de Estadística (decisión 13).

## Decisiones abiertas (las toma JuanEs)

Lo que dice la literatura sobre cada una está en `docs/ESTADO_DEL_ARTE.md`; sobre la 13, en
`docs/DESTINOS.md`.

1. Departamento: **cerrada**, Caldas (ver «Decisiones tomadas»).
2 a 8. **Cerradas** el 2026-12-15 (ver «Decisiones tomadas»). La 3 está escrita con
números en `docs/REGLA_DE_DECISION.md`, aprobada el mismo día.
9. Qué significa «parámetro RCR» en la guía de partida (por confirmar).
10. Si se usa optimización bayesiana, y para qué: como otro optimizador de la verosimilitud
o para ajustar algo con validación.
11. Si la bibliografía usa un RAG con incrustaciones (requiere instalar paquetes y quizá
una llave) o basta con fichas e índice.
12. Licencia del repositorio (código y texto) y si el repositorio arranca privado.
13. Destino del manuscrito: **cerrada** el 2026-12-16, Revista Colombiana de Estadística. Queda abierto si antes va a un preprint.
14 a 16. **Cerradas** el 2026-12-15 (ver «Decisiones tomadas»).
17. **Cerrada** el 2026-12-15, y cambiada el mismo día: un γ por zona (ver «Decisiones tomadas»). Rangos por zona
fijados el 2026-12-15 con la temperatura; la alta no se ajusta.
18 y 19. **Cerradas** el 2026-12-15 (ver «Decisiones tomadas»).

## Lo que no sirvió (para no repetirlo)

* Lanzar al bibliógrafo con varias escrituras en una sola tanda: tres veces se negó el permiso después
de la tercera ficha, sin decir la causa. Con una escritura por mensaje no volvió a pasar.

## Cómo correr (comandos; variables de entorno sin sus valores)

python -m venv .venv
source .venv/bin/activate        (Windows: .venv\\Scripts\\activate)
pip install -r requirements.txt
python scripts/03_error_rk4.py      (simulado: error del RK4 y verosimilitud; escribe en resultados/simulado/)
python scripts/04_ajuste_prueba.py  (simulado: ajuste de un brote y perfiles; cerca de medio minuto)
python scripts/05_tamano_brote.py   (simulado: cuántos casos hacen falta; unos 47 minutos antes de compilar con numba)
python scripts/06_orden_zonas.py    (simulado: orden entre zonas con un γ común; unos 18 minutos)
python scripts/07_gamma_por_zona.py (simulado: un γ por zona; unos 25 minutos)
python scripts/08_crecimiento.py    (simulado: velocidad de crecimiento; unos 15 minutos)
python scripts/11_rangos_caldas.py  (simulado: las dos anteriores con los rangos de Caldas; unos 23 minutos; guarda su avance)
python scripts/10_prueba_datos.py   (registros inventados: prueba 01_agregar.py y 09_elegir_brote.py; menos de un minuto)
python scripts/12_corte_brote.py    (simulado: brote cortado en el 20 % del pico; unos 9 minutos)
python scripts/replicar.py          (comprobación corta de todo lo simulado; unos minutos)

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

### 2026-12-15 02:58 · JuanEs · DECISIÓN

«Apruebo la calidad de P1, podemos prescindir de las tres fichas pendientes y ahora continúa con
P2». Se refiere a la pregunta P1 del encargo 02. Antes, en la misma sesión, aprobó el plan de
búsqueda con «aprobada». Evidencia: `bibliografia/PLAN.md` y `bibliografia/INDICE.md`.

### 2026-12-15 02:58 · Claude Code · RESULTADO

Encargo 02, P1 (modelos de dengue ajustados a casos en Colombia): seis fichas. Evidencia:
`bibliografia/INDICE.md`, `bibliografia/referencias.bib` y `bibliografia/fichas/`, con las mismas
seis claves. Tres fuentes más quedaron sin ficha, porque se negó el permiso de escritura y JuanEs
decidió prescindir de ellas; el índice las nombra. Por confirmar, porque no abrieron: Arias y otros
(2018, Cali, DOI 10.17230/ingciencia.14.28.3) y Lizarralde-Bejarano y otros (2017, Bello, DOI
10.1016/j.apm.2016.11.022). Las ecuaciones leídas en versión web se cotejan con el PDF antes de
usarlas. Sigue P2.

### 2026-12-15 03:15 · JuanEs · DECISIÓN

«sí, sigue con P3 cuando termine P2» y, ante la pregunta de si se escribían las siete fichas de P2
que faltaban por un permiso negado, «autorizo».

### 2026-12-15 03:15 · Claude Code · RESULTADO

Encargo 02, P2 (dengue, altitud y temperatura): diez fichas, el máximo. Van dieciséis con P1.
Evidencia: `bibliografia/INDICE.md`, `bibliografia/referencias.bib` y `bibliografia/fichas/`, con las
mismas dieciséis claves. No se encontró ningún trabajo que estime β, γ o R₀ por zonas de altitud en
Colombia. Por confirmar, porque no abrió: Kache y otros (2024, preprint de medRxiv). Por cotejar con
el PDF: los cortes de altitud de `vasquez2019factores`, la tabla 2 de `marcelo2023spatial` (se
contradice en el signo de la altitud) y las ecuaciones de `huber2018seasonal` y
`mordecai2017detecting`. Las cifras de P2 las leyó el bibliógrafo; no se cotejaron aparte. Sigue P3.

### 2026-12-15 03:28 · JuanEs · DECISIÓN

«sí, sigue con P4 cuando termine P3».

### 2026-12-15 03:28 · Claude Code · RESULTADO

Encargo 02, P3 (máxima verosimilitud en modelos epidémicos): diez fichas, el máximo. Van veintiséis.
`ramirez2023gaussian`, de P2, también responde a P3. Evidencia: `bibliografia/INDICE.md`,
`bibliografia/referencias.bib` y `bibliografia/fichas/`, con las mismas veintiséis claves. Por
confirmar: Earn, Park y Bolker (2024, DOI 10.1007/s11538-024-01326-9) y Karami y otros (2026,
arXiv:2606.08475), porque el texto solo se encontró en PDF; Sarti y otros (2016, DOI
10.1016/j.ijid.2016.01.015), sin abrir. Por cotejar con el PDF: la tabla 2 de `stocks2020model`, los
teoremas de `bergstrom2025identifiability` y las cifras de dengue de `carabali2021assessing`, que no
cuadran entre sí. Nada de P3 se cotejó aparte. Sigue P4.

### 2026-12-15 08:56 · JuanEs · DECISIÓN

«sí, sigue con P5 cuando termine P4».

### 2026-12-15 08:56 · Claude Code · RESULTADO

Encargo 02, P4 (optimización bayesiana para calibrar modelos): diez fichas, el máximo. Van treinta y
seis. Evidencia: `bibliografia/INDICE.md`, `bibliografia/referencias.bib` y `bibliografia/fichas/`,
con las mismas treinta y seis claves. No se encontró ninguna comparación directa entre optimización
bayesiana y optimizadores clásicos, ni con MCMC, en un SIR o SEIR de ecuaciones diferenciales. Sin
ficha: Gutmann y Corander (2016, JMLR), porque solo se leyó el resumen, y Gupta y otros (2023,
arXiv:2312.05456), abierta y fuera por el tope. Por cotejar con el PDF: las cifras de
`acerbi2017practical`, `karami2025comparative` y `reiker2021emulator`. Nada de P4 se cotejó aparte.
Sigue P5.

### 2026-12-15 09:04 · JuanEs · DECISIÓN

«sí, sigue con P6 cuando termine P5».

### 2026-12-15 09:04 · Claude Code · RESULTADO

Encargo 02, P5 (destinos sin cobro): diez fichas, el máximo: dos preprints, cuatro revistas
colombianas y cuatro de fuera. Van cuarenta y seis. Evidencia: `bibliografia/INDICE.md`,
`bibliografia/referencias.bib` y `bibliografia/fichas/*2026destino.md`, con las mismas cuarenta y
seis claves. Cotejado con una segunda lectura de la página oficial: Biomédica no admite trabajos ya
aparecidos como preprint; ni Biomédica ni la Revista Colombiana de Estadística cobran; arXiv pide aval
para el primer envío. Los demás datos de P5 se leyeron una sola vez. Sin confirmar el cobro: Revista
de Salud Pública (UNAL) y varias revistas internacionales de suscripción que no abrieron. Sigue P6.

### 2026-12-15 09:11 · Claude Code · RESULTADO

Encargo 02, P6 (V Congreso Colombiano de Estadística): una ficha, `cce2027congreso`. El resumen se
envía a más tardar el 2027-02-05; la fecha se leyó dos veces, por separado, en la página oficial. La
sede y las fechas que ya estaban anotadas son correctas. Por confirmar: formato del resumen y si un
estudiante de pregrado puede presentar.

### 2026-12-15 09:11 · Claude Code · HECHO

Encargo 02 completo: 47 fichas (6, 10, 10, 10, 10 y 1). Evidencia: `docs/ESTADO_DEL_ARTE.md`,
`docs/DESTINOS.md`, `bibliografia/` y `docs/encargos/2026-12-15_bibliografia_REPORTE.md`. Tablero
actualizado. Sin comprobar: casi todas las cifras y ecuaciones se leyeron una vez, en versión web, y
ninguna se cotejó con el PDF. Necesita: la revisión de JuanEs, su palabra para el commit y la
decisión 1.

### 2026-12-15 09:11 · Claude Code · PREGUNTA

`AGENTS.md` dice que la fecha límite de resúmenes está por confirmar, y ya se conoce (2027-02-05). El
encargo no permite tocar ese archivo. ¿JuanEs autoriza corregirlo?

### 2026-12-15 09:26 · JuanEs · DECISIÓN

«Yo mismo realizo el commit y encárgate de la corrección a AGENTS.md». Responde a la PREGUNTA de las
09:11. También pidió que un testigo verificara cinco referencias al azar. Evidencia: `AGENTS.md`, con
la fecha límite de resúmenes (2027-02-05).

### 2026-12-15 09:26 · Claude Code, subagente testigo · RESULTADO

Cinco referencias al azar de 47: las cinco existen y las cinco necesitan correcciones antes de
citarse. Evidencia: `docs/encargos/2026-12-15_bibliografia_TESTIGO.md`. Lo más grave está en
`lopez2019forecasts`: el DOI no abre (comprobado aparte, 404), y el texto completo, que sí está en la
página de la revista, trae un modelo solo de humanos con βSI en fracciones. No se ha corregido nada.
Necesita: la palabra de JuanEs para corregir.

### 2026-12-15 09:31 · JuanEs · DECISIÓN

«autorizo, corrige las cinco fichas y los documentos. Coteja cada fuente encargando al subagente
testigo para asegurarnos de la fiabilidad de la bibliografía. Cuando estemos seguros, realizo el
commit».

### 2026-12-15 09:31 · Claude Code · HECHO

Corregidas las cinco fichas que revisó el testigo, y con ellas `referencias.bib`, `INDICE.md`,
`ESTADO_DEL_ARTE.md`, `DESTINOS.md` y el reporte del encargo 02. De López se comprobó aparte el texto
de la revista, y sus R₀ se recalcularon con B/(μ + θ): coinciden. Sigue la revisión de las otras 42
fuentes por tandas: P2 (10), P3 (8), P1 (5), P4 (9) y P5 con P6 (10).

### 2026-12-15 09:50 · Claude Code, subagente testigo · RESULTADO

Revisadas las diez fuentes de P2: todas existen y ninguna tiene cifras mal copiadas; siete
necesitaban correcciones, ya aplicadas en fichas, `.bib` y documentos. Evidencia:
`docs/encargos/2026-12-15_bibliografia_TESTIGO_P2.md`. Aviso para las decisiones 1 y 7: entre 1999 y
2010, solo 2801 de 628 016 casos del SIVIGILA (0,45 %) fueron en municipios sobre 1800 m. Es un dato
de Padilla y otros citado en `ruiz2016presencia`, comprobado allí pero no en el original. Sigue P3.

### 2026-12-15 10:10 · Claude Code, subagente testigo · RESULTADO

Revisadas las ocho fuentes pendientes de P3: todas existen y no hay cifras mal copiadas. Siete
necesitaban correcciones, ya aplicadas; de `raue2009profile` solo se confirmó la referencia, porque la
revista no dejó leer el texto. Evidencia: `docs/encargos/2026-12-15_bibliografia_TESTIGO_P3.md`, que
además trae las fórmulas transcritas. Aviso para las decisiones 5, 8 y 15: con solo casos notificados y
S(0) = N, lo que se estima es el número efectivo β(1 − π)/γ, no R₀. Se comprobó aparte, integrando con
`solve_ivp` los casos semanales de dos juegos de parámetros: la diferencia máxima fue menor que 0,0001
casos. El cálculo no se guardó en el repositorio. Sigue P1.

### 2026-12-15 10:27 · Claude Code, subagente testigo · RESULTADO

Revisadas las cinco fuentes pendientes de P1: todas existen, sin retractaciones registradas.
Correcciones aplicadas. Evidencia: `docs/encargos/2026-12-15_bibliografia_TESTIGO_P1.md`. El aviso de
retractación de `becerra2026stochastic` era texto de plantilla. Comprobado aparte: el DOI de Medina y
la errata de β(T) en `ospina2023mobility`. Avisos: `catano2023disturbances` y
`lizarralde2020sensitivity` dan R₀ menor que 1 en Bello, y no conviene usarlos como referencia; el
repositorio de Catano ofrece registros por persona, que nadie descargó (regla 4). Sigue P4.

### 2026-12-15 11:43 · Claude Code, subagente testigo · RESULTADO

Revisadas las nueve fuentes pendientes de P4: todas existen, sin retractaciones registradas.
Correcciones aplicadas. Evidencia: `docs/encargos/2026-12-15_bibliografia_TESTIGO_P4.md`.
`niu2024graybox`, `chen2024practical` y `karami2025comparative` ya salieron en revista (comprobado
aparte en Crossref); de Chen y Karami solo se leyó el preprint. Aviso: la página de PyBADS trae
instrucciones para agentes; no se abrieron ni se siguieron (regla 10). Sigue la última tanda, P5 y P6.

### 2026-12-15 11:55 · Claude Code, subagente testigo · RESULTADO

Revisadas las diez fuentes pendientes de P5 y P6: correcciones aplicadas. Con esto el testigo revisó las
47. Evidencia: `docs/encargos/2026-12-15_bibliografia_TESTIGO_P5P6.md`. Comprobado aparte en sus
páginas: arXiv normalmente no acepta investigación de pregrado ni trabajos de curso; medRxiv pide
supervisión ética también con datos agregados, salvo que ya sean abiertos, y no sube lo que esté en otro
servidor. Sin cotejar: el contenido de Raue, Becerra y Medina, y la versión de revista de Chen y Karami.
Queda listo para el commit de JuanEs.

### 2026-12-15 12:11 · JuanEs · DECISIÓN

Decisión 1: «Elijo para empezar hacer el estudio en Caldas». Falta comprobar, con datos agregados, si
hay casos suficientes en más de una zona: `ospina2023mobility` da unos 1033 en todo el departamento en
2015. Evidencia: `docs/ESTADO_DEL_ARTE.md`, sección 1. Commit del encargo 02 hecho: 880ff30.

### 2026-12-15 14:03 · JuanEs · DECISIÓN

Cerradas las decisiones 2 a 8, con las palabras de JuanEs en «Decisiones tomadas». Actualizados
`docs/MODELO.md` y `docs/DATOS.md`. Precisión anotada en el modelo: de los casos sale primero R_e, y R₀ se
obtiene después, suponiendo la inmunidad previa. Comprobado con `solve_ivp`: con inmunidad de 0, 30 y 50 %
la curva de casos y la de R_e(t) son iguales, y R₀ cambia. El cálculo no se guardó en el repositorio.

### 2026-12-15 14:04 · Claude Code · RESULTADO

Cotejado `raue2009profile` con el PDF que aportó JuanEs (fuera de git). El umbral del perfil va sobre
−2·log L, y la covarianza es 2·H⁻¹. Evidencia: `bibliografia/fichas/raue2009profile.md`.

### 2026-12-15 14:33 · JuanEs · DECISIÓN

Cerradas las decisiones 14, 15 y 16. Con su autorización se pusieron al día tres líneas de `AGENTS.md`:
departamento, eventos y forma de la ecuación. `docs/MODELO.md` ya no tiene pendientes. Sin commit.

### 2026-12-15 14:38 · Claude Code · HECHO

Escrito el borrador del encargo 03 (integrador, ajuste y tamaño mínimo de brote, con datos simulados):
`docs/encargos/2026-12-15_metodo_simulado.md`. Espera la aprobación de JuanEs; no se ha programado nada.
Las decisiones 1 a 8 y 14 a 16 ya tienen commit: 18f59e1.

### 2026-12-15 14:42 · Claude Code · RESULTADO

Encargo 03, pasos 1 y 2 (simulado). Pendiente del error del RK4: 3,94, 3,96 y 3,91 con Re de 1,2, 1,5 y 2,0.
La verosimilitud coincide con SciPy. Con un cuarto de semana el error es menor de 0,1 % en esos tres casos,
pero en la esquina de los límites de búsqueda (Re = 10, 2 días) el integrador se rompe. Evidencia:
`scripts/03_error_rk4.py` y `resultados/simulado/03_resumen.json`, `03_error_rk4.csv` y `03_mapa_paso.csv`. Dos
corridas dieron archivos idénticos. Espera que JuanEs escoja el paso (parada 1).

### 2026-12-15 14:50 · Claude Code · RESULTADO

Encargo 03, paso 3 (simulado, un solo brote de 1053 casos). L-BFGS-B llega al mejor valor en 49 de 50
arranques y Nelder-Mead en 39. **γ casi no se puede estimar:** el intervalo del periodo infeccioso va del
límite de 2 días hasta 17. Con γ libre, el de Re(0) va de 1,21 a 3,00 (el verdadero es 1,5); con γ fijo en su
valor verdadero, de 1,46 a 1,60. Evidencia: `scripts/04_ajuste_prueba.py`, `scripts/ajuste.py` y
`resultados/simulado/04_resumen.json`. Dos corridas dieron lo mismo, salvo los tiempos. Espera a JuanEs
(parada 2).

### 2026-12-15 14:54 · Claude Code · RESULTADO

Corrección a la entrada anterior (encargo 03, paso 3): se afinaron los perfiles y el intervalo de Re(0) con γ
libre va de 1,18 a 3,00, no de 1,21. Lo demás no cambia. Evidencia: `resultados/simulado/04_resumen.json`.

### 2026-12-15 15:11 · Claude Code · AVISO

Está corriendo la prueba completa de tamaños de brote (encargo 03, pasos 4 a 6), comprobado a esta hora.
Comando: `python scripts/05_tamano_brote.py`. El piloto de 4 series por combinación tardó 1,6 minutos.

### 2026-12-15 16:43 · Claude Code · RESULTADO

Encargo 03 terminado (simulado). Con γ fijo en su valor verdadero cumplen los criterios 11 de 12 combinaciones,
de 50 a 2000 casos; con γ libre, 1 de 12. Con γ fijo en un valor errado (4, 7 o 14 días, siendo 5), los
intervalos aciertan el 12, 1 y 0 %. Cuatro ajustes de 3300 no convergieron. Dos corridas completas dieron
archivos idénticos; la primera terminó, aunque el sistema informó código −1. Evidencia:
`docs/encargos/2026-12-15_metodo_simulado_REPORTE.md` y `resultados/simulado/05_resumen.csv`. El piloto está en
`_papelera/`. Espera las decisiones 17, 18 y 19, y el commit de JuanEs.

### 2026-12-15 16:48 · JuanEs · DECISIÓN

Cerradas las decisiones 18 y 19: mínimo de 100 casos por zona y γ fijo en `docs/MODELO.md`, ya cambiado. Escrito el
borrador del encargo 04 (valor de γ y orden entre zonas): `docs/encargos/2026-12-15_gamma_y_orden.md`. Espera su
aprobación; no se ha buscado ni programado nada.

### 2026-12-15 16:52 · JuanEs · DECISIÓN

Aprobado el encargo 04: primero γ fijo y, si no basta, buscar cómo estimarlo. Se agregó la parte C al encargo.
Empieza la parte A con el subagente `bibliografo`.

### 2026-12-15 17:04 · Claude Code, subagente bibliógrafo · RESULTADO

Encargo 04, parte A: ocho fichas nuevas (G1 a G4), 55 en total. Provisional: el tiempo entre contagios publicado va
casi siempre de 15 a 17 días, con una excepción de 30 días a 25 °C. Ninguna fuente da un valor en texto o tabla para
menos de 24,6 °C. Sigue la revisión del testigo. Evidencia: `bibliografia/INDICE.md`.

### 2026-12-15 17:24 · Claude Code, subagente testigo · RESULTADO

Encargo 04, parte A terminada. Las ocho fuentes existen; 33 correcciones aplicadas. Corrige la entrada anterior: los
14,9 y 16,7 días de `choo2026measuring` y los 15 a 17 de `aldstadt2012space` no son medias, y Siraj sí da medias desde
22 °C, en una figura. La única media estimada con casos es la de `guzzetta2018quantifying`, 17,3 días. Comprobado
aparte: con las etapas de Choo, la moda da sus cifras publicadas. Evidencia: `docs/GAMMA.md` y
`docs/encargos/2026-12-15_gamma_TESTIGO.md`. Espera la decisión 17 (parada 1).

### 2026-12-15 17:44 · Claude Code · AVANCE

Encargo 04, parte B: corrida completa de `scripts/06_orden_zonas.py` en marcha, comprobada a esta hora (26 casos, 100
pares, tres γ fijados). El piloto tardaba 7,6 minutos y proyectaba unas 3 horas; se aceleró sin cambiar el método (curvas
idénticas, mismas decisiones en los 312 ajustes) y quedó en 4,4. Proyección: unos 110 minutos. Se agregaron, antes de
correr, los pares en que la zona fresca transmite más.

### 2026-12-15 17:54 · Claude Code · AVANCE

Encargo 04, parte B: a pedido de JuanEs de que demorara menos, se detuvo la corrida anterior y se lanzó otra con la
curva compilada con numba 0.68.1 (instalado solo en `.venv`, anotado en `requirements.txt`). Comprobado: 2000 de 2000
curvas idénticas y piloto idéntico; cada curva es unas 60 veces más rápida.

### 2026-12-15 18:13 · Claude Code · RESULTADO

Encargo 04, parte B terminada (7800 ajustes simulados, 18 sin converger). Con igual tiempo entre contagios, un γ común
cumple los criterios aunque esté mal fijado. Si la zona fresca tarda 23 o 30 días, no: la diferencia falsa va de 58 a
100 %, y el orden puede invertirse. Una sensibilidad con γ común no lo detecta. Evidencia:
`resultados/simulado/06_resumen.csv` y `docs/encargos/2026-12-15_gamma_y_orden_REPORTE.md`. Espera: si se hace la parte C y con
qué criterios (parada 2). Nota: las dos entradas anteriores dicen «AVANCE», que no es un tipo de esta torre; léanse como
HECHO.

### 2026-12-15 18:45 · Claude Code · RESULTADO

Encargo 04 terminado. La parte B, corrida dos veces, dio archivos idénticos. Parte C (un γ por zona con información previa,
2600 pares simulados, 17 sin converger): cumple los tres criterios en los 26 casos. Diferencia falsa, 3 % como máximo;
ninguna al revés. Detecta poco: entre 1,5 y 1,8, del 0 al 93 % según el tiempo verdadero. Evidencia:
`resultados/simulado/07_resumen.csv` y `docs/encargos/2026-12-15_gamma_y_orden_REPORTE.md`. Espera: si pasa a ser el análisis
principal, lo que cambiaría `docs/MODELO.md` y la decisión 17.

### 2026-12-15 18:52 · Claude Code · DECISIÓN

JuanEs aprobó que el análisis principal use un γ por zona con información previa. `docs/MODELO.md` cambiado: ecuaciones 8 (ajuste
penalizado) y 9 (velocidad de crecimiento), qué se reporta y límites. Los rangos se revisan con la temperatura de cada
zona antes de ver los casos. Falta la zona alta. Sigue: `docs/REGLA_DE_DECISION.md`.

### 2026-12-15 19:13 · Claude Code · RESULTADO

Velocidad de crecimiento probada con 2600 pares simulados (17 sin converger). **No cumple en todos los casos:** 22 de 26. En 4 el
intervalo acierta entre 86 y 89 %, y se pedía 90 %. En conjunto acierta cerca del 94 %, y al juntar los casos con los mismos valores
verdaderos ningún grupo baja de 90 %. Diferencias falsas: 8 y 9 %. Por eso el borrador de `docs/REGLA_DE_DECISION.md` pide un límite
más alto para la velocidad (6,63). Evidencia: `resultados/simulado/08_resumen.csv` y `08_pares.csv`. Espera: que JuanEs apruebe o
cambie la regla.

### 2026-12-15 19:17 · Claude Code · DECISIÓN

JuanEs aprobó `docs/REGLA_DE_DECISION.md` como está, antes de descargar datos. Falta su commit. Después sigue el encargo de datos.

### 2026-12-15 19:24 · Claude Code · HECHO

Regla de decisión con commit (303601c), antes de descargar datos. Escrito el borrador del encargo 05,
`docs/encargos/2026-12-15_datos.md`: zonas y γ primero, programas con casos inventados después, y casos reales al final.
Espera: que JuanEs lo apruebe.

### 2026-12-15 19:31 · Claude Code · RESULTADO

Encargo 05, parte A, a medias. Los 27 municipios tienen altitud y zona (`resultados/altitud_municipios.csv`): tres modelos de
elevación dan la misma zona en todos. No se encontró una tabla oficial de altitudes; cinco fichas de la Gobernación coinciden en
la zona. Falta la población del DANE para pesar la temperatura. Necesita: que JuanEs descargue los dos archivos del DANE que dice
`docs/DATOS.md`.

### 2026-12-15 19:36 · Claude Code · RESULTADO

Encargo 05, parte A terminada. Temperatura por zona, pesada por población: baja 27,6 °C, media 19,5 y alta 16,7. Población en
2015: 99 605, 416 434 y 468 321. Propuesta de γ: baja sin cambio; media, de 18 a 45 días en vez de 15 a 35; alta, no
ajustarla. Evidencia: `resultados/zonas_previa_gamma.json`, `resultados/poblacion_zona.csv` y `docs/GAMMA.md`. Espera: decisión de
JuanEs (parada 1).

### 2026-12-15 20:43 · Claude Code · HECHO

Rangos de γ de las zonas baja y media escritos en `docs/MODELO.md`. La prueba con esos rangos (`scripts/11_rangos_caldas.py`) se
detuvo hacia las 20:30 por falta de memoria, sin resultados. JuanEs pidió guardar el avance y relanzarla con 4 procesos: corriendo,
comprobado a esta hora. El avance queda en `datos/procesados/11_parcial.jsonl`; si se corta, se lanza el mismo comando.

### 2026-12-15 20:54 · Claude Code · HECHO

JuanEs preguntó si la prueba podía demorar mucho menos. Se compiló el cálculo completo del ajuste (`scripts/rapido.py`) y se relanzó
`scripts/11_rangos_caldas.py` desde cero con 4 procesos: corriendo, comprobado a esta hora. En 60 tareas comparadas con la versión
anterior, diferencias de millonésimas en Re(0) y ninguna decisión distinta. Lo calculado antes quedó en `_papelera/encargo05_prueba/`.

### 2026-12-15 21:19 · Claude Code · RESULTADO

Prueba con los rangos de Caldas terminada (3600 pares simulados por cantidad, 21 sin converger, 23 minutos). Rₑ(0): 36 de 36 casos
cumplen. Velocidad: 32 de 36; en 4 el intervalo acierta entre 86 y 89 %, y se pedía 90 %. El límite de 6,63, probado con series
nuevas, da como máximo 4 % de diferencias falsas. Las 880 tareas hechas con la versión lenta dan las mismas decisiones.
A pedido de JuanEs: `scripts/replicar.py` (7 de 7 pruebas coinciden) e instrucciones de réplica en `README.md`. Evidencia:
`resultados/simulado/11_resumen.json`. Parada 1 del encargo 05 cerrada.

### 2026-12-15 21:47 · Claude Code · RESULTADO

Encargo 05, parte B: `01_agregar.py` y `09_elegir_brote.py` pasan 23 de 23 pruebas con registros inventados. Con el brote cortado en el
20 % del pico, el límite de 1000 infectados iniciales hace que el intervalo de Rₑ(0) en la zona media acierte el 71,6 % (se pedía 90 %).
Con un límite del 10 % de la población acierta el 96,2 %, y cumplen 64 de 72 casos. Evidencia: `resultados/simulado/12_resumen.json`.

### 2026-12-15 21:47 · Claude Code · PREGUNTA

Parada 2. JuanEs decide: (1) subir el límite de infectados iniciales al 10 % de la población; (2) contar probables y confirmados, sin
descartados ni errores de digitación, como el INS; (3) si acepta que el archivo traiga `cer_def` (número del certificado de
defunción), sin leerla. Detalle: `docs/encargos/2026-12-15_datos_REPORTE.md`.

### 2026-12-15 21:51 · JuanEs (anotado por Claude Code) · DECISIÓN

«apruebo las tres decisiones». Responde a la PREGUNTA de la parada 2. Se decidió antes de descargar o ver casos reales. El límite nuevo de
infectados iniciales se aplica en el encargo 06; `scripts/ajuste.py` no cambia, para que las pruebas anteriores se puedan repetir.

### 2026-12-15 23:14 · Claude Code · RESULTADO

JuanEs descargó los 38 archivos, completos. Primer conteo: el 28 % de Caldas quedó fuera por un error de `01_agregar.py`, que no leía los días
escritos con una cifra. Corregido, con una prueba nueva (24 de 24 pasan). Segundo conteo: 10 777 contados y 542 sin municipio, de 11 319.
En 2019, 2022 y 2024 coincide con el INS. No se ha corrido `09_elegir_brote.py` con datos reales.

### 2026-12-15 23:14 · Claude Code · PREGUNTA

En el archivo de 2013 la fecha de inicio de síntomas no es creíble (`resultados/calidad_fechas.csv`). JuanEs decide, antes de ver los brotes: usar
la columna `semana` solo en ese archivo, o dejar 2013 sin dato. Se conocen los totales por año, no las curvas ni los brotes.

### 2026-12-15 23:22 · JuanEs (anotado por Claude Code) · DECISIÓN

«apruebo usar la columna semana solo para 2013». Responde a la última PREGUNTA. Razón: la fecha de síntomas de ese archivo no es creíble
(`resultados/calidad_fechas.csv`). Tomada antes de ver las curvas o los brotes. Pendiente: la frase en el manuscrito.

### 2026-12-15 23:34 · Claude Code · RESULTADO

`scripts/09_elegir_brote.py`, corrido una vez después del commit 1a2e671: 24 brotes, 2 cumplen. Elegido: 2024-03-03 a 2024-12-08, 41 semanas,
358 casos en la zona baja y 1971 en la media. Evidencia: `resultados/brotes_candidatos.csv`.

### 2026-12-15 23:34 · Claude Code · PREGUNTA

Parada 3. La interpretación de que un pico pegado a otro mayor es parte de él influyó: sin ella ganaría una ventana de septiembre de 2023 a
julio de 2025. Se fijó antes de descargar los casos. JuanEs decide si la mantiene. No se ha ajustado nada.

### 2026-12-15 23:37 · JuanEs (anotado por Claude Code) · DECISIÓN

«apruebo el brote de 2024 y mantener la interpretación». Cierra la parada 3 y el encargo 05. Claude Code escribió el borrador del encargo 06
(`docs/encargos/2026-12-15_ajuste.md`), por aprobar. No se ha ajustado nada.

### 2026-12-16 00:09 · Claude Code · RESULTADO

JuanEs: «apruebo el encargo 06, empieza la parte A». Programa de ajuste probado con casos simulados del tamaño del brote de 2024: los intervalos
aciertan del 94 al 99 % en conjunto, pero en 7 de 36 casos entre 86 y 89 %. Las diferencias falsas de Rₑ(0) llegan al 16 % si en la zona media
pasan 40 días entre contagios (se pedía 10 %). Evidencia: `resultados/simulado/13_resumen.json`.

### 2026-12-16 00:09 · Claude Code · AVISO

La prueba de la regla «90 % de las semanas dentro del rango» aceptó todos los brotes simulados con dos picos. Pasarla no demuestra que el SIR
describa el brote. La regla no se cambia; se propone reportar además la autocorrelación de los residuos, con límites fijados antes del ajuste
real. Evidencia: `resultados/simulado/13_bondad_resumen.csv`.

### 2026-12-16 00:15 · Claude Code · RESULTADO

Ajuste real del brote de 2024, corrido una vez después del commit df61b3c. Rₑ(0): 1,58 (1,34 a 1,97) en la zona media y 1,19 (1,07 a 1,33) en la
baja. Velocidad: 0,153 y 0,077 por semana. Según la regla los ajustes son válidos y hay diferencia en las dos cantidades. Evidencia:
`resultados/ajuste_2024.json` y `resultados/comparacion_2024.json`.

### 2026-12-16 00:15 · Claude Code · AVISO

El modelo no sigue la forma del brote: la autocorrelación de los residuos es 0,619 en la zona media y 0,451 en la baja, mayor que en todos los
brotes simulados de una ola. La diferencia entre zonas no debe presentarse como firme. Falta la parte C.

### 2026-12-16 00:18 · Claude Code · RESULTADO

Encargo 06, parte C. Con el corte en el 30 % del pico no hay diferencia entre zonas: sube Q 2,45 por Rₑ(0) y 0,34 por la velocidad. Según la sección 5
de la regla, la diferencia del resultado principal **no es firme**. Se mantiene con el corte del 10 %, con Poisson y con el mismo γ en las dos
zonas. Evidencia: `resultados/apoyo_2024.csv`. Nota: el commit 0c23ab0 dice «Encargo 05, parte B», pero es la parte B del encargo 06.

### 2026-12-16 00:32 · JuanEs (anotado por Claude Code) · DECISIÓN

«apruebo la conclusión, lanza al testigo». Cierra la parada 3 del encargo 06. El testigo escribe en `docs/encargos/2026-12-15_ajuste_TESTIGO.md`.

### 2026-12-16 01:17 · Claude Code · RESULTADO

El testigo revisó el encargo 06: la conclusión se sostiene, con correcciones, y sin hallazgos graves. Se le negó el permiso para guardar su informe;
JuanEs: «autorizo, guarda el informe del testigo y haz las correcciones». Sus cuatro hallazgos medios se confirmaron con
`scripts/15_revision_testigo.py`: basta quitar la última semana para que la velocidad deje de ser «diferencia», y con tiempos entre contagios en los
extremos de los rangos Rₑ(0) da hasta 80 % de diferencias falsas. Evidencia: `resultados/revision_2024.csv` y `resultados/simulado/15_*`.

### 2026-12-16 01:17 · Claude Code · AVISO

Corrige la entrada sobre la parte C: con Poisson la diferencia aparece, pero ese ajuste no es válido en la zona media (56 % de las semanas dentro), así
que no la apoya. El límite de infectados iniciales del 10 % está en esta torre y en el programa, no en `docs/MODELO.md`: falta que JuanEs decida si
se anota allí.

### 2026-12-16 01:21 · Claude Code · AVISO

El INS sí tiene condiciones de uso para su sitio web, y limitan copiar, utilizar y publicar la información sin permiso. No se sabe si se aplican a los
microdatos del SIVIGILA (detalle y enlace en `docs/DATOS.md`). El repositorio de GitHub ya tiene tablas agregadas por zona y semana. Quedaron
los borradores del resumen del congreso y de la consulta al INS en `manuscrito/`. No se envió nada.

### 2026-12-16 01:34 · Claude Code · HECHO

Borrador 1 del manuscrito en `manuscrito/manuscrito.md`, con `scripts/16_revisar_manuscrito.py`, que coteja sus cifras con `resultados/` y sus citas
con el `.bib`. Corrige un error del resumen del congreso: decía que la zona alta no se ajustó por tener pocos casos. Tuvo 166, más que el mínimo de
100; no se ajustó por su temperatura, decidido antes de ver los casos. Sin comprobar: las fuentes citadas se leyeron en la web y falta cotejarlas
con el PDF. No se envió nada.

### 2026-12-16 08:48 · Claude Code · HECHO

Artículo en LaTeX, en inglés (normal y versión ciega) y en español, en `manuscrito/latex/`. Las 51 cifras coinciden con `resultados/` en los dos idiomas.
**Sin compilar:** no hay LaTeX, y se negó el permiso para un paso que incluía usar el compilador Tectonic y buscar la plantilla oficial. El estilo es
propio. Cuadernos `01_experimentacion` y `02_generacion`, ejecutados completos. Verificación de los encargos en `docs/VERIFICACION_ENCARGOS.md`: 28 de
29 puntos se cumplen. El borrador en Markdown se movió a `_papelera/manuscrito_borrador1.md`. En `.venv` se instalaron ipykernel, nbclient y nbformat, y
también pymupdf, que no se usó.

### 2026-12-16 09:16 · Claude Code · HECHO

JuanEs: «Autorizo» (descomprimir Tectonic en `.venv` y compilar). Los tres artículos compilan sin errores: 13 páginas cada uno, en `manuscrito/latex/`.
Al verlos se corrigieron el signo «¿» y el símbolo de grados, que salían cambiados, una tabla que se salía del margen, los espacios y los enlaces de las
referencias. El contenido y las cifras no cambiaron (51 de 51 en los dos idiomas).

### 2026-12-16 09:22 · Claude Code · HECHO

JuanEs: «autorizo, agrega los dos datos a MODELO.md». Agregados el límite de $I(0)$, 10 % de la población de la zona, y los escenarios de inmunidad
previa, 0, 30 y 50 %. Los dos estaban decididos desde el 2026-12-15 y el programa ya los usaba: no cambia ninguna ecuación ni ningún resultado.
