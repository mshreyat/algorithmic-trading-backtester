import pandas as pd

def generate_signals(data):

    data["Signal"] = 0

    # BUY signal
    data.loc[data["Short_MA"] > data["Long_MA"], "Signal"] = 1

    # SELL signal
    data.loc[data["Short_MA"] < data["Long_MA"], "Signal"] = -1

    return data