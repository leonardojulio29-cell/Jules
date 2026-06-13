import unittest
import pandas as pd
import numpy as np
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_simulate_bitcoin_prices_invalid_days(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=-1)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=100001)
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")

    def test_simulate_bitcoin_prices_invalid_mu(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=101)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=-101)
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(mu="0.1")

    def test_simulate_bitcoin_prices_invalid_sigma(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=101)
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(sigma="0.5")

    def test_simulate_trading_invalid_cash(self):
        df = pd.DataFrame({'Date': [pd.Timestamp('2023-01-01')], 'Price': [60000], 'Position': [0]})
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-1)
        with self.assertRaises(TypeError):
            simulate_trading(df, initial_cash="10000")

    def test_simulate_trading_missing_position(self):
        df = pd.DataFrame({'Date': [pd.Timestamp('2023-01-01')], 'Price': [60000]})
        with self.assertRaises(KeyError):
            simulate_trading(df)

if __name__ == '__main__':
    unittest.main()
