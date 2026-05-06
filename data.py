import requests
import pandas as pd

def get_candles(symbol, interval="15m", limit=200):
    url = "https://api.binance.com/api/v3/klines"
    params = {"symbol": symbol, "interval": interval, "limit": limit}
    data = requests.get(url, params=params, timeout=10).json()

    df = pd.DataFrame(data, columns=[
        "time","open","high","low","close","volume",
        "_1","_2","_3","_4","_5","_6"
    ])

    df = df[["time","open","high","low","close","volume"]]
    df = df.astype(float)
    df["time"] = pd.to_datetime(df["time"], unit="ms")
    return df