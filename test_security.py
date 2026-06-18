import unittest
import pandas as pd
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_simulate_bitcoin_prices_invalid_days(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=-1)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=2000000)
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days=10.5)
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="10")

    def test_simulate_bitcoin_prices_invalid_s0(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(s0=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(s0=-1)

    def test_simulate_bitcoin_prices_invalid_mu_sigma(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=101)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=-101)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=101)

    def test_simulate_trading_invalid_cash(self):
        df = simulate_bitcoin_prices(days=10)
        df['Position'] = 0
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-1)

    def test_simulate_trading_invalid_df(self):
        with self.assertRaises(TypeError):
            simulate_trading(None)
        with self.assertRaises(KeyError):
            df = pd.DataFrame({'Price': [1], 'Date': [pd.Timestamp('2023-01-01')]})
            simulate_trading(df)

    def test_numeric_validation_rejects_bool(self):
        # Booleans are instances of int in Python, so we must explicitly check for them.
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days=True)

if __name__ == '__main__':
    unittest.main()
