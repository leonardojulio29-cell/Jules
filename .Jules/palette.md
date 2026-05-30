# Palette's UX Journal

Critical UX and accessibility learnings.

## 2026-05-30 - [Accessible CLI Financial Indicators]
**Learning:** ANSI escape codes for color break visual alignment in automated table generators like `pandas.to_string()` because they have a non-zero character length but zero display width. Additionally, emojis often occupy 2 display cells.
**Action:** Use manual iteration with calculated padding when building CLI tables that include both emojis and ANSI colors to ensure perfect alignment for all users, including those relying on redundant cues (color + symbols).
