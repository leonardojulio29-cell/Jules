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

        if ledger_df.empty:
            self.assertEqual(final_value, initial_cash)
            self.assertEqual(total_return, 0)
        else:
            self.assertIn('Action', ledger_df.columns)
            self.assertIn('Cash', ledger_df.columns)

    def test_input_validation(self):
        cases = [
            (simulate_bitcoin_prices, {'days': '60'}, TypeError),
            (simulate_bitcoin_prices, {'days': True}, TypeError),
            (simulate_bitcoin_prices, {'days': 0}, ValueError),
            (simulate_bitcoin_prices, {'mu': 101}, ValueError),
            (simulate_trading, {'df': pd.DataFrame(), 'initial_cash': 1000}, ValueError),
            (simulate_trading, {'df': simulate_bitcoin_prices(), 'initial_cash': -1}, ValueError),
        ]
        for func, params, exc in cases:
            with self.subTest(params=params):
                with self.assertRaises(exc):
                    func(**params)

if __name__ == '__main__':
    unittest.main()
