import unittest
import pandas as pd
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_simulate_bitcoin_prices_invalid_days(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=-1)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=100001)

    def test_simulate_bitcoin_prices_invalid_s0(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(s0="60000")
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(s0=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(s0=-100)

    def test_simulate_bitcoin_prices_invalid_mu(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(mu="0.1")
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=101)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=-101)

    def test_simulate_bitcoin_prices_invalid_sigma(self):
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(sigma="0.5")
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=0)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=101)

    def test_simulate_trading_invalid_initial_cash(self):
        df = pd.DataFrame({'Price': [60000], 'Date': [pd.Timestamp('2023-01-01')], 'Position': [0]})
        with self.assertRaises(TypeError):
            simulate_trading(df, initial_cash="10000")
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=0)
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-100)

if __name__ == '__main__':
    unittest.main()
