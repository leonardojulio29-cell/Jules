import unittest
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_simulate_bitcoin_prices_validation(self):
        # Test for DoS/numerical instability via invalid inputs
        iv = [{'days': -1}, {'days': 2000000}, {'days': '100'},
              {'mu': 'high'}, {'sigma': -0.5}, {'s0': -100}, {'days': True}]
        for p in iv:
            with self.subTest(p=p):
                with self.assertRaises((ValueError, TypeError)):
                    simulate_bitcoin_prices(**p)

    def test_simulate_trading_validation(self):
        # Test for invalid initial cash
        import pandas as pd
        df = pd.DataFrame({'Date': [pd.Timestamp('2023-01-01')], 'Price': [60000], 'Position': [0]})
        for cash in [-100, 'lots', None, False]:
            with self.subTest(cash=cash):
                with self.assertRaises((ValueError, TypeError)):
                    simulate_trading(df, initial_cash=cash)

if __name__ == '__main__':
    unittest.main()
