import numpy as np
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt
import seaborn as sns

def download_data(ticker, period="3y"):
    data = yf.download(ticker, period=period)
    data["LogReturn"] = np.log(data["Close"] / data["Close"].shift(1))
    data = data.dropna()
    return data

def optimize_sma(data, short_windows=range(5,105,5), long_windows=range(20,210,10)):
    results = []
    for short in short_windows:
        for long in long_windows:
            if short >= long:
                continue
            df = data.copy()
            df["SMA_short"] = df["Close"].rolling(short).mean()
            df["SMA_long"] = df["Close"].rolling(long).mean()
            df["Signal"] = np.where(df["SMA_short"] > df["SMA_long"], 1, -1)
            df["StrategyReturn"] = df["Signal"].shift(1) * df["LogReturn"]
            df = df.dropna()
            sharpe = (df["StrategyReturn"].mean() / df["StrategyReturn"].std()) * np.sqrt(252)
            results.append([short, long, sharpe])
    results_df = pd.DataFrame(results, columns=["SMA_short","SMA_long","Sharpe"])
    best = results_df.sort_values(by="Sharpe", ascending=False).iloc[0]
    return int(best["SMA_short"]), int(best["SMA_long"]), best["Sharpe"], results_df

def plot_heatmap(results_df, ticker):
    heatmap_data = results_df.pivot(index="SMA_short", columns="SMA_long", values="Sharpe")
    plt.figure(figsize=(10,7))
    sns.heatmap(
        heatmap_data, annot=True, fmt=".3f", cmap="RdYlGn",
        cbar_kws={"label":"Sharpe Ratio"}, linewidths=0.5, linecolor="gray",
        vmax=heatmap_data.max().max(), vmin=heatmap_data.min().min()
    )
    best = results_df.iloc[0]
    plt.scatter(best["SMA_long"]+0.5, best["SMA_short"]+0.5,
                s=200, edgecolor="black", facecolor="none", linewidth=2)
    plt.title(f"Heatmap del Sharpe Ratio\n({ticker} - Optimización SMA)")
    plt.xlabel("SMA Larga")
    plt.ylabel("SMA Corta")
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    ticker = "MSFT"
    period = "3y"
    data = download_data(ticker, period)
    best_short, best_long, best_sharpe, results_df = optimize_sma(data)
    print(f"Mejor configuración: SMA corta={best_short}, SMA larga={best_long}, Sharpe={best_sharpe:.2f}")
    plot_heatmap(results_df, ticker)