import matplotlib.pyplot as plt


def plot_results(data):

    plt.figure(figsize=(12,6))

    # stock price
    plt.plot(data["Close"], label="Stock Price", alpha=0.6)

    # moving averages
    plt.plot(data["Short_MA"], label="Short MA")
    plt.plot(data["Long_MA"], label="Long MA")

    # buy signals
    buy_signals = data[data["Signal"] == 1]
    plt.scatter(buy_signals.index, buy_signals["Close"], marker="^", color="green", label="Buy")

    # sell signals
    sell_signals = data[data["Signal"] == -1]
    plt.scatter(sell_signals.index, sell_signals["Close"], marker="v", color="red", label="Sell")

    plt.title("Trading Signals")
    plt.legend()
    plt.show()


def plot_portfolio(data):

    plt.figure(figsize=(12,6))

    plt.plot(data["Portfolio_Value"], label="Strategy")
    plt.plot(data["Buy_Hold_Value"], label="Buy & Hold")

    plt.title("Strategy vs Buy & Hold")

    plt.legend()
    plt.show()