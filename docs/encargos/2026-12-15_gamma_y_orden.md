# Encargo 04 · El valor de γ y el orden entre zonas
Fecha: 2026-12-15 · De: JuanEs · Para: el agente (Claude Code)
Guardar como: `docs/encargos/2026-12-15_gamma_y_orden.md`
Sigue al encargo 03 (`2026-12-15_metodo_simulado.md`); valen las mismas reglas.
Estado: aprobado por JuanEs el 2026-12-15: «Pon a prueba el encargo dejando el parámetro gamma fijo y sino buscamos en lo
posible estimarlo para un trabajo de alcance más completo». Por eso se agregó la parte C.

## Para qué sirve
El encargo 03 mostró que γ no se puede estimar con los casos y que fijarlo mal sesga Rₑ(0). Este encargo
responde dos preguntas:
1. ¿Qué valor de γ conviene fijar, y qué otros van en la tabla de sensibilidad? (decisión 17)
2. Si γ está mal fijado, ¿se sigue sabiendo qué zona transmite más?

## La dificultad que hay que resolver
En este SIR, 1/γ es a la vez el periodo infeccioso y el tiempo medio entre un contagio y el siguiente. En dengue
son cosas distintas: entre dos personas está el mosquito, donde el virus tarda en madurar. Ese tiempo depende
de la temperatura, así que **podría ser más largo en la zona media que en la baja**. Si es así, usar el mismo γ en
todas las zonas podría crear una diferencia falsa. Es una deducción: la parte A la busca en la literatura
y la parte B mide cuánto importa.

## Lee primero
1. `AGENTS.md` y `docs/TORRE_DE_CONTROL.md`
2. `docs/MODELO.md`
3. `docs/encargos/2026-12-15_metodo_simulado_REPORTE.md`
4. `bibliografia/INDICE.md`, para no repetir fuentes, y `.claude/agents/bibliografo.md`

## Parte A · Qué dice la literatura
Un solo subagente `bibliografo` a la vez, una escritura por mensaje, sin descargar PDF. Máximo ocho fuentes nuevas
en total.

- **G1.** Tiempo entre un contagio y el siguiente en dengue (en inglés, *generation interval* y *serial interval*):
  valores, intervalos, cómo se definió y con qué datos.
- **G2.** Cómo cambia con la temperatura el tiempo de maduración del virus en el mosquito (*extrinsic incubation
  period*), sobre todo entre 17 y 28 °C.
- **G3.** Qué valor de γ usan los modelos de dengue solo en humanos y cómo lo justifican. Empieza por las fichas que
  ya existen.
- **G4.** Qué relación hay entre la velocidad de crecimiento, el tiempo entre contagios y el número de reproducción,
  y qué error se comete al resumir todo en un solo γ.

Después, un `testigo` nuevo coteja todas las fuentes nuevas, y se corrige lo que encuentre.

Escribe `docs/GAMMA.md`: una tabla con cada valor, su fuente y su definición; dos o tres opciones para el valor
principal, y los valores de la tabla de sensibilidad. **No decidas: expón.**

**PARADA 1:** me muestras `docs/GAMMA.md` y decido el valor de γ y los de la parte B.

## Parte B · ¿Se mantiene el orden entre zonas? (simulado)
`scripts/06_orden_zonas.py`, con las funciones de `sir.py` y `ajuste.py`. Cada prueba simula dos zonas, A y B, las
ajusta por separado con el mismo γ fijo y compara sus Rₑ(0).

| Qué se varía | Valores |
|-|-|
| Rₑ(0) verdadero, A y B | 1,5 y 1,5 (sin diferencia); 1,5 y 1,65; 1,5 y 1,8 |
| Casos esperados por zona | 100 y 500 |
| k | 0,2 |
| γ verdadero | igual en las dos zonas; y más lento en A que en B, con los valores de la parte A |
| γ que se fija | el correcto, y los de la tabla de sensibilidad |

- 100 pares de brotes por combinación, semilla 2026, L-BFGS-B con cinco arranques y paso de 1/16 de semana.
- Hay diferencia entre zonas si obligar a que las dos tengan el mismo Rₑ(0) aumenta −2·log L en más de 3,84.
- Primero un piloto de cuatro pares, con una estimación del tiempo.

