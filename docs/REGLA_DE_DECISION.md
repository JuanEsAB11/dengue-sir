# Regla de decisión

**Estado: APROBADA por JuanEs el 2026-12-15,** antes de descargar o ver ningún dato real. Vale desde su commit. Lo marcado con (D)
venía de decisiones anteriores; lo marcado con (P) se propuso en el borrador y se aprobó con él.

Esta regla fija de antemano qué brote se usa, cómo se comparan las zonas y qué se podrá afirmar, para no escoger después lo que
más convenga. El modelo está en `docs/MODELO.md`.

## 1. Antes de ver los casos
1. Se fija la información previa sobre γ de cada zona con su temperatura media (D). Fuente de la temperatura: por confirmar.
   - Zona baja: 17,3 días (95 % de 13 a 23), y zona media: 23 días (15 a 35), salvo que la temperatura obligue a cambiarlas.
   - Zona alta: se decide ahora o no se ajusta. Por debajo de 22 °C no hay valores publicados.
2. Cada municipio va a una zona por la altitud de su **cabecera** (P), donde vive la mayor parte de la gente:
   menos de 1000 m, de 1000 a 2000 m, más de 2000 m (D).
3. Cada caso se asigna al municipio de **probable contagio** (P). Si el portal no lo trae, al de residencia, y se dice en el texto.
4. Se usan todos los años completos que ofrezca el portal (P). El año en curso no entra.
5. Se cuentan los eventos 210 y 220 sumados, por semana epidemiológica (D), según la fecha de inicio de síntomas (P).

## 2. Cómo se elige el brote
Se miran solo los conteos semanales. No se ajusta ningún modelo antes de elegir.

1. Se suma la serie de las zonas baja y media, y se suaviza con una media de 5 semanas centrada (P). La serie suavizada sirve
   solo para poner fechas: el ajuste usa los casos sin suavizar.
2. **Inicio y fin:** desde un pico hacia atrás y hacia adelante, la primera semana en que la serie suavizada baja del 20 % de ese
   pico (P). Las dos fechas son las mismas para todas las zonas (D).
3. Un brote es **candidato** si cumple todo:
   - tiene subida, pico y bajada (D): en cada zona, el pico suavizado está a 4 semanas o más de los dos extremos (P);
   - las zonas baja y media tienen **al menos 100 casos** cada una dentro de esas fechas (D);
   - dura 104 semanas o menos, que es lo simulado (P);
   - no le falta ninguna semana (P);
   - no cae, ni en parte, entre marzo de 2020 y diciembre de 2021, cuando la pandemia pudo cambiar la consulta y la
     notificación (P).
4. Si hay varios, se elige aquel en que **la zona con menos casos tiene más casos** (P). Si empatan, el más reciente.
5. Se publica la lista completa de brotes, con la razón por la que cada uno quedó dentro o fuera.
6. **Si ninguno cumple, se para y se avisa.** No se afloja la regla para que alguno entre.

La zona alta se ajusta solo si tiene 100 casos en el brote elegido (D) y su información previa ya estaba fijada.

## 3. Cuándo un ajuste es válido
- Se hacen 50 arranques por zona, con semilla 2026 (P).
- Converge si al menos 5 de los 50 quedan a menos de 0,1 del mejor, en la cantidad Q de `docs/MODELO.md` (P).
- Si un parámetro queda en el borde de su intervalo permitido, se dice y no se concluye nada de esa zona (P).
- Al menos el 90 % de las semanas cae dentro del rango del 95 % que da el modelo (P), y se muestra la gráfica del ajuste. Si no,
  el SIR no describe ese brote, y la zona se describe sin comparar.

Un ajuste no válido se reporta tal cual. No se cambia de brote por eso.

## 4. Cómo se comparan las zonas
Se comparan dos cantidades (D):
- **la velocidad de crecimiento inicial**, r, y
- **Rₑ(0)**, con un γ por zona.

Se obliga a que las dos zonas tengan el mismo valor y se mira cuánto sube la suma de Q:

| Cantidad | Indicio | Diferencia |
|-|-|-|
| Rₑ(0) | no se usa | más de 3,84 (D) |
| Velocidad | entre 3,84 y 6,63 (P) | más de 6,63 (P) |

La velocidad lleva un límite más alto porque con 3,84 las simulaciones dieron de 8 a 9 % de diferencias falsas, cerca del tope de
10 %. Con 6,63 bajan a entre 0 y 2 %, a cambio de detectar menos: entre 1,5 y 1,8, con igual tiempo entre contagios y 100 casos, del
80 al 65 %. Un indicio se reporta como indicio, no como diferencia.

Si también se ajusta la zona alta hay tres comparaciones, y los límites pasan a 5,73 para Rₑ(0) y para el indicio, y a 8,62 para la
diferencia de velocidad (P).

| Velocidad | Rₑ(0) | Qué se escribe |
|-|-|-|
| distinta | distinto | El brote creció más rápido en una zona, y la diferencia se mantiene al incluir la duda sobre γ |
| distinta | sin diferencia | Creció más rápido en una zona. No se puede saber si por más transmisión o por un tiempo más corto entre contagios |
| sin diferencia | distinto | Se reporta como resultado dudoso, que depende de la información previa |
| sin diferencia | sin diferencia | No se pudieron distinguir las zonas. **No** se escribe que transmitan igual |

## 5. Comprobaciones de apoyo
No cambian el resultado principal. Dicen qué tan firme es:
1. El mismo γ en todas las zonas: 12, 17,3, 23 y 30 días, con el punto de quiebre (D).
2. Inicio y fin del brote en el 10 % y en el 30 % del pico, en vez del 20 % (P).
3. Poisson en vez de binomial negativa (D).
4. R₀ con 0, 30 y 50 % de inmunidad previa, como escenarios y no como estimación (P).

Una diferencia se llama **firme** solo si se mantiene, en el mismo sentido, en las dos variantes del punto 2.

## 6. Qué no se podrá afirmar, salga lo que salga
- **Que la altitud causa la diferencia.** Son dos o tres zonas y un solo brote. También cambian la temperatura, la inmunidad, la
  notificación, el control del mosquito y la forma de los municipios.
- Que el resultado vale para otros brotes u otros departamentos.
- Que $R_0$ está estimado: solo lo está Rₑ(0).
- Que γ salió de los casos: depende de la información previa.

## 7. Cambios a esta regla
Después del commit, un cambio necesita la palabra de JuanEs, una entrada en la torre con la razón y la fecha, y una frase en el
manuscrito que diga si se hizo antes o después de ver los datos.

## Lo que respaldan las simulaciones
| Parte de la regla | Evidencia |
|-|-|
| Mínimo de 100 casos | `resultados/simulado/05_resumen.csv` |
| Un γ por zona y límite de 3,84 para Rₑ(0) | `resultados/simulado/07_resumen.csv` |
| Velocidad de crecimiento | `resultados/simulado/08_resumen.csv` y `08_pares.csv`. **Cumple en 22 de 26 casos:** en 4 el intervalo acierta entre 86 y 89 %, y se pedía 90 %. Se usa, diciendo que el intervalo del 95 % acierta cerca del 94 % |
| No probado: fechas con el 20 % del pico, zonas que empiezan en semanas distintas, límites de 5,73 y 8,62 | ninguna |
