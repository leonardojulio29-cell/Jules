import pandas as pd
import numpy as np

def simulate_bitcoin_prices(days=60, s0=60000, mu=0.1, sigma=0.5):
    """
    Simulates Bitcoin price data using Geometric Brownian Motion.
    mu: annualized expected return
    sigma: annualized volatility
    """
    # Security: Validate inputs to prevent DoS and numerical instability
    if not isinstance(days, int):
        raise TypeError("days must be an integer")
    if not (0 < days <= 100000):
        raise ValueError("days must be between 1 and 100,000")
    if not isinstance(s0, (int, float, np.number)):
        raise TypeError("s0 must be a number")
    if s0 <= 0:
        raise ValueError("s0 must be positive")
    if not isinstance(mu, (int, float, np.number)):
        raise TypeError("mu must be a number")
    if abs(mu) > 100:
        raise ValueError("mu must be between -100 and 100")
    if not isinstance(sigma, (int, float, np.number)):
        raise TypeError("sigma must be a number")
    if not (0 < sigma <= 100):
        raise ValueError("sigma must be between 0 and 100")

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
    # Security: Validate initial_cash to prevent invalid financial state
    if not isinstance(initial_cash, (int, float, np.number)):
        raise TypeError("initial_cash must be a number")
    if initial_cash <= 0:
        raise ValueError("initial_cash must be positive")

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

    print("--- Daily Trade Ledger ---")
    if ledger_df.empty:
        print("No trades executed.")
    else:
        print(ledger_df.to_string(index=False))

    print("\n--- Final Portfolio Performance ---")
    print(f"Final Portfolio Value: ${final_value:.2f}")
    print(f"Total Return: {total_return:.2f}%")
