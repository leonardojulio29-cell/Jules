import unittest
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading, apply_golden_cross_strategy
import pandas as pd

class TestSecurity(unittest.TestCase):
    def test_days_validation(self):
        with self.assertRaises((ValueError, TypeError)):
            simulate_bitcoin_prices(days=-1)
        with self.assertRaises((ValueError, TypeError)):
            simulate_bitcoin_prices(days=100001)
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days=True)

    def test_mu_sigma_validation(self):
        with self.assertRaises((ValueError, TypeError)):
            simulate_bitcoin_prices(mu=11)
        with self.assertRaises((ValueError, TypeError)):
            simulate_bitcoin_prices(sigma=-1)

    def test_initial_cash_validation(self):
        df = simulate_bitcoin_prices(days=10)
        df = apply_golden_cross_strategy(df)
        with self.assertRaises((ValueError, TypeError)):
            simulate_trading(df, initial_cash=-1)
        with self.assertRaises(TypeError):
            simulate_trading(df, initial_cash=False)

if __name__ == '__main__':
    unittest.main()
