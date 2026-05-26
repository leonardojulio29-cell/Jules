import unittest
import pandas as pd
import numpy as np
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_days_bounds(self):
        # Test upper bound
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=3651)
        # Test lower bound
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=-1)

    def test_days_type(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days=60.5)

    def test_initial_cash_bounds(self):
        df = simulate_bitcoin_prices(days=10)
        # Should not allow negative starting cash
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-1000)

    def test_initial_cash_type(self):
        df = simulate_bitcoin_prices(days=10)
        with self.assertRaises(TypeError):
            simulate_trading(df, initial_cash="10000")

if __name__ == '__main__':
    unittest.main()
