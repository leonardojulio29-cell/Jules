## 2026-06-16 - Optimization of DataFrame iteration in trading simulation
**Learning:** Iterating over a full DataFrame with `iterrows()` when only a few rows contain actionable signals is a major bottleneck. Pre-filtering for signals and switching to `itertuples()` with lazy date formatting significantly reduces execution time.
**Action:** Always check if a loop can be pre-filtered for sparse signals and prefer `itertuples()` or vectorization over `iterrows()`.
