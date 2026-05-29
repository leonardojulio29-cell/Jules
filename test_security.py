import unittest
import pandas as pd
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading, apply_golden_cross_strategy

class TestSecurity(unittest.TestCase):
    def test_negative_initial_cash(self):
        df = simulate_bitcoin_prices(days=10)
        df = apply_golden_cross_strategy(df)
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-1000)

    def test_invalid_days_type(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")

    def test_excessive_days(self):
        # We want to cap days to prevent DoS. Let's say max 3650 days (10 years)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=10000)

    def test_zero_or_negative_days(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=-1)

if __name__ == '__main__':
    unittest.main()
