## 2025-05-14 - Redundant Cues for CLI Financial Status

**Learning:** When displaying financial status (like BUY/SELL or Profit/Loss) in the CLI, using only color is insufficient for accessibility (color-blindness or limited terminal support). Adding emojis (🟢/🔴) provides a redundant visual cue that improves scannability and accessibility.

**Action:** Always pair ANSI color codes with distinct symbols or emojis in CLI reports to ensure information is accessible and quickly digestible.

## 2025-05-14 - Manual Padding for Colorized CLI Tables

**Learning:** Standard library tools like `pandas.to_string()` fail to align columns correctly when rows contain ANSI escape codes (which have zero display width) or multi-cell emojis.

**Action:** Implement manual row iteration and padding logic, accounting for the specific display width of emojis and ignoring the length of ANSI escape sequences to maintain perfect table alignment.
