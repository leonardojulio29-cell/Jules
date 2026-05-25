import unittest
import pandas as pd
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_simulate_prices_invalid_days_low(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=0)

    def test_simulate_prices_invalid_days_high(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=3651)

    def test_simulate_prices_invalid_days_type(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")

    def test_simulate_trading_invalid_cash(self):
        df = simulate_bitcoin_prices(days=10)
        df['Position'] = 0 # No trades
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-1)

if __name__ == '__main__':
    unittest.main()
