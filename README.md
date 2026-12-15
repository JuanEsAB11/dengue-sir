# Dengue y altitud en Colombia: un modelo SIR estimado por máxima verosimilitud

*Título provisional.*

> **Proyecto en curso.** Todavía no hay datos descargados, scripts ni resultados. Lo que sigue
> describe lo que se va a hacer.

Este proyecto ajusta un modelo SIR a los casos de dengue notificados en un departamento de
Colombia, para comparar la transmisión entre zonas de distinta altitud.

## Pregunta de investigación

¿Cómo cambian los parámetros de transmisión del dengue (β, γ y R₀), estimados por máxima
verosimilitud sobre un modelo SIR, entre las zonas altitudinales de un departamento de Colombia?

Departamento: **por decidir**.

## Por qué importa

El dengue lo transmiten mosquitos, y la temperatura del lugar donde viven cambia con la altitud.
En un departamento de montaña, municipios cercanos pueden tener climas muy distintos. La
hipótesis es que esa diferencia se refleja en los parámetros de transmisión. Si es así,
estimarlos por zona describiría mejor un brote que usar un solo valor para todo el departamento.

El respaldo de esta hipótesis en la literatura está por confirmar: la revisión bibliográfica
no ha empezado.

## Datos

- **Casos:** Portal SIVIGILA, del Instituto Nacional de Salud.
- **Población por municipio:** proyecciones del DANE. Archivo exacto por confirmar.
- **Altitud por municipio:** fuente por confirmar.

**Los datos no están en este repositorio.** Los microdatos del SIVIGILA son registros
individuales de salud, y el análisis usa solo casos agregados por municipio y semana
epidemiológica. Las fuentes y los pasos para descargarlos están en
[`docs/DATOS.md`](docs/DATOS.md).

## Modelo

El modelo SIR divide la población en susceptibles (S), infectados (I) y recuperados (R). Las
personas pasan de S a I según la tasa de infección β, y de I a R según la tasa de recuperación γ.
El número básico de reproducción, R₀, indica si un brote crece (R₀ > 1) o se frena (R₀ < 1).

Siguen abiertas la forma exacta de las ecuaciones, la inclusión del mosquito y la manera en que
entra la altitud. Las ecuaciones y lo que falta por decidir están en
[`docs/MODELO.md`](docs/MODELO.md).

## Métodos numéricos

Está planeado:

- **Integración:** un Runge-Kutta de orden 4 (RK4) propio, comprobado contra
  `scipy.integrate.solve_ivp` con el error en función del paso.
- **Estimación:** máxima verosimilitud, con arranques múltiples del optimizador para reducir el
  riesgo de quedarse en un óptimo local.
- **Incertidumbre:** perfiles de verosimilitud, para ver qué tan bien determinan los datos cada
  parámetro.

## Estructura de carpetas

```text
datos/crudos/        datos tal como se descargaron (fuera de git)
datos/procesados/    tablas agregadas que generan los scripts (fuera de git)
scripts/             un script por paso, numerados
resultados/          parámetros y métricas (.json, .csv) y figuras (.png)
cuadernos/           exploración y cuaderno final
bibliografia/        referencias y fichas de lectura (los PDF, fuera de git)
manuscrito/          texto para el congreso y el preprint
docs/                modelo, datos, torre de control, encargos y traspasos
```

## Cómo correr

Por ahora solo se puede preparar el entorno. Las versiones se instalaron con Python 3.13 en
Windows; en otros sistemas no se han probado.

```bash
git clone https://github.com/JuanEsAB11/dengue-sir.git
cd dengue-sir
python -m venv .venv
source .venv/bin/activate        # en Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Los comandos del análisis se agregarán cuando existan los scripts.

## Autor

Juan Esteban Agudelo Burgos, Universidad Nacional de Colombia, sede Manizales.

## Licencia

Por decidir.
