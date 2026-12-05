
import pandas as pd

from config import FAST_MA, SLOW_MA


def generate_signals(df):

    # Create a copy of the market data
    df = df.copy()

    # Calculate fast moving average
    df["Fast_MA"] = df["Close"].rolling(
        window=FAST_MA
    ).mean()

    # Calculate slow moving average
    df["Slow_MA"] = df["Close"].rolling(
        window=SLOW_MA
    ).mean()

    # Initially, there are no trading signals
    df["Signal"] = "HOLD"

    # Check for moving average crossovers
    for i in range(1, len(df)):

        previous_fast = df.loc[i - 1, "Fast_MA"]
        previous_slow = df.loc[i - 1, "Slow_MA"]

        current_fast = df.loc[i, "Fast_MA"]
        current_slow = df.loc[i, "Slow_MA"]

        # Skip rows where moving averages are unavailable
        if pd.isna(previous_fast) or pd.isna(previous_slow):
            continue

        if pd.isna(current_fast) or pd.isna(current_slow):
            continue

        # BUY: Fast MA crosses above Slow MA
        if (
            previous_fast <= previous_slow
            and current_fast > current_slow
        ):
            df.loc[i, "Signal"] = "BUY"

        # SELL: Fast MA crosses below Slow MA
        elif (
            previous_fast >= previous_slow
            and current_fast < current_slow
        ):
            df.loc[i, "Signal"] = "SELL"

    return df
