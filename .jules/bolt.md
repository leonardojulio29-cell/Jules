## 2026-07-03 - Initial Performance Profile
**Learning:** `simulate_trading` is the primary bottleneck, taking ~8.2s for 100k days due to `iterrows()` and frequent `strftime()` calls. `simulate_bitcoin_prices` also has a Python loop that can be vectorized.
**Action:** Use `itertuples()`, pre-filter signal rows, and defer `strftime()` in `simulate_trading`. Use `np.cumprod()` in `simulate_bitcoin_prices`.
