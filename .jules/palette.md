## 2026-06-23 - [Emoji Alignment in CLI Tables]
**Learning:** Standard terminal padding using character length (e.g., `f"{val:<12}"`) fails when mixing ANSI escape codes and double-width emojis (📈, 📉). Emojis often occupy 2 cells, and ANSI codes occupy 0 cells, but Python's `len()` counts them as 1 and multiple characters respectively.
**Action:** Use manual padding for columns containing emojis by calculating the visible width and appending the necessary number of spaces to reach the target column width.
