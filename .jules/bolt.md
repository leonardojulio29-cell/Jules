## 2026-06-03 - Vectorization and Sparse Iteration
**Learning:** Benchmarking revealed that `simulate_trading` using `iterrows()` was the dominant bottleneck in the simulation, taking ~10s for 100,000 days. Vectorizing the price simulation using `np.cumprod` and optimizing the trading loop by pre-filtering for signal rows and using `itertuples()` provides a massive speedup (approx 100x).
**Action:** Always pre-filter DataFrames to target rows of interest before looping, and prefer `itertuples()` or vectorization over `iterrows()`.
