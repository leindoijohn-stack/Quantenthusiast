import requests
import pandas as pd
from datetime import datetime
import time

balance = 1000
position = 0

while True:
    url = "https://api.binance.com/api/v3/klines"
    params = {"symbol": "BTCUSDT", "interval": "1h", "limit": 50}
    data = requests.get(url, params=params).json()

    closes = [float(c[4]) for c in data]
    df = pd.DataFrame(closes, columns=["Close"])

    df["MA5"] = df["Close"].rolling(5).mean()
    df["MA10"] = df["Close"].rolling(10).mean()

    latest = df.iloc[-1]

    # BUY
    if latest["MA5"] > latest["MA10"] and position == 0:
        position = balance / latest["Close"]
        balance = 0
        print("BUY at", latest["Close"])

    # SELL
    elif latest["MA5"] < latest["MA10"] and position > 0:
        balance = position * latest["Close"]
        position = 0
        print("SELL at", latest["Close"])

    print("Balance:", balance if position == 0 else position * latest["Close"])

    time.sleep(60)  # runs every minute