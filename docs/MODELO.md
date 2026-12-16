# Modelo SIR

Las ecuaciones del proyecto viven en este archivo, y el código debe coincidir con él. Si hay
que cambiar una ecuación, se cambia primero aquí, con la palabra de JuanEs (regla 11 de
`AGENTS.md`).

**Estado: decidido y programado** en `scripts/sir.py` y `scripts/ajuste.py`. JuanEs cerró las decisiones 4 a 8, 14 a
19 el 2026-12-15. El $\gamma$ por zona está en `scripts/07_gamma_por_zona.py`.

## Alcance

Un SIR solo en humanos por cada zona de altitud de Caldas, sin paso de personas entre zonas:

| Zona | Altitud del municipio |
|-|-|
| Baja | menos de 1000 m s. n. m. |
| Media | de 1000 a 2000 m s. n. m. |
| Alta | más de 2000 m s. n. m. |

La zona alta **se describe y no se ajusta**: con 16,7 °C de media, la transmisión local es dudosa, y no hay tiempos entre contagios
publicados por debajo de 22 °C (`docs/GAMMA.md`). Las zonas baja y media se ajustan si su brote tiene **al menos 100 casos** (eventos
210 y 220 sumados). La altitud es la de la cabecera del municipio (`resultados/altitud_municipios.csv`).

## Variables y parámetros

| Símbolo | Qué es | Unidades |
|-|-|-|
| $t$ | tiempo | semanas |
| $S(t)$, $I(t)$, $R(t)$ | personas susceptibles, infectadas y recuperadas | personas |
| $N$ | población total de la zona, constante, dato del DANE | personas |
| $\beta$ | tasa de infección | 1/semana |
| $\gamma$ | tasa de recuperación; $1/\gamma$ es aquí el tiempo medio entre un contagio y el siguiente, que se reporta también en días ($7/\gamma$). **Uno por zona**, con información previa | 1/semana |
| $\rho$ | fracción de los contagios que se notifica | sin unidades |
| $\pi$ | fracción de la población ya inmune al empezar el brote; **no se conoce** | sin unidades |
| $k$ | dispersión de los casos; $k = 0$ equivale a Poisson | sin unidades |

## Ecuaciones

$$\frac{dS}{dt} = -\beta \frac{S I}{N} \tag{1}$$

$$\frac{dI}{dt} = \beta \frac{S I}{N} - \gamma I \tag{2}$$

$$\frac{dR}{dt} = \gamma I \tag{3}$$

Se cumple $S + I + R = N$ en todo momento, lo que sirve para comprobar el integrador.

**Condiciones iniciales:** $I(0)$ se estima, $R(0) = 0$ y $S(0) = N - I(0)$. En el ajuste, $I(0)$ puede llegar como máximo al 10 % de la
población de la zona (JuanEs, 2026-12-15). Con el límite anterior, de 1000 personas, el intervalo de $R_e(0)$ de la zona media acertaba el
72 % de las veces en las simulaciones; con el 10 %, el 96 % (`resultados/simulado/12_resumen.json`).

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
  inmunidad previa.
- **$R_0$ sí depende de $\pi$.** Se obtiene después, y solo suponiendo un valor:
  $R_0 = R_e(0)/(1-\pi)$. Se reporta como una tabla de escenarios de $\pi$, no como una estimación.
  Los valores de $\pi$ son 0, 30 y 50 %, fijados en `docs/REGLA_DE_DECISION.md` antes de ver los casos.
- **$\hat\rho$ se llama «fracción efectiva»**, porque mezcla notificación e inmunidad.

Fuente: `bergstrom2025identifiability`, teorema 1, que supone $\gamma$ conocida.

### Un $\gamma$ por zona, con información previa

En este SIR, $1/\gamma$ es el tiempo medio entre un contagio y el siguiente. En dengue incluye el paso por el mosquito, que tarda
más con el frío, así que puede cambiar entre zonas (`docs/GAMMA.md`). Las simulaciones mostraron que:

- **Los casos no alcanzan para estimar $\gamma$ por sí solos:** su intervalo fue de menos de 2 días a 17, siendo 5 el
  verdadero (`resultados/simulado/04_resumen.json`).
- **Un mismo $\gamma$ para todas las zonas puede crear diferencias falsas** de $R_e(0)$, o invertir su orden, si ese tiempo es
  distinto en ellas (`resultados/simulado/06_resumen.csv`).
- **Un $\gamma$ por zona, guiado por lo publicado, evita esas conclusiones falsas,** aunque detecta pocas diferencias
  (`resultados/simulado/07_resumen.csv`).

Sea $T_z = 7/\gamma_z$ el tiempo medio en días de la zona $z$. Se supone $\ln T_z \sim \text{Normal}(m_z, s_z^2)$, con $m_z$ y $s_z$ puestos
para que el 95 % quede en el rango:

