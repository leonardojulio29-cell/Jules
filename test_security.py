import unittest
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading
import pandas as pd

class TestSecurity(unittest.TestCase):
    def test_days_dos_prevention(self):
        """Ensure extremely large 'days' values are rejected to prevent DoS."""
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=10**9)

    def test_numeric_type_validation(self):
        """Ensure non-numeric types (including booleans) are rejected."""
        invalid_inputs = ["100", None, True, False, [60]]
        for val in invalid_inputs:
            with self.subTest(val=val):
                with self.assertRaises((ValueError, TypeError)):
                    simulate_bitcoin_prices(days=val)

    def test_parameter_ranges(self):
        """Ensure parameters are within reasonable bounds to prevent instability."""
        # Test negative starting price
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(s0=-1)

        # Test extreme mu/sigma
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(mu=100)
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(sigma=100)

    def test_trading_initial_cash_validation(self):
        """Ensure initial_cash in simulate_trading is validated."""
        df = pd.DataFrame({'Date': [pd.Timestamp('2023-01-01')], 'Price': [60000], 'Position': [0]})
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-100)
        with self.assertRaises((ValueError, TypeError)):
            simulate_trading(df, initial_cash="1000")

if __name__ == '__main__':
    unittest.main()
