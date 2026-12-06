<<<<<<< HEAD

# Trading Strategy Backtesting Engine

## 1. Project Overview

This project implements a simple trading strategy backtesting engine using Python.

It processes historical market data, generates trading signals using moving averages, simulates trade execution and calculates performance metrics.

## 2. Technologies Used

- Python
- Pandas
- NumPy
- Pytest

## 3. Trading Strategy

The project uses two moving averages:

- Fast Moving Average: 5 periods
- Slow Moving Average: 20 periods

Trading rules:

- BUY when the fast moving average crosses above the slow moving average.
- SELL when the fast moving average crosses below the slow moving average.
- Signals are executed at the next candle's opening price.
- Only one long position can be open at a time.
- Short selling is not supported.

## 4. Trade Execution Rules

- Initial capital: INR 100,000
- Maximum capital allocation: 20% of available cash per trade
- Transaction cost: 0.1% on entry and exit
- Stop loss: 2% below entry price
- Take profit: 4% above entry price
- Remaining positions are closed at the final candle's closing price.

### Execution Assumptions

- If the market opens beyond the stop-loss or take-profit level, execution occurs at the opening price.
- If both stop-loss and take-profit are touched within the same candle, stop-loss is assumed to occur first.
- Signals generated at a candle's close are executed at the next candle's open.
- No signal is executed if there is no subsequent candle.

## 5. Data Processing

The CSV input contains:

- Timestamp
- Open
- High
- Low
- Close
- Volume

Data handling policies:

- Missing and invalid records are removed.
- Duplicate timestamps are removed, keeping the first record.
- Invalid OHLC relationships are rejected.
- Records are sorted chronologically.

## 6. Project Structure

```text
Python_Project/
│
├── data/
│   ├── market_data.csv
│   └── sample_market_data.csv
│
├── tests/
│   ├── test_strategy.py
│   ├── test_backtester.py
│   └── test_data_processor.py
│
├── config.py
├── data_processor.py
├── strategy.py
├── backtester.py
├── report.py
├── main.py
├── generate_sample_data.py
├── requirements.txt
├── sample_output.txt
└── README.md
```

## 7. Installation

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 8. Run the Project

```bash
python main.py
```

## 9. Run Unit Tests

```bash
python -m pytest -q
```

## 10. Performance Reporting

The engine reports:

- Initial and final capital
- Total completed trades
- Profitable and unprofitable trades
- Win rate
- Gross and net P&L
- Maximum drawdown
- Individual trade history

## 11. Limitations

- Uses historical CSV data only.
- Does not include taxes, brokerage variations or slippage beyond the configured transaction cost.
- Uses candle OHLC data, so the exact order of intrabar price movements is unknown.
- Sample market data is synthetic and intended for testing, not live trading.
- Supports one instrument and one moving-average strategy.

## 12. Future Improvements

- Support multiple instruments.
- Add additional trading strategies.
- Compare different moving-average configurations.
- Add visual equity curve charts.
- Support streaming market data.
=======
# Python_Project
A Python-based trading strategy backtesting engine using moving average crossover signals.
>>>>>>> 24a5dd91775f8fbf7bd11f3677e70da2c03e8eb3
