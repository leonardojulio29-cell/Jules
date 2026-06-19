## 2026-06-19 - Optimizing DataFrame Iteration in simulate_trading
**Learning:** Optimizing `simulate_trading` by pre-filtering for signal rows (`Position` is 1 or -1) and switching to `itertuples()` for iteration, combined with deferring `strftime` formatting, achieved an ~57x speedup (from ~8.58s to ~0.15s) for 100,000 simulation days.
**Action:** Always look for ways to filter DataFrames before iteration and prefer `itertuples()` or vectorization over `iterrows()`.
