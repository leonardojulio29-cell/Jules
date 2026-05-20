## 2026-05-20 - Optimize price simulation and trading loop
**Learning:** Pre-filtering DataFrames for specific trade signals and using `itertuples()` instead of `iterrows()` achieved a ~70x performance improvement in the trading simulation backtest loop. Vectorizing the price simulation using `np.cumprod` ensures linear scalability with number of simulation days.
**Action:** Always avoid `iterrows()` for large DataFrames; pre-filter and use `itertuples()` or vectorized operations whenever possible.
