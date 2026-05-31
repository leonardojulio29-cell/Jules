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

    # ⚡ Bolt Optimization: Use vectorized np.cumprod instead of an O(N) Python loop.
    # Vectorization leverages low-level C implementation for significantly faster execution.
    prices = np.empty(days + 1)
    prices[0] = s0
    prices[1:] = s0 * np.cumprod(returns)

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

    # ⚡ Bolt Optimization: Pre-filter the DataFrame to only include rows with non-zero signals.
    # This avoids iterating over thousands of days where no trading action occurs.
    signals = df[df['Position'].isin([1, -1])]

    # ⚡ Bolt Optimization: Use itertuples() for faster iteration and implement lazy formatting.
    # itertuples() is significantly faster than iterrows() because it returns namedtuples.
    for row in signals.itertuples():
        price = row.Price
        position = row.Position

        if position == 1:  # Buy signal
            btc_holdings = cash / price
            cash = 0
            # Lazy formatting: only format the date if a trade actually happens.
            date = row.Date.strftime('%Y-%m-%d')
            ledger.append({'Date': date, 'Action': 'BUY', 'Price': price, 'Cash': cash, 'BTC': btc_holdings})
        elif position == -1:  # Sell signal
            cash = btc_holdings * price
            btc_holdings = 0
            # Lazy formatting: only format the date if a trade actually happens.
            date = row.Date.strftime('%Y-%m-%d')
            ledger.append({'Date': date, 'Action': 'SELL', 'Price': price, 'Cash': cash, 'BTC': btc_holdings})

    final_price = df.iloc[-1]['Price']
    final_value = cash + (btc_holdings * final_price)
    total_return = (final_value - initial_cash) / initial_cash * 100

    return pd.DataFrame(ledger), final_value, total_return

if __name__ == "__main__":
    df = simulate_bitcoin_prices()
    df = apply_golden_cross_strategy(df)
    ledger_df, final_value, total_return = simulate_trading(df)

    print("--- Daily Trade Ledger ---")
    if ledger_df.empty:
        print("No trades executed.")
    else:
        print(ledger_df.to_string(index=False))

    print("\n--- Final Portfolio Performance ---")
    print(f"Final Portfolio Value: ${final_value:.2f}")
    print(f"Total Return: {total_return:.2f}%")
