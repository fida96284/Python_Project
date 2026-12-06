
import math

from config import (
    INITIAL_CAPITAL,
    MAX_CAPITAL_ALLOCATION,
    TRANSACTION_COST,
    STOP_LOSS,
    TAKE_PROFIT
)


def run_backtest(df):

    cash = INITIAL_CAPITAL
    position = None
    trades = []
    equity_curve = []

    pending_signal = None

   
    for i in range(len(df)):

        candle = df.iloc[i]

        timestamp = candle["Timestamp"]
        open_price = float(candle["Open"])
        high_price = float(candle["High"])
        low_price = float(candle["Low"])
        close_price = float(candle["Close"])

       

        if pending_signal == "BUY" and position is None:

            budget = cash * MAX_CAPITAL_ALLOCATION

            quantity = math.floor(
                budget / (open_price * (1 + TRANSACTION_COST))
            )

            if quantity > 0:

                entry_value = quantity * open_price
                entry_fee = entry_value * TRANSACTION_COST

                cash -= entry_value + entry_fee

                position = {
                    "entry_time": timestamp,
                    "entry_price": open_price,
                    "quantity": quantity,
                    "entry_fee": entry_fee
                }

        elif pending_signal == "SELL" and position is not None:

            exit_value = position["quantity"] * open_price
            exit_fee = exit_value * TRANSACTION_COST

            cash += exit_value - exit_fee

            gross_pnl = (
                exit_value
                - position["quantity"] * position["entry_price"]
            )

            net_pnl = (
                gross_pnl
                - position["entry_fee"]
                - exit_fee
            )

            trades.append({
                **position,
                "exit_time": timestamp,
                "exit_price": open_price,
                "exit_fee": exit_fee,
                "gross_pnl": gross_pnl,
                "net_pnl": net_pnl,
                "exit_reason": "SELL_SIGNAL"
            })

            position = None

     
        pending_signal = None

        # Check stop-loss and take-profit
        if position is not None:

            entry_price = position["entry_price"]

            stop_price = entry_price * (1 - STOP_LOSS)
            target_price = entry_price * (1 + TAKE_PROFIT)

            exit_price = None
            exit_reason = None

            # Handle price gaps at the candle open
            if open_price <= stop_price:

                exit_price = open_price
                exit_reason = "STOP_LOSS"

            elif open_price >= target_price:

                exit_price = open_price
                exit_reason = "TAKE_PROFIT"

            
            elif low_price <= stop_price and high_price >= target_price:

                
                exit_price = stop_price
                exit_reason = "STOP_LOSS"

            elif low_price <= stop_price:

                exit_price = stop_price
                exit_reason = "STOP_LOSS"

            elif high_price >= target_price:

                exit_price = target_price
                exit_reason = "TAKE_PROFIT"

           
            if exit_price is not None:

                exit_value = position["quantity"] * exit_price
                exit_fee = exit_value * TRANSACTION_COST

                cash += exit_value - exit_fee

                gross_pnl = (
                    exit_value
                    - position["quantity"] * entry_price
                )

                net_pnl = (
                    gross_pnl
                    - position["entry_fee"]
                    - exit_fee
                )

                trades.append({
                    **position,
                    "exit_time": timestamp,
                    "exit_price": exit_price,
                    "exit_fee": exit_fee,
                    "gross_pnl": gross_pnl,
                    "net_pnl": net_pnl,
                    "exit_reason": exit_reason
                })

                position = None

       
        equity = cash

        if position is not None:
            equity += position["quantity"] * close_price

        equity_curve.append({
            "Timestamp": timestamp,
            "Equity": equity
        })

        
        pending_signal = candle["Signal"]

  
    if position is not None:

        final_candle = df.iloc[-1]
        exit_price = float(final_candle["Close"])

        exit_value = position["quantity"] * exit_price
        exit_fee = exit_value * TRANSACTION_COST

        cash += exit_value - exit_fee

        gross_pnl = (
            exit_value
            - position["quantity"] * position["entry_price"]
        )

        net_pnl = (
            gross_pnl
            - position["entry_fee"]
            - exit_fee
        )

        trades.append({
            **position,
            "exit_time": final_candle["Timestamp"],
            "exit_price": exit_price,
            "exit_fee": exit_fee,
            "gross_pnl": gross_pnl,
            "net_pnl": net_pnl,
            "exit_reason": "END_OF_DATA"
        })

        position = None

      
        if equity_curve:
            equity_curve[-1]["Equity"] = cash

    return {
        "initial_capital": INITIAL_CAPITAL,
        "final_capital": cash,
        "trades": trades,
        "equity_curve": equity_curve
    }
