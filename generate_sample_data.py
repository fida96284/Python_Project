
import pandas as pd
from pathlib import Path

prices = [100.0] * 20
prices += [100 + (i * 0.05) for i in range(1, 21)]
prices += [101 - (i * 0.05) for i in range(1, 21)]
rows = []

for i, close in enumerate(prices):
    open_price = prices[i - 1] if i > 0 else close

    rows.append({
        "Timestamp": pd.Timestamp("2026-12-01 09:15") + pd.Timedelta(minutes=i),
        "Open": open_price,
        "High": max(open_price, close) + 0.02,
        "Low": min(open_price, close) - 0.02,
        "Close": close,
        "Volume": 1000 + (i * 10)
    })

df = pd.DataFrame(rows)
output_path = Path("data/sample_market_data.csv")
df.to_csv(output_path, index=False)

print("Sample market data created successfully!")
print(f"Total candles: {len(df)}")
print(f"Saved to: {output_path}")
