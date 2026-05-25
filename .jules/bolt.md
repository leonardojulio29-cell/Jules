## 2025-05-25 - Trading Simulation Optimization
**Learning:** `simulate_trading` using `iterrows()` was the dominant bottleneck in the simulation, taking ~8.4s for 100,000 days. Pre-filtering DataFrames for specific trade signals and using `itertuples()` instead of `iterrows()` achieved a ~90x performance improvement (~0.09s).
**Action:** Always pre-filter DataFrames to target specific rows before iterating and prioritize `itertuples()` or vectorization over `iterrows()` for large datasets.
