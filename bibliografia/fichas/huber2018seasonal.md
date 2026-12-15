# huber2018seasonal

**Referencia.** Huber, J. H., Childs, M. L., Caldwell, J. M., y Mordecai, E. A. (2018). Seasonal temperature variation influences climate suitability for dengue, chikungunya, and Zika transmission. *PLoS Neglected Tropical Diseases*, 12(5), e0006451.

- DOI: 10.1371/journal.pntd.0006451
- Enlace abierto: https://pmc.ncbi.nlm.nih.gov/articles/PMC5963813 (2026-12-15)
- Tipo: artículo de revista.
- **Qué se verificó:** texto en HTML, salvo el último tramo de la página y el apéndice, leído mediante el extracto automático de la herramienta. La tabla 1 se consultó dos veces y dio los mismos valores. La web pierde fracciones, raíces y exponentes: todas las ecuaciones de abajo están reconstruidas y hay que cotejarlas con el PDF.

## Resumen propio

- **Pregunta:** cómo influyen la temperatura media y su variación a lo largo del año en el tamaño de una epidemia transmitida por *Aedes aegypti*.
- **Región y periodo:** simulaciones generales y veinte ciudades del mundo, con temperaturas de 2016. Incluye Bogotá, Medellín, Cali, Barranquilla y Cartagena.
- **Datos:** temperaturas medias mensuales de Weather Underground. En lo leído no hay ajuste a casos notificados.
- **Modelo:** SEI en mosquitos y SEIR en humanos, con la temperatura dentro de los parámetros del mosquito y del virus.
- **Ecuaciones (reconstruidas):** dSv/dt = EFD·pEA·MDR·μ⁻¹·Nv·(1 − Nv/K) − (a·pMI·Ih/Nh + μ)·Sv; dEv/dt = a·pMI·(Ih/Nh)·Sv − (PDR + μ)·Ev; dIv/dt = PDR·Ev − μ·Iv; dSh/dt = −a·b·(Iv/Nh)·Sh; dEh/dt = a·b·(Iv/Nh)·Sh − δ·Eh; dIh/dt = δ·Eh − η·Ih; dRh/dt = η·Ih. Dependen de la temperatura EFD, pEA, MDR, μ, a, pMI, PDR, b y K.
- **Estimación:** ninguna con casos. Toma las curvas térmicas ya ajustadas por Mordecai et al. (2017).
- **Altitud o temperatura:** la temperatura cambia en el tiempo. La altitud no aparece en lo leído.
- **Hallazgo principal:** con poca variación estacional, las mayores epidemias salen con medias de 25 a 35 °C. Con más variación, ese intervalo se corre hacia medias más frescas.

## Datos para las decisiones de la torre

- **Departamentos o lugares:** cinco ciudades colombianas, sin datos por departamento.
- **Rango de altitudes, cortes y justificación:** no los da.
- **Temperatura asociada (media anual de 2016) y proporción final de infectados sin inmunidad previa:** Bogotá 14,7 °C y 0,0001; Medellín 17,9 °C y 0,0025; Cali 25,1 °C y 0,9909; Barranquilla 28,8 °C y 0,9997; Cartagena 28,6 °C y 0,9997. Los autores las presentan como cotas superiores.
- **Medida de dengue o del vector:** tamaño final simulado de la epidemia.
- **Funciones de la temperatura (T en °C):** Brière, c·T·(T − T0)·(Tm − T)^(1/2); cuadrática, c·(T − T0)·(T − Tm), con c negativa. Fuera del intervalo entre T0 y Tm valen cero, salvo la mortalidad μ (ver abajo).

| Parámetro | Unidad | Función | c | T0 (°C) | Tm (°C) |
|---|---|---|---|---|---|
| a, tasa de picadura | por día | Brière | 2,02e-4 | 13,35 | 40,08 |
| EFD, huevos por hembra | por día | Brière | 8,56e-3 | 14,58 | 34,61 |
| pEA, supervivencia de huevo a adulto | probabilidad | cuadrática | −5,99e-3 | 13,56 | 38,29 |
| MDR, desarrollo de huevo a adulto | por día | Brière | 7,86e-5 | 11,36 | 39,17 |
| lf, vida del adulto | días | cuadrática | −1,48e-1 | 9,16 | 37,73 |
| b, mosquito que llega a ser infeccioso | probabilidad | Brière | 8,49e-4 | 17,05 | 35,83 |
| pMI, infección del mosquito | probabilidad | Brière | 4,91e-4 | 12,22 | 37,46 |
| PDR, incubación en el mosquito | por día | Brière | 6,65e-5 | 10,68 | 45,90 |

- **Relación entre μ y lf:** μ = 1/lf entre T0 y Tm. Fuera de ese intervalo, μ = 24 por día.
- **Temperatura en el año:** T(t) = ((Tmax − Tmin)/2)·sen(2πt/365) + Tmedia, con t en días y las T como extremos y media de los promedios mensuales.
- **Capacidad de mosquitos K(T):** función tipo Arrhenius con máximo a 29 °C y energía de activación 0,5. K(T) = [(F − μ(T0)) / F]·Nm·exp(−EA·(T − T0)² / (κB·(T + 273)·(T0 + 273))), con F = EFD·pEA·MDR·μ⁻¹ evaluada en T0, EA = 0,5, κB = 8,617·10⁻⁵ eV/K y Nm la capacidad máxima (ecuación 8). Aquí T0 = 29 °C es la temperatura de referencia, no la mínima de la tabla.
- **Valores fijos:** incubación humana de 5,9 días, periodo infeccioso humano de 5,0 días, dos mosquitos por persona a 29 °C.
- **Forma de la incidencia:** dividida por Nh en las dos direcciones del contagio.
- **¿Compara parámetros entre zonas?** Compara resultados entre ciudades, no β, γ ni R₀ estimados.
- **Periodo:** temperaturas de 2016.

## Dudas

- La media de 17,9 °C para Medellín parece baja para esa ciudad (coincide con el aeropuerto de Rionegro, a 2137 m, y no con la ciudad; deducción). El artículo no nombra la estación. La aptitud casi nula de Medellín depende de ese dato: **no usar el resultado de Medellín.**
- La proporción de Bogotá, 0,0001, es la misma con la que empieza la simulación: significa que no hubo contagio.
- Revisada por el testigo y corregida el 2026-12-15. Sus 24 números de la tabla 1 coinciden con la fuente.

## Por qué sirve

Da, en una sola tabla, funciones de temperatura con parámetros y unidades, puestas dentro de un sistema de ecuaciones diferenciales. Es un ejemplo completo de la opción «parámetros como función de la temperatura».
