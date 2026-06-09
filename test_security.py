import unittest
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading
import pandas as pd

class TestSecurity(unittest.TestCase):
    def test_simulate_bitcoin_prices_validation(self):
        # Test days validation
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=100001)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=-1)

        # Test s0 validation
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(s0="60000")
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(s0=-1)

        # Test mu validation
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(mu="0.1")
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=101)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=-101)

        # Test sigma validation
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(sigma="0.5")
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=101)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=-0.5)

    def test_simulate_trading_validation(self):
        df = pd.DataFrame({'Date': [pd.Timestamp('2023-01-01')], 'Price': [60000], 'Position': [0]})

        # Test initial_cash validation
        with self.assertRaises(TypeError):
            simulate_trading(df, initial_cash="10000")
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-1)

if __name__ == '__main__':
    unittest.main()
