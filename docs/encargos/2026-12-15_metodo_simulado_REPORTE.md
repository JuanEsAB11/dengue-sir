# Reporte · Encargo 03: integrador, ajuste y tamaño del brote

Fecha: 2026-12-15 · De: Claude Code · Para: JuanEs
Encargo: `docs/encargos/2026-12-15_metodo_simulado.md`. **Todo es simulado: nada de esto describe a Caldas.**

## Lo principal

1. **El RK4 propio y la verosimilitud están bien.**
2. **Con una sola curva de casos, γ no se puede estimar con una precisión útil.** Con γ libre, solo un caso de
   doce cumple los criterios: 2000 casos y variación Poisson.
3. **Con γ fijo en su valor verdadero, bastan brotes pequeños.** Cumplen los criterios todos los tamaños, de 50
   a 2000 casos, menos uno que falla por un punto.
4. **Lo que más pesa es acertar con γ, no tener muchos casos.** Con γ mal fijado, los intervalos del 95 %
   contienen el valor verdadero entre el 0 y el 12 % de las veces.

## 1. Integrador (`03_resumen.json`, `03_mapa_paso.csv`)

- Pendiente del error: 3,94, 3,96 y 3,91, con Rₑ(0) de 1,2, 1,5 y 2,0. Se esperaba cerca de 4.
- Paso escogido por JuanEs: 1/16 de semana. No se rompe en ninguna de las 36 combinaciones de los límites de
  búsqueda, y en 29 el error es menor de 0,1 %.

## 2. Ajuste de un brote de 1053 casos (`04_resumen.json`, `04_perfiles.csv`)

- L-BFGS-B llega al mejor valor en 49 de 50 arranques; Nelder-Mead, en 39. Once ajustes de Nelder-Mead y uno de
  L-BFGS-B declararon convergencia sin haber llegado.
- Intervalo del periodo infeccioso: de menos de 2 días a 17. El verdadero es 5.
- Rₑ(0), verdadero 1,5: de 1,18 a 3,00 con γ libre, y de 1,46 a 1,60 con γ fijo.

## 3. Tamaño del brote, con γ fijo en 5 días (`05_resumen.csv`)

| Casos esperados | k | Converge | Sesgo | Error < 20 % | Intervalo acierta | ¿Alcanza? |
|-|-|-|-|-|-|-|
| 2000 | 0 | 100 % | 0,0 % | 100 % | 95 % | sí |
| 1000 | 0 | 100 % | −0,1 % | 100 % | 94 % | sí |
| 500 | 0 | 100 % | 0,2 % | 100 % | 96 % | sí |
| 250 | 0 | 99 % | −0,1 % | 99 % | 95 % | sí |
| 100 | 0 | 100 % | 1,0 % | 100 % | 97 % | sí |
| 50 | 0 | 100 % | 0,6 % | 100 % | 93 % | sí |
| 2000 | 0,2 | 100 % | 0,4 % | 100 % | 92 % | sí |
| 1000 | 0,2 | 100 % | 0,0 % | 100 % | 95 % | sí |
| **500** | **0,2** | 100 % | 0,0 % | 100 % | **89 %** | **no** |
| 250 | 0,2 | 100 % | −0,1 % | 100 % | 93 % | sí |
| 100 | 0,2 | 100 % | 0,5 % | 100 % | 92 % | sí |
| 50 | 0,2 | 100 % | 1,2 % | 100 % | 94 % | sí |

- **El fallo de 500 no parece cosa del tamaño**, porque 250, 100 y 50 sí cumplen. Con 100 series, ese porcentaje
  varía unos tres puntos por azar. El criterio no se cambió.
- **Con k = 0,2 los intervalos salen algo estrechos en general.** Juntando los seis tamaños aciertan en 555 de 600
  series (92,5 %), frente a 570 de 600 (95 %) con k = 0.
- Con 50 casos, el 90 % central de las estimaciones de Rₑ(0) va de 1,41 a 1,65 con k = 0,2. Con 2000, de 1,45
  a 1,55. Una diferencia pequeña entre zonas no se vería con pocos casos.

**Con γ libre** falla sobre todo el error: queda por debajo de 20 % solo en el 36 a 64 % de las series con
k = 0,2, aun con 2000 casos.

## 4. Si el modelo se equivoca: 500 casos, k = 0,2 (`05_resumen.csv`)

| Prueba | Rₑ(0) verdadero | Mediana estimada | Intervalo acierta |
|-|-|-|-|
| γ fijo en 4 días (verdadero, 5) | 1,5 | 1,39 | 12 % |
| γ fijo en 7 días | 1,5 | 1,72 | 1 % |
| γ fijo en 14 días | 1,5 | 2,52 | 0 % |
| γ correcto, otro Rₑ(0) | 1,2 | 1,20 | 90 % |
| γ correcto, otro Rₑ(0) | 2,0 | 2,01 | 93 % |
| γ correcto, contagios con azar | 1,5 | 1,50 | 89 % |

## Ajustes que no convergieron

Cuatro de 3300: uno con γ fijo y tres con γ libre. En los cuatro, un solo arranque llegó al mejor valor. Cuentan
como fallos en la tabla. «Converge» se definió en el script antes de correrlo.

## Qué no se pudo comprobar

- **Cuántos casos hacen falta con datos reales.** El mínimo simulado es un piso. No se probaron retrasos
  variables, cambios en la notificación, clima, brotes que se solapan ni casos de fondo entre brotes.
- **Si el orden entre zonas se mantiene con un γ equivocado.** Es lo que más importa para comparar zonas, y no
  se simuló.
- **Otros tamaños de población.** Todo se hizo con N = 100 000, I(0) = 10 y el brote completo en 52 semanas.
- Un k mayor de 0,2.

## Diferencias con el encargo

- `scripts/ajuste.py` es un archivo nuevo, y hay una prueba más con γ fijo en 14 días. Aprobadas en la parada 2.
- La corrida completa terminó y escribió sus archivos, pero el sistema informó un código de salida −1. Se
  comprobó que están las 3300 filas, sin valores perdidos, y se repitió entera.
- La repetición completa dio archivos idénticos, incluida la figura.
- El piloto de cuatro series se movió a `_papelera/`.

## Qué espera tu decisión

1. El mínimo de casos para ajustar una zona.
2. El valor de γ para los datos reales (decisión 17), después de consultar la literatura.
3. Cambiar `docs/MODELO.md`, que todavía dice que γ se estima. Este encargo no permitía tocarlo.
