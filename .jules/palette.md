## 2025-05-15 - Separation of Concerns in CLI UX
**Learning:** When adding terminal UX enhancements like ANSI colors and emojis to data structures (e.g., DataFrames), injecting them directly into the data model pollutes it, making it unusable for further analysis, export (CSV/JSON), or testing. Emojis and ANSI codes also disrupt default column alignment in tools like pandas.
**Action:** Always apply presentation-layer formatting (colors, emojis, manual padding) at the final output stage, preferably on a copy of the data, to preserve the integrity of the underlying data model.
