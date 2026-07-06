import pandas as pd
import numpy as np
import re

# Pre-compile ANSI escape code regex for performance
ANSI_ESCAPE = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')

def pad(text, width):
    """Accurately pads text containing ANSI codes and double-width emojis."""
    plain_text = ANSI_ESCAPE.sub('', text)
    # 📈 and 📉 are double-width in most terminals
    emoji_count = plain_text.count('📈') + plain_text.count('📉')
    visible_width = len(plain_text) + emoji_count
    return text + ' ' * max(0, width - visible_width)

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

    print("\n\033[1m--- Daily Trade Ledger ---\033[0m")
    if ledger_df.empty:
        print("No trades executed.")
        print("\033[93mTip: Try increasing 'mu' or 'days' to see more trading activity!\033[0m")
    else:
        # Custom table rendering for better UX and alignment
        header = f"{'Date':<12} {'Action':<12} {'Price':<15} {'Cash':<15} {'BTC':<12}"
        print(f"\033[1m{header}\033[0m")

        for _, row in ledger_df.iterrows():
            is_buy = row['Action'] == 'BUY'
            color = "\033[92m" if is_buy else "\033[91m"
            icon = "📈 BUY" if is_buy else "📉 SELL"
            action_colored = f"{color}{icon}\033[0m"

            print(f"{row['Date']:<12} "
                  f"{pad(action_colored, 12)} "
                  f"${row['Price']:<14,.2f} "
                  f"${row['Cash']:<14,.2f} "
                  f"{row['BTC']:<12.6f}")

    print("\n\033[1m--- Final Portfolio Performance ---\033[0m")
    print(f"Final Portfolio Value: \033[1m${final_value:,.2f}\033[0m")

    ret_color = "\033[92m" if total_return >= 0 else "\033[91m"
    print(f"Total Return: {ret_color}{total_return:+.2f}%\033[0m")
