# Bolt's Performance Journal

## 2026-06-21 - Optimized simulate_trading with signal filtering
**Learning:** Iterating over a full DataFrame with `iterrows()` is a major bottleneck (O(N)), especially when most rows don't require processing. Filtering for signal-only rows and switching to `itertuples()` dramatically reduces the iteration overhead. Deferring expensive operations like `strftime` until they are strictly necessary further improves performance.
**Action:** Always check if a loop can be avoided or if the dataset can be pre-filtered. Use `itertuples()` or vectorization over `iterrows()` whenever possible.
