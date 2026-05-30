import unittest
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading, apply_golden_cross_strategy
import pandas as pd

class TestSecurity(unittest.TestCase):
    def test_simulate_prices_bounds(self):
        # Test extremely large 'days' to check for resource exhaustion protection
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=10**6)

        # Test negative 'days'
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=-1)

    def test_simulate_trading_negative_cash(self):
        # Test negative initial_cash
        df = simulate_bitcoin_prices(days=10)
        df = apply_golden_cross_strategy(df)
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-100)

if __name__ == '__main__':
    unittest.main()
