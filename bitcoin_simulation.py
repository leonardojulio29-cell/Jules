import pandas as pd
import numpy as np

def simulate_bitcoin_prices(days=60, s0=60000, mu=0.1, sigma=0.5):
    """
    Simulates Bitcoin price data using Geometric Brownian Motion.
    mu: annualized expected return
    sigma: annualized volatility
    """
    dt = 1 / 365
    returns = np.exp((mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * np.random.normal(0, 1, days))
    prices = [s0]
    for r in returns:
        prices.append(prices[-1] * r)

    dates = pd.date_range(start='2023-01-01', periods=days+1)
    df = pd.DataFrame({'Date': dates, 'Price': prices})
    return df

def apply_golden_cross_strategy(df):
    """
    Calculates moving averages and generates trading signals.
    """
    df['SMA7'] = df['Price'].rolling(window=7).mean()
    df['SMA30'] = df['Price'].rolling(window=30).mean()

    df['Signal'] = 0
    # Buy signal: SMA7 > SMA30 (1)
    # Sell signal: SMA7 < SMA30 (0)
    df.loc[df['SMA7'] > df['SMA30'], 'Signal'] = 1
    df['Position'] = df['Signal'].diff()

    return df

def simulate_trading(df, initial_cash=10000):
    """
    Simulates trading based on signals and records a ledger.
    """
    cash = initial_cash
    btc_holdings = 0
    ledger = []

    for index, row in df.iterrows():
        price = row['Price']
        date = row['Date'].strftime('%Y-%m-%d')

        if row['Position'] == 1:  # Buy signal
            btc_holdings = cash / price
            cash = 0
            ledger.append({'Date': date, 'Action': 'BUY', 'Price': price, 'Cash': cash, 'BTC': btc_holdings})
        elif row['Position'] == -1:  # Sell signal
            cash = btc_holdings * price
            btc_holdings = 0
            ledger.append({'Date': date, 'Action': 'SELL', 'Price': price, 'Cash': cash, 'BTC': btc_holdings})

    final_price = df.iloc[-1]['Price']
    final_value = cash + (btc_holdings * final_price)
    total_return = (final_value - initial_cash) / initial_cash * 100

    return pd.DataFrame(ledger), final_value, total_return

def format_ledger_cli(ledger_df):
    """
    Formats the trade ledger for CLI display with colors and emojis.
    Ensures alignment despite ANSI codes and multi-cell emojis.
    """
    if ledger_df.empty:
        return "No trades executed."

    w = 12
    header = f"{'Date':<{w}} | {'Action':<{w}} | {'Price':<{w}} | {'Cash':<{w}} | {'BTC':<{w}}"
    separator = "-" * 72
    lines = [header, separator]

    for _, row in ledger_df.iterrows():
        date = str(row['Date'])
        price = f"{row['Price']:.2f}"
        cash = f"{row['Cash']:.2f}"
        btc = f"{row['BTC']:.6f}"

        action = row['Action']
        emoji = "🟢 " if action == 'BUY' else "🔴 "
        color = "\033[92m" if action == 'BUY' else "\033[91m"
        reset = "\033[0m"

        # Manual alignment calculation for terminal output with emojis and ANSI codes
        # Emojis are typically 2-cells wide, ANSI codes are 0-cells wide
        visible_width = 2 + 1 + len(action)
        display_action = f"{emoji}{color}{action}{reset}"
        padding = " " * max(0, w - visible_width)

        action_col = display_action + padding
        lines.append(f"{date:<{w}} | {action_col} | {price:<{w}} | {cash:<{w}} | {btc:<{w}}")

    return "\n".join(lines)

if __name__ == "__main__":
    df = simulate_bitcoin_prices()
    df = apply_golden_cross_strategy(df)
    ledger_df, final_value, total_return = simulate_trading(df)

    print("\n\033[1m--- 📊 Daily Trade Ledger ---\033[0m")
    print(format_ledger_cli(ledger_df))

    color = "\033[92m" if total_return >= 0 else "\033[91m"
    reset = "\033[0m"

    print(f"\n\033[1m--- 🏁 Final Portfolio Performance ---\033[0m")
    print(f"Final Portfolio Value: {color}${final_value:.2f}{reset}")
    print(f"Total Return:          {color}{total_return:.2f}%{reset}\n")
