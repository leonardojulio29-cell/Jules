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
    Formats the trade ledger for a beautiful CLI display with emojis and colors.
    """
    if ledger_df.empty:
        return

    # ANSI escape codes
    GREEN = "\033[92m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    RESET = "\033[0m"

    headers = ["Date", "Action", "Price", "Cash", "BTC"]
    print(f"{BOLD}{' | '.join(h.ljust(12) for h in headers)}{RESET}")
    print("-" * 72)

    for _, row in ledger_df.iterrows():
        date = row['Date']
        action = row['Action']
        price = f"{row['Price']:,.2f}"
        cash = f"{row['Cash']:,.2f}"
        btc = f"{row['BTC']:,.4f}"

        if action == "BUY":
            # '📈 BUY' has 6 visible characters -> 6 spaces padding
            action_fmt = f"{GREEN}📈 BUY{RESET}      "
        else:
            # '📉 SELL' has 7 visible characters -> 5 spaces padding
            action_fmt = f"{RED}📉 SELL{RESET}     "

        print(f"{date:<12} | {action_fmt} | {price:<12} | {cash:<12} | {btc:<12}")

if __name__ == "__main__":
    df = simulate_bitcoin_prices()
    df = apply_golden_cross_strategy(df)
    ledger_df, final_value, total_return = simulate_trading(df)

    print("\033[1m--- Daily Trade Ledger ---\033[0m")
    if ledger_df.empty:
        print("No trades executed.")
    else:
        format_ledger_cli(ledger_df)

    # Performance formatting
    COLOR = "\033[92m" if total_return >= 0 else "\033[91m"
    BOLD = "\033[1m"
    RESET = "\033[0m"

    print(f"\n{BOLD}--- Final Portfolio Performance ---{RESET}")
    print(f"{BOLD}Final Portfolio Value:{RESET} ${final_value:,.2f}")
    print(f"{BOLD}Total Return:{RESET} {COLOR}{total_return:+.2f}%{RESET}")
