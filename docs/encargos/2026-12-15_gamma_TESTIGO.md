# Testigo · Encargo 04, parte A: ocho fuentes sobre el tiempo entre contagios y γ

Fecha: 2026-12-15 · De: subagente `testigo` (no participó en la búsqueda) · Para: JuanEs
Revisado: ocho fuentes en `bibliografia/referencias.bib` y sus fichas, contra el texto original.

## Veredicto

Las ocho existen, sus DOI llevan al trabajo correcto y ninguna tiene corrección ni retractación. Las cifras están bien
copiadas. El problema está en **qué mide cada una**: de los valores de «15 a 17 días», varios son modas (el valor más
frecuente) y no medias. En un SIR, 1/γ es una media, así que no se pueden mezclar.

| Clave | Veredicto | Lo que más pesa |
|-|-|-|
| `choo2026measuring` | Con correcciones (**importantes**) | Los 14,9 y 16,7 días son promedios de modas, no medias. Su fórmula de temperatura no es la de Chan. Tailandia va de 18 a 29 °C |
| `siraj2017temperature` | Con correcciones (**importantes**) | Sí hay valores por debajo de 25 °C, en la figura 2B. Y muestra que el intervalo exponencial, el del SIR, aproxima peor |
| `subramanian2020predicting` | Con correcciones (**importantes**) | El texto principal sí da el valor: γ = 1/17 por día. La ficha decía que no |
| `chan2012incubation` | Con correcciones | La fórmula del bibliógrafo es correcta; la diferencia es redondeo. Falta que el efecto de la temperatura se reduce a la mitad sin los datos censurados |
| `aldstadt2012space` | Con correcciones | Los 15 a 17 días están bien. El texto completo es abierto y resuelve la duda de la fecha |
| `guzzetta2018quantifying` | Se puede creer, con añadidos | 17,3 días es la única **media estimada con casos**. Falta el número de artículo: 2837 |
| `park2019practical` | **Se puede creer** | La fórmula es exactamente la ecuación 6 |
| `pandey2013comparing` | Se puede creer, solo lo del resumen | Los R₀ de 1,57 y 1,10 siguen sin confirmar |

## Qué cambia para la decisión 17 y para usar el mismo γ en todas las zonas

1. **Medias y modas.** Son medias: Guzzetta (17,3) y Siraj (30 a 25 °C). Son modas o se parecen a una: Aldstadt (15 a 17), Siraj (16) y
   Choo (14,9 y 16,7). Subramanian (17) es otra cosa: incubación más síntomas en la persona. La coincidencia en «15 a 17» es en parte aparente.
2. **El tiempo es más largo donde hace menos calor en las dos fuentes que lo calculan**, pero no coinciden en cuánto. De 28 a 22 °C, la media de
   Siraj sube de 23 a 40 días (figura 2B) y la de Choo, recalculada por mí con su código, de 17 a 22.
3. **Siraj probablemente exagera en el frío (deducción mía).** Suma la incubación completa en el mosquito sin descontar los mosquitos que mueren
   antes. Al descontarlos, mi cálculo da 32 días a 22 °C en vez de 40, y 22 en vez de 23 a 28 °C. La diferencia se reduce, pero no desaparece.
4. **El SIR baja R aunque 1/γ sea la media correcta (cálculo mío con la ecuación de Park).** Con κ = 0,2, parecido al que sale de las etapas de
   Siraj, un R real de 1,5 se ve como 1,42, y uno de 2 como 1,74. Vale para la subida del brote, no para la curva completa.
5. **Un mismo γ puede crear una diferencia falsa (cálculo mío).** Dos zonas con R = 1,5 y tiempos de 17 y 30 días, ajustadas con 16 días, darían
   1,40 y 1,23. La parte B del encargo es necesaria.
6. No hay en estas fuentes un valor medido con casos a una temperatura conocida por debajo de 25 °C.

## 1. Comprobado, y cómo