| Zona | Centro | Rango del 95 % | $s_z$ |
|-|-|-|-|
| Baja (cálida) | 17,3 días | 13 a 23 | 0,146 |
| Media (fresca) | 28,5 días | 18 a 45 | 0,234 |
| Alta | no se ajusta | no aplica | no aplica |

Los rangos son una propuesta del proyecto a partir de `docs/GAMMA.md`, no valores publicados. JuanEs los fijó el 2026-12-15 con la
temperatura de cada zona (27,6 °C la baja y 19,5 la media, `resultados/zonas_previa_gamma.json`), **antes de ver los casos**. Ya no se
cambian. Con estos rangos, y tiempos verdaderos de 23, 30 y 40 días en la zona media, las simulaciones cumplen
los criterios en 36 de 36 casos para $R_e(0)$ y en 32 de 36 para la velocidad (`resultados/simulado/11_resumen.json`). Las de
`07_resumen.csv` usaron de 15 a 35 días.

## Casos observados

Sea $C_w$ el número de casos notificados en la semana $w$ (eventos 210 y 220 sumados) y $x_w$ los
contagios nuevos de esa semana según el modelo:

$$x_w = \int_{w-1}^{w} \beta \frac{S I}{N}\,dt = S(w-1) - S(w)$$

Entonces:

$$C_w \sim \text{BinNeg}(\mu_w, k), \qquad \mu_w = \rho \, x_w, \qquad \text{Var}(C_w) = \mu_w + k\mu_w^2 \tag{6}$$

$$P(C_w = c) = \frac{\Gamma(c + 1/k)}{\Gamma(1/k)\,c!}\left(\frac{1}{1 + k\mu_w}\right)^{1/k}\left(\frac{k\mu_w}{1 + k\mu_w}\right)^{c} \tag{7}$$

En cada zona se estiman $\beta$, $\gamma$, $\rho$, $k$ e $I(0)$ minimizando

$$Q_z = -2\log L_z + \left(\frac{\ln T_z - m_z}{s_z}\right)^2 \tag{8}$$

donde $\log L_z$ es la suma de los logaritmos de (7). Es **máxima verosimilitud penalizada**: solo $\gamma$ lleva información previa, y
el texto debe decirlo. La fracción $\rho$ va en la media: los casos no se multiplican antes de ajustar. Poisson se ajusta también, como
comparación. El intervalo del 95 % de $R_e(0)$ reúne los valores cuyo mínimo de (8), ajustando lo demás, sube 3,84 o menos.

## Qué se reporta

1. **Principal, velocidad de crecimiento inicial de cada zona:**

$$r = \gamma\,(R_e(0) - 1) \tag{9}$$

   Casi no depende de $\gamma$, porque es lo que muestran los casos. En las
   simulaciones, su intervalo del 95 % acierta cerca del 94 % de las veces (`resultados/simulado/08_pares.csv`).

2. **Principal, $R_e(0)$ y $R_e(t)$ de cada zona,** con un $\gamma$ por zona. Hay diferencia entre dos zonas si obligarlas a tener el
   mismo $R_e(0)$, cada una con su $\gamma$, sube la suma de sus $Q_z$ en más de 3,84.
3. **De apoyo, $R_e(0)$ con el mismo $\gamma$ en todas las zonas:** 17,3 días, y 12, 23 y 30 en la tabla de sensibilidad. Se acompaña del
   punto de quiebre: el orden de dos zonas se invierte si el tiempo entre contagios de la de menor $R_e(0)$ es más de
   $(R_e^{\text{mayor}} - 1)/(R_e^{\text{menor}} - 1)$ veces el de la otra.

## Límites que hay que reconocer

- El modelo solo explica la bajada del brote por el agotamiento de susceptibles. En dengue también influyen
  el clima y el control del mosquito, y eso puede sesgar $R_e$ y $\hat\rho$.
- Se supone que el caso se notifica la misma semana del contagio. Un retraso constante sobre todo corre la
  curva en el tiempo; uno variable la ensancha.
- **Los casos casi no informan sobre $\gamma$:** su valor y el ancho del intervalo de $R_e(0)$ dependen de la información previa. El
  análisis principal detecta pocas diferencias entre zonas, y tener más casos casi no ayuda.
- «No se encontró diferencia» no quiere decir que las zonas transmitan igual.
- El SIR supone tiempos entre contagios muy variables; en dengue parecen más regulares, y eso puede bajar algo $R_e(0)$.
- $\beta$ reúne en un número todo lo que hace el mosquito.
- Una diferencia de $R_e(0)$ entre zonas puede venir de la transmisión o de la inmunidad previa.
- Un modelo sin azar da intervalos demasiado estrechos, aun con binomial negativa (`king2015avoidable`).
- Cada zona se trata como una sola población bien mezclada, aunque reúna municipios separados.
