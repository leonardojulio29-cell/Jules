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
            simulate_bitcoin_prices(days=100001)

    def test_mu_validation(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(mu="0.1")
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=-11)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=11)

    def test_sigma_validation(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(sigma="0.5")
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=-0.1)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=11)

    def test_initial_cash_validation(self):
        df = pd.DataFrame({'Date': pd.date_range('2023-01-01', periods=5), 'Price': [1, 2, 3, 4, 5], 'Position': [0, 0, 0, 0, 0]})
        with self.assertRaises(TypeError):
            simulate_trading(df, initial_cash="10000")
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-1)

if __name__ == '__main__':
    unittest.main()
