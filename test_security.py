import unittest
import pandas as pd
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_simulate_prices_invalid_days_type(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")

    def test_simulate_prices_negative_days(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=-1)

    def test_simulate_prices_zero_days(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=0)

    def test_simulate_prices_too_many_days(self):
        # Setting a reasonable limit, e.g., 36500 (100 years)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=1000000)

    def test_simulate_prices_invalid_s0(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(s0=-100)

    def test_simulate_prices_invalid_sigma(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=-0.1)

    def test_simulate_trading_invalid_cash_type(self):
        df = pd.DataFrame({'Date': [pd.Timestamp('2023-01-01')], 'Price': [60000], 'Position': [0]})
        with self.assertRaises(TypeError):
            simulate_trading(df, initial_cash="10000")

    def test_simulate_trading_negative_cash(self):
        df = pd.DataFrame({'Date': [pd.Timestamp('2023-01-01')], 'Price': [60000], 'Position': [0]})
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-100)

if __name__ == '__main__':
    unittest.main()
