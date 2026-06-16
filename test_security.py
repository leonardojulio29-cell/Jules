import unittest
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading, apply_golden_cross_strategy

class TestSecurity(unittest.TestCase):
    def test_simulate_bitcoin_prices_validation(self):
        cases = [
            ({"days": -1}, ValueError), ({"days": 0}, ValueError),
            ({"days": 60.5}, TypeError), ({"days": 100001}, ValueError),
            ({"days": True}, TypeError), ({"s0": -1}, ValueError),
            ({"s0": "60k"}, TypeError), ({"mu": 101}, ValueError),
            ({"sigma": 0}, ValueError), ({"sigma": 101}, ValueError)
        ]
        for params, exc in cases:
            with self.subTest(params=params):
                with self.assertRaises(exc):
                    simulate_bitcoin_prices(**params)

    def test_simulate_trading_validation(self):
        df = apply_golden_cross_strategy(simulate_bitcoin_prices(days=10))
        for val, exc in [(-1, ValueError), ("1k", TypeError), (True, TypeError)]:
            with self.subTest(initial_cash=val):
                with self.assertRaises(exc):
                    simulate_trading(df, initial_cash=val)

if __name__ == '__main__':
    unittest.main()
