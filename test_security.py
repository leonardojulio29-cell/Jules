import unittest
import pandas as pd
from bitcoin_simulation import simulate_bitcoin_prices, simulate_trading

class TestSecurity(unittest.TestCase):
    def test_simulate_bitcoin_prices_invalid_days_type(self):
        """Test that simulate_bitcoin_prices raises TypeError for non-integer days."""
        with self.assertRaises(TypeError):
            simulate_bitcoin_prices(days="60")

    def test_simulate_bitcoin_prices_days_out_of_bounds_low(self):
        """Test that simulate_bitcoin_prices raises ValueError for days < 1."""
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=0)

    def test_simulate_bitcoin_prices_days_out_of_bounds_high(self):
        """Test that simulate_bitcoin_prices raises ValueError for extremely large days (DoS protection)."""
        with self.assertRaises(ValueError):
            simulate_bitcoin_prices(days=1000000)

    def test_simulate_trading_negative_initial_cash(self):
        """Test that simulate_trading raises ValueError for negative initial_cash."""
        df = simulate_bitcoin_prices(days=10)
        # Mocking apply_golden_cross_strategy columns if necessary,
        # but simulate_trading mostly needs 'Price', 'Date', 'Position'
        df['Position'] = 0
        with self.assertRaises(ValueError):
            simulate_trading(df, initial_cash=-100)

    def test_simulate_trading_invalid_cash_type(self):
        """Test that simulate_trading raises TypeError for non-numeric initial_cash."""
        df = simulate_bitcoin_prices(days=10)
        df['Position'] = 0
        with self.assertRaises(TypeError):
            simulate_trading(df, initial_cash="1000")

if __name__ == '__main__':
    unittest.main()
