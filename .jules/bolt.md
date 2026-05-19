## 2025-05-15 - Trading Simulation Loop Optimization
**Learning:** In this repository's simulation logic, using `df.iterrows()` and calling `strftime()` on every row is a major bottleneck. Pre-filtering the DataFrame for rows with trade signals and using `itertuples()` for iteration, combined with deferred string formatting, significantly improves performance.
**Action:** Always pre-filter DataFrames to the minimum set of rows needed for loops and use vectorized operations or `itertuples()` instead of `iterrows()`.
