 Trading Strategy Backtesting Engine
 ===================================

A simple Python project to test a moving average crossover trading strategy using historical market data.

 Technologies
- Python , Pandas , NumPy,  Pytest


 strataegy
- 5-period and 20-period moving averages.
- BUY when the fast average crosses above the slow average.
- SELL when the fast average crosses below the slow average.
- Trades execute at the next candle's opening price.

 trading settings
- Initial capital: ₹1,00,000
- Trade allocation: 20%
- Transaction cost: 0.1%
- Stop loss: 2%
- Take profit: 4%

 Project runningg

```bash
pip install -r requirements.txt
python main.py
```

 Run Tests

```bash
python -m pytest -q
```
