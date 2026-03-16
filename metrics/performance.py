import numpy as np

def calculate_performance(data, initial_capital=10000):

    final_value = data["Portfolio_Value"].iloc[-1]

    total_return = (final_value - initial_capital) / initial_capital

    # daily returns
    returns = data["Portfolio_Value"].pct_change().dropna()

    # Sharpe ratio
    sharpe_ratio = (returns.mean() / returns.std()) * np.sqrt(252)

    # maximum drawdown
    cumulative_max = data["Portfolio_Value"].cummax()
    drawdown = (data["Portfolio_Value"] - cumulative_max) / cumulative_max
    max_drawdown = drawdown.min()

    results = {
        "Final Portfolio Value": final_value,
        "Total Return": total_return,
        "Sharpe Ratio": sharpe_ratio,
        "Max Drawdown": max_drawdown
    }

    return results