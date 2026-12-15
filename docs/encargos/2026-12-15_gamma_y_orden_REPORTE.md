# Reporte del encargo 04 · γ y el orden entre zonas

Escrito: 2026-12-15 · Estado: partes A, B y C hechas. Todo lo de las partes B y C es simulado.

## Respuesta corta
**Un γ común sirve para comparar zonas solo si el tiempo entre contagios es igual en ellas.** Si en la zona fresca es más
largo, aparecen diferencias falsas y el orden puede invertirse.

**Con un γ por zona e información previa, las conclusiones falsas casi desaparecen,** y se cumplen los criterios en los 26 casos. El
costo es que muchas diferencias reales no se detectan, y tener más casos casi no ayuda.

## Parte A
Ocho fuentes nuevas, revisadas por el testigo. Opciones y valores en `docs/GAMMA.md`. JuanEs decidió 17,3 días.

## Parte B: resultados
A es la zona fresca y B la cálida, con 17,3 días. Ajuste con 17,3 días en las dos. Porcentajes sobre 100 pares, con 100 y
con 500 casos por zona (leídos de `resultados/simulado/06_resumen.csv`).

| Días verdaderos en A | Rₑ(0) verdadero, A y B | Qué se mide | 100 casos | 500 casos | ¿Cumple? |
|-|-|-|-|-|-|
| 17,3 | 1,5 y 1,5 | diferencia falsa (máximo 10 %) | 9 % | 7 % | sí |
| 17,3 | 1,5 y 1,65 | orden correcto (mínimo 90 %) | 96 % | 100 % | sí |
| 17,3 | 1,5 y 1,8 | orden correcto | 99 % | 100 % | sí |
| 23 | 1,5 y 1,5 | diferencia falsa | **58 %** | **98 %** | no |
| 23 | 1,65 y 1,5 | orden correcto | **37 %** | **28 %** | no |
| 23 | 1,8 y 1,5 | orden correcto | **87 %** | 95 % | solo con 500 |
| 30 | 1,5 y 1,5 | diferencia falsa | **99 %** | **100 %** | no |
| 30 | 1,65 y 1,5 | orden correcto | **1 %** | **0 %** | no |
| 30 | 1,8 y 1,5 | orden correcto | **25 %** | **5 %** | no |

Con 23 o 30 días en A y B transmitiendo más, el orden sale bien en 98 % o más, pero porque el error empuja hacia ese lado.

- **Más casos no lo arreglan:** hacen más segura la conclusión equivocada. Con 30 días y 1,65 contra 1,5, la diferencia se
  declara al revés en el 63 % de los pares con 100 casos y en el 99 % con 500.
- **La tabla de sensibilidad con un γ común no lo detecta.** Con 12, 17,3 y 30 días se llega a la misma decisión en el 98 %
  de los pares, acertada o no. La sensibilidad debe cambiar γ **por zona**.
- **Tener igual tiempo tampoco da mucha potencia con 100 casos:** la diferencia entre 1,5 y 1,65 se declara en el 38 % de
  los pares, y la que hay entre 1,5 y 1,8, en el 84 %.

## Por qué pasa
Los datos muestran qué tan rápido crece el brote, (Rₑ(0) − 1)·γ, y no Rₑ(0) y γ por separado. Al fijar mal γ sale:

Rₑ(0) estimado ≈ 1 + (Rₑ(0) verdadero − 1) · (días fijados / días verdaderos)

Con 17,3 días fijados y 30 verdaderos, 1,65 se vuelve 1,37; la mediana simulada es 1,36. En todos los casos revisados con
17,3 días fijados la fórmula difiere de la simulación en unas dos centésimas como máximo.

## Qué se podrá afirmar al comparar zonas
- **Sí:** en qué zona crece más rápido el brote. No depende de γ.
- **Sí, con condición:** en qué zona es mayor Rₑ(0), si el tiempo entre contagios es igual en las dos.
- **No, con γ común:** que la altitud cambia Rₑ(0), porque el mismo resultado sale de un tiempo más largo en el frío.

## Comprobaciones
- 7800 ajustes, sin vacíos. No convergieron 18 y cuentan como fallo: en 16 solo un arranque de cinco llegó al mínimo, y en 2
  el ajuste separado quedó en un mínimo peor. Con los datos reales hay que usar más de cinco arranques.
