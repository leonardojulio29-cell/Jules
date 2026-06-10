import unittest
import pandas as pd
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_simulation_inputs(self):
        for days in ["60", -1, 100001]:
            with self.subTest(days=days):
                self.assertRaises((TypeError, ValueError), simulate_bitcoin_prices, days=days)
        for mu in ["0.1", 200]:
            with self.subTest(mu=mu):
                self.assertRaises((TypeError, ValueError), simulate_bitcoin_prices, mu=mu)
        for sigma in ["0.5", 200, -0.5]:
            with self.subTest(sigma=sigma):
                self.assertRaises((TypeError, ValueError), simulate_bitcoin_prices, sigma=sigma)

    def test_trading_inputs(self):
        df = simulate_bitcoin_prices(days=10)
        for cash in ["1000", 0, -1000]:
            with self.subTest(cash=cash):
                self.assertRaises((TypeError, ValueError), simulate_trading, df, initial_cash=cash)

if __name__ == '__main__':
    unittest.main()
