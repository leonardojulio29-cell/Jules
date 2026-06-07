import pandas as pd
import numpy as np

# CLI Colors and Styles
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
    Manually formats the ledger DataFrame for CLI with colors and alignment.
    Accommodates emojis and ANSI codes which standard DataFrame.to_string() misses.
    """
    if ledger_df.empty:
        print("No trades executed.")
        return

    # Header - Action column set to 12
    header = f"{BOLD}{'Date':<12} {'Action':<12} {'Price':>15} {'Cash':>15} {'BTC':>15}{RESET}"
    print(header)
    print("-" * 73)

    styles = {
        'BUY': {'color': GREEN, 'emoji': '🟢', 'label': 'BUY', 'padding': '      '},
        'SELL': {'color': RED, 'emoji': '🔴', 'label': 'SELL', 'padding': '     '}
    }

    for row in ledger_df.itertuples():
        style = styles.get(row.Action, {'color': '', 'emoji': '', 'label': row.Action, 'padding': '      '})
        action_str = f"{style['color']}{style['emoji']} {style['label']}{RESET}{style['padding']}"

        print(f"{row.Date:<12} {action_str} {row.Price:>15.2f} {row.Cash:>15.2f} {row.BTC:>15.6f}")

if __name__ == "__main__":
    df = simulate_bitcoin_prices()
    df = apply_golden_cross_strategy(df)
    ledger_df, final_value, total_return = simulate_trading(df)

    print(f"{BOLD}--- Daily Trade Ledger ---{RESET}")
    format_ledger_cli(ledger_df)

    # Colorize performance
    perf_color = GREEN if total_return >= 0 else RED

    print(f"\n{BOLD}--- Final Portfolio Performance ---{RESET}")
    print(f"Final Portfolio Value: {BOLD}${final_value:.2f}{RESET}")
    print(f"Total Return: {perf_color}{BOLD}{total_return:.2f}%{RESET}")
