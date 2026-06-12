import unittest
import pandas as pd
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_invalid_days_type(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")

    def test_invalid_days_value(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=-1)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=1000001)

    def test_invalid_initial_cash(self):
        from bitcoin_simulation import apply_golden_cross_strategy
        df = simulate_bitcoin_prices(days=10)
        df = apply_golden_cross_strategy(df)
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-100)

    def test_invalid_mu_sigma(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=101)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=-1)

if __name__ == '__main__':
    unittest.main()
