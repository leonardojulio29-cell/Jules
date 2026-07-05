import time
import pandas as pd
from bitcoin_simulation import simulate_bitcoin_prices, apply_golden_cross_strategy, simulate_trading

def run_benchmark(days=100000):
    print(f"Running benchmark with {days} days...")

    start_time = time.time()
    df = simulate_bitcoin_prices(days=days)
    prices_time = time.time() - start_time
    print(f"simulate_bitcoin_prices: {prices_time:.4f}s")

    start_time = time.time()
    df = apply_golden_cross_strategy(df)
    strategy_time = time.time() - start_time
    print(f"apply_golden_cross_strategy: {strategy_time:.4f}s")

    start_time = time.time()
    ledger_df, final_value, total_return = simulate_trading(df)
    trading_time = time.time() - start_time
    print(f"simulate_trading: {trading_time:.4f}s")

    total_time = prices_time + strategy_time + trading_time
    print(f"Total time: {total_time:.4f}s")

if __name__ == "__main__":
    run_benchmark()
