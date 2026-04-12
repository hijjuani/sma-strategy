# SMA Strategy Optimizer & Backtesting Engine

## Descripción

Sistema de optimización y backtesting de una estrategia de cruce de
medias móviles (SMA), evaluada mediante Sharpe Ratio y comparada contra
Buy & Hold.

Incluye:

-   Descarga de datos históricos
-   Optimización paramétrica de SMA
-   Heatmap del Sharpe Ratio
-   Backtesting completo
-   Métricas de rendimiento y riesgo

![image alt](https://github.com/hijjuani/sma-strategy-dashboard/blob/937b41dcd01a32441665bd8b829a4be3cf80bb01/Example%20Heatmap.png)

![image alt](https://github.com/hijjuani/sma-strategy-dashboard/blob/937b41dcd01a32441665bd8b829a4be3cf80bb01/Example%20Strategy.png)

------------------------------------------------------------------------

## Problema

El cruce de medias móviles es una estrategia clásica de análisis
técnico.

Preguntas que aborda este proyecto:

-   ¿Qué combinación de ventanas es óptima?
-   ¿La estrategia mejora el rendimiento ajustado por riesgo?
-   ¿Es superior al Buy & Hold?

El proyecto responde estas preguntas mediante optimización sistemática y
evaluación cuantitativa.

------------------------------------------------------------------------

## Estructura del Proyecto

    .
    ├── main.py
    ├── optimizer.py
    ├── strategy.py
    └── README.md

------------------------------------------------------------------------

## Funcionamiento

### 1. Descarga de datos

``` python
download_data(ticker, period)
```

-   Descarga datos con yfinance
-   Calcula retornos logarítmicos
-   Limpia valores faltantes

### 2. Optimización

``` python
optimize_sma(data)
```

Explora combinaciones:

-   SMA corta: 5 a 100 días
-   SMA larga: 20 a 200 días

Para cada combinación:

-   Genera señales
-   Calcula retornos de estrategia
-   Calcula Sharpe Ratio anualizado
-   Guarda resultados en un DataFrame

Devuelve:

``` python
best_short, best_long, best_sharpe, results_df
```

### 3. Visualización

``` python
plot_heatmap(results_df, ticker)
```

-   Construye matriz SMA_short vs SMA_long
-   Visualiza Sharpe Ratio
-   Marca la mejor combinación

### 4. Backtesting

``` python
run_strategy(ticker, sma_short, sma_long)
```

Incluye:

-   Señales de compra/venta
-   Retorno acumulado
-   Comparación contra Buy & Hold

Métricas:

-   Rendimiento total
-   Volatilidad anualizada
-   Sharpe Ratio

------------------------------------------------------------------------

## Métricas Utilizadas

-   Retornos logarítmicos
-   Volatilidad anualizada
-   Sharpe Ratio anualizado
-   Retorno acumulado

------------------------------------------------------------------------

## Instalación

Clonar repositorio:

``` bash
git clone https://github.com/hijjuani/sma-strategy.git
cd sma-strategy
```

Instalar dependencias:

``` bash
pip install -r requirements.txt
```

Dependencias principales:

-   numpy
-   pandas
-   yfinance
-   matplotlib
-   seaborn

------------------------------------------------------------------------

## Ejecutar

``` bash
python main.py
```

------------------------------------------------------------------------

## Configuración actual

``` python
ticker = "MSFT"
period = "3y"
```

Editable en main.py.

------------------------------------------------------------------------

## Posibles Mejoras Futuras

-   Incorporar costos de transacción
-   Agregar Stop Loss / Take Profit
-   Implementar Walk-Forward Validation
-   Calcular Max Drawdown
-   Agregar Sortino Ratio
-   Exportar resultados a CSV

------------------------------------------------------------------------

## Disclaimer

Proyecto con fines educativos. No constituye asesoramiento financiero.

------------------------------------------------------------------------

## Autor

Ingeniero Industrial enfocado en finanzas cuantitativas y análisis de
datos.

Contacto:

-   LinkedIn: https://www.linkedin.com/in/juan-moyano-572043135/
-   Email: kndjuani@hotmail.com
-   GitHub: https://github.com/hijjuani
