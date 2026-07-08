import time
import pandas as pd
import numpy as np
from bitcoin_simulation import simulate_bitcoin_prices, apply_golden_cross_strategy, simulate_trading

def benchmark():
    days = 100000
    start_time = time.time()

    # Simulate prices
    df_prices = simulate_bitcoin_prices(days=days)
    prices_time = time.time()

    # Apply strategy
    df_strategy = apply_golden_cross_strategy(df_prices)
    strategy_time = time.time()

    # Simulate trading
    ledger_df, final_value, total_return = simulate_trading(df_strategy)
    trading_time = time.time()

    print(f"Benchmark results for {days} days:")
    print(f"Price simulation: {prices_time - start_time:.4f}s")
    print(f"Strategy application: {strategy_time - prices_time:.4f}s")
    print(f"Trading simulation: {trading_time - strategy_time:.4f}s")
    print(f"Total time: {trading_time - start_time:.4f}s")

if __name__ == "__main__":
    benchmark()