- El ajuste conjunto con un arranque dio en el piloto lo mismo que con tres: diferencia máxima de 6·10⁻⁷ en −2·log L.
- La curva compilada con numba da resultados idénticos a la anterior (2000 curvas, piloto y archivos `04_*`).
- La parte B corrida dos veces completa dio archivos idénticos (`06_pares.csv`, `06_resumen.csv` y `06_resumen.json`).

## Parte C: un γ por zona con información previa
Información previa aprobada: zona cálida, 17,3 días (95 % entre 13 y 23); zona fresca, 23 días (95 % entre 15 y 35). Mismas series
simuladas de la parte B. Los valores salen de `resultados/simulado/07_resumen.csv`.

| Criterio | Se pide | Peor caso de los 26 | ¿Cumple? |
|-|-|-|-|
| El intervalo de Rₑ(0) contiene el valor verdadero | al menos 90 % | 90 % | sí |
| Diferencia falsa | como máximo 10 % | 3 % | sí |
| Diferencia al revés, contando lo que no converge | como máximo 5 % | 3 % | sí |

Ninguna diferencia declarada salió al revés: ese 3 % son pares que no convergieron.

**Con qué frecuencia se detecta una diferencia que sí existe:**

| Rₑ(0) verdadero, A y B | Días verdaderos en A | 100 casos | 500 casos |
|-|-|-|-|
| 1,5 y 1,65 | 17,3 / 23 / 30 | 0 / 0 / 40 % | 0 / 0 / 41 % |
| 1,5 y 1,8 | 17,3 / 23 / 30 | 2 / 21 / 79 % | 0 / 23 / 93 % |
| 1,65 y 1,5 | 23 / 30 | 1 / 0 % | 0 / 0 % |
| 1,8 y 1,5 | 23 / 30 | 12 / 1 % | 22 / 0 % |

- **El límite es γ, no el número de casos.** De 100 a 500 casos, el ancho mediano del intervalo de la zona fresca solo baja de 0,57 a
  0,51, y el de la cálida, de 0,43 a 0,37. Lo que haría falta es conocer mejor el tiempo entre contagios.
- **Las detecciones del 40 al 93 % con 30 días son en parte suerte:** ahí el tiempo verdadero es más largo que el centro de la
  información previa, y el error empuja hacia la respuesta correcta.
- **Si el tiempo verdadero no está en el centro de la información previa, la estimación se corre.** Con 17,3 días verdaderos en la
  zona fresca, 1,5 sale en 1,69 con 100 casos. El intervalo lo cubre, pero el valor central no debe leerse solo.
- 17 de 2600 pares no convergieron. En 2 de ellos una zona quedó en un mínimo malo (Rₑ(0) cerca de 0,8).

**Punto de quiebre.** Con los dos Rₑ(0) estimados con un mismo γ, el orden se invierte si el tiempo entre contagios de la zona con
menor Rₑ(0) es, frente al de la otra, más de (Rₑ mayor − 1) / (Rₑ menor − 1) veces más largo. Ejemplo: 1,37 y 1,50 se invierten si es más de
1,35 veces más largo (23 días contra 17,3 son 1,33 veces). Se obtiene de la fórmula de la sección «Por qué pasa».

**Comprobaciones:** los intervalos coinciden con Nelder-Mead en dos casos (milésimas); los cuatro primeros pares son idénticos a los del
piloto; 2600 pares sin vacíos. La corrida completa de la parte C no se repitió.

## Propuesta para los datos reales (sin aprobar)
1. **Principal:** velocidad de crecimiento por zona, que no depende de γ, y Rₑ(0) con un γ por zona e información previa.
2. **De apoyo:** Rₑ(0) con 17,3 días en todas las zonas, con el punto de quiebre al lado.
3. Antes de ver los casos, fijar la información previa de cada zona con su temperatura.
4. Usar 50 arranques por ajuste.

## Cambios frente al encargo
- Se agregaron, antes de correr, los pares en que la zona fresca transmite más.
- 23 días se usó como valor verdadero, pero no como valor fijado.
- Se instaló numba 0.68.1 en `.venv`. El piloto quedó en `_papelera/encargo04_piloto/`.

## No se pudo comprobar
- Cuánto cambia el tiempo entre contagios en las zonas de Caldas: falta la temperatura de cada una, y por debajo de 22 °C no
  hay valores publicados. Los rangos de la parte C son una propuesta nuestra, no un valor publicado.
- Qué pasa si los datos no siguen un SIR: aquí se simula y se ajusta con el mismo modelo, que es el caso favorable.
- Zonas con número de casos muy distinto, u otros valores de k.
