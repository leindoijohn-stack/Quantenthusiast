requests
import pandas as pd
from datetime import datetime

# Binance API endpoint (1-hour candles)
url = "https://api.binance.com/api/v3/klines"

params = {
    "symbol": "BTCUSDT",
    "interval": "1h",
    "limit": 24   # last 24 hours
}

response = requests.get(url, params=params)
data = response.json()

# Extract relevant fields
rows = []
for candle in data:
    open_time = datetime.fromtimestamp(candle[0] / 1000)
    high_price = float(candle[2])  # HIGH = peak price of that hour
    
    rows.append({
        "Hour": open_time.strftime("%Y-%m-%d %H:%M"),
        "Peak Price (USD)": high_price
    })

df = pd.DataFrame(rows)

print(df)