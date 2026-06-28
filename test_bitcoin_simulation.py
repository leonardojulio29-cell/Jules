import unittest
import pandas as pd
import numpy as np
from bitcoin_simulation import simulate_bitcoin_prices, apply_golden_cross_strategy, simulate_trading

class TestBitcoinSimulation(unittest.TestCase):
    def test_simulation_length(self):
        days = 60
        df = simulate_bitcoin_prices(days=days)
        self.assertEqual(len(df), days + 1)
        self.assertIn('Date', df.columns)
        self.assertIn('Price', df.columns)

    def test_strategy_columns(self):
        df = simulate_bitcoin_prices(days=60)
        df = apply_golden_cross_strategy(df)
        self.assertIn('SMA7', df.columns)
        self.assertIn('SMA30', df.columns)
        self.assertIn('Signal', df.columns)
        self.assertIn('Position', df.columns)

    def test_trading_initial_cash(self):
        df = simulate_bitcoin_prices(days=60)
        df = apply_golden_cross_strategy(df)
        initial_cash = 10000
        ledger_df, final_value, total_return = simulate_trading(df, initial_cash=initial_cash)

        # If no trades, final_value should be initial_cash
        if ledger_df.empty:
            self.assertEqual(final_value, initial_cash)
            self.assertEqual(total_return, 0)
        else:
            # Check if ledger has expected columns
            self.assertIn('Action', ledger_df.columns)
            self.assertIn('Cash', ledger_df.columns)

    def test_invalid_inputs(self):
        # Test type validation (rejecting bool)
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days=True)
        with self.assertRaises(TypeError):
            simulate_trading(pd.DataFrame(), initial_cash="1000")

        # Test range validation
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=200000)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(s0=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=-0.1)
        with self.assertRaises(ValueError):
            simulate_trading(pd.DataFrame(), initial_cash=-1)

if __name__ == '__main__':
    unittest.main()
