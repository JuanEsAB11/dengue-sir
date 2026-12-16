# Dengue y altitud en Colombia: un modelo SIR estimado por máxima verosimilitud

*Título provisional.*

> **Proyecto en curso.** El método está programado y probado con datos simulados. Con los casos
> de 2024 no se pudo afirmar que la transmisión fuera distinta entre las zonas baja y media: la diferencia no es firme, y el modelo no sigue la forma
> del brote. Detalle en el [artículo](manuscrito/latex/article_es.pdf).

Este proyecto ajusta un modelo SIR a los casos de dengue notificados en Caldas,
Colombia, para comparar la transmisión entre zonas de distinta altitud.

## Pregunta de investigación

¿Cómo cambian los parámetros de transmisión del dengue (β, γ y R₀), estimados por máxima
verosimilitud sobre un modelo SIR, entre las zonas altitudinales de Caldas, Colombia?

## Por qué importa

El dengue lo transmiten mosquitos, y la temperatura del lugar donde viven cambia con la altitud.
En un departamento de montaña, municipios cercanos pueden tener climas muy distintos. La
hipótesis es que esa diferencia se refleja en los parámetros de transmisión. Si es así,
estimarlos por zona describiría mejor un brote que usar un solo valor para todo el departamento.

Lo que dice la literatura, a favor y en contra, está en [`docs/ESTADO_DEL_ARTE.md`](docs/ESTADO_DEL_ARTE.md).

## Datos

- **Casos:** Portal SIVIGILA, del Instituto Nacional de Salud.
- **Población por municipio:** proyecciones del DANE.
- **Altitud de cada cabecera:** modelo de elevación Copernicus, en las coordenadas oficiales del DANE.
- **Temperatura:** normales climatológicas del IDEAM, 1991-2020.

**Los casos no están en este repositorio.** Los microdatos del SIVIGILA son registros
individuales de salud, y el análisis usa solo casos agregados por municipio y semana
epidemiológica. Las fuentes y los pasos para descargarlos están en
[`docs/DATOS.md`](docs/DATOS.md).

## Modelo

El modelo SIR divide la población en susceptibles (S), infectados (I) y recuperados (R). Las
personas pasan de S a I según la tasa de infección β, y de I a R según la tasa de recuperación γ.
El número básico de reproducción, R₀, indica si un brote crece (R₀ > 1) o se frena (R₀ < 1).

Es un SIR solo en humanos por cada zona de altitud. El tiempo entre un contagio y el siguiente (1/γ) es distinto en cada
zona y se guía por valores publicados, porque los casos no alcanzan para estimarlo. Como no se conoce cuánta gente era ya
inmune, se estima el número efectivo, Rₑ, y no R₀. Las ecuaciones están en [`docs/MODELO.md`](docs/MODELO.md), y el marco
de trabajo para elegir el brote y comparar las zonas, en [`docs/REGLA_DE_DECISION.md`](docs/REGLA_DE_DECISION.md).

## Métodos numéricos

- **Integración:** un Runge-Kutta de orden 4 (RK4) propio, comprobado contra
  `scipy.integrate.solve_ivp` con el error en función del paso.
- **Estimación:** máxima verosimilitud penalizada (solo γ lleva información previa), con arranques múltiples del optimizador para reducir el
  riesgo de quedarse en un óptimo local.
- **Incertidumbre:** perfiles de verosimilitud, para ver qué tan bien determinan los datos cada
  parámetro.

## Estructura de carpetas

```text
datos/crudos/        datos tal como se descargaron (fuera de git)
datos/procesados/    tablas agregadas que generan los scripts (fuera de git)
scripts/             un script por paso, numerados
resultados/          parámetros y métricas (.json, .csv) y figuras (.png)
cuadernos/           01_experimentacion (cómo se probó el método) y 02_generacion (de dónde sale cada resultado)
bibliografia/        referencias y fichas de lectura (los PDF, fuera de git)
manuscrito/          latex/ (el artículo, en inglés y español)
docs/                modelo, datos, marco de trabajo, estado del arte y elección de γ
```

## Cómo correr

Las versiones se instalaron con Python 3.13 en Windows; en otros sistemas no se han probado.

