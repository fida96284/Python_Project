
import pandas as pd

from strategy import generate_signals


def test_moving_average_calculation():

    # Create sample closing prices
    prices = list(range(100, 80, -1))
    prices += list(range(82, 121))
    prices += list(range(120, 79, -1))

    df = pd.DataFrame({
        "Timestamp": pd.date_range(
            start="2026-12-01 09:15",
            periods=len(prices),
            freq="min"
        ),
        "Open": prices,
        "High": [price + 2 for price in prices],
        "Low": [price - 2 for price in prices],
        "Close": prices,
        "Volume": [1000] * len(prices)
    })

    result = generate_signals(df)

    # Check that moving averages are calculated
    assert "Fast_MA" in result.columns
    assert "Slow_MA" in result.columns

    # Check that BUY and SELL signals are generated
    assert "BUY" in result["Signal"].values
    assert "SELL" in result["Signal"].values


def test_no_signal_before_slow_average_is_available():

    prices = list(range(100, 115))

    df = pd.DataFrame({
        "Close": prices
    })

    result = generate_signals(df)

    # Slow moving average needs 20 candles
    assert result["Slow_MA"].isna().all()

    # No trading signals should be generated
    assert (result["Signal"] == "HOLD").all()
