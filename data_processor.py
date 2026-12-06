
import pandas as pd


def load_market_data(file_path):
    df = pd.read_csv(file_path)

    
    required_columns = [
        "Timestamp",
        "Open",
        "High",
        "Low",
        "Close",
        "Volume"
    ]

    
    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing required column: {column}")

   
    df = df[required_columns].copy()

    
    df["Timestamp"] = pd.to_datetime(
        df["Timestamp"], errors="coerce"
    )

    
    numeric_columns = [
        "Open",
        "High",
        "Low",
        "Close",
        "Volume"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

    
    df = df.dropna()

    
    df = df.drop_duplicates(
        subset="Timestamp", keep="first"
    )

    
    valid_rows = (
        (df["Open"] > 0) &
        (df["High"] > 0) &
        (df["Low"] > 0) &
        (df["Close"] > 0) &
        (df["Volume"] >= 0) &
        (df["High"] >= df["Low"]) &
        (df["High"] >= df[["Open", "Close"]].max(axis=1)) &
        (df["Low"] <= df[["Open", "Close"]].min(axis=1))
    )

    df = df[valid_rows]
    df = df.sort_values("Timestamp")
    df = df.reset_index(drop=True)

    return df
