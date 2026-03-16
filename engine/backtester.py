def run_backtest(data, initial_capital=10000):

    capital = initial_capital
    shares = 0
    portfolio_values = []

    for index, row in data.iterrows():

        price = row["Close"]
        signal = row["Signal"]

        if signal == 1 and shares == 0:
            shares = capital // price
            capital -= shares * price

        elif signal == -1 and shares > 0:
            capital += shares * price
            shares = 0

        portfolio_value = capital + shares * price
        portfolio_values.append(portfolio_value)

    data["Portfolio_Value"] = portfolio_values

    # BUY & HOLD BENCHMARK
    first_price = data["Close"].iloc[0]
    buy_hold_shares = initial_capital // first_price

    data["Buy_Hold_Value"] = buy_hold_shares * data["Close"]

    return data