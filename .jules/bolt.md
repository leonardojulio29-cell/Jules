## 2026-06-08 - Optimized Bitcoin Trading Simulation
**Learning:** Significant bottlenecks were identified in `simulate_trading` due to `iterrows()` and eager date formatting in every iteration. Vectorizing price simulation with `np.cumprod` also provided a boost.
**Action:** Always prefer `itertuples()` or vectorization over `iterrows()`. Pre-filter DataFrames when only a subset of rows is relevant for the loop logic. Use lazy formatting for strings like dates inside high-frequency loops.
