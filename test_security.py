import pandas as pd
import numpy as np
import pytest
from bitcoin_simulation import simulate_bitcoin_prices, apply_golden_cross_strategy, simulate_trading

def test_negative_days():
    with pytest.raises(ValueError, match="days must be a positive integer"):
        simulate_bitcoin_prices(days=-1)

def test_non_int_days():
    with pytest.raises(ValueError, match="days must be a positive integer"):
        simulate_bitcoin_prices(days=1.5)

def test_large_days():
    with pytest.raises(ValueError, match="days exceeds the maximum allowed limit of 10000"):
        simulate_bitcoin_prices(days=10001)

def test_negative_initial_cash():
    df = simulate_bitcoin_prices(days=40)
    df = apply_golden_cross_strategy(df)
    with pytest.raises(ValueError, match="initial_cash cannot be negative"):
        simulate_trading(df, initial_cash=-1000)

def test_valid_inputs():
    df = simulate_bitcoin_prices(days=40)
    assert len(df) == 41
    df = apply_golden_cross_strategy(df)
    ledger_df, final_value, total_return = simulate_trading(df, initial_cash=1000)
    assert isinstance(final_value, (float, np.float64, np.float32))
    assert isinstance(total_return, (float, np.float64, np.float32))

if __name__ == "__main__":
    # If run directly without pytest
    try:
        test_negative_days()
        test_non_int_days()
        test_large_days()
        test_negative_initial_cash()
        test_valid_inputs()
        print("All security tests passed!")
    except Exception as e:
        print(f"Tests failed: {e}")
        exit(1)
