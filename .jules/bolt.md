## 2025-03-06 - Bottleneck in Trading Simulation Loop
**Learning:** Using `iterrows()` and performing date formatting (`strftime`) on every row in a large DataFrame loop is extremely slow, especially when only a small fraction of rows actually trigger a state change (trade).
**Action:** Pre-filter DataFrames for signal rows and use `itertuples()` for faster iteration. Move lazy operations like date formatting inside conditional blocks.
