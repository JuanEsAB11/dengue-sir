# Reporte del encargo 05 · Datos
Estado: partes A, B y C hechas. Parada 3 cerrada: «apruebo el brote de 2024 y mantener la interpretación» (JuanEs, 2026-12-15).

## Parte A
Zonas, población, temperatura e información previa de γ: `resultados/zonas_municipios.csv`, `docs/GAMMA.md` y `docs/MODELO.md`.

## Parte B
### Programas
- `scripts/01_agregar.py` cuenta casos por municipio y semana. `scripts/09_elegir_brote.py` aplica la sección 2 de la regla.
- `scripts/10_prueba_datos.py`: las pruebas con registros inventados pasan (23 en la parada 2, 25 hoy)
  (`resultados/simulado/10_pruebas.csv`). Encontraron dos errores, ya corregidos: la cola de un brote salía como otro brote, y el
  archivo de casos quedaba abierto al detenerse.

### El corte en el 20 % del pico (`scripts/12_corte_brote.py`, `resultados/simulado/12_*`)
7200 pares con el límite amplio; la regla aceptó 6960. 1440 con el límite viejo; aceptó 1399.

| Infectados iniciales permitidos | Rₑ(0), zona media | Rₑ(0), baja | Velocidad, media | Velocidad, baja |
|-|-|-|-|-|
| Hasta 1000 (encargo 03) | **71,6 %** | 94,9 % | **72,9 %** | **87,6 %** |
| Hasta 10 % de la población | 96,2 % | 99,4 % | 94,2 % | 94,2 % |

Son las veces que el intervalo contiene el valor verdadero; se pedía 90 %. **Con el límite viejo no se cumple:** al cortar en el 20 % del
pico ya hay más infectados que los permitidos. Las pruebas anteriores empezaban con 10 infectados y no lo mostraban.

Con el límite amplio se cumple en conjunto, pero no en todos los casos: 64 de 72. En los otros 8 acierta entre 85 y 89 %; 6 de ellos
tienen 40 días entre contagios en la zona media.

### Zonas que no van a la vez (picos separados 10 semanas, o ninguna)
- **Velocidad:** si es igual en las dos zonas, se declara diferencia como máximo en 3 %.
- **Rₑ(0):** si es igual y el tiempo entre contagios de la zona media es de 23 o 30 días, como máximo en 5,1 %. **Con 40 días, entre 9 y
  21 %**, sobre el tope de 10 % de las pruebas anteriores. Parte se debe a que el Rₑ(0) en la fecha de corte sí es distinto: la zona que va
  adelante ya gastó susceptibles.

## No comprobado
- Las condiciones de uso del portal.
- Un nivel de casos constante entre brotes, los límites para tres zonas y zonas con más de 10 semanas de separación.

## Decisiones de la parada 2 (JuanEs, 2026-12-15: «apruebo las tres decisiones»)
1. Los infectados iniciales pueden llegar al 10 % de la población de la zona. El encargo 06 debe usar ese límite. `scripts/ajuste.py`
   conserva el de 1000, porque con él se hicieron las pruebas 04 a 11.
2. Cuentan los casos probables y confirmados, sin descartados ni errores de digitación.
3. Se acepta que el archivo traiga `cer_def`, sin usarla.

## Interpretación de la regla que conviene conocer
Si un pico menor está pegado a uno mayor, sin que la serie baje antes del 20 % del menor, el programa lo anota como parte del brote mayor y no
como candidato. La regla no lo decía.

## Parte C
### Conteo
38 archivos, 1 755 705 filas, 11 319 registros de Caldas: 10 777 contados y 542 sin municipio. Coincide con el INS en 2019, 2022 y 2024.
Detalle, errores corregidos y la decisión sobre 2013: `docs/DATOS.md`.

### Brotes (`resultados/brotes_candidatos.csv`, `resultados/casos_por_zona.png`)
La regla se corrió una vez, después del commit 1a2e671, sin cambiar ningún número. De 24 brotes cumplen 2:

| Brote | Semanas | Casos baja | Casos media | Casos alta | |
|-|-|-|-|-|-|
| 2024-03-03 a 2024-12-08 | 41 | 358 | 1971 | 166 | **elegido** |
| 2009-12-06 a 2010-09-12 | 41 | 332 | 1027 | 109 | cumple |

Se elige el que tiene más casos en la zona con menos: 358 contra 332. Un cálculo aparte, sin las funciones del programa, da las mismas fechas y
casos en los dos.

### La interpretación de los picos pegados sí influyó
Leída al pie de la letra, la regla también admite los picos menores pegados al brote de 2024. Su ventana iría de septiembre de 2023 a julio de
2025 (95 a 97 semanas, unos 670 casos en la zona baja) y **ganaría**. Contiene el brote elegido y las olas de antes y después. La interpretación
quedó en el programa y en este reporte antes de descargar los casos (commit 1b2141b). Esta comparación se hizo después de ver el resultado.

### Lo que puede dar problemas en el ajuste
- **Zona media, dos picos:** mayo (67 casos por semana, suavizados) y septiembre (78). Un SIR da uno solo.
- **Zona baja, sin bajada completa:** al final quedan 6,4 casos por semana, el 44 % de su propio pico. El 20 % se mide sobre la suma de las zonas,
  donde manda la media.
- Si el SIR no describe el brote, la regla ya dice qué hacer (sección 3): se reporta y no se comparan las zonas. No se cambia de brote.