```bash
git clone https://github.com/JuanEsAB11/dengue-sir.git
cd dengue-sir
python -m venv .venv
source .venv/bin/activate        # en Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Cómo replicar los resultados

Todo lo de `resultados/simulado/` sale de datos inventados por los propios scripts, con semilla 2026. No hace falta descargar nada.

**Comprobación corta, de 3 a 8 minutos según lo ocupado que esté el computador:**

```bash
python scripts/replicar.py
```

Repite una muestra de cada prueba y la compara con los resultados guardados, sin cambiarlos. Dice `COINCIDE` si las
decisiones son iguales y los números difieren menos de una milésima en términos relativos. Para revisar una sola:
`python scripts/replicar.py 07`.

**Cuadernos.** Para ejecutarlos: `pip install -r requirements-cuadernos.txt`, y abrirlos con VS Code o Jupyter. Tardan menos de un minuto cada uno y no
escriben en `resultados/`. Las salidas ya están guardadas.

**Réplica completa.** Estos comandos escriben de nuevo en `resultados/`; con `git diff` se ve si algo cambió.

| Comando | Qué responde | Tiempo medido |
|-|-|-|
| `python scripts/03_error_rk4.py` | ¿El RK4 es preciso? ¿Con qué paso? | menos de 1 min |
| `python scripts/04_ajuste_prueba.py` | ¿Qué parámetros se pueden estimar con un brote? | menos de 1 min |
| `python scripts/05_tamano_brote.py` | ¿Cuántos casos hacen falta? | 47 min, medido antes de compilar la curva |
| `python scripts/06_orden_zonas.py` | ¿Un mismo γ permite comparar zonas? | 18 min |
| `python scripts/07_gamma_por_zona.py` | ¿Y un γ por zona? | 25 min |
| `python scripts/08_crecimiento.py` | ¿Es confiable la velocidad de crecimiento? | 15 min |
| `python scripts/10_prueba_datos.py` | ¿Los programas de datos cuentan y eligen bien? | menos de 1 min |
| `python scripts/11_rangos_caldas.py` | ¿Funciona con los rangos de Caldas? | 23 min |
| `python scripts/12_corte_brote.py` | ¿Y si el brote se corta y las zonas van desfasadas? | 9 min |
| `python scripts/14_prueba_ajuste.py` | ¿Funciona el programa de ajuste con brotes del tamaño del real? | 17 min |
| `python scripts/15_revision_testigo.py` | ¿De qué depende la diferencia entre zonas en 2024? | 9 min |
| `python scripts/16_revisar_manuscrito.py` | ¿Las cifras del artículo salen de `resultados/`? | segundos |
| `python scripts/17_figuras_articulo.py` | Dibuja las figuras del artículo | segundos |
| `python scripts/18_datos_abiertos.py` | ¿Nuestros conteos son los que el INS publica como datos abiertos? (necesita internet) | segundos |

Los tiempos son de un portátil con 8 hilos y 8 GB de memoria. La prueba 11 guarda su avance: si se corta, se lanza otra vez y sigue.

En otro computador pueden cambiar los últimos decimales. Esperamos que los porcentajes cambien como mucho uno o dos puntos,
aunque no lo hemos probado en otra máquina.

**Zonas, altitud y temperatura:** `python scripts/02_altitud.py` necesita internet. `python scripts/02_zonas.py` necesita además los
dos archivos de población del DANE que indica [`docs/DATOS.md`](docs/DATOS.md).

**Casos por zona y elección del brote:** hay que descargar del Portal SIVIGILA los 38 archivos (cerca de 1,2 GB). Son registros individuales
de salud: antes lee [`docs/DATOS.md`](docs/DATOS.md).

```bash
python scripts/00_descargar.py 210 220
python scripts/01_agregar.py          # unos 10 minutos; solo muestra conteos
python scripts/09_elegir_brote.py
python scripts/13_ajuste_brote.py --real   # no necesita los archivos del SIVIGILA: usa los casos por zona de resultados/
python scripts/13_ajuste_brote.py --apoyo  # comprobaciones de apoyo
```

## Autor

Juan Esteban Agudelo Burgos, Universidad Nacional de Colombia, sede Manizales.

## Licencia

Por decidir.
