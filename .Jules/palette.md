# Palette Journal

## 2026-06-18 - Terminal Alignment for Emojis and ANSI Codes
**Learning:** Terminal-based table alignment for rows containing both emojis (2-cell width) and ANSI codes (0-cell width) requires manual padding calculations because standard string formatting treats escape codes as characters with length but they have zero display width.
**Action:** Calculate the visible width of the string (e.g., 2 for emoji + 1 for space + len(text)) and manually append the required number of spaces to reach the fixed column width.
