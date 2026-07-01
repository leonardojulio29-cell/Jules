## 2026-07-01 - Multi-layered optimization of Bitcoin simulation
**Learning:** Significant performance gains (~64x overall) in simulation scripts can be achieved by combining vectorized NumPy operations for data generation with efficient Pandas iteration techniques (filtering signals + `itertuples`) for the trading logic.
**Action:** Always check if manual loops in data generation can be vectorized with `np.cumprod` or similar, and use `itertuples` on pre-filtered DataFrames instead of `iterrows` on the full dataset.
