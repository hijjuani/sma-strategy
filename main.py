from optimizer import download_data, optimize_sma
from strategy import run_strategy

def main():
    ticker = "MSFT"
    period = "3y"

    # 1️⃣ Descargar datos
    data = download_data(ticker, period)

    # 2️⃣ Optimizar SMA
    best_short, best_long, best_sharpe, results_df = optimize_sma(data)
    print(f"Mejor configuración encontrada: SMA corta={best_short}, SMA larga={best_long}, Sharpe={best_sharpe:.2f}")

    # 3️⃣ Mostrar heatmap
    from optimizer import plot_heatmap
    plot_heatmap(results_df, ticker)

    # 4️⃣ Ejecutar estrategia con la mejor SMA
    run_strategy(ticker, best_short, best_long, period)

if __name__ == "__main__":
    main()