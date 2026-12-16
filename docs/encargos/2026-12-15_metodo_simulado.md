# Encargo 03 · El integrador, el ajuste y cuántos casos hacen falta
Fecha: 2026-12-15 · De: JuanEs · Para: el agente (Claude Code)
Guardar como: `docs/encargos/2026-12-15_metodo_simulado.md`
Estado: aprobado por JuanEs hasta la parada 1 (2026-12-15: «adelante, apruebo el encargo 03 hasta la parada 1») y hasta
la parada 2 («apruebo el paso de 1/16, sigue hasta la parada 2»). Paso del RK4: 1/16 de semana.
Pasos 4 a 6 aprobados («apruebo γ fijo, sigue con los pasos 4 a 6»), con tres ajustes: L-BFGS-B con cinco arranques,
una prueba más con γ fijo en 14 días, y `scripts/ajuste.py` como archivo nuevo.

## Para qué sirve
Comprobar el método con brotes simulados, donde se conoce la respuesta, antes de usar los datos reales.
Responde tres preguntas:
1. ¿El RK4 propio está bien, y qué paso conviene?
2. ¿El ajuste recupera β, γ, ρ, k e I(0), o algunos no se pueden separar?
3. ¿Cuántos casos necesita una zona para ajustarse? De aquí sale el mínimo de
   `docs/REGLA_DE_DECISION.md`, que se escribe después.

## Lee primero
1. `AGENTS.md`
2. `docs/TORRE_DE_CONTROL.md`
3. `docs/MODELO.md`: las ecuaciones salen de ahí y de ningún otro sitio.
4. `bibliografia/fichas/raue2009profile.md`, por los intervalos, y
   `bibliografia/fichas/karami2025comparative.md`, por los mínimos falsos.

## Reglas
1. Valen todas las de `AGENTS.md`. Semilla 2026 y Python de `.venv`.
2. No se usa ningún dato real. Cada resultado y cada figura dice «simulado».
3. No se instala nada: bastan numpy, scipy, pandas y matplotlib.
4. Los criterios del paso 6 no se cambian después de ver los resultados.
5. Un ajuste que no converge se cuenta y se reporta. No se descarta en silencio.

## Valores de la simulación
Son escenarios, no estimaciones de Caldas.

| Qué | Valor | De dónde sale |
|-|-|-|
| Periodo infeccioso, 7/γ | 5 días | `huber2018seasonal`, valor fijo |
| Rₑ(0) | 1,5; y 1,2 y 2,0 en la comprobación del paso 5 | propuesta |
| N | 100 000 | propuesta |
| I(0) | 10 | propuesta |
| k | 0 (Poisson) y 0,2 | 0,2 es uno de los valores de `king2015avoidable` |
| Duración | 52 semanas | propuesta |
| Casos esperados en el brote | 2000, 1000, 500, 250, 100 y 50 | propuesta; se logran cambiando ρ |

**Límites de búsqueda:** Rₑ(0) de 0,5 a 10; 7/γ de 2 a 21 días; ρ de 0,0001 a 1; k de 0 a 5; I(0) de 1 a
1000. β se obtiene como Rₑ(0)·γ: es el mismo modelo, con parámetros más fáciles de buscar.

## Pasos
1. **Integrador.** `scripts/sir.py`: ecuaciones, RK4 de paso fijo y contagios nuevos por semana.
   `scripts/03_error_rk4.py`: compara con `solve_ivp` (DOP853, tolerancia relativa de 1e-12) con pasos de
   1, 1/2, 1/4, 1/8, 1/16, 1/32 y 1/64 de semana.
   - Figura del error contra el paso, en escala logarítmica, con la pendiente medida. Se espera cerca de 4.
   - Comprobar que S + I + R = N.
   - Se elige el paso más grande con error relativo menor que 0,1 % en los contagios de cada semana.
