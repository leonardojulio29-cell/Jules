import pandas as pd
import numpy as np
import re

# ANSI escape codes for CLI styling
GREEN, RED, BOLD, RESET = "\033[92m", "\033[91m", "\033[1m", "\033[0m"
ANSI_ESCAPE = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')

def pad(t, w):
    """Pads text 't' to width 'w' considering ANSI codes and emojis."""
    vis = ANSI_ESCAPE.sub('', str(t))
    actual_w = len(vis) + vis.count('📈') + vis.count('📉')
    return str(t) + ' ' * max(0, w - actual_w)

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

if __name__ == "__main__":
    df = simulate_bitcoin_prices()
    df = apply_golden_cross_strategy(df)
    ledger_df, final_value, total_return = simulate_trading(df)

    print(f"{BOLD}--- Daily Trade Ledger ---{RESET}")
    if ledger_df.empty:
        print("No trades executed.")
        print(f"{BOLD}Tip:{RESET} Try increasing simulation 'days' or 'mu' to see more signals.")
    else:
        cols = ["Date", "Action", "Price", "Cash", "BTC"]
        widths = [12, 10, 12, 12, 12]
        header = "".join(pad(c, w) for c, w in zip(cols, widths))
        print(f"{BOLD}{header}{RESET}")

        for _, row in ledger_df.iterrows():
            color = GREEN if row['Action'] == 'BUY' else RED
            action = f"{color}{row['Action']}{RESET}"
            line = pad(row['Date'], widths[0])
            line += pad(action, widths[1])
            line += pad(f"{row['Price']:.2f}", widths[2])
            line += pad(f"{row['Cash']:.2f}", widths[3])
            line += pad(f"{row['BTC']:.6f}", widths[4])
            print(line)

    ret_color = GREEN if total_return >= 0 else RED
    emoji = "📈" if total_return >= 0 else "📉"
    print(f"\n{BOLD}--- Final Portfolio Performance ---{RESET}")
    print(f"Final Portfolio Value: ${final_value:.2f}")
    print(f"Total Return: {ret_color}{total_return:.2f}% {emoji}{RESET}")
