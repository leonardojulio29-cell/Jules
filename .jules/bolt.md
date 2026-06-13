## 2026-06-13 - Optimized trading simulation loop
**Learning:** Iterating over a full DataFrame with `iterrows()` when only a few rows contain actionable signals (like trade signals) is a major performance bottleneck. Pre-filtering for signals and using `itertuples()` plus lazy date formatting provides a significant speedup.
**Action:** Always pre-filter sparse event-based DataFrames before looping, and prefer `itertuples()` over `iterrows()` for row-level iteration.
