import unittest
import pandas as pd
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_days_validation_high(self):
        with self.assertRaises(ValueError) as cm:
            simulate_bitcoin_prices(days=10000)
        self.assertEqual(str(cm.exception), "The 'days' parameter must be an integer between 1 and 3650.")

    def test_days_validation_low(self):
        with self.assertRaises(ValueError) as cm:
            simulate_bitcoin_prices(days=0)
        self.assertEqual(str(cm.exception), "The 'days' parameter must be an integer between 1 and 3650.")

    def test_days_validation_type(self):
        with self.assertRaises(ValueError) as cm:
            simulate_bitcoin_prices(days="60")
        self.assertEqual(str(cm.exception), "The 'days' parameter must be an integer between 1 and 3650.")

    def test_initial_cash_validation(self):
        df = simulate_bitcoin_prices(days=60)
        with self.assertRaises(ValueError) as cm:
            simulate_trading(df, initial_cash=-100)
        self.assertEqual(str(cm.exception), "The 'initial_cash' parameter must be non-negative.")

if __name__ == '__main__':
    unittest.main()
