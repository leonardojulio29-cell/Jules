# Bolt's Journal - Critical Performance Learnings

## 2025-05-23 - Optimizing Pandas Backtest Loops
**Learning:** Using `df.iterrows()` in a loop to process a large DataFrame is a massive performance bottleneck (~9.5s for 100k rows). Pre-filtering the DataFrame for rows containing specific signals and using `itertuples()` for row-by-row access provides a ~100x speedup (~0.09s).
**Action:** Always pre-filter DataFrames to target specific signal rows before iterating, and prefer `itertuples()` or vectorization over `iterrows()`.
