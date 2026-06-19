import pandas as pd
import numpy as np

def _validate_numeric(val, name, min_val=None, max_val=None, must_be_int=False, allow_zero=True):
    """
    Validates that a value is numeric, not a boolean, and within optional bounds.
    """
    if isinstance(val, bool):
        raise TypeError(f"{name} cannot be a boolean")

    if must_be_int:
        if not isinstance(val, (int, np.integer)):
            raise TypeError(f"{name} must be an integer")
    else:
        if not isinstance(val, (int, float, np.number)):
            raise TypeError(f"{name} must be a number")

    if min_val is not None:
        if allow_zero:
            if val < min_val:
                raise ValueError(f"{name} must be >= {min_val}")
        else:
            if val <= min_val:
                raise ValueError(f"{name} must be > {min_val}")

    if max_val is not None:
        if val > max_val:
            raise ValueError(f"{name} must be <= {max_val}")

def simulate_bitcoin_prices(days=60, s0=60000, mu=0.1, sigma=0.5):
    """
    Simulates Bitcoin price data using Geometric Brownian Motion.
    mu: annualized expected return
    sigma: annualized volatility
    """
    # Defensive validation to prevent DoS or numerical instability
    _validate_numeric(days, "days", min_val=1, max_val=1000000, must_be_int=True)
    _validate_numeric(s0, "s0", min_val=0, allow_zero=False)
    _validate_numeric(mu, "mu", min_val=-100, max_val=100)
    _validate_numeric(sigma, "sigma", min_val=0, max_val=100, allow_zero=False)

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
    # Defensive validation
    if not isinstance(df, pd.DataFrame) or df.empty:
        raise ValueError("Input df must be a non-empty pandas DataFrame")

    required_cols = ['Price', 'Date', 'Position']
    if not all(col in df.columns for col in required_cols):
        raise ValueError(f"Input df must contain columns: {required_cols}")

    _validate_numeric(initial_cash, "initial_cash", min_val=0)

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
