# Qué valor de γ fijar

Encargo: `docs/encargos/2026-12-15_gamma_y_orden.md`, parte A · Escrito: 2026-12-15

Este documento expone opciones y **no decide**: es la decisión 17 de la torre. Los valores pasaron por el testigo
(`docs/encargos/2026-12-15_gamma_TESTIGO.md`). «Deducción» marca lo que no dice una fuente.

## Qué representa γ aquí

En `docs/MODELO.md`, 1/γ es la **media** del tiempo entre un contagio y el siguiente. En dengue ese tiempo incluye la
incubación en la persona, el paso al mosquito, la maduración del virus en él y el paso a otra persona. Por eso no sirve
el periodo infeccioso humano solo (de 3 a 10 días en los modelos con mosquito), ni una moda, que es menor que la media.

## Valores publicados

| Fuente | Valor | Qué es | Temperatura | 1/γ utilizable |
|-|-|-|-|-|
| `guzzetta2018quantifying` | 17,3 días (16,7 a 18,0) | Media, **estimada con casos** de Porto Alegre | no la da | **17,3 días** |
| `siraj2017temperature`, texto | 30 y 15 días | Media, calculada por etapas | 25 y 35 °C | sí |
| `siraj2017temperature`, figura 2B | 40; 28,7; 23,3; 21,1 días | Media, leída en la imagen, con error de medio día | 22, 25, 28 y 30 °C | sí, con cautela |
| `choo2026measuring` | 14,9 y 16,7 días | Promedio de la **moda**, aunque el artículo la llama media | Singapur y norte de Tailandia | no; las medias recalculadas son de unos 17 y 19 días |
| `aldstadt2012space` | 15 a 17 días | Ventana más frecuente, de síntoma a síntoma; 14 pares de casos | no la da | no es media |
| `subramanian2020predicting` | 17 días | Incubación más síntomas, solo en la persona; supuesto | no aplica | no mide lo mismo |

Solo Guzzetta da una media estimada con casos reales. Las demás se calculan por etapas o miden otra cosa.

## Qué pasa con la temperatura

- **Con más frío el tiempo se alarga.** Coinciden las dos fuentes que lo calculan, pero no en cuánto: de 28 a 22 °C,
  Siraj sube de 23 a 40 días y Choo, recalculado, de 17 a 22.
- Siraj no descuenta los mosquitos que mueren antes de contagiar; al hacerlo serían unos 32 días a 22 °C (deducción del
  testigo).
- **Por debajo de 22 °C no hay ninguna media publicada.** Los experimentos con mosquitos en frío son escasos.
- Falta la temperatura de cada zona de Caldas. Sin ella no se puede asignar un valor a cada una.

## Cuánto pesa γ

Ilustración con Rₑ(0) = 1 + r·(1/γ), que es la relación del SIR (`park2019practical`), para un brote que se duplica
cada cuatro semanas (r = 0,173 por semana; cálculo propio):

| 1/γ, en días | 5 | 12 | 17,3 | 23 | 30 |
|-|-|-|-|-|-|
| Rₑ(0) | 1,12 | 1,30 | 1,43 | 1,57 | 1,74 |

- El mismo brote da valores muy distintos: **Rₑ(0) siempre se reporta junto con el γ que se usó.**
- Aun con la media correcta, el SIR subestima algo: supone tiempos muy variables (κ = 1), y en dengue parecen más regulares
  (κ de 0,1 a 0,2, calculado con las etapas de Choo y Siraj). Un valor verdadero de 1,5 saldría cerca de 1,42 (deducción).

## Opciones

### Opción 1. Un solo γ para todas las zonas: 17,3 días (γ = 0,40 por semana)
- **A favor:** es la única media estimada con casos, y las zonas se comparan con la misma regla.
- **En contra:** viene de Porto Alegre. Si en la zona media el tiempo es más largo, su Rₑ(0) saldrá más bajo de lo real y
  parecerá un efecto de la altitud.
- **Sensibilidad:** 12, 23 y 30 días.

