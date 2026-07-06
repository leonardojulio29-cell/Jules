import unittest
import numpy as np
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_dos_days(self):
        # Extremely large number of days should be rejected
        with self.assertRaises((ValueError, OverflowError, MemoryError)):
            simulate_bitcoin_prices(days=10**9)

    def test_numerical_instability_mu(self):
        # Extremely large mu should be rejected
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=10**6)

    def test_numerical_instability_sigma(self):
        # Extremely large sigma should be rejected
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=10**6)

    def test_invalid_types_bool(self):
        # Booleans should be rejected for numeric inputs
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days=True)

    def test_negative_days(self):
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=-1)

if __name__ == '__main__':
    unittest.main()
