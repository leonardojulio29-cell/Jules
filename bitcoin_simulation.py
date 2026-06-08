import pandas as pd
import numpy as np

# CLI Colors and Formatting
GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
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

def format_ledger_cli(ledger_df):
    """
    Returns a beautifully formatted string representation of the trade ledger.
    """
    if ledger_df.empty:
        return "No trades executed."

    header = f"{BOLD}{'Date':<12} {'Action':<12} {'Price':>15} {'Cash':>15} {'BTC':>15}{RESET}"
    separator = "-" * 73
    lines = [header, separator]

    action_styles = {
        'BUY': f"{GREEN}BUY{RESET}",
        'SELL': f"{RED}SELL{RESET}"
    }

    for _, row in ledger_df.iterrows():
        action_styled = action_styles.get(row['Action'], row['Action'])
        # Add emoji prefix for micro-UX delight
        emoji = "🟢 " if row['Action'] == 'BUY' else "🔴 " if row['Action'] == 'SELL' else ""

        # Adjust padding for action because it contains ANSI codes
        # visible Action header is 12.
        # "🟢 BUY" -> emoji (2) + space (1) + BUY (3) = 6 visible
        visible_width = 3 + len(row['Action']) # emoji + space is 3
        padding = " " * (12 - visible_width)

        line = (
            f"{row['Date']:<12} "
            f"{emoji}{action_styled}{padding} "
            f"{row['Price']:>15.2f} "
            f"{row['Cash']:>15.2f} "
            f"{row['BTC']:>15.6f}"
        )
        lines.append(line)

    return "\n".join(lines)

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

    print(f"\n{BOLD}{CYAN}=== Bitcoin Strategy Simulation ==={RESET}")
    print("\n--- Daily Trade Ledger ---")
    print(format_ledger_cli(ledger_df))

    perf_color = GREEN if total_return >= 0 else RED

    print(f"\n{BOLD}--- Final Portfolio Performance ---{RESET}")
    print(f"Final Portfolio Value: {BOLD}${final_value:,.2f}{RESET}")
    print(f"Total Return:          {BOLD}{perf_color}{total_return:+.2f}%{RESET}")
