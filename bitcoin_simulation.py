import pandas as pd
import numpy as np

# ANSI escape codes for CLI coloring
GREEN = "\033[92m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"

def format_ledger_cli(ledger_df):
    """
    Manually formats the trade ledger for CLI with emojis and colors.
    Ensures correct alignment for emojis (2-cell width) and ANSI codes.
    """
    if ledger_df.empty:
        return "No trades executed."

    header = f"{BOLD}{'Date':<12} | {'Action':<12} | {'Price':<12} | {'Cash':<12} | {'BTC':<12}{RESET}"
    separator = "-" * 72
    lines = [header, separator]

    for _, row in ledger_df.iterrows():
        date_str = f"{row['Date']:<12}"

        # Handle Action with emojis and color
        # '📈 BUY' has 6 visible chars, '📉 SELL' has 7 visible chars
        if row['Action'] == 'BUY':
            action_text = f"{GREEN}📈 BUY{RESET}"
            action_col = action_text + " " * 6  # 6 visible chars + 6 spaces = 12
        else:
            action_text = f"{RED}📉 SELL{RESET}"
            action_col = action_text + " " * 5  # 7 visible chars + 5 spaces = 12

        price_str = f"{row['Price']:>12,.2f}"
        cash_str = f"{row['Cash']:>12,.2f}"
        btc_str = f"{row['BTC']:>12,.6f}"

        lines.append(f"{date_str} | {action_col} | {price_str} | {cash_str} | {btc_str}")

    return "\n".join(lines)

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

    print(f"\n{BOLD}--- Daily Trade Ledger ---{RESET}")
    print(format_ledger_cli(ledger_df))

    perf_color = GREEN if total_return >= 0 else RED
    print(f"\n{BOLD}--- Final Portfolio Performance ---{RESET}")
    print(f"Final Portfolio Value: {perf_color}${final_value:,.2f}{RESET}")
    print(f"Total Return: {perf_color}{total_return:.2f}%{RESET}")
