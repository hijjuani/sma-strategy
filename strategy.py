import yfinance as yf
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from optimizer import download_data

def run_strategy(ticker, sma_short, sma_long, period="3y"):
    data = yf.download(ticker, period=period)
    data = data[["Close"]].rename(columns={"Close":"Price"})

    # Medias móviles
    data["SMA_short"] = data["Price"].rolling(sma_short).mean()
    data["SMA_long"] = data["Price"].rolling(sma_long).mean()

    # Señales
    data["Signal"] = 0
    data.loc[data["SMA_short"] > data["SMA_long"], "Signal"] = 1
    data.loc[data["SMA_short"] < data["SMA_long"], "Signal"] = -1

    # Retornos
    data["LogReturn"] = np.log(data["Price"] / data["Price"].shift(1))
    data["StrategyReturn"] = data["Signal"].shift(1) * data["LogReturn"]

    # Retorno acumulado
    data["CumulativeAsset"] = data["LogReturn"].cumsum().apply(np.exp)
    data["CumulativeStrategy"] = data["StrategyReturn"].cumsum().apply(np.exp)

    # Gráficos
    fig, axes = plt.subplots(2, 1, figsize=(12,10), sharex=True)

    # Precio + SMA + Señales
    axes[0].plot(data["Price"], label=ticker, alpha=0.6)
    axes[0].plot(data["SMA_short"], label=f"SMA {sma_short}", linestyle="--", alpha=0.8)
    axes[0].plot(data["SMA_long"], label=f"SMA {sma_long}", linestyle="--", alpha=0.8)
    buy = data[data["Signal"]==1]
    sell = data[data["Signal"]==-1]
    axes[0].scatter(buy.index, buy["Price"], marker="^", color="green", label="Compra")
    axes[0].scatter(sell.index, sell["Price"], marker="v", color="red", label="Venta")
    axes[0].set_title("Cruce de Medias Móviles - Señales")
    axes[0].legend()
    axes[0].grid(True)

    # Retorno acumulado
    axes[1].plot(data["CumulativeAsset"], label=f"{ticker} (Buy & Hold)")
    axes[1].plot(data["CumulativeStrategy"], label=f"Estrategia SMA {sma_short}/{sma_long}")
    axes[1].set_title("Backtesting: Crecimiento de $1 invertido")
    axes[1].set_xlabel("Fecha")
    axes[1].set_ylabel("Crecimiento de $1")
    axes[1].legend()
    axes[1].grid(True)
    plt.tight_layout()
    plt.show()

    # Métricas
    total_return_asset = data["CumulativeAsset"].iloc[-1]-1
    total_return_strategy = data["CumulativeStrategy"].iloc[-1]-1
    volatility_asset = data["LogReturn"].std()*np.sqrt(252)
    volatility_strategy = data["StrategyReturn"].std()*np.sqrt(252)
    sharpe_asset = (data["LogReturn"].mean()/data["LogReturn"].std())*np.sqrt(252)
    sharpe_strategy = (data["StrategyReturn"].mean()/data["StrategyReturn"].std())*np.sqrt(252)

    print(f"Rendimiento total (Buy & Hold): {total_return_asset*100:.2f}%")
    print(f"Rendimiento total (Estrategia): {total_return_strategy*100:.2f}%")
    print(f"Volatilidad (Buy & Hold): {volatility_asset*100:.2f}%")
    print(f"Volatilidad (Estrategia): {volatility_strategy*100:.2f}%")
    print(f"Sharpe Ratio (Buy & Hold): {sharpe_asset:.2f}")
    print(f"Sharpe Ratio (Estrategia): {sharpe_strategy:.2f}")

if __name__ == "__main__":
    from optimizer import optimize_sma
    ticker = "MSFT"
    period = "3y"
    data = download_data(ticker, period)
    best_short, best_long, best_sharpe, _ = optimize_sma(data)
    print(f"Usando mejor SMA encontrada: corta={best_short}, larga={best_long}, Sharpe={best_sharpe:.2f}")
    run_strategy(ticker, best_short, best_long, period)