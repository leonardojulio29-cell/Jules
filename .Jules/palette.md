## 2026-05-25 - Accessible and aligned CLI trade ledger
**Learning:** ANSI escape codes and multi-cell emojis break visual alignment in automated table generators like `pandas.to_string()` because they have a non-zero character length but zero or non-standard display width. Manual formatting with calculated padding is required to maintain a professional look while providing redundant cues (color + emojis) for accessibility.
**Action:** Use manual string formatting with width calculations that account for emoji display width (typically 2 cells) when building colorized CLI tables.
