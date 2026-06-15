## 2026-06-15 - Redundant cues for CLI trade signals
**Learning:** Combining emojis and ANSI color codes creates 'redundant cues' ensuring key events (like BUY/SELL) are immediately identifiable even for color-blind users or in terminals with limited color support.
**Action:** Always use both an icon/emoji and a color for critical status changes in CLI tools.

## 2026-06-15 - Terminal-based table alignment
**Learning:** Terminal-based table alignment for rows containing both emojis (2-cell width) and ANSI codes (0-cell width) requires manual padding calculations because standard string formatting treats escape codes as characters with width.
**Action:** Calculate visible width by accounting for emoji width (usually 2) and ignoring ANSI escape sequences when padding columns.
