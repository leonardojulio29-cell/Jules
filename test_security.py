import unittest
import pandas as pd
import numpy as np
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_simulate_bitcoin_prices_invalid_days(self):
        with self.assertRaises((ValueError, TypeError)):
            simulate_bitcoin_prices(days=-1)
        with self.assertRaises((ValueError, TypeError)):
            simulate_bitcoin_prices(days=1000001)
        with self.assertRaises((ValueError, TypeError)):
            simulate_bitcoin_prices(days="60")
        with self.assertRaises((ValueError, TypeError)):
            simulate_bitcoin_prices(days=True) # bool is int in Python

    def test_simulate_bitcoin_prices_invalid_s0(self):
        with self.assertRaises((ValueError, TypeError)):
            simulate_bitcoin_prices(s0=-60000)
        with self.assertRaises((ValueError, TypeError)):
            simulate_bitcoin_prices(s0="60000")

    def test_simulate_bitcoin_prices_invalid_mu_sigma(self):
        with self.assertRaises((ValueError, TypeError)):
            simulate_bitcoin_prices(mu=101)
        with self.assertRaises((ValueError, TypeError)):
            simulate_bitcoin_prices(sigma=-1)
        with self.assertRaises((ValueError, TypeError)):
            simulate_bitcoin_prices(sigma=101)

    def test_simulate_trading_invalid_cash(self):
        df = simulate_bitcoin_prices(days=10)
        # We need Position column for simulate_trading to work normally,
        # but let's see how it handles invalid initial_cash first.
        # simulate_trading expects 'Position' column after apply_golden_cross_strategy
        df['Position'] = 0
        with self.assertRaises((ValueError, TypeError)):
            simulate_trading(df, initial_cash=-100)
        with self.assertRaises((ValueError, TypeError)):
            simulate_trading(df, initial_cash="10000")

    def test_simulate_trading_invalid_df(self):
        with self.assertRaises((ValueError, TypeError)):
            simulate_trading(None)
        with self.assertRaises((ValueError, TypeError)):
            simulate_trading(pd.DataFrame()) # Empty DF
        with self.assertRaises((ValueError, TypeError)):
            simulate_trading(pd.DataFrame({'A': [1]})) # Missing columns

if __name__ == '__main__':
    unittest.main()
