# Testigo del encargo 06

> Nota de Claude Code: al testigo se le negó el permiso para guardar este informe. Lo guardó Claude Code el 2026-12-16 con autorización de JuanEs
> («autorizo, guarda el informe del testigo y haz las correcciones»), sin cambiar el texto. Solo se quitó el aviso inicial de que el informe no
> había quedado escrito. Las correcciones están en el reporte del encargo 06, sección «Revisión del testigo».

## Veredicto: la conclusión se sostiene, con correcciones
No hay hallazgos graves. Hay cuatro medios, y ninguno cambia la conclusión.

## Hallazgos
«Reporte» es `docs/encargos/2026-12-15_ajuste_REPORTE.md`; el número es la línea.

### Medios
1. **Las pruebas favorecen a la zona baja** (`scripts/14_prueba_ajuste.py:33-35`; reporte, 14 y 19). Lo recalculé con 200 pares por caso.
   - El tiempo verdadero de la zona baja es siempre 17,3 días, el centro de su información previa. Por eso Rₑ(0) acierta el 99,4 %.
   - Con 13 o 23 días, los extremos del rango aprobado, acierta del 64 al 78 %. En los extremos es normal acertar menos.
   - Si las dos zonas tardan 23 días y tienen igual Rₑ(0), hay diferencia falsa en 20 a 23 %.
   - *Corregir:* el «solo si en la zona media pasan 40 días» vale solo para lo que se probó. La velocidad no tiene este problema: acierta de 92 a 97 %.
2. **Falta probar la comparación de zonas cuando el brote no es un SIR** (`scripts/14_prueba_ajuste.py:115-144` y `171-181`; reporte, 22-31). Lo recalculé con 200 pares por caso.
   - Usé olas con igual Rₑ(0) e igual tiempo: dos picos en la media, y uno o dos más juntos en la baja.
   - La regla declara distinta velocidad en 99 a 100 %, con todos los ajustes «válidos».
   - Ahí sale más rápida la baja, al revés que en 2024. No explica el resultado real, pero muestra que la regla puede fallar.
   - *Corregir:* agregarlo al reporte.
3. **El corte del 10 % no apoya de verdad la diferencia** (reporte, 79 y 87-89). Lo recalculé.
   - En la zona baja esa ventana junta tres subidas, con máximos suavizados de 10,8, 14,4 y 9,6 casos por semana.
   - 219 de sus 577 casos están fuera del brote elegido. De ahí salen el 0,022 y el 95,40.
   - *Corregir:* decirlo, aunque la regla cuente esa variante a favor.
4. **No se explica por qué la diferencia desaparece con el 30 %** (reporte, 80 y 87-89). Lo recalculé.
   - Basta quitar las 4 últimas semanas: la subida de Q por velocidad pasa de 9,64 a 0,76, y por Rₑ(0), de 8,32 a 3,20.
   - Quitar solo la primera semana casi no cambia nada: 8,38 y 7,83.
   - En esas 4 semanas la zona baja tiene 6, 5, 9 y 11 casos. Parece el comienzo de la ola siguiente.
   - *Corregir:* decir que el resultado principal depende de esas semanas.

### Menores
5. **Primeras 8 semanas** (reporte, 67-69). Las cifras están bien (74 a 220 y 11 a 44). Pero de 6 en 6 semanas crece más la media: 2,3 contra 1,7 veces.
6. **Valle** (reporte, 63-64). No es exacto. El mínimo es 44, la semana del 19 de mayo; suavizado, la del 2 de junio. El 47 es del 16 y el 23 de junio. Falta decir que las 2 primeras semanas van por debajo de la curva.
7. **Límites 0,174 y 0,158** (reporte, 33-36). Se fijaron antes del ajuste, pero después de ver las curvas. Hay que decirlo.
8. **Autocorrelación alta** (reporte, 60-62). Puede venir de la forma de la curva o de semanas que no son independientes. En la zona media el dibujo muestra la forma; en la baja es menos claro.
9. **Conclusión** (reporte, 102-104). «No se puede afirmar» es un juicio aprobado por JuanEs, no una salida de la regla. Conviene separarlos.
10. **Poisson** (torre, entrada del 2026-12-16 00:18). Dice que la diferencia se mantiene con Poisson, pero ese ajuste no es válido en la zona media (56,1 % de semanas dentro).
11. **Piloto de 96 simulaciones** (reporte, 39). Sus archivos están en `_papelera/encargo06_piloto/`, no en `resultados/`.
12. **Límite del 10 % de infectados iniciales.** No está en `docs/MODELO.md` ni en la regla; sí en la torre y el programa.
13. **`resultados/ajuste_2024.png`.** El eje de abajo no tiene nombre, y «residuo» no dice su unidad.
14. **`docs/DATOS.md:3`.** Dice que no se ha descargado ningún archivo de casos; la línea 24 dice que hay 38.