### Opción 2. Un γ por zona, según su temperatura
- **A favor:** recoge el efecto del mosquito, que es parte de la pregunta del proyecto.
- **En contra:** los valores salen de una figura, las fuentes no coinciden y por debajo de 22 °C hay que extrapolar. La
  diferencia entre zonas dependería en parte de un supuesto puesto por nosotros.

### Opción 3. Estimar γ con información previa (parte C del encargo 04)
- **A favor:** la duda sobre γ pasa a los intervalos de Rₑ(0), y el trabajo queda más completo.
- **En contra:** con una curva por zona, el resultado dependerá mucho de lo publicado. Hay que probarlo con simulaciones.

Las opciones no se excluyen: la 1 puede ser el análisis principal, la 2 una comprobación y la 3 la ampliación.

## Valores propuestos para la parte B

| Qué | Valores |
|-|-|
| 1/γ verdadero, zona A (fresca) y zona B (cálida) | 17,3 y 17,3 días; 23 y 17,3; 30 y 17,3 |
| 1/γ que se fija en las dos | 12; 17,3 y 30 días |
| Duración de la simulación | 104 semanas, porque con 17 días los brotes son más lentos que con 5 |

## No se pudo confirmar

- La dispersión del tiempo entre contagios en Guzzetta (está en un suplemento en PDF).
- Qué γ usa `pandey2013comparing`, que halló que el SIR describía mejor los datos de Tailandia que un modelo con mosquito: su
  texto completo es de pago.
- Codeço y otros (2018, DOI 10.1016/j.epidem.2018.05.011), sobre el tiempo entre contagios según la temperatura en Brasil: de
  pago, sin ficha. Sería la fuente más útil que falta.

## Propuesta por zona, con la temperatura de Caldas (2026-12-15, aprobada por JuanEs)

Encargo 05, parada 1. Hecha antes de ver ningún caso. Los valores salen de `resultados/zonas_previa_gamma.json`
(`scripts/02_zonas.py`), con la temperatura de cada cabecera pesada por su población.

| Días entre contagios, según | Baja, 27,6 °C | Media, 19,5 °C | Alta, 16,7 °C |
|-|-|-|-|
| Siraj, descontando los mosquitos que mueren | 22,6 | 44,4 | 64,1 |
| Siraj, sin descontarlos | 24,2 | 75,0 | 173,5 |
| Maduración de Huber, etapas de Siraj | 22,4 | 31,9 | 42,7 |
| Maduración de Huber, etapas de Choo | 15,4 | 24,9 | 35,7 |
| Choo, según su código | 17,0 | 24,3 | 26,8 |
| Guzzetta, estimado con casos; no da temperatura | 17,3 | no aplica | no aplica |

Por debajo de 22 °C todo es extrapolación. Sin descontar los mosquitos que mueren, los tiempos en frío no son creíbles: superan por
mucho la vida del mosquito. Las combinaciones de etapas de fuentes distintas son nuestras, no están publicadas.

| Zona | Rango del 95 % aprobado | Propuesta | Centro | Por qué |
|-|-|-|-|-|
| Baja | 13 a 23 | **13 a 23, sin cambio** | 17,3 | Cubre cinco de los seis valores; el otro es 24,2 |
| Media | 15 a 35 | **18 a 45** | 28,5 | Cubre los valores de 24 a 44, y deja lugar a contagios en partes más cálidas que la cabecera |
| Alta | por decidir | **no ajustar, solo describir** | no aplica | A 16,7 °C la transmisión local es dudosa |

**Sobre la zona alta:** `mordecai2017detecting` pone el límite frío de la transmisión cerca de 17,8 °C (intervalo de 14,6 a 21,2). Si la
cabecera de Manizales está por debajo, muchos casos pudieron contagiarse en sectores más bajos o en otro municipio (deducción).
Un SIR local no describiría eso.

**En contra:** la misma fuente baja ese límite a 13,5 °C si la temperatura varía 8 °C en el día, así que no se descarta que haya
transmisión local. Además, la zona alta tiene casi la mitad de la población de Caldas, y sin ella el ajuste compara solo dos zonas. Si
se quiere ajustar, el rango tendría que ser muy ancho, por ejemplo de 20 a 65 días, y habría que probarlo antes con simulaciones.