### Para todas
- **DOI:** los ocho responden en doi.org y redirigen a la revista correcta. Los siete enlaces del `.bib` abren y llevan al trabajo (Pandey no tiene enlace).
- **Datos de publicación:** autores, año, título, revista, volumen, número y páginas, comparados entre el `.bib`, la ficha y Crossref. Coinciden, salvo
  el número de artículo de Guzzetta, que faltaba. Ninguna de las ocho es un preprint sin publicar; de Park se leyó el preprint y la entrada ya cita la revista.
- **Correcciones y retractaciones:** ninguna en Crossref ni en OpenAlex. Siraj (2017-07-31) y Choo (2026-01-29) tienen un registro de «New version» que
  apunta a su mismo DOI; no es una corrección.
- **Texto leído:** Siraj, Chan y Choo en la página de PLOS (Choo también en XML, con su suplemento en Word y su código); Guzzetta en XML; Aldstadt y Subramanian en
  PubMed Central; Park en bioRxiv; de Pandey, el resumen en Europe PMC y PubMed.
- **Cálculos míos:** script fuera del repositorio, con el Python de `.venv`. Corrido dos veces, dio exactamente lo mismo.

### Cifras que coinciden
- **Siraj:** «mean generation interval halved from 30 to 15 days with a change in temperature from 25 to 35°C». Moda de «approximately 16 days at 28–32°C».
  Es de contagio a contagio. Las cuatro etapas, 5,97 y 1,64, 0,115 por día, 1000 muestras, 1950 a 2000 y 2040 a 2060. Reconstruí su media con las etapas: 28,2 días a 25 °C.
- **Guzzetta:** 17,3 días (16,7 a 18,0), **estimado** por MCMC con una gamma de dos parámetros y previas uniformes, no supuesto. El intervalo es de la media («average
  generation time»). 17,7 y 16,9; 15 a 19 días de Sanches y Massad; 3413, 646 y 935; 70,4 %. No da temperatura: solo «colder temperatures compared to the rest of Brazil».
- **Aldstadt:** 15 a 17 días, 2 a 5 días, 32 a 34 días, 200 m y 262 pacientes.
- **Chan:** 15 (10 a 20) y 6,5 (4,8 a 8,8) días; 5 a 33 y 2,4 a 15; 4,7 a 6,5 entre modelos; 5,9 y 3,4 a 10; 146 y 204 observaciones; 8 y 35 estudios; 140 y 6;
  16,4 a 35,0 °C, mediana de 26,5; 92 temperaturas tomadas de promedios climáticos.
- **Tabla de la ficha de Chan:** las tres columnas están bien calculadas. La recalculé entera, con la función de Brière de `huber2018seasonal`.
- **Choo:** 14,9 y 16,7; 0,66 y 2,49; 11,5 y 8; 13 a 18; 10; 75,0 y 48,0 %; 24,6 a 30,0 °C. Están bien copiadas, pero no significan lo que dice la ficha.
- **Subramanian:** R₀ de 1,79 a 2,09 y de 0,31 a 0,52; 4 a 10 y 2 a 7 días; binomial negativa; γ fijo y perfil en la figura S9.
- **Park:** las tres fórmulas, la definición de tiempo entre contagios y el orden de los extremos.
- **Pandey:** el resumen dice que el SIR fue «substantially better» y que incluir el mosquito «may not be necessary» **para algunas poblaciones**. La ficha lo dice así.
- **Conversiones a γ por semana:** 0,23, 0,47, 0,40, 0,41, 0,47 y 0,42 están bien calculadas.

### Dudas de las fichas que quedan resueltas