## Respuestas
**1. El ajuste, con código propio: coincide.** Usé `solve_ivp`, `scipy.stats` y L-BFGS-B, sin importar nada de `scripts/`.

| | Rₑ(0) media / baja | r media / baja | Q media / baja | Sube por Rₑ(0) | Sube por r |
|-|-|-|-|-|-|
| Principal | 1,577 / 1,192 | 0,153 / 0,077 | 335,693 / 218,287 | 8,317 | 9,637 |
| Corte 30 % | 1,479 / 1,263 | 0,121 / 0,106 | 293,256 / 186,931 | 2,446 | 0,336 |

- Coinciden también los intervalos de los dos casos, y las fechas de los cortes del 10, 20 y 30 %.
- Coinciden las subidas de Q del corte del 10 %, Poisson y el γ común de 12, 17,3 y 23 días.
- `apoyo_2024.csv` no guarda Q para el corte del 30 %, así que esa no tiene con qué compararse.

**2. La conclusión sí sale de la regla,** con los matices de arriba. «No firme» tampoco prueba igualdad. Simulé 200 pares con el modelo ajustado como verdad: la regla declara las dos diferencias en 75 %, y de esos, el 75 % las conserva con el corte del 30 %.

**3. El orden se siguió, hasta donde git lo muestra.**
- El último commit de la regla es 303601c (19:18), y el de `MODELO.md`, 920e995 (21:23). La primera huella de la descarga es de las 22:22.
- El programa y los límites entraron en df61b3c (00:13:43). Los resultados reales son de las 00:14.
- `scripts/13_ajuste_brote.py` y sus módulos no cambiaron después.
- Git no prueba que nadie corriera el ajuste antes: el programa existe desde las 23:43, y los casos también estaban.

**4. Cifras del reporte.**
- *Recalculadas, coinciden:* parámetros, subidas de Q, semanas dentro del rango, autocorrelaciones, tramos de residuos, aciertos en conjunto, los máximos 0,461 y 0,421, y los límites.
- *Repetidas:* dos corridas de `--real` y `--apoyo` dan archivos idénticos a los guardados. `replicar.py 12 14` coincide, con diferencia cero.
- *Solo leídas, coinciden:* los 7 de 36 casos, la tabla de dos picos, el punto de quiebre y los R₀ con inmunidad.
- *No coincide:* el valle.

**5. Las pruebas prueban solo una parte** (hallazgos 1 y 2).
- «Una zona contra sí misma» casi no puede fallar. La de los programas 07 y 08 usa el mismo cálculo compilado.
- 108 pares con 50 arranques dan las mismas decisiones que con 10.
- La referencia de la autocorrelación es justa. Con los modelos ajustados, el 95 % queda bajo 0,173 y 0,168, y ninguno de 200 pares llega a lo observado.

**6. Limitaciones que faltan en el manuscrito.**
- El resultado depende de las 4 últimas semanas.
- La regla da por válidos ajustes con mala forma, y «no firme» no es «iguales».
- Los ρ estimados implican unos 255 000 contagios en la media (59 % de la población) y 28 000 en la baja (28 %), suponiendo que nadie era inmune.
- El intervalo de Rₑ(0) de la baja depende de que su tiempo entre contagios esté cerca de 17,3 días.
- La autocorrelación se escogió después de ver las curvas.
- Con un brote y dos zonas, nada se puede atribuir a la altitud. La regla ya lo dice, pero falta en la lista del encargo.

## No pude comprobar
- Guardar el informe final, por el permiso negado.
- Que los casos por zona salgan bien de los microdatos: no abrí `datos/`.
- Qué se vio y cuándo, más allá de los commits y las fechas de los archivos.
- El piloto original: vi los nombres de sus archivos, pero no los abrí.
- La prueba 14 completa: repetí muestras, y de los dos picos solo revisé los archivos guardados.
- El γ común de 30 días con mi código: no revisé esa salida. Sí coincide al repetir el programa 13.

Mis programas están en `C:/Users/USUARIO/.claude/jobs/df2f10ab/tmp/testigo06/`. Las simulaciones de las respuestas 2 y 5 sí usan los programas del proyecto, con 10 arranques salvo la de 50. Por las huellas de los archivos, en `resultados/`, `scripts/` y `docs/` solo cambió el borrador del testigo.
