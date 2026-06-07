import unittest
import pandas as pd
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_simulate_bitcoin_prices_invalid_days_type(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")

    def test_simulate_bitcoin_prices_negative_days(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=-1)

    def test_simulate_bitcoin_prices_zero_days(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=0)

    def test_simulate_bitcoin_prices_max_days_exceeded(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=100001)

    def test_simulate_bitcoin_prices_invalid_s0_type(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(s0="60000")

    def test_simulate_bitcoin_prices_negative_s0(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(s0=-100)

    def test_simulate_bitcoin_prices_invalid_mu_type(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(mu="0.1")

    def test_simulate_bitcoin_prices_extreme_mu(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=101)

    def test_simulate_bitcoin_prices_invalid_sigma_type(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(sigma="0.5")

    def test_simulate_bitcoin_prices_negative_sigma(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=-0.5)

    def test_simulate_bitcoin_prices_extreme_sigma(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=101)

    def test_simulate_trading_invalid_initial_cash_type(self):
        df = pd.DataFrame({'Date': pd.date_range('2023-01-01', periods=2), 'Price': [60000, 61000], 'Position': [0, 0]})
        with self.assertRaises(TypeError):
            simulate_trading(df, initial_cash="10000")

    def test_simulate_trading_negative_initial_cash(self):
        df = pd.DataFrame({'Date': pd.date_range('2023-01-01', periods=2), 'Price': [60000, 61000], 'Position': [0, 0]})
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-1000)

if __name__ == '__main__':
    unittest.main()