| Ficha | Duda | Respuesta | Dónde |
|-|-|-|-|
| Siraj | ¿La espera hasta la picadura es una etapa? | No hay etapa aparte. El paso del mosquito a la persona es la vida que le queda al mosquito (unos 9 días). La tasa de picadura solo entra en R₀ | Métodos |
| Siraj | ¿Valores por debajo de 25 °C? | En la figura 2B, desde 22 °C. No están en texto ni en tabla del artículo | Figura 2B |
| Siraj | ¿Qué es el «parámetro de escala»? | La media del logaritmo del tiempo. Su figura 2A da unos 13 días a 25 °C: usaron los coeficientes redondeados de Chan | Figura 2A |
| Chan | ¿Cuál es la fórmula? | La del bibliógrafo. Tabla 1: μ(X) = e^(βX) y τ es la «precision» | Tablas 1 y 2 |
| Chan | ¿Por qué da 13,0 y 5,8, y no 15 y 6,5? | Por el redondeo a un decimal, dentro de una doble exponencial. No es por centrar la temperatura: el coeficiente publicado ya viene corregido | Ver la sección 4 |
| Choo | ¿El signo de la temperatura? | La tabla 1 está impresa al revés. El código usa `sM <- 1/(b0-b1*t)`: el tiempo baja con el calor | Código y figura 1 |
| Choo | ¿Las varianzas? | Son la variación **entre días**, no entre contagios. La ficha acertó | Código |
| Choo | ¿Por qué 10 días y no 12? | 10 es la moda; la media es 12,3 | Código |
| Aldstadt | ¿Qué fecha usan? | «The reported date of onset of symptoms». Es de síntoma a síntoma | Métodos |
| Subramanian | ¿Qué valor de γ? | 1/17 por día, es decir, 0,41 por semana | Métodos |
| Park | ¿La fórmula? | Ecuación 6, leída en la imagen | Sección 3.1 |

## 2. No coincide

### Gravedad alta

**C1. `choo2026measuring`: 14,9 y 16,7 días no son la media del tiempo entre contagios. Son el promedio, entre días, de la moda.**
- El artículo dice «a mean of 14.9 days», pero su código guarda `which.max(w_td)` en una variable comentada como «modal gen time».
- La figura E del suplemento se titula «Mean Generation Time» y sube y baja a saltos de un día, como corresponde a esa moda.
- **Lo reproduje:** con las temperaturas de Tailandia leídas en la figura B, el promedio de la moda da 16,7 y su varianza 2,40 (publicado: 16,7 y 2,49). Las medias de verdad
  darían **18,9 días**. En Singapur, con temperaturas semanales de 2012 a 2024, la moda da 14,95 (publicado: 14,9) y la media, **16,7**.
- El hecho de que sea la moda lo deduzco del código y de esa reproducción; los autores no lo dicen.

Cambios:
- `bibliografia/fichas/choo2026measuring.md`. Donde dice «- **Medias (texto de resultados):** 14,9 días en Singapur y 16,7 días en el norte de Tailandia. En Singapur, la media varió entre 13 y 18 días de 2012 a 2024. Equivalen a γ de 0,47 y 0,42 por semana (conversión propia).», poner «- **14,9 días en Singapur y 16,7 en el norte de Tailandia:** el artículo los llama medias, pero su código promedia la moda de cada día (`which.max`). El testigo los reprodujo así. Las medias, recalculadas por él, son de unos 16,7 y 18,9 días, o γ de 0,42 y 0,37 por semana. El rango de 13 a 18 días de Singapur también es de modas. Son valores calculados con etapas supuestas, no estimados con casos.».
- `bibliografia/fichas/choo2026measuring.md`. Donde dice «- **Valor fijo que usan para comparar:** 10 días.», poner «- **Valor fijo que usan para comparar:** 10 días, que es la moda; la media de esa distribución es de 12,3 días (cálculo del testigo).».
- `bibliografia/fichas/choo2026measuring.md`. Donde dice «Da medias a temperaturas reales, de 24,6 a 30,0 °C, y muestra», poner «Calcula el tiempo entre contagios con temperaturas reales, de 18,0 a 30,0 °C, aunque publica modas y no medias, y muestra».

**C2. `choo2026measuring`: su efecto de la temperatura no es el de Chan, ni el que reconstruyó la ficha.**
- En Chan la media de la gamma es exp(7,9 − 0,21·T). En el código de Choo es 4,3·(7,9 − 0,21·T): una recta, sin la exponencial.
- A 18 °C la primera da 62 días y la segunda 17,7. Por eso Choo cambia mucho menos con el frío. Que sea un descuido de los autores es deducción mía.
- La reconstrucción de la ficha tampoco reproduce las modas: daría 9,9 a 33 °C; el artículo dice 11,5 y el código da 11,3.

