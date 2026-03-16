from data.data_loader import load_stock_data
from indicators.moving_average import calculate_moving_averages
from strategies.ma_crossover import generate_signals
from engine.backtester import run_backtest
from metrics.performance import calculate_performance
from visualization.plots import plot_results, plot_portfolio
def main():

    ticker = "AAPL"

    data = load_stock_data(ticker)

    data = calculate_moving_averages(data)

    data = generate_signals(data)

    data = run_backtest(data)

    print(data[["Close","Signal","Portfolio_Value"]].tail())

    results = calculate_performance(data)

    print("\nPerformance Metrics")

    for key, value in results.items():
        print(f"{key}: {value}")

    plot_results(data)

    plot_portfolio(data)    


if __name__ == "__main__":
    main()