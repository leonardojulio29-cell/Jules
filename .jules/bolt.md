## 2025-05-15 - Optimizing Sparse Event Loops in DataFrames
**Learning:** In simulations where actions (trades) occur on only a small fraction of the total timeline, iterating over every row with `iterrows()` is a massive bottleneck. Pre-filtering the DataFrame to only include signal rows and then using `itertuples()` provides a dramatic speedup (approx. 70-100x).
**Action:** Always check if a loop can be pre-filtered for relevant events before iterating. Use `itertuples()` instead of `iterrows()` for significantly better performance in Python loops.
