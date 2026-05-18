## 2025-05-18 - Optimized simulation and trading loops
**Learning:** Replacing Python loops with NumPy vectorization (like `np.cumprod`) and pre-filtering DataFrames before iteration (using `itertuples`) yields massive speedups in financial backtesting. `simulate_trading` went from ~1s for 10k rows to ~1s for 1M rows (~100x improvement).
**Action:** Always check for vectorization opportunities and avoid `iterrows()` on large DataFrames. Filter for signal rows before starting expensive trade loops.
