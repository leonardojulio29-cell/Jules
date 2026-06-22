import unittest
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading
import pandas as pd

class TestSecurity(unittest.TestCase):
    def test_days_validation(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=1000001)
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days=1.5)
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days=True)

    def test_s0_validation(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(s0=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(s0=-1)
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(s0="100")

    def test_mu_sigma_validation(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=101)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=-101)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=101)

    def test_trading_validation(self):
        df = pd.DataFrame({'Price': [100], 'Date': [pd.Timestamp('2023-01-01')], 'Position': [0]})
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-1)
        with self.assertRaises(TypeError):
            simulate_trading(df, initial_cash=False)

if __name__ == '__main__':
    unittest.main()
