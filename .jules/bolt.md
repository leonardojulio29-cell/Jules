# Bolt's Performance Journal

This journal records critical performance learnings and optimization patterns identified in this codebase.

## 2026-05-21 - Benchmarking revealed that `simulate_trading` using `iterrows()` was the dominant bottleneck in the simulation.
**Learning:** Iterating over large DataFrames with `iterrows()` is extremely slow because it returns a Series for each row. Furthermore, performing expensive operations like `strftime()` within a loop that mostly handles non-trade days adds significant overhead.
**Action:** Use `itertuples()` for much faster row iteration. More importantly, pre-filter the DataFrame to target only the relevant rows (signals) before entering the loop to reduce the total number of iterations from O(n) to O(trades).
