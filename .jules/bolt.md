## 2026-06-02 - Optimize Trading Loop with Pre-filtering and Efficient Iteration
**Learning:** Using `df.iterrows()` and calling `strftime()` on every row in a large DataFrame is a massive performance bottleneck. Pre-filtering the DataFrame to only actionable rows and using `itertuples()` provides orders of magnitude improvement.
**Action:** Always check if a loop can be avoided by pre-filtering or vectorization. When iteration is necessary, prefer `itertuples()` over `iterrows()` and delay expensive formatting operations until they are absolutely needed.
