import unittest
import pandas as pd
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_days_type_validation(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")

    def test_days_lower_bound(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=-1)

    def test_days_upper_bound(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=3651)

    def test_initial_cash_non_negative(self):
        df = pd.DataFrame({'Date': [pd.Timestamp('2023-01-01')], 'Price': [60000], 'Position': [0]})
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-100)

if __name__ == '__main__':
    unittest.main()
