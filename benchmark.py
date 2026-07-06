import time
import pandas as pd
from bitcoin_simulation import simulate_bitcoin_prices, apply_golden_cross_strategy, simulate_trading

def benchmark():
    days = 100000
    start_time = time.time()
    df = simulate_bitcoin_prices(days=days)
    price_sim_time = time.time() - start_time

    start_time = time.time()
    df = apply_golden_cross_strategy(df)
    strategy_time = time.time() - start_time

    start_time = time.time()
    ledger_df, final_value, total_return = simulate_trading(df)
    trading_time = time.time() - start_time

    print(f"Benchmark results for {days} days:")
    print(f"Price Simulation: {price_sim_time:.4f}s")
    print(f"Strategy Application: {strategy_time:.4f}s")
    print(f"Trading Simulation: {trading_time:.4f}s")
    print(f"Total Time: {price_sim_time + strategy_time + trading_time:.4f}s")

if __name__ == "__main__":
    benchmark()
