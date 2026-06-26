## 2026-06-26 - Vectorized Simulation and Optimized Iteration
**Learning:** Significant performance gains in Python simulations are achieved by vectorizing math operations with NumPy and minimizing row-level operations in Pandas. Specifically, filtering for signal rows before iterating and switching from `iterrows()` to `itertuples()` dramatically reduces execution time for large datasets.
**Action:** Always prefer `np.cumprod` over loops for cumulative math. For trading loops, pre-filter for relevant rows and use `itertuples()` with lazy formatting to maximize throughput.
