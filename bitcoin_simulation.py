import pandas as pd
import numpy as np

# ANSI escape codes for CLI colorization
GREEN = "\033[92m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"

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
    Manually formats the ledger for CLI display with colors and emojis.
    Accounts for multi-cell emoji widths and ANSI escape sequences.
    """
    if ledger_df.empty:
        return "No trades executed."

    header = f"{BOLD}{'Date':<12} {'Action':<12} {'Price':>15} {'Cash':>15} {'BTC':>15}{RESET}"
    lines = [header, "-" * 75]

    for _, row in ledger_df.iterrows():
        action_raw = row['Action']
        if action_raw == 'BUY':
            # '🟢 BUY' is 6 display cells (2 for emoji, 4 for ' BUY')
            # Padding to 12: 12 - 6 = 6 spaces
            action_styled = f"{GREEN}🟢 BUY{RESET}"
            padding = " " * 6
        elif action_raw == 'SELL':
            # '🔴 SELL' is 7 display cells (2 for emoji, 5 for ' SELL')
            # Padding to 12: 12 - 7 = 5 spaces
            action_styled = f"{RED}🔴 SELL{RESET}"
            padding = " " * 5
        else:
            action_styled = action_raw
            padding = " " * (12 - len(action_raw))

        line = (f"{row['Date']:<12} "
                f"{action_styled}{padding} "
                f"{row['Price']:>15.2f} "
                f"{row['Cash']:>15.2f} "
                f"{row['BTC']:>15.6f}")
        lines.append(line)

    return "\n".join(lines)

if __name__ == "__main__":
    df = simulate_bitcoin_prices()
    df = apply_golden_cross_strategy(df)
    ledger_df, final_value, total_return = simulate_trading(df)

    print(f"\n{BOLD}--- Daily Trade Ledger ---{RESET}")
    print(format_ledger_cli(ledger_df))

    # Determine color for performance summary
    perf_color = GREEN if total_return >= 0 else RED

    print(f"\n{BOLD}--- Final Portfolio Performance ---{RESET}")
    print(f"{BOLD}Final Portfolio Value:{RESET} {perf_color}${final_value:.2f}{RESET}")
    print(f"{BOLD}Total Return:{RESET} {perf_color}{total_return:.2f}%{RESET}\n")
