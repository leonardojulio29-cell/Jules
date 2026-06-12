## 2026-06-12 - Accessible CLI Table Alignment
**Learning:** Standard string formatting with `f"{action:<12}"` fails to maintain alignment in CLI tables when mixing ANSI escape codes (0 visible width) and multi-cell emojis (e.g., 🟢 which has a visible width of 2).
**Action:** Manually calculate padding for rows containing both emojis and ANSI codes by accounting for the specific visible width of characters rather than just the string length.
