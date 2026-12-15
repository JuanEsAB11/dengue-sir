# Modelo SIR

Las ecuaciones del proyecto viven en este archivo, y el código debe coincidir con él. Si hay
que cambiar una ecuación, se cambia primero aquí, con la palabra de JuanEs (regla 11 de
`AGENTS.md`).

**Estado: decidido y programado** en `scripts/sir.py` y `scripts/ajuste.py`. JuanEs cerró las decisiones 4 a 8, 14 a
16, 18 y 19 el 2026-12-15. Falta el valor de $\gamma$ (decisión 17).

## Alcance

Un SIR solo en humanos por cada zona de altitud de Caldas, sin paso de personas entre zonas:

| Zona | Altitud del municipio |
|-|-|
| Baja | menos de 1000 m s. n. m. |
| Media | de 1000 a 2000 m s. n. m. |
| Alta | más de 2000 m s. n. m. |

La zona alta se describe, y solo se ajusta si tiene casos suficientes. **Una zona se ajusta si su brote tiene al
menos 100 casos** (eventos 210 y 220 sumados). Si no llega, se describe sin ajustar. Qué altitud se usa (cabecera o
promedio del municipio) está por confirmar.

## Variables y parámetros

| Símbolo | Qué es | Unidades |
|-|-|-|
| $t$ | tiempo | semanas |
| $S(t)$, $I(t)$, $R(t)$ | personas susceptibles, infectadas y recuperadas | personas |
| $N$ | población total de la zona, constante, dato del DANE | personas |
| $\beta$ | tasa de infección | 1/semana |
| $\gamma$ | tasa de recuperación; $1/\gamma$ es el periodo infeccioso medio, que se reporta también en días ($7/\gamma$). **Fijo**, igual en todas las zonas | 1/semana |
| $\rho$ | fracción de los contagios que se notifica | sin unidades |
| $\pi$ | fracción de la población ya inmune al empezar el brote; **no se conoce** | sin unidades |
| $k$ | dispersión de los casos; $k = 0$ equivale a Poisson | sin unidades |

## Ecuaciones

$$\frac{dS}{dt} = -\beta \frac{S I}{N} \tag{1}$$

$$\frac{dI}{dt} = \beta \frac{S I}{N} - \gamma I \tag{2}$$

$$\frac{dR}{dt} = \gamma I \tag{3}$$

Se cumple $S + I + R = N$ en todo momento, lo que sirve para comprobar el integrador.

**Condiciones iniciales:** $I(0)$ se estima, $R(0) = 0$ y $S(0) = N - I(0)$.

**Integración:** RK4 propio, con paso de 1/16 de semana, escogido por su error frente a
`scipy.integrate.solve_ivp` (`resultados/simulado/03_resumen.json`).

La guía de partida usaba $\beta S I$, sin dividir por $N$, junto con $R_0 = \beta/\gamma$, y las dos
cosas no casan: con esa forma el umbral es $\beta N/\gamma$. Con la división por $N$, sí.

## Números de reproducción

$$R_0 = \frac{\beta}{\gamma}, \qquad R_e(t) = R_0 \, \frac{S(t)}{N} \tag{4}$$

$R_0$ supone que nadie es inmune. $R_e(t)$ cuenta solo a los susceptibles que quedan: el brote crece si
$R_e(t) > 1$ y baja si $R_e(t) < 1$.

### Qué se puede estimar y qué no

El ajuste supone $S(0) \approx N$. Si en realidad una fracción $\pi$ ya era inmune, los valores que salen del
ajuste (con sombrero) no son los verdaderos:

$$\hat\beta = \beta(1-\pi), \qquad \hat\rho = \rho(1-\pi), \qquad \frac{\hat\beta}{\gamma} = R_0(1-\pi) = R_e(0) \tag{5}$$

- **$R_e(t)$ no depende de $\pi$.** La curva $\hat\beta\,\hat S(t)/(\gamma N)$ es la misma con cualquier
  inmunidad previa. Es el resultado principal.
- **$R_0$ sí depende de $\pi$.** Se obtiene después, y solo suponiendo un valor:
  $R_0 = R_e(0)/(1-\pi)$. Se reporta como una tabla de escenarios de $\pi$, no como una estimación.
  Los valores de $\pi$ están por decidir.
- **$\hat\rho$ se llama «fracción efectiva»**, porque mezcla notificación e inmunidad.

Fuente: `bergstrom2025identifiability`, teorema 1, que supone $\gamma$ conocida.

### Por qué $\gamma$ va fijo

Con brotes simulados, los casos no alcanzan para estimar $\gamma$: su intervalo fue de menos de 2 días a 17, siendo
5 el verdadero (`resultados/simulado/04_resumen.json`). Por eso se fija con un valor publicado y los resultados se
repiten con otros valores, en una tabla de sensibilidad. Un $\gamma$ errado sesga $R_e(0)$ y sus intervalos
(`resultados/simulado/05_resumen.csv`).

## Casos observados

Sea $C_w$ el número de casos notificados en la semana $w$ (eventos 210 y 220 sumados) y $x_w$ los
contagios nuevos de esa semana según el modelo:

$$x_w = \int_{w-1}^{w} \beta \frac{S I}{N}\,dt = S(w-1) - S(w)$$

Entonces:

$$C_w \sim \text{BinNeg}(\mu_w, k), \qquad \mu_w = \rho \, x_w, \qquad \text{Var}(C_w) = \mu_w + k\mu_w^2 \tag{6}$$

$$P(C_w = c) = \frac{\Gamma(c + 1/k)}{\Gamma(1/k)\,c!}\left(\frac{1}{1 + k\mu_w}\right)^{1/k}\left(\frac{k\mu_w}{1 + k\mu_w}\right)^{c} \tag{7}$$

Con $\gamma$ fijo, se estiman $\beta$, $\rho$, $k$ e $I(0)$ maximizando la suma de los logaritmos de (7). La fracción va en la
media: los casos no se multiplican antes de ajustar. Poisson se ajusta también, como comparación.

## Límites que hay que reconocer

- El modelo solo explica la bajada del brote por el agotamiento de susceptibles. En dengue también influyen
  el clima y el control del mosquito, y eso puede sesgar $R_e$ y $\hat\rho$.
- Se supone que el caso se notifica la misma semana del contagio. Un retraso constante sobre todo corre la
  curva en el tiempo; uno variable la ensancha.
- Los intervalos no incluyen la duda sobre $\gamma$; esa se ve en la tabla de sensibilidad.
- En este SIR, $1/\gamma$ es también el tiempo medio entre un contagio y el siguiente. En dengue ese tiempo incluye
  el paso por el mosquito y podría cambiar con la temperatura, y por tanto entre zonas (encargo 04).
- $\beta$ reúne en un número todo lo que hace el mosquito.
- Una diferencia de $R_e(0)$ entre zonas puede venir de la transmisión o de la inmunidad previa.
- Un modelo sin azar da intervalos demasiado estrechos, aun con binomial negativa (`king2015avoidable`).
- Cada zona se trata como una sola población bien mezclada, aunque reúna municipios separados.
