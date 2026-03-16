import yfinance as yf
import pandas as pd


def load_stock_data(ticker, start="2020-01-01", end=None):

    print(f"Downloading data for {ticker}...")

    data = yf.download(ticker, start=start, end=end)

    # FIX: flatten multi-index columns
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    data = data.dropna()

    return data