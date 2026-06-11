## 2026-06-11 - CLI Emoji Alignment
**Learning:** Terminal-based table alignment for rows containing both emojis (2-cell width) and ANSI codes (0-cell width) requires manual padding calculations because standard string formatting treats escape codes as characters with width.
**Action:** Use manual padding for columns with emojis and ANSI codes: `visible_width = emoji_width + text_width`, then `padding = column_width - visible_width`.
