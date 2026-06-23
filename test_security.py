import unittest
import pandas as pd
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_days_validation(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days=True)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=1000001)

    def test_mu_sigma_validation(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=101)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=101)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=0)

    def test_trading_input_validation(self):
        with self.assertRaises(ValueError):
            simulate_trading(pd.DataFrame())
        with self.assertRaises(ValueError):
            simulate_trading(pd.DataFrame({'A': [1]}))
        with self.assertRaises(TypeError):
            simulate_trading(pd.DataFrame({'Price': [1], 'Date': [pd.Timestamp('2023-01-01')], 'Position': [0]}), initial_cash="1000")

if __name__ == '__main__':
    unittest.main()
