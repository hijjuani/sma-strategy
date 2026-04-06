📈 SMA Strategy Optimizer & Backtesting Engine
📌 Descripción del Proyecto

Este proyecto implementa un sistema completo de:

📥 Descarga de datos financieros históricos
⚙️ Optimización de estrategia de cruce de medias móviles (SMA)
🔥 Visualización mediante heatmap del Sharpe Ratio
📊 Backtesting comparado contra Buy & Hold
📈 Evaluación de métricas de performance

El objetivo es encontrar la combinación óptima de medias móviles (SMA corta y larga) que maximiza el Sharpe Ratio, y luego evaluar su desempeño histórico.

Este proyecto fue desarrollado como parte de mi formación en finanzas cuantitativas y análisis de datos con Python.

🧠 Problema que Resuelve

El cruce de medias móviles es una de las estrategias más utilizadas en análisis técnico.

Sin embargo:

¿Qué ventanas de medias móviles deberían utilizarse?
¿La estrategia realmente mejora el rendimiento ajustado por riesgo?
¿Cómo se compara contra simplemente mantener el activo (Buy & Hold)?

Este proyecto responde esas preguntas mediante:

Exploración sistemática de combinaciones de SMA
Cálculo del Sharpe Ratio para cada combinación
Visualización matricial (heatmap)
Backtesting detallado de la mejor configuración

🏗️ Estructura del Proyecto
.
├── main.py
├── optimizer.py
├── strategy.py
└── README.md
⚙️ Funcionamiento del Código
1️⃣ Descarga de Datos
download_data(ticker, period)
Descarga datos usando yfinance
Calcula retornos logarítmicos
Limpia valores NaN
2️⃣ Optimización de SMA
optimize_sma(data)

Evalúa combinaciones:

SMA corta: 5 a 100 días
SMA larga: 20 a 200 días

Para cada combinación:

Genera señales (1 / -1)
Calcula retorno de estrategia
Calcula Sharpe Ratio anualizado
Guarda resultados en DataFrame

Devuelve:

best_short, best_long, best_sharpe, results_df
3️⃣ Heatmap de Resultados
plot_heatmap(results_df, ticker)
Construye matriz SMA_short vs SMA_long
Muestra Sharpe Ratio
Resalta la mejor combinación

Esto permite detectar visualmente zonas robustas vs. sobreajuste.

4️⃣ Backtesting
run_strategy(ticker, sma_short, sma_long)

Incluye:

Señales de compra/venta
Retorno acumulado
Comparación vs Buy & Hold
Métricas:
Rendimiento total
Volatilidad anualizada
Sharpe Ratio

También genera:

Gráfico de precio + SMAs + señales
Curva de crecimiento de $1 invertido
📊 Métricas Utilizadas
Retornos logarítmicos
Sharpe Ratio anualizado
Volatilidad anualizada
Cumulative returns

🚀 Cómo Ejecutarlo
1️⃣ Clonar repositorio
git clone https://github.com/hijjuani/sma-strategy.git
cd sma-strategy
2️⃣ Instalar dependencias
pip install -r requirements.txt

Dependencias principales:

numpy
pandas
yfinance
matplotlib
seaborn
3️⃣ Ejecutar
python main.py
🧪 Ejemplo

Actualmente el proyecto está configurado para:

ticker = "MSFT"
period = "3y"

Pero puede modificarse fácilmente en main.py.

📌 Posibles Mejoras Futuras
Agregar costos de transacción
Incorporar Stop Loss / Take Profit
Exportar resultados a CSV

⚠️ Disclaimer

Este proyecto es únicamente con fines educativos.
No constituye asesoramiento financiero.


📫 Contacto
LinkedIn: https://www.linkedin.com/in/juan-moyano-572043135/
Email: kndjuani@hotmail.com
GitHub: https://github.com/hijjuani

🧩 Qué Demuestra Este Proyecto
Programación estructurada en Python
Manejo de datos financieros
Pensamiento cuantitativo
Optimización paramétrica
Visualización analítica
Evaluación de riesgo-retorno
