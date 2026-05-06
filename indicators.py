import numpy as np

def add_indicators(df):
    c = df["close"]

    delta = c.diff()
    gain = delta.clip(lower=0).rolling(14).mean()
    loss = -delta.clip(upper=0).rolling(14).mean()
    rs = gain / loss
    df["RSI"] = 100 - (100/(1+rs))

    ema12 = c.ewm(span=12).mean()
    ema26 = c.ewm(span=26).mean()
    df["MACD"] = ema12 - ema26
    df["MACD_sig"] = df["MACD"].ewm(span=9).mean()

    sma = c.rolling(20).mean()
    std = c.rolling(20).std()
    df["BB_up"] = sma + 2*std
    df["BB_low"] = sma - 2*std

    tr = np.maximum(df["high"]-df["low"],
         np.maximum(abs(df["high"]-c.shift()),
                    abs(df["low"]-c.shift())))
    df["ATR"] = tr.rolling(14).mean()

    return df