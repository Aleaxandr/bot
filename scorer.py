def score(df):
    last = df.iloc[-1]
    price = last["close"]

    long = 0
    short = 0

    if last["RSI"] < 35:
        long += 25
    if last["RSI"] > 65:
        short += 25

    if last["MACD"] > last["MACD_sig"]:
        long += 25
    else:
        short += 25

    if price < last["BB_low"]:
        long += 20
    if price > last["BB_up"]:
        short += 20

    if last["ATR"] > df["ATR"].mean():
        long += 15
        short += 15

    if long > short:
        return "LONG", long
    elif short > long:
        return "SHORT", short
    return "NO", max(long, short)