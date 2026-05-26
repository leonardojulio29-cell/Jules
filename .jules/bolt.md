## 2025-05-22 - Optimize Trading Simulation Loop
**Learning:** Using `df.iterrows()` in a loop is a major performance bottleneck for large datasets. Pre-filtering the DataFrame for rows containing actual signals and switching to `itertuples()` provides massive speedups (approx. 90-100x in this case). Moving expensive operations like `strftime()` inside conditional blocks also saves unnecessary CPU cycles.
**Action:** Always prefer `itertuples()` or vectorization over `iterrows()`. When dealing with sparse signals, pre-filter the DataFrame before iterating.