Cambios:
- `bibliografia/fichas/choo2026measuring.md`. Donde dice «| Incubación extrínseca, según la temperatura | Gamma(forma 4,3, tasa 7,9 − 0,21·T), con T en °C |», poner «| Incubación extrínseca, según la temperatura | La tabla dice Gamma(forma 4,3, tasa 7,9 − 0,21·T); el código usa tasa 1/(7,9 − 0,21·T), con media 4,3·(7,9 − 0,21·T) días y T en °C |».
- `bibliografia/fichas/choo2026measuring.md`. Donde dice «Si la expresión es el logaritmo de la media, exp(7,9 − 0,21·T) da 14 días a 25 °C y 7,5 a 28 °C. Sumada a las otras etapas a 28 °C da unos 15,5 días, cerca de los 14,9 publicados (deducción y cálculo propios, a mano).», poner «Resuelto por el testigo con el código de los autores: la tasa es el inverso, 1/(7,9 − 0,21·T), y la media, 4,3·(7,9 − 0,21·T): 11,4 días a 25 °C y 8,7 a 28 °C. No es la fórmula de `chan2012incubation`, cuya media es exp(7,9 − 0,21·T), y se aparta mucho de ella en el frío: 17,7 días frente a 62 a 18 °C.».

**C3. `choo2026measuring`: sí usa temperaturas por debajo de 24,6 °C.**
- «The Northern Thailand temperature dataset had the widest temperature range of 18.0°C – 29.0°C». La media es de unos 25,4 °C (leída por mí en la figura B).
- Afecta a la frase de la torre «Ninguna fuente da un valor en texto o tabla para menos de 24,6 °C». Sigue siendo cierto que ninguna da un valor **a una temperatura fija** más baja, en texto o tabla.

Cambios:
- `bibliografia/fichas/choo2026measuring.md`. Donde dice «Las del norte de Tailandia no aparecen en lo leído.», poner «Norte de Tailandia, de 18,0 a 29,0 °C (texto), con media de unos 25,4 °C (leída en la figura B del suplemento por el testigo).».
- `bibliografia/fichas/choo2026measuring.md`. Donde dice «- **Temperaturas de 1000 a 2000 m en Colombia:** no. Por debajo de 24,6 °C habría que extrapolar.», poner «- **Temperaturas de 1000 a 2000 m en Colombia:** el rango de Tailandia llega a 18,0 °C, pero solo publican el promedio de los 200 días. Con su código, el testigo obtiene medias de 22 días a 22 °C y 24 a 20 °C; arrastran la fórmula sin exponencial, así que no conviene usarlas solas.».
- En la torre no propongo cambiar la entrada de la bitácora: conviene aclararlo en una entrada nueva.

**R1. `subramanian2020predicting`: el valor de γ sí está en el texto principal.**
- «we fixed the recovery rate γ to be 1/17, assuming an exponentially distributed duration of infection with mean of 17 days».
- También explican qué representa: «the infected stage served as a proxy for the exposed and infected human compartments in a vector model», suponiendo que el mosquito se equilibra rápido. No es el tiempo entre contagios.
- El manuscrito de la NSF que leyó el bibliógrafo no trae el «1/17»; la versión de la revista, sí.

Cambios:
- `bibliografia/fichas/subramanian2020predicting.md`. Donde dice «- **Valor numérico:** no aparece en el texto principal. Si se suman los dos límites, 10 + 7 = 17 días, o γ = 0,41 por semana (deducción). **Por confirmar en el suplemento.**», poner «- **Valor numérico:** γ = 1/17 por día, o 0,41 por semana, con duración exponencial de media 17 días (métodos de la versión de la revista, PMC7328382, leída por el testigo).».
- `bibliografia/fichas/subramanian2020predicting.md`. Donde dice «El texto no lo presenta como tiempo entre contagios, y no cuenta al mosquito. Que se parezca a los 15 a 17 días de ese tiempo puede ser coincidencia o intención: no lo dice.», poner «Junta la incubación y los síntomas en la persona, en un solo compartimento, y supone que el mosquito se equilibra rápido con las personas. No es el tiempo entre contagios: que se parezca a los 15 a 17 días es coincidencia de números, no un dato que los respalde.».

