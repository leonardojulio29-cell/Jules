import unittest
import pandas as pd
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_simulate_bitcoin_prices_bounds(self):
        # Test lower bound
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=0)

        # Test upper bound
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=3651)

        # Test type validation
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=60.5)

    def test_simulate_trading_initial_cash_validation(self):
        # Create a dummy dataframe for testing
        df = pd.DataFrame({
            'Price': [60000],
            'Date': [pd.Timestamp('2023-01-01')],
            'Position': [0]
        })

        # Test negative initial cash
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-100)

if __name__ == '__main__':
    unittest.main()
