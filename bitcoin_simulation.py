import pandas as pd
import numpy as np

# ANSI escape codes for terminal styling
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

if __name__ == "__main__":
    df = simulate_bitcoin_prices()
    df = apply_golden_cross_strategy(df)
    ledger_df, final_value, total_return = simulate_trading(df)

    print(f"\n{BOLD}--- Daily Trade Ledger ---{RESET}")
    if ledger_df.empty:
        print("No trades executed.")
    else:
        # Custom table formatting for better UX and handling of ANSI/Emoji widths
        header = f"{BOLD}{'Date':<12} {'Action':<12} {'Price':>15} {'Cash':>15} {'BTC':>15}{RESET}"
        print(header)

        for _, row in ledger_df.iterrows():
            date = row['Date']
            action = row['Action']
            price = f"{row['Price']:,.2f}"
            cash = f"{row['Cash']:,.2f}"
            btc = f"{row['BTC']:,.8f}"

            if action == 'BUY':
                # '📈 BUY' occupies 7 visual columns (Emoji=2, Space=1, B=1, U=1, Y=1)
                # In a 12-width column, we need 5 spaces to reach the 13th column.
                action_str = f"{GREEN}📈 BUY{RESET}"
                padding = " " * 5
            else:
                # '📉 SELL' occupies 8 visual columns (Emoji=2, Space=1, S=1, E=1, L=1, L=1)
                # In a 12-width column, we need 4 spaces.
                action_str = f"{RED}📉 SELL{RESET}"
                padding = " " * 4

            print(f"{date:<12} {action_str}{padding} {price:>15} {cash:>15} {btc:>15}")

    print(f"\n{BOLD}--- Final Portfolio Performance ---{RESET}")
    perf_color = GREEN if total_return >= 0 else RED
    print(f"Final Portfolio Value: {BOLD}${final_value:,.2f}{RESET}")
    print(f"Total Return: {perf_color}{total_return:+.2f}%{RESET}")
