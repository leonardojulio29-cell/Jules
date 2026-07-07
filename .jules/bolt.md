## 2026-07-06 - Vectorization and Signal Filtering
**Learning:** Manual loops over large DataFrames and iterative calculations like price generation are massive bottlenecks. Using `np.cumprod` for Geometric Brownian Motion and filtering DataFrames for signal-only rows before iterating can yield ~100x speedups.
**Action:** Always look for `iterrows()` on large datasets and replace with pre-filtering + `itertuples()` or full vectorization where possible.
