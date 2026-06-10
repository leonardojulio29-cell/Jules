## 2026-06-10 - Vectorization and Iteration Optimization
**Learning:** Iterating over a full DataFrame with `iterrows()` when only sparse signals are needed is a massive bottleneck (~8.7s for 100k rows). Pre-filtering for signals and using `itertuples()` plus lazy date formatting reduced execution time to ~0.12s.
**Action:** Always check if a loop over a DataFrame can be pre-filtered for sparse events or vectorized entirely. Use `itertuples()` or `to_dict('records')` instead of `iterrows()` for a ~10x speedup in Python-side loops.
