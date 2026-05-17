## 2026-05-17 - Optimization of Backtest and Simulation
**Learning:** Using `itertuples()` instead of `iterrows()` achieved a massive performance improvement in the trading simulation backtest loop. Vectorizing price simulation with `np.cumprod` also provided a significant boost compared to Python loops. While pre-filtering signals helps, the overhead of Pandas iteration is the primary bottleneck.
**Action:** Always avoid `iterrows()` for large DataFrames. Use NumPy vectorization where possible, or `itertuples()` if row-by-row logic is necessary.
