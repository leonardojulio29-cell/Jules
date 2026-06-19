## 2026-06-19 - CLI Table Alignment with Emojis and ANSI Codes
**Learning:** ANSI escape codes (for colors) have zero visible width, but some emojis (like 📈, 📉) have a visible width of 2 cells in many terminals despite being a single character in Python. Mixing these requires manual padding calculations to maintain perfect column alignment in fixed-width CLI tables.
**Action:** When building CLI tables, manually pad columns containing multi-width characters by calculating the visible width rather than relying on standard string `format()` or `ljust()` which only count characters.
