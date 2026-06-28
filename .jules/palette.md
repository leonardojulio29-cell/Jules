# Palette's Journal

## 2026-06-28 - CLI Scannability with Emojis and Colors
**Learning:** Standard terminal output often lacks visual hierarchy, making it hard to distinguish between different actions (BUY/SELL) at a glance. Using distinct emojis and ANSI colors (Green for Buy, Red for Sell) significantly improves scannability. However, emojis often occupy two display cells despite being one character, which breaks `pandas.DataFrame.to_string()` alignment.
**Action:** Use manual string formatting with explicit padding for columns containing emojis to ensure headers and rows align perfectly in the terminal.
