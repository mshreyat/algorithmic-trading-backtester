import pandas as pd


def calculate_moving_averages(data, short_window=20, long_window=50):
    """
    Calculate short and long moving averages.

    Parameters:
        data (DataFrame): stock price dataset
        short_window (int): short moving average period
        long_window (int): long moving average period

    Returns:
        DataFrame with moving averages
    """

    data["Short_MA"] = data["Close"].rolling(window=short_window).mean()
    data["Long_MA"] = data["Close"].rolling(window=long_window).mean()

    return data