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
    Custom CLI formatter for the trade ledger with accessibility cues and colors.
    """
    if ledger_df.empty:
        return "No trades executed."

    # ANSI escape codes
    GREEN = "\033[92m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    RESET = "\033[0m"

    headers = ["Date", "Action", "Price ($)", "Cash ($)", "BTC Holdings"]
    # Column widths: Date(12), Action(12), Price(15), Cash(15), BTC(15)
    header_str = f"{BOLD}{headers[0]:<12}{headers[1]:<12}{headers[2]:>15}{headers[3]:>15}{headers[4]:>15}{RESET}"
    lines = [header_str, "-" * 69]

    for _, row in ledger_df.iterrows():
        date = f"{row['Date']:<12}"

        # Manual padding for Action to handle emojis (2 cells) and ANSI codes (0 cells)
        if row['Action'] == 'BUY':
            action = f"{GREEN}🟢 BUY{RESET}" + " " * 6  # 6 (display) + 6 (spaces) = 12
        else:
            action = f"{RED}🔴 SELL{RESET}" + " " * 5  # 7 (display) + 5 (spaces) = 12

        price = f"{row['Price']:>15,.2f}"
        cash = f"{row['Cash']:>15,.2f}"
        btc = f"{row['BTC']:>15,.6f}"

        lines.append(f"{date}{action}{price}{cash}{btc}")

    return "\n".join(lines)

if __name__ == "__main__":
    df = simulate_bitcoin_prices()
    df = apply_golden_cross_strategy(df)
    ledger_df, final_value, total_return = simulate_trading(df)

    # ANSI escape codes
    GREEN = "\033[92m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    RESET = "\033[0m"

    print(f"\n{BOLD}--- Daily Trade Ledger ---{RESET}")
    print(format_ledger_cli(ledger_df))

    print(f"\n{BOLD}--- Final Portfolio Performance ---{RESET}")
    print(f"Final Portfolio Value: ${final_value:,.2f}")

    color = GREEN if total_return >= 0 else RED
    print(f"Total Return: {color}{total_return:.2f}%{RESET}")
