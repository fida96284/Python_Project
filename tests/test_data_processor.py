
import pandas as pd
import pytest

from data_processor import load_market_data


def test_data_is_sorted_and_duplicates_are_removed(tmp_path):

    sample_data = pd.DataFrame([
        ["2026-12-01 09:17:00", 104, 106, 103, 105, 1000],
        ["2026-12-01 09:15:00", 99, 102, 98, 100, 1200],
        ["2026-12-01 09:15:00", 99, 102, 98, 999, 1500],
    ], columns=[
        "Timestamp", "Open", "High", "Low", "Close", "Volume"
    ])

    file_path = tmp_path / "market_data.csv"
    sample_data.to_csv(file_path, index=False)

    result = load_market_data(file_path)

    # Check chronological order
    assert result["Timestamp"].is_monotonic_increasing

    # Check duplicate timestamps are removed
    assert len(result) == 2

    # Check the first duplicate record is retained
    assert result.iloc[0]["Close"] == 100


def test_missing_and_invalid_records_are_removed(tmp_path):

    sample_data = pd.DataFrame([
        ["2026-12-01 09:15:00", 100, 103, 99, 102, 1000],
        ["2026-12-01 09:16:00", 102, 105, 101, None, 1200],
        ["2026-12-01 09:17:00", 105, 103, 104, 102, 1500],
    ], columns=[
        "Timestamp", "Open", "High", "Low", "Close", "Volume"
    ])

    file_path = tmp_path / "market_data.csv"
    sample_data.to_csv(file_path, index=False)

    result = load_market_data(file_path)

    # Only the valid record should remain
    assert len(result) == 1
    assert result.iloc[0]["Close"] == 102


def test_missing_required_column_raises_error(tmp_path):

    sample_data = pd.DataFrame({
        "Timestamp": ["2026-12-01 09:15:00"],
        "Open": [100],
        "Close": [102]
    })

    file_path = tmp_path / "market_data.csv"
    sample_data.to_csv(file_path, index=False)

    with pytest.raises(ValueError):
        load_market_data(file_path)
