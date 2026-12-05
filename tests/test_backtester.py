
import pandas as pd
import pytest

from backtester import run_backtest


# Helper function to create sample market data
def create_test_data(candles):

    return pd.DataFrame([
        {
            "Timestamp": pd.Timestamp("2026-12-01 09:15") + pd.Timedelta(minutes=i),
            "Open": candle[0],
            "High": candle[1],
            "Low": candle[2],
            "Close": candle[3],
            "Signal": candle[4]
        }
        for i, candle in enumerate(candles)
    ])


def test_buy_executes_at_next_candle_open():

    df = create_test_data([
        (100, 101, 99, 100, "BUY"),
        (101, 103, 100, 102, "HOLD")
    ])

    results = run_backtest(df)

    assert len(results["trades"]) == 1

    trade = results["trades"][0]

    assert trade["entry_price"] == 101
    assert trade["exit_price"] == 102
    assert trade["exit_reason"] == "END_OF_DATA"


def test_take_profit():

    df = create_test_data([
        (100, 101, 99, 100, "BUY"),
        (100, 105, 99, 104, "HOLD")
    ])

    results = run_backtest(df)

    trade = results["trades"][0]

    assert trade["exit_reason"] == "TAKE_PROFIT"
    assert trade["exit_price"] == pytest.approx(104)


def test_stop_loss():

    df = create_test_data([
        (100, 101, 99, 100, "BUY"),
        (100, 101, 97, 98, "HOLD")
    ])

    results = run_backtest(df)

    trade = results["trades"][0]

    assert trade["exit_reason"] == "STOP_LOSS"
    assert trade["exit_price"] == pytest.approx(98)


def test_stop_loss_when_both_levels_are_touched():

    df = create_test_data([
        (100, 101, 99, 100, "BUY"),
        (100, 105, 97, 101, "HOLD")
    ])

    results = run_backtest(df)

    trade = results["trades"][0]

    assert trade["exit_reason"] == "STOP_LOSS"
    assert trade["exit_price"] == pytest.approx(98)


def test_sell_signal_closes_existing_position():

    df = create_test_data([
        (100, 101, 99, 100, "BUY"),
        (100, 103, 99, 102, "HOLD"),
        (102, 103, 101, 102, "SELL"),
        (102, 103, 101, 102, "HOLD")
    ])

    results = run_backtest(df)

    trade = results["trades"][0]

    assert trade["entry_price"] == 100
    assert trade["exit_price"] == 102
    assert trade["exit_reason"] == "SELL_SIGNAL"
