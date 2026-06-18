## 2026-06-18 - Sparse Signal Optimization in Trading Simulation
**Learning:** Optimizing `simulate_trading` by pre-filtering for signal rows (`Position` is 1 or -1) and switching to `itertuples()` for iteration, combined with deferring `strftime` formatting, reduced simulation time for 100,000 days from ~8.5s to ~0.1s (approx. 85x speedup).
**Action:** Always check if a loop iterates over many rows where no action is taken; filtering for "active" rows before iterating is a massive win in pandas.
