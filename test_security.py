import unittest
import pandas as pd
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_invalid_days_type(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days=True) # Booleans should be rejected

    def test_invalid_days_range(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=100001) # Max 100,000

    def test_invalid_initial_cash(self):
        df = simulate_bitcoin_prices(days=10)
        from bitcoin_simulation import apply_golden_cross_strategy
        df = apply_golden_cross_strategy(df)
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-1)
        with self.assertRaises(TypeError):
            simulate_trading(df, initial_cash="1000")

    def test_invalid_mu_sigma_range(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=11) # Max 10
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=-1) # Min 0

if __name__ == '__main__':
    unittest.main()
