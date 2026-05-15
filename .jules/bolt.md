## 2026-05-15 - [Vectorized Simulation and Signal Filtering]
**Learning:** In this repository's simulation logic, avoid using `df.iterrows()` and redundant operations like `strftime()` within large loops. Use NumPy vectorization (e.g., `np.cumprod`) or pre-filter DataFrames to target specific signal rows for significantly better performance.
**Action:** Always check if a simulation loop can be replaced by a vectorized NumPy operation and if trading logic can be limited to signal rows rather than every data point.
