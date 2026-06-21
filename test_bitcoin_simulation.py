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

    def test_security_validation(self):
        """Test input validation for security and stability."""
        for days, mu, s0 in [(1000001, 0.1, 60000), (60, 101, 60000), (60, 0.1, 0)]:
            with self.subTest(days=days, mu=mu, s0=s0):
                with self.assertRaises(ValueError): simulate_bitcoin_prices(days=days, mu=mu, s0=s0)
        with self.assertRaises(TypeError): simulate_bitcoin_prices(days=True)
        df = apply_golden_cross_strategy(simulate_bitcoin_prices(days=10))
        with self.assertRaises(ValueError): simulate_trading(df, initial_cash=-1)
        with self.assertRaises(ValueError): simulate_trading(pd.DataFrame())

if __name__ == '__main__':
    unittest.main()
