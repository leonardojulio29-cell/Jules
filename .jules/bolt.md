## 2026-06-06 - Optimized DataFrame iteration in simulate_trading
**Learning:** Iterating over a full DataFrame with `iterrows()` when only a few rows contain actionable signals is a major bottleneck. For 100k rows, `iterrows()` plus unconditional `strftime()` took ~8.6s.
**Action:** Pre-filter DataFrames for actionable rows (Position != 0) and use `itertuples()` for faster iteration. Move heavy operations like `strftime()` inside signal blocks (lazy-formatting) to further reduce CPU cycles. This achieved a ~95x speedup in this specific case.
