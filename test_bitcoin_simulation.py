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
        """Verify that invalid inputs raise appropriate exceptions."""
        df_dummy = pd.DataFrame({'Date': [pd.Timestamp('2023-01-01')], 'Price': [60000], 'Position': [0]})

        test_cases = [
            ("days large", simulate_bitcoin_prices, {"days": 100001}, ValueError),
            ("days negative", simulate_bitcoin_prices, {"days": -1}, ValueError),
            ("days float", simulate_bitcoin_prices, {"days": 10.5}, TypeError),
            ("days bool", simulate_bitcoin_prices, {"days": True}, TypeError),
            ("mu high", simulate_bitcoin_prices, {"mu": 11}, ValueError),
            ("sigma high", simulate_bitcoin_prices, {"sigma": 11}, ValueError),
            ("initial_cash negative", simulate_trading, {"df": df_dummy, "initial_cash": -1}, ValueError),
            ("initial_cash bool", simulate_trading, {"df": df_dummy, "initial_cash": True}, TypeError),
        ]

        for name, func, kwargs, expected_exception in test_cases:
            with self.subTest(name=name):
                with self.assertRaises(expected_exception):
                    func(**kwargs)

if __name__ == '__main__':
    unittest.main()
