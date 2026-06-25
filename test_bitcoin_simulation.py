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

    def test_simulate_bitcoin_prices_validation(self):
        cases = [
            ("days negative", {"days": -1}, ValueError),
            ("days too large", {"days": 100001}, ValueError),
            ("days float", {"days": 10.5}, TypeError),
            ("days bool", {"days": True}, TypeError),
            ("mu bool", {"mu": True}, TypeError),
            ("sigma negative", {"sigma": -0.1}, ValueError),
            ("s0 zero", {"s0": 0}, ValueError),
        ]
        for name, kwargs, expected_exception in cases:
            with self.subTest(name=name):
                with self.assertRaises(expected_exception):
                    simulate_bitcoin_prices(**kwargs)

    def test_simulate_trading_validation(self):
        df = pd.DataFrame({'Date': pd.date_range('2023-01-01', periods=5),
                           'Price': [100.0]*5,
                           'Position': [0.0]*5})

        cases = [
            ("initial_cash negative", {"initial_cash": -100}, ValueError),
            ("initial_cash bool", {"initial_cash": True}, TypeError),
            ("initial_cash string", {"initial_cash": "1000"}, TypeError),
        ]
        for name, kwargs, expected_exception in cases:
            with self.subTest(name=name):
                with self.assertRaises(expected_exception):
                    simulate_trading(df, **kwargs)

if __name__ == '__main__':
    unittest.main()
