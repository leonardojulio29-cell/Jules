import unittest
import pandas as pd
import numpy as np
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_simulate_bitcoin_prices_validation(self):
        # Valid inputs should not raise
        simulate_bitcoin_prices(days=100)

        # Test 'days' validation
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=100001)
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days=10.5)
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days=True) # Booleans should be rejected

        # Test 's0' validation
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(s0=-1)
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(s0="1000")

        # Test 'mu' validation
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=-11)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=11)

        # Test 'sigma' validation
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=-0.1)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=11)

    def test_simulate_trading_validation(self):
        from bitcoin_simulation import apply_golden_cross_strategy
        df = simulate_bitcoin_prices(days=60)
        df = apply_golden_cross_strategy(df)
        # Valid input
        simulate_trading(df, initial_cash=1000)

        # Invalid 'initial_cash'
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-100)
        with self.assertRaises(TypeError):
            simulate_trading(df, initial_cash=None)
        with self.assertRaises(TypeError):
            simulate_trading(df, initial_cash=False)

if __name__ == '__main__':
    unittest.main()
