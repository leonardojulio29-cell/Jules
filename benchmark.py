import time
import pandas as pd
import numpy as np
from bitcoin_simulation import simulate_bitcoin_prices, apply_golden_cross_strategy, simulate_trading

def benchmark():
    days = 100000
    print(f"Benchmarking with {days} days...")

    start_prices = time.time()
    df = simulate_bitcoin_prices(days=days)
    end_prices = time.time()
    print(f"simulate_bitcoin_prices: {end_prices - start_prices:.4f}s")

    start_strategy = time.time()
    df = apply_golden_cross_strategy(df)
    end_strategy = time.time()
    print(f"apply_golden_cross_strategy: {end_strategy - start_strategy:.4f}s")

    start_trading = time.time()
    ledger_df, final_value, total_return = simulate_trading(df)
    end_trading = time.time()
    print(f"simulate_trading: {end_trading - start_trading:.4f}s")

    total_time = end_trading - start_prices
    print(f"Total time: {total_time:.4f}s")

if __name__ == "__main__":
    benchmark()
