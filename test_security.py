import unittest
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading
import pandas as pd

class TestSecurity(unittest.TestCase):
    def test_simulate_bitcoin_prices_invalid_days_type(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")

    def test_simulate_bitcoin_prices_invalid_days_value_negative(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=-1)

    def test_simulate_bitcoin_prices_invalid_days_value_too_large(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=100001)

    def test_simulate_bitcoin_prices_invalid_s0_type(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(s0="60000")

    def test_simulate_bitcoin_prices_invalid_s0_value(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(s0=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(s0=-100)

    def test_simulate_bitcoin_prices_invalid_mu_type(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(mu="0.1")

    def test_simulate_bitcoin_prices_invalid_mu_value(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=101)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=-101)

    def test_simulate_bitcoin_prices_invalid_sigma_type(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(sigma="0.5")

    def test_simulate_bitcoin_prices_invalid_sigma_value(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=-0.1)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=101)

    def test_simulate_trading_invalid_initial_cash_type(self):
        df = pd.DataFrame({'Date': [pd.Timestamp('2023-01-01')], 'Price': [60000], 'Position': [0]})
        with self.assertRaises(TypeError):
            simulate_trading(df, initial_cash="10000")

    def test_simulate_trading_invalid_initial_cash_value(self):
        df = pd.DataFrame({'Date': [pd.Timestamp('2023-01-01')], 'Price': [60000], 'Position': [0]})
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-1)

if __name__ == '__main__':
    unittest.main()
