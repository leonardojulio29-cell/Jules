## 2026-05-31 - Iteration Speedup in Trading Simulation
**Learning:** Benchmarking revealed that `simulate_trading` using `iterrows()` was the dominant bottleneck in the simulation, taking ~8.8s for 100,000 days, which was reduced to ~0.09s (~97x speedup) by pre-filtering signals, using `itertuples()`, and lazy-formatting dates.
**Action:** Use NumPy vectorization (e.g., `np.cumprod`) or pre-filter DataFrames to target specific signal rows and then iterate with `itertuples()` for significantly better performance in simulations.
