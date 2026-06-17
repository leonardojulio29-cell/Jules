## 2026-06-17 - Vectorization and Sparse Iteration
**Learning:** Significant speedups in financial simulations can be achieved by combining vectorized array operations (like `np.cumprod`) with sparse data iteration (pre-filtering DataFrames for signal rows) and choosing the right iteration method (`itertuples` vs `iterrows`).
**Action:** Always check if loops can be vectorized with NumPy or if DataFrame iteration can be restricted to only relevant rows before defaulting to a full scan.
