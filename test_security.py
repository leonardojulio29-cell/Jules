import unittest
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading
import pandas as pd

class TestSecurity(unittest.TestCase):
    def test_simulate_bitcoin_prices_invalid_days_type(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")

    def test_simulate_bitcoin_prices_negative_days(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=-1)

    def test_simulate_bitcoin_prices_excessive_days(self):
        # Limit should be 100,000 as per memory
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=100001)

    def test_simulate_trading_invalid_initial_cash_type(self):
        df = pd.DataFrame({'Date': [pd.Timestamp('2023-01-01')], 'Price': [60000], 'Position': [0]})
        with self.assertRaises(TypeError):
            simulate_trading(df, initial_cash="10000")

    def test_simulate_trading_negative_initial_cash(self):
        df = pd.DataFrame({'Date': [pd.Timestamp('2023-01-01')], 'Price': [60000], 'Position': [0]})
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-100)

if __name__ == '__main__':
    unittest.main()
