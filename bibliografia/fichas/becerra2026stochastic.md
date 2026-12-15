# becerra2026stochastic

**Referencia.** Becerra-Becerra, D. A., Rangel, J., y Arunachalam, V. (2026). Stochastic modeling, analysis, and simulation of Dengue in Valle del Cauca: A case study. *Mathematical Biosciences and Engineering*, 23(2), 266-290.

- DOI: 10.3934/mbe.2026011
- Enlace abierto: https://www.aimspress.com/article/doi/10.3934/mbe.2026011 (2026-12-15)
- Tipo: artículo de revista. En línea desde el 30 de diciembre de 2025.
- **Qué se verificó:** resumen, pies de figura y lista de referencias en la página de la editorial. El texto completo solo está en PDF y no se descargó.
- **Aviso resuelto (2026-12-15):** el texto de retractación de journal.hep.com.cn es de plantilla y sale también en otros artículos. Ni la editorial, ni Crossref, ni PubMed registran retractación.

## Resumen propio

- **Pregunta:** cómo se comporta el dengue por grupos de edad en el Valle del Cauca y cómo pronosticarlo.
- **Región y periodo:** Valle del Cauca, 2013 a 2023.
- **Datos:** casos del SIVIGILA; las figuras los muestran por mes y grupo de edad.
- **Modelo:** SIR en humanos y SI en mosquitos, con azar (ecuaciones diferenciales estocásticas) y dos grupos de edad: de 0 a 17 años, y de 18 en adelante. Las ecuaciones no están en la página: por confirmar. Aparte, un modelo de series de tiempo (SARIMA) para la incidencia mensual.
- **Estimación:** unos parámetros se fijan con la literatura y otros se estiman; la página no dice con qué método.
- **Método numérico:** Euler-Maruyama para simular.
- **Altitud o temperatura:** no lo dice la página.
- **Hallazgo principal:** los dos grupos de edad siguen patrones distintos y la mayor carga de infección está en los adultos.

## Datos para las decisiones de la torre

- **Forma de la incidencia:** no lo dice la página.
- **Qué es N:** no lo dice la página.
- **Incluye mosquito:** sí, por la estructura SIR-SI.
- **Qué se compara con los casos:** un pie de figura indica que las infecciones observadas se superponen a las simuladas; la cantidad exacta, por confirmar.
- **Condiciones iniciales:** no lo dice la página.
- **Unidad de tiempo:** las figuras de casos son mensuales; la del modelo, por confirmar.
- **Lugar y periodo:** Valle del Cauca, 2013 a 2023.
- **Método de estimación:** por confirmar; sus referencias sugieren mínimos cuadrados con SciPy (deducción).
- **Valores de β, γ y R₀:** no están en la página.

## Por qué sirve

Es el trabajo más reciente encontrado que aplica un modelo de compartimentos a un departamento con datos del SIVIGILA, y viene de un grupo de estadística de la UNAL. Vale la pena leer el texto completo.
