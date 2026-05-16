## 2025-05-15 - Optimizing Trading Simulation with Pre-filtering and itertuples()
**Learning:** In simulations involving large DataFrames (e.g., 100k+ rows), iterating over every row using `df.iterrows()` is extremely slow, especially when performing expensive operations like `strftime()` on every iteration.
**Action:** Pre-filter the DataFrame to only include rows that require action (e.g., non-zero trading signals) and use `itertuples()` instead of `iterrows()` for a ~100x performance boost in simulation loops.
