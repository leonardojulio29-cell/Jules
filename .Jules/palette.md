## 2026-06-16 - Enhanced CLI Trading Ledger
**Learning:** In terminal-based UIs, combining emojis (which occupy 2 visible cells) and ANSI color codes (which occupy 0 visible cells) requires manual padding calculations to maintain table alignment, as standard string formatting functions (like `: <12`) often miscalculate the visible width.
**Action:** Use manual padding by calculating `visible_width = emoji_width + text_width` and subtracting from the target column width to ensure consistent alignment across different terminal emulators.
