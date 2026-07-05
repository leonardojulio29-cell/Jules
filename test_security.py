import unittest
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading
import numpy as np

class TestSecurity(unittest.TestCase):
    def test_dos_prevention_days(self):
        # Extremely large number of days should be rejected
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=10**9)

    def test_numerical_stability_mu(self):
        # Extremely large mu should be rejected
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=1000)

    def test_numerical_stability_sigma(self):
        # Extremely large sigma should be rejected
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=1000)

    def test_invalid_type_days(self):
        # Boolean should be rejected even though it's an int subclass
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days=True)

    def test_negative_days(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=-1)

    def test_invalid_initial_cash(self):
        with self.assertRaises(ValueError):
            simulate_trading(None, initial_cash=-100)

if __name__ == '__main__':
    unittest.main()
