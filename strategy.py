
import pandas as pd

from config import FAST_MA, SLOW_MA
def generate_signals(df):

    df = df.copy()

    df["Fast_MA"] = df["Close"].rolling(
        window=FAST_MA
    ).mean()

    df["Slow_MA"] = df["Close"].rolling(
        window=SLOW_MA
    ).mean()
    df["Signal"] = "HOLD"

    for i in range(1, len(df)):

        previous_fast = df.loc[i - 1, "Fast_MA"]
        previous_slow = df.loc[i - 1, "Slow_MA"]

        current_fast = df.loc[i, "Fast_MA"]
        current_slow = df.loc[i, "Slow_MA"]

        if pd.isna(previous_fast) or pd.isna(previous_slow):
            continue

        if pd.isna(current_fast) or pd.isna(current_slow):
            continue

        if (
            previous_fast <= previous_slow
            and current_fast > current_slow
        ):
            df.loc[i, "Signal"] = "BUY"

        elif (
            previous_fast >= previous_slow
            and current_fast < current_slow
        ):
            df.loc[i, "Signal"] = "SELL"

    return df
