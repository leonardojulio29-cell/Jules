## 2026-05-30 - Massive speedup in trading simulation loop
**Learning:** Benchmarking revealed that `simulate_trading` using `iterrows()` was the dominant bottleneck in the simulation, taking ~8.4s for 100,000 days.
**Action:** Pre-filtering DataFrames for specific trade signals and using `itertuples()` instead of `iterrows()` achieved a ~100x performance improvement. Lazy-formatting dates inside the signal block further reduced overhead.
