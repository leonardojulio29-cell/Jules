## 2026-07-08 - Pandas Sparse Signal Optimization
**Learning:** For financial simulations where actions (trades) are sparse, filtering the DataFrame for signal rows (`Position != 0`) before iterating can yield massive performance gains (e.g., >100x speedup) by reducing the iteration count from $O(N)$ to $O(K)$.
**Action:** Always check if iteration can be performed on a pre-filtered subset of data when dealing with event-driven logic in Pandas.

## 2026-07-08 - Iteration and Formatting Overhead
**Learning:** `itertuples(index=False)` is consistently faster than `iterrows()`. Furthermore, deferring string formatting (like `strftime`) to only occur when necessary (e.g., inside a conditional) avoids unnecessary overhead on every row.
**Action:** Prioritize `itertuples` and lazy-evaluate expensive row-level operations during iteration.
