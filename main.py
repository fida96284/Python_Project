
from data_processor import load_market_data
from strategy import generate_signals
from backtester import run_backtest
from report import generate_report, display_report


# Step 1: Load market data
data = load_market_data("data/sample_market_data.csv")


# Step 2: Generate trading signals
data = generate_signals(data)


# Step 3: Run backtesting
results = run_backtest(data)


# Step 4: Generate performance report
report = generate_report(results)


# Step 5: Display performance report
display_report(report)


# Step 6: Display readable trade history
print("\n================ TRADE HISTORY ================")

if results["trades"]:

    for number, trade in enumerate(results["trades"], start=1):

        print(f"\nTrade Number: {number}")
        print(f"Entry Time:   {trade['entry_time']}")
        print(f"Entry Price:  Rs. {trade['entry_price']:.2f}")
        print(f"Quantity:     {trade['quantity']}")

        print(f"Exit Time:    {trade['exit_time']}")
        print(f"Exit Price:   Rs. {trade['exit_price']:.2f}")

        print(f"Gross P&L:    Rs. {trade['gross_pnl']:.2f}")
        print(f"Net P&L:      Rs. {trade['net_pnl']:.2f}")

        print(f"Exit Reason:  {trade['exit_reason']}")
        print("-----------------------------------------------")

else:
    print("No completed trades found.")

print("\n================================================")
