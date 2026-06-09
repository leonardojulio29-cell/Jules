## 2026-06-09 - pandas iteration optimization
**Learning:** Iterating over a full DataFrame with `iterrows()` is a massive bottleneck in trade simulations where only a fraction of rows contain actionable signals.
**Action:** Pre-filter DataFrames for rows of interest and use `itertuples()` for significantly faster row-wise processing in performance-critical loops.
