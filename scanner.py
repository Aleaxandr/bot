from scorer import score

def scan(symbols, data_loader, indicator_fn):
    best = None

    for s in symbols:
        df = data_loader(s)
        df = indicator_fn(df)

        signal, sc = score(df)

        if signal != "NO":
            if best is None or sc > best["score"]:
                best = {
                    "symbol": s,
                    "signal": signal,
                    "score": sc,
                    "price": df["close"].iloc[-1]
                }

    return best