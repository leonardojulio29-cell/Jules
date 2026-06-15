## 2026-06-15 - Optimization of simulation loop with filtering and itertuples
**Learning:** Replacing `iterrows()` with `itertuples()` and pre-filtering the DataFrame for trade signals (Position 1 or -1) significantly reduces the overhead of iterating over irrelevant rows. Additionally, lazy date formatting (moving `strftime` inside signal-handling logic) avoids expensive string operations for non-trading days.
**Action:** Always check if a loop can be pre-filtered for sparse signals and prefer `itertuples()` over `iterrows()` for Pandas iteration.
