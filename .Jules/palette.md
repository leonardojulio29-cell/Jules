## 2026-05-31 - [Color and Emoji Enhancement for CLI Ledger]
**Learning:** ANSI escape codes and multi-cell emojis break standard string alignment tools like `pandas.to_string()`. Manual padding calculation is necessary to maintain visual consistency in CLI tables when using these decorative elements.
**Action:** When colorizing CLI output or using emojis in tables, implement a custom formatter that accounts for the non-printing nature of ANSI codes and the double-width nature of many emojis.
