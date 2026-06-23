## 2026-06-23 - Initial Performance Profile
**Learning:** Found that `simulate_trading` is the primary bottleneck, taking ~8.2s for 100,000 days due to `df.iterrows()` and unconditional `strftime()` calls. `simulate_bitcoin_prices` also uses a loop for cumulative products which can be vectorized.
**Action:** Use `itertuples()` and filter for signal rows in `simulate_trading`. Vectorize `simulate_bitcoin_prices` using `np.cumprod()`.
