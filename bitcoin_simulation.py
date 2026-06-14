import pandas as pd
import numpy as np

# ANSI escape codes for CLI formatting
GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"
BOLD = "\033[1m"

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
    Prints the trade ledger with emojis, colors, and consistent padding.
    Each column is 12 characters wide, separated by ' | '. Total width: 72.
    """
    header = f"{'Date':<12} | {'Action':<12} | {'Price':<12} | {'Cash':<12} | {'BTC':<12}"
    print(BOLD + header + RESET)
    print("-" * 72)

    for _, row in ledger_df.iterrows():
        date = row['Date']
        action_val = row['Action']
        price = f"{row['Price']:.2f}"
        cash = f"{row['Cash']:.2f}"
        btc = f"{row['BTC']:.6f}"

        if action_val == 'BUY':
            color = GREEN
            emoji = "🟢"
        else:
            color = RED
            emoji = "🔴"

        # Emoji has a visible width of 2, so we adjust padding for Action column
        # "Action" column (12 chars): emoji(2) + " " + action_text
        action_text = f"{emoji} {action_val}"
        action_padding = " " * (12 - (2 + 1 + len(action_val)))

        line = (
            f"{date:<12} | "
            f"{color}{action_text}{RESET}{action_padding} | "
            f"{price:<12} | "
            f"{cash:<12} | "
            f"{btc:<12}"
        )
        print(line)

if __name__ == "__main__":
    df = simulate_bitcoin_prices()
    df = apply_golden_cross_strategy(df)
    ledger_df, final_value, total_return = simulate_trading(df)

    print(BOLD + "\n--- Daily Trade Ledger ---" + RESET)
    if ledger_df.empty:
        print("No trades executed.")
    else:
        format_ledger_cli(ledger_df)

    perf_color = GREEN if total_return >= 0 else RED
    print(BOLD + "\n--- Final Portfolio Performance ---" + RESET)
    print(f"Final Portfolio Value: {BOLD}${final_value:.2f}{RESET}")
    print(f"Total Return: {perf_color}{total_return:.2f}%{RESET}")
