## 2026-06-05 - Optimizing Sparse Iteration in Pandas
**Learning:** In datasets where operations only occur on specific rows (sparse signals), pre-filtering the DataFrame to those rows before looping is significantly faster than checking a condition inside a full loop. Combining this with `itertuples()` and lazy formatting of expensive operations like `strftime()` provides massive speedups (observed ~100x).
**Action:** Always check if a loop over a DataFrame can be pre-filtered or vectorized. If iteration is necessary, use `itertuples()` and defer expensive formatting until absolutely needed.
