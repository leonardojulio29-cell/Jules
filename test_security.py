import unittest
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading
import pandas as pd

class TestSecurity(unittest.TestCase):
    def test_dos_protection_days(self):
        # Extremely large 'days' should be rejected to prevent DoS
        with self.assertRaises((ValueError, TypeError)):
            simulate_bitcoin_prices(days=10**9)

    def test_invalid_types_days(self):
        # Booleans should be rejected even though they are ints in Python
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days=True)
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")

    def test_numerical_stability_mu_sigma(self):
        # Extreme mu/sigma should be rejected
        with self.assertRaises((ValueError, TypeError)):
            simulate_bitcoin_prices(mu=1000)
        with self.assertRaises((ValueError, TypeError)):
            simulate_bitcoin_prices(sigma=1000)

    def test_invalid_initial_cash(self):
        df = pd.DataFrame({
            'Date': pd.date_range('2023-01-01', periods=2),
            'Price': [60000, 61000],
            'Position': [0, 0]
        })
        with self.assertRaises((ValueError, TypeError)):
            simulate_trading(df, initial_cash=-1)
        with self.assertRaises((ValueError, TypeError)):
            simulate_trading(df, initial_cash="10000")

if __name__ == '__main__':
    unittest.main()