**S1. `siraj2017temperature`: hay valores por debajo de 25 °C, en la figura 2B.**
- Leí la línea de la media en la imagen (error aproximado de medio día): 22 °C, 40; 23 °C, 35; 24 °C, 31,5; 25 °C, 28,7; 28 °C, 23,3; 30 °C, 21,1; 32 °C, 19,1; 35 °C, 14,8.
- El «30 a 25 °C» del texto es un redondeo: en la figura es casi 29. A 30 °C la mediana es de 19 días y la moda, de unos 16: la media es 5 días mayor que la moda.

Cambios:
- `bibliografia/fichas/siraj2017temperature.md`. Donde dice «- **Otras temperaturas:** solo en la figura 2B. Por confirmar.», poner «- **Otras temperaturas (media, leída en la figura 2B por el testigo, con error de medio día):** 22 °C, 40 días; 23 °C, 35; 24 °C, 31,5; 25 °C, 28,7; 28 °C, 23,3; 30 °C, 21,1; 32 °C, 19,1; 35 °C, 14,8.».
- `bibliografia/fichas/siraj2017temperature.md`. Donde dice «el texto no da valores por debajo de 25 °C. Habría que leerlos en la figura o recalcularlos con su código.», poner «la figura 2B empieza en 22 °C, con una media de unos 40 días. Por debajo no hay valores. Suma la incubación completa sin descontar los mosquitos que mueren antes; al descontarlos, el testigo calcula unos 32 días a 22 °C (deducción).».

### Gravedad media

**S2. `siraj2017temperature`: la ficha omite que el intervalo exponencial, el del SIR, es la peor aproximación.**
- «A fixed-length generation interval yielded a consistently better approximation [...] than did an exponentially distributed generation interval». Probaron justamente una media de 16 días, fija y según la temperatura.
- También omite que con variación de 8 °C entre el día y la noche la media se acorta.

Cambio:
- `bibliografia/fichas/siraj2017temperature.md`. Donde dice «- **Dispersión:** no hay desviación ni intervalo en el texto.», poner «- **Dispersión:** no hay desviación ni intervalo en el texto. Con sus etapas, el testigo calcula κ de 0,14 a 0,21 entre 22 y 30 °C, muy lejos del κ = 1 del SIR. Los autores hallan que un intervalo fijo aproxima mejor la velocidad de crecimiento que uno exponencial, con media de 16 días o según la temperatura (figura 5). Con 8 °C de variación diaria, la media se acorta.».

**S3. `siraj2017temperature`: dos dudas ya tienen respuesta.**
- `bibliografia/fichas/siraj2017temperature.md`. Donde dice «el extracto no deja claro si entra como etapa aparte. Por confirmar.», poner «no es una etapa aparte. El paso del mosquito a la persona es la vida que le queda al mosquito (unos 9 días por debajo de 30 °C) y la tasa de picadura solo entra en R₀.».
- `bibliografia/fichas/siraj2017temperature.md`. Donde dice «no puede ser la mediana en días: a 25 °C daría 2,5 días, y la fuente original da una media de 15.», poner «es la media del logaritmo del tiempo, y 4,9 es la precisión (tabla 1 de Chan). Con esos coeficientes redondeados da 13 días a 25 °C, como su figura 2A, y no los 15 publicados por Chan.».

**H1. `chan2012incubation`: la fórmula es correcta, pero los coeficientes redondeados dan valores demasiado bajos.**
- Solo por el redondeo, la media a 25 °C puede ir de 9 a 21 días, y a 30 °C de 4,3 a 8,3.
- Con 2,893 y −0,0774, que se redondean a 2,9 y −0,08, salen exactamente 15 y 6,5, y los intervalos de 5,6 a 33 y de 2,4 a 14.
- En el frío importa más: 98 días a 18 °C en vez de 82.

