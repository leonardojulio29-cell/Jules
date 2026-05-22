# Bolt's Performance Journal

This journal tracks critical performance learnings and optimizations.

## 2026-05-22 - Replacing iterrows() and Redundant Iterations in Pandas
**Learning:** `df.iterrows()` is notoriously slow because it creates a Series for each row. Furthermore, iterating over every single row in a large DataFrame when only a few rows contain relevant signals (like trading actions) is highly inefficient. Pre-filtering the DataFrame to target specific signal rows and then using `itertuples()` provides a massive speed boost (~100x in this case).
**Action:** Always prefer vectorized operations or `itertuples()` over `iterrows()`. When dealing with sparse signals in a time-series, pre-filter the DataFrame before iterating.
