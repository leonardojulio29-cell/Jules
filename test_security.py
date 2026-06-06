import unittest
import pandas as pd
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_dos_protection_limit(self):
        # Test that days exceeding the limit raises ValueError
        with self.assertRaises(ValueError) as cm:
            simulate_bitcoin_prices(days=100001)
        self.assertEqual(str(cm.exception), "days exceeds maximum allowed limit of 100,000")

    def test_invalid_days_type(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")

    def test_negative_days(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=-1)

    def test_invalid_initial_price(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(s0=-100)

    def test_invalid_initial_cash(self):
        df = simulate_bitcoin_prices(days=10)
        # Assuming apply_golden_cross_strategy is not needed for this validation check
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-1000)
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=0)

if __name__ == '__main__':
    unittest.main()
