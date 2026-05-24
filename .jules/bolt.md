## 2026-05-24 - Optimizing Trading Simulation Backtest Loop
**Learning:** Pre-filtering DataFrames for specific trade signals and using itertuples() instead of iterrows() achieved a ~100x performance improvement in the trading simulation backtest loop.
**Action:** Always avoid iterrows() for large datasets; prefer vectorization, pre-filtering, or itertuples() to minimize iteration overhead.
