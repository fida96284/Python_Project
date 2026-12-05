
import pandas as pd


def load_market_data(file_path):

    # Read CSV file
    df = pd.read_csv(file_path)

    # Required columns
    required_columns = [
        "Timestamp",
        "Open",
        "High",
        "Low",
        "Close",
        "Volume"
    ]

    # Check required columns
    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing required column: {column}")

    # Keep only required columns
    df = df[required_columns].copy()

    # Convert timestamp into datetime format
    df["Timestamp"] = pd.to_datetime(
        df["Timestamp"], errors="coerce"
    )

    # Convert market values into numeric format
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

    # Remove rows with missing or invalid values
    df = df.dropna()

    # Remove duplicate timestamps (keep first record)
    df = df.drop_duplicates(
        subset="Timestamp", keep="first"
    )

    # Validate prices and volume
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

    # Sort records by timestamp
    df = df.sort_values("Timestamp")

    # Reset row numbering
    df = df.reset_index(drop=True)

    return df