2. **Verosimilitud.** En `scripts/sir.py`, la fórmula (7) de `docs/MODELO.md`. Se compara con `nbinom` y
   `poisson` de SciPy, también con k casi cero.
   **PARADA 1:** me muestras la pendiente, el paso elegido y estas comprobaciones.
3. **Ajuste de prueba.** `scripts/04_ajuste_prueba.py`: un brote simulado de 1000 casos, con k = 0,2.
   - Nelder-Mead y L-BFGS-B, cada uno con 50 arranques al azar.
   - Cuántos arranques llegan al mejor valor (a menos de 0,1 en −2·log L) y cuánto tarda cada método.
   - Perfil de verosimilitud de Rₑ(0), γ, ρ, k e I(0), con umbral de 3,84.
   - Con lo que tardó, una estimación del tiempo del paso 4.
   **PARADA 2:** me muestras el ajuste, los perfiles y el tiempo. Si γ o ρ salen con el perfil plano, me
   propones qué fijar y decido yo.
4. **Tamaño del brote.** `scripts/05_tamano_brote.py`: 100 series por cada combinación de tamaño y k (1200 en
   total), con el método y los arranques que salgan del paso 3. Se hace con γ libre y con γ fijo en su valor
   verdadero.
   - Para saber si el intervalo del 95 % contiene el valor verdadero basta reajustar con Rₑ(0) fijo en él y
     comparar con 3,84. Así no hay que trazar 1200 perfiles.
   - Se guarda una fila por serie, incluidas las que fallan.
5. **Qué pasa si el modelo se equivoca**, con 100 series de 500 casos y k = 0,2 en cada prueba:
   - γ fijo en un valor errado: 4 y 7 días.
   - Rₑ(0) verdadero de 1,2 y de 2,0.
   - Brotes generados con azar en los contagios, no solo en la notificación (`king2015avoidable`).
6. **Resumen.** Una tabla por tamaño de brote. Un tamaño «alcanza» si cumple los cuatro criterios:

   | Criterio para Rₑ(0) | Se pide |
   |-|-|
   | Series con ajuste que converge | al menos 95 % |
   | Sesgo de la mediana | como máximo 5 % |
   | Series con error menor de 20 % | al menos 90 % |
   | Intervalos del 95 % que contienen el valor verdadero | al menos 90 % |

   No decidas el mínimo de casos: muestra la tabla y lo decido yo.

## Qué no puedes tocar
- `AGENTS.md`, `CLAUDE.md`, `.claude/`, `docs/MODELO.md`, `docs/referencia/`, `datos/`, `bibliografia/`.
- Si una ecuación de `docs/MODELO.md` parece equivocada, no la cambies: para y pregúntame.

## Para y avísame cuando
- Llegues a las paradas 1 y 2.
- La pendiente del error no esté entre 3,5 y 4,5.
- El paso 4 o el 5 vaya a tardar más de dos horas: propón cómo reducirlo.
- Ningún tamaño cumpla los cuatro criterios.

## Está hecho cuando
- [x] Los tres scripts corren de principio a fin desde cero y dan dos veces los mismos números.
- [x] Cada cifra del reporte sale de un archivo de `resultados/`.
- [x] Están contados los ajustes que no convergieron.
- [x] El reporte dice qué no se pudo comprobar.
- [x] `docs/TORRE_DE_CONTROL.md` dice cómo correr los scripts.

## Qué entregas y dónde
- `scripts/sir.py`, `03_error_rk4.py`, `04_ajuste_prueba.py` y `05_tamano_brote.py`. Los números 01 y 02 quedan
  para los datos reales.
- `resultados/simulado/`: tablas `.csv` o `.json` y figuras `.png`.
- `docs/encargos/2026-12-15_metodo_simulado_REPORTE.md`, corto.
- La torre actualizada y una entrada nueva en la bitácora.

## Límite que hay que recordar
Los brotes simulados cumplen casi todo lo que supone el modelo; los reales no. El mínimo de casos que salga de
aquí es un piso: con datos reales puede hacer falta más.
