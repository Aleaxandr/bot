import time
import config
from data import get_candles
from indicators import add_indicators
from scanner import scan
from telegram_bot import send

while True:
    best = scan(
        config.SYMBOLS,
        lambda s: get_candles(s, config.INTERVAL),
        add_indicators
    )

    if best and best["score"] > config.SCORE_THRESHOLD:
        msg = f"""🔥 SIGNAL
{best['symbol']}
{best['signal']}
Score: {best['score']}
Price: {best['price']}
"""
        send(msg)
        print(msg)

    time.sleep(60)