Cambios:
- `bibliografia/fichas/chan2012incubation.md`. Donde dice «### Fórmula, reconstruida (por confirmar con la tabla 2)», poner «### Fórmula, confirmada por el testigo con las tablas 1 y 2».
- `bibliografia/fichas/chan2012incubation.md`. Donde dice «Cálculo propio, hecho a mano: **hay que recalcularlo con un script antes de usarlo.**», poner «Recalculado con un script por el testigo, con los coeficientes redondeados de la tabla 2. La diferencia con lo publicado es por ese redondeo: con 2,893 y −0,0774 salen 15 y 6,5 días, y la columna lognormal sería de 98, 39, 15, 8,7 y 6,5 días. Por debajo de 25 °C, tómese como extrapolación muy incierta.».
- `bibliografia/fichas/chan2012incubation.md`. Donde dice «`choo2026measuring` usa la versión gamma. Con la lectura que se explica en esa ficha, su media es exp(7,9 − 0,21·T).», poner «La versión gamma de la tabla 2 tiene media exp(7,9 − 0,21·T). `choo2026measuring` toma esos coeficientes, pero sin la exponencial, así que sus tiempos no son los de esta fuente.».

**H2. `chan2012incubation`: falta que el efecto de la temperatura depende de los datos censurados.**
- Sin las observaciones en las que el mosquito nunca contagió, el coeficiente baja de −0,08 a −0,04 (tabla 2, última fila). A 20 °C daría unos 22 días en vez de 43 (cálculo mío, con coeficientes redondeados).
- Los autores prefieren el modelo con todos los datos. Es la mayor duda sobre cuánto más largo es el tiempo en zonas frescas.

Cambio:
- `bibliografia/fichas/chan2012incubation.md`. Donde dice «- Temperatura constante o promedio: los autores dicen que es una simplificación.», poner «- Temperatura constante o promedio: los autores dicen que es una simplificación.<br>- Sin los datos censurados por la derecha, el efecto de la temperatura baja a la mitad (−0,04 en vez de −0,08, tabla 2): unos 22 días a 20 °C en vez de 43 (cálculo del testigo). Los autores prefieren el modelo con todos los datos.».

**A1. `aldstadt2012space`: el texto completo es abierto (PMC4099473) y trae límites que pesan.**
- El valor de 15 a 17 días sale de **14 pares** de casos a menos de 500 m, 13 de ellos a menos de 200 m.
- «very few nearby pairs were observed in the cooler portion of the year»: no informa sobre épocas frescas.
- Citan 18 a 19 días para un brote en Puerto Rico con el mismo método (Aldstadt, 2007; no la abrí).

Cambios:
- `bibliografia/fichas/aldstadt2012space.md`. Donde dice «- **Qué se verificó:** solo el resumen y los datos bibliográficos. El repositorio dice que el texto no está disponible allí.», poner «- **Qué se verificó:** el bibliógrafo, el resumen; el testigo, el manuscrito completo en https://pmc.ncbi.nlm.nih.gov/articles/PMC4099473/ (2026-12-15).».
- `bibliografia/fichas/aldstadt2012space.md`. Donde dice «- La fecha usada para cada caso (síntomas u hospitalización) no está en el resumen: por confirmar.», poner «- La fecha es la de inicio de síntomas. El valor sale de solo 14 pares de casos a menos de 500 m, con muy pocos pares en la época fresca. El mismo método dio 18 a 19 días en Puerto Rico, según los autores.».
- `bibliografia/fichas/aldstadt2012space.md`. Donde dice «- **Temperaturas de 1000 a 2000 m en Colombia:** el resumen no da temperaturas.», poner «- **Temperaturas de 1000 a 2000 m en Colombia:** el artículo no da la temperatura del lugar.».
- `bibliografia/fichas/aldstadt2012space.md`. Donde dice «La media y la dispersión no están en el resumen.», poner «El artículo no da media ni dispersión.».

**G1. `guzzetta2018quantifying`: falta el número de artículo.**
- `bibliografia/fichas/guzzetta2018quantifying.md`. Donde dice «9(1). Número de artículo: por confirmar.», poner «9(1), 2837.».
- `bibliografia/referencias.bib`. Donde dice «  note    = {Numero de articulo por confirmar}», poner «  pages   = {2837}».

### Gravedad baja

- `bibliografia/referencias.bib`. Donde dice «  note    = {Coeficientes de las tablas 2 y 3 sin leer (son imagenes)}», poner «  note    = {Tablas 1 a 3 leidas en las imagenes de la revista}».
- `bibliografia/referencias.bib`. Donde dice «  url     = {https://digitalcommons.uri.edu/cmb_facpubs/372},», poner «  url     = {https://pmc.ncbi.nlm.nih.gov/articles/PMC4099473/},».
- En esa misma entrada (`aldstadt2012space`), la nota «Verificado solo el resumen» ya no es cierta: poner «Leido el manuscrito de autor en PubMed Central». Va a mano porque ese texto está dos veces en el `.bib`; la de `pandey2013comparing` debe quedarse.
- `bibliografia/referencias.bib`. Donde dice «  url     = {https://par.nsf.gov/biblio/10162243/media/xml}», poner «  url     = {https://pmc.ncbi.nlm.nih.gov/articles/PMC7328382/}».
- `bibliografia/referencias.bib`. Donde dice «  author  = {Pandey, A. and Mubayi, A. and Medlock, J.},», poner «  author  = {Pandey, Abhishek and Mubayi, Anuj and Medlock, Jan},».
- `bibliografia/INDICE.md`. Donde dice «prueba de Knox · altitud no lo dice el resumen · G1», poner «prueba de Knox · altitud no · G1».
- `bibliografia/fichas/subramanian2020predicting.md`. Donde dice «- **Ecuaciones:** en el suplemento, sin leer. R₀ = β₀/γ y β(t) = β₀·(1 + ε·sen(ω·t + φ)).», poner «- **Ecuaciones:** R₀ = β₀/γ y β(t) = β₀·(1 + δ·sen(ω·t + φ)), en el texto principal. El resto, en los métodos y el suplemento.».
- `bibliografia/fichas/chan2012incubation.md`. Donde dice «Media de 5,9 días; intervalo central del 95 %, de 3,4 a 10 días (lognormal).», poner «Media de 5,9 días; intervalo central del 95 %, de 3,4 a 10 días (lognormal), con las 153 observaciones de los 8 estudios anteriores a 1940.».
- `bibliografia/fichas/park2019practical.md`. Donde dice «Las ecuaciones son imágenes: las de abajo están reconstruidas a partir del texto.», poner «La fórmula general es la ecuación 6 del preprint, leída en la imagen por el testigo; los casos κ = 1 y κ → 0 están en el texto.».
- `bibliografia/fichas/guzzetta2018quantifying.md`. Donde dice «Los casos no notificados pueden alargar el intervalo aparente (deducción).», poner «Los casos no notificados pueden alargar el intervalo aparente (deducción). Con datos simulados, los autores recuperan el tiempo entre contagios con un error menor del 15 % si se notifica al menos la mitad.».

## 3. No pude comprobar, y por qué

- **Pandey, texto completo:** es de pago y no hay copia abierta registrada. No sé qué γ usa, ni si los R₀ de 1,57 y 1,10 son reales. No deben citarse.
- **Park, versión de la revista:** leí el preprint. bioRxiv limitó por un rato las imágenes de ecuaciones; más tarde abrieron con normalidad.
- **Guzzetta, forma y tasa de la gamma (dispersión) y paso de la fecha de síntomas a la de contagio:** están en el suplemento, que es un PDF y no lo descargué.
- **Subramanian, perfil de γ (figura S9):** está en el suplemento; no lo abrí. No sé qué tan bien determinan los datos los 17 días.
- **Siraj, valores de la figura S2 y la tabla S4:** son PDF. No ejecuté su paquete de R (15 MB); reconstruí sus medias con las etapas publicadas.
- **Choo:** el repositorio no trae las temperaturas de Tailandia ni las diarias de Singapur. Usé las de la figura B y las semanales. No puedo asegurar que el código publicado sea idéntico al usado para el artículo.
- **Fuentes citadas por las fichas y fuera de las ocho** (Sanches y Massad, Wallinga y Lipsitch, Tjaden): solo comprobé que las dos últimas existen en Crossref. PubMed Central tiene copia de Wallinga y Lipsitch (PMC1766383), que no abrí.
- **Temperatura de las zonas de Caldas:** no hay dato en el proyecto. Sin él no se puede decir qué fila de Siraj corresponde a cada zona.

## 4. Fórmulas transcritas

**Chan y Johansson (2012)**, tablas 1 y 2, T en °C:
- Predictor: βX = β₀ + β_T·T. El β₀ publicado ya incluye la corrección por centrar T y por la variación entre estudios.
- Lognormal: densidad e^(−τ(ln t − μ)²/2)·t⁻¹·√(τ/2π), con μ = e^(βX). **Media = exp( e^(2,9 − 0,08·T) + 1/(2·4,9) ).**
- Gamma: tasa λ = ν/e^(βX). Media = exp(7,9 − 0,21·T), ν = 4,3.

| Modelo | ν o τ | β₀ | β_T | Media a 30 °C |
|-|-|-|-|-|
| Exponencial | no aplica | 8 | −0,20 | 6,1 |
| Weibull | 1,6 | −13 | 0,34 | 4,7 |
| Gamma | 4,3 | 7,9 | −0,21 | 5,9 |
| Lognormal | 4,9 | 2,9 (2,3 a 3,5) | −0,08 (−0,10 a −0,05) | 6,5 |
| Lognormal, sin datos censurados por la derecha | 7 | 1,9 | −0,04 (−0,069 a −0,016) | 7 |

Incubación en la persona (tabla 3), lognormal: τ = 13,7 y β₀ = 0,56, con media de 5,9 días. Gamma: 16 y 1,78.

**Siraj (2017):** tiempo entre contagios = incubación humana + paso al mosquito + incubación en el mosquito + paso a la persona.

**Choo (2026):** w(T) = I_H + T_HM + I_M*(T) + T_MH. En el código, la media de I_M* es 4,3·(7,9 − 0,21·T) días.

**Park (2019)**, ecuaciones 5 y 6: 1/R = ∫ g(τ)·exp(−τ/C) dτ, con C = 1/r, y **R ≈ (1 + κ·r·G)^(1/κ)**. Con κ = 1, que es el SIR, R = 1 + r·G. Con κ → 0, R = exp(r·G).

## 5. Valores comprobados, con su definición exacta

| Fuente | Valor | Qué mide | Medida | ¿Incluye vida del mosquito y espera? | ¿Estimado con casos? | Temperatura | γ por semana |
|-|-|-|-|-|-|-|-|
| Guzzetta | 17,3 días (16,7 a 18,0) | Contagio a contagio | **Media** | Sí, según los autores | **Sí** | No la da | 0,40 |
| Siraj, texto | 30 y 15 días | Contagio a contagio | **Media** | Sí, la vida restante. La picadura no va aparte | No, etapas | 25 y 35 °C | 0,23 y 0,47 |
| Siraj, figura 2B | 40; 28,7; 23,3; 21,1 días | Contagio a contagio | **Media**, leída en la imagen | Igual | No | 22, 25, 28 y 30 °C | 0,18; 0,24; 0,30; 0,33 |
| Siraj, discusión | Unos 16 días | Contagio a contagio | Moda | Igual | No | 28 a 32 °C | No convertir: es moda |
| Aldstadt | 15 a 17 días | Síntoma a síntoma | Ventana más frecuente | Sí, por ser observado (deducción) | Sí, 14 pares | No la da | No convertir: no es media |
| Choo | 14,9 y 16,7 días | Síntoma a síntoma, por etapas | Promedio diario de la **moda** | No la vida: un día fijo en cada paso | No, etapas | 24,6 a 30,0 y 18,0 a 29,0 °C | No convertir: es moda |
| Choo, recalculado por mí | 16,7 y 18,9 días | Lo mismo | **Media** | Igual | No | Singapur 2012 a 2024, media 28,0; Tailandia, media 25,4 °C | 0,42 y 0,37 |
| Subramanian | 17 días | Incubación más síntomas, solo en la persona | **Media**, supuesta | No | No, fijado | No aplica | 0,41 |
| Chan | 15 y 6,5 días | Incubación en el mosquito | **Media** | No | No, experimentos | 25 y 30 °C | No aplica |
| Chan | 5,9 días | Incubación en la persona, contagio a síntomas | **Media** | No | No, 8 estudios anteriores a 1940 | No aplica | No aplica |
