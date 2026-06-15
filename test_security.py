import unittest
import pandas as pd
import numpy as np
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading, apply_golden_cross_strategy

class TestSecurity(unittest.TestCase):
    def test_dos_large_days(self):
        # This is expected to fail or be slow before the fix
        # We want to enforce a limit to prevent DoS
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=1000001)

    def test_invalid_types_days(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")

    def test_invalid_range_s0(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(s0=-1)

    def test_numerical_instability_mu(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=1000)

    def test_numerical_instability_sigma(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=1000)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=-0.5)

    def test_trading_invalid_cash(self):
        df = simulate_bitcoin_prices(days=60)
        df = apply_golden_cross_strategy(df)
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-100)
        with self.assertRaises(TypeError):
            simulate_trading(df, initial_cash="10000")

if __name__ == '__main__':
    unittest.main()
