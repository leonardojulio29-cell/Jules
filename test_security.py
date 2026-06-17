import unittest
import numpy as np
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading, apply_golden_cross_strategy

class TestSecurity(unittest.TestCase):
    def test_invalid_days_type(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="10")

    def test_invalid_days_value_negative(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=-1)

    def test_invalid_days_value_too_large(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=10**7)

    def test_invalid_mu_too_large(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=1000)

    def test_invalid_sigma_too_large(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=1000)

    def test_invalid_sigma_negative(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=-0.5)

    def test_invalid_initial_cash(self):
        df = simulate_bitcoin_prices(days=10)
        df = apply_golden_cross_strategy(df)
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-100)

if __name__ == "__main__":
    unittest.main()
