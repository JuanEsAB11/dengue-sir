# Modelo SIR

Las ecuaciones del proyecto viven en este archivo, y el código debe coincidir con él. Si hay
que cambiar una ecuación, se cambia primero aquí, con la palabra de JuanEs (regla 11 de
`AGENTS.md`).

**Estado: provisional.** Las ecuaciones son las de la guía de partida
(`docs/referencia/Guia_Harness.md`, sección «Idea de proyecto»). No se programan hasta que se
resuelva la sección «Pendiente de decisión».

## Variables y parámetros

| Símbolo | Qué es | Unidades |
|-|-|-|
| $t$ | tiempo | por confirmar (días o semanas) |
| $S(t)$ | personas susceptibles | personas |
| $I(t)$ | personas infectadas, que pueden transmitir | personas |
| $R(t)$ | personas recuperadas o removidas | personas |
| $N$ | tamaño de la población, constante | personas |
| $\beta$ | tasa de infección | depende de la forma de la incidencia (ver abajo) |
| $\gamma$ | tasa de recuperación; $1/\gamma$ es el periodo infeccioso medio | 1/tiempo |

En todo momento se cumple

$$S(t) + I(t) + R(t) = N$$

## Ecuaciones, como están en la guía

$$\frac{dS}{dt} = -\beta S I \tag{1}$$

$$\frac{dI}{dt} = \beta S I - \gamma I \tag{2}$$

$$\frac{dR}{dt} = \gamma I \tag{3}$$

La suma de las tres derivadas es cero, así que $N$ se conserva. Esto servirá para comprobar
el integrador.

## Número básico de reproducción

La guía lo define como

$$R_0 = \frac{\beta}{\gamma}$$

Si $R_0 > 1$ la enfermedad tiende a propagarse, y si $R_0 < 1$ el brote se frena.

> **Aviso.** Esta definición no corresponde a las ecuaciones (1) a (3) tal como están
> escritas. La sección siguiente explica por qué.

## Pendiente de decisión

### Forma de la incidencia: $\beta S I$ o $\beta S I / N$

Los infectados crecen cuando $dI/dt > 0$. Al inicio del brote, con casi toda la población
susceptible ($S \approx N$), esa condición da un umbral distinto en cada forma:

| | Incidencia $\beta S I$ | Incidencia $\beta S I / N$ |
|-|-|-|
| Condición de crecimiento | $\beta S > \gamma$ | $\beta S / N > \gamma$ |
| $R_0$, con $S \approx N$ | $\beta N / \gamma$ | $\beta / \gamma$ |
| Unidades de $\beta$ | 1/(persona · tiempo) | 1/tiempo |
| $R_0$ sin unidades | sí, con la $N$ incluida | sí |

La guía usa la incidencia de la primera columna y el $R_0$ de la segunda. Con esa mezcla,
$\beta/\gamma$ tendría unidades de 1/persona y compararlo con 1 no tendría sentido.

Con $N$ constante, las dos formas describen la misma curva: basta con llamar
$\beta_{\text{segunda}} = N \, \beta_{\text{primera}}$. Lo que cambia es el valor de $\beta$ que
se reporta y cómo se lee entre zonas con poblaciones distintas. En la primera forma, el valor
de $\beta$ lleva dentro el tamaño de la población; en la segunda, no.

La decisión está abierta y la toma JuanEs.

### Decisiones abiertas de la torre que afectan este archivo

La numeración es la de `docs/TORRE_DE_CONTROL.md`, «Decisiones abiertas».

- **4.** Forma de la ecuación: $\beta S I$ o $\beta S I / N$, con el $R_0$ que corresponde.
- **5.** Qué es $N$: la población total del municipio o zona, o una fracción susceptible que se estima.
- **6.** SIR solo en humanos, o SIR con mosquito (humanos SIR, vector SI). La segunda opción
  agrega ecuaciones y cambia la expresión de $R_0$.
- **7.** Cómo entra la altitud: un SIR por zona de piso térmico, o $\beta$ como función de la
  temperatura de cada altitud.
- **8.** Distribución de los casos observados (Poisson o binomial negativa), y si se estima la
  fracción de casos que se notifica.
- **14.** Qué cantidad del modelo se compara con los casos semanales: los infectados presentes
  $I(t)$ o los contagios nuevos de cada semana.
- **15.** Condiciones iniciales $S(0)$, $I(0)$ y $R(0)$: si se fijan o se estiman.
- **16.** Unidad de tiempo del modelo: días o semanas.
