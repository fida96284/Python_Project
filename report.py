
def generate_report(results):

    trades = results["trades"]
    equity_curve = results["equity_curve"]

    initial_capital = results["initial_capital"]
    final_capital = results["final_capital"]

    # Count completed trades
    total_trades = len(trades)

    # Count profitable and unprofitable trades
    profitable_trades = sum(
        1 for trade in trades if trade["net_pnl"] > 0
    )

    unprofitable_trades = sum(
        1 for trade in trades if trade["net_pnl"] <= 0
    )

    # Calculate win rate
    win_rate = (
        (profitable_trades / total_trades) * 100
        if total_trades > 0 else 0
    )

    # Calculate gross and net profit/loss
    gross_pnl = sum(
        trade["gross_pnl"] for trade in trades
    )

    net_pnl = sum(
        trade["net_pnl"] for trade in trades
    )

    # Calculate maximum drawdown
    peak = initial_capital
    max_drawdown = 0

    for point in equity_curve:

        equity = point["Equity"]

        if equity > peak:
            peak = equity

        if peak > 0:
            drawdown = ((peak - equity) / peak) * 100
            max_drawdown = max(max_drawdown, drawdown)

    # Prepare report
    report = {
        "initial_capital": initial_capital,
        "final_capital": final_capital,
        "total_trades": total_trades,
        "profitable_trades": profitable_trades,
        "unprofitable_trades": unprofitable_trades,
        "win_rate": win_rate,
        "gross_pnl": gross_pnl,
        "net_pnl": net_pnl,
        "max_drawdown": max_drawdown
    }

    return report


def display_report(report):

    print("\n========== BACKTESTING PERFORMANCE REPORT ==========")

    print(f"Initial Capital:       Rs. {report['initial_capital']:.2f}")
    print(f"Final Capital:         Rs. {report['final_capital']:.2f}")

    print(f"Total Trades:          {report['total_trades']}")
    print(f"Profitable Trades:     {report['profitable_trades']}")
    print(f"Unprofitable Trades:   {report['unprofitable_trades']}")

    print(f"Win Rate:              {report['win_rate']:.2f}%")

    print(f"Gross P&L:             Rs. {report['gross_pnl']:.2f}")
    print(f"Net P&L:               Rs. {report['net_pnl']:.2f}")

    print(f"Maximum Drawdown:      {report['max_drawdown']:.2f}%")

    print("=====================================================")