**Criterios**, que no se cambian después de ver los resultados:

| Criterio | Se pide |
|-|-|
| Rₑ(0) distintos: el orden sale bien | al menos 90 % de los pares |
| Rₑ(0) iguales: se declara una diferencia que no existe | como máximo 10 % de los pares |

Valores aprobados en la parada 1: los de `docs/GAMMA.md`. Antes de correr se agregaron los pares en que la zona fresca
transmite más (1,65 y 1,5; 1,8 y 1,5), cuando el tiempo entre contagios es distinto: es el caso en que un γ común puede
invertir el orden.

**PARADA 2:** me muestras la tabla y qué se podrá afirmar, y qué no, al comparar zonas.

## Parte C · Si γ fijo no basta: cómo estimarlo
Se hace si la parte B no cumple los criterios, o si JuanEs la pide en la parada 2 para ampliar el alcance. Una sola
curva no alcanza (encargo 03), así que hay que darle más información al ajuste. Opciones por probar, con datos
simulados:
- **C1. Un γ común a varias curvas:** ajustar juntas las zonas, o varios brotes, con el mismo γ y lo demás distinto. Supone
  que γ es igual en todas, que es justo lo que la parte A puede poner en duda.
- **C2. γ con información previa:** estimarlo, pero penalizando los valores que se alejen del intervalo publicado. Así la
  duda sobre γ pasa a los intervalos de Rₑ(0). El resultado depende en parte de lo publicado, y hay que decirlo.

Los criterios de la parte C se escriben y se aprueban en la parada 2, antes de correrla.

**Aprobado por JuanEs en la parada 2 (2026-12-15).** La parte B muestra que C1 supone justo lo que falla, así que se hace C2, con
un γ distinto en cada zona:

| Qué | Propuesta |
|-|-|
| Información previa, zona cálida | 17,3 días, con 95 % entre 13 y 23 |
| Información previa, zona fresca | 23 días, con 95 % entre 15 y 35 |
| Casos simulados | los mismos de la parte B |
| Criterio 1 | el intervalo del 95 % de Rₑ(0) contiene el valor verdadero en al menos 90 % |
| Criterio 2 | diferencia falsa, como máximo 10 % |
| Criterio 3 | diferencia declarada al revés, como máximo 5 % |
| Se reporta, sin mínimo | en cuántos pares se detecta una diferencia que sí existe |

Los rangos son una propuesta a partir de `docs/GAMMA.md`, no valores publicados, y se revisan cuando se conozca la
temperatura de cada zona. Además, para cada comparación se informa cuánto más largo tendría que ser el tiempo en una zona para
que el orden se invierta.

## Qué no puedes tocar
- `AGENTS.md`, `CLAUDE.md`, `.claude/`, `docs/MODELO.md`, `docs/referencia/`, `datos/`.
- Si un resultado obliga a cambiar el modelo, para y pregúntame.

## Para y avísame cuando
- Llegues a las paradas 1 y 2.
- Un sitio pida registrarse, pagar o aceptar términos, o se niegue un permiso.
- Las fuentes se contradigan tanto que no haya un valor defendible.
- El cálculo vaya a tardar más de dos horas.

## Está hecho cuando
- [x] Cada fuente nueva tiene ficha, entrada en el `.bib` y línea en el índice, y pasó por el testigo.
- [x] `docs/GAMMA.md` existe y no decide por mí.
- [x] `scripts/06_orden_zonas.py` corre de principio a fin y da dos veces los mismos números.
- [x] Cada cifra sale de `resultados/simulado/` o de una ficha.
- [x] El reporte dice qué no se pudo comprobar.

## Qué entregas y dónde
- `docs/GAMMA.md`, fichas nuevas en `bibliografia/`, `scripts/06_orden_zonas.py` y `resultados/simulado/06_*`.
- `docs/encargos/2026-12-15_gamma_y_orden_REPORTE.md`, corto.
- La torre actualizada y una entrada en la bitácora.

## Lo que sigue después
Con γ decidido y la parte B, se escribe `docs/REGLA_DE_DECISION.md` (cómo se elige el brote, mínimo de 100 casos y cómo
se comparan las zonas), con commit antes de ver los datos. Después, el encargo de datos.
