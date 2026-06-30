## 2026-06-30 - Trading Simulation Optimization
**Learning:** Significant performance gains (~100x) in trading simulations can be achieved by pre-filtering DataFrames for signal rows and using `itertuples()` instead of `iterrows()`. Deferring expensive operations like `strftime()` until they are strictly necessary also contributes to efficiency.
**Action:** Always prefer `itertuples()` over `iterrows()` for large DataFrame iterations and filter datasets as early as possible.
