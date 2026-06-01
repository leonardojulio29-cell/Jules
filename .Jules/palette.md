## 2026-06-01 - Redundant CLI Cues and Multi-cell Alignment
**Learning:** ANSI escape codes have zero display width but non-zero character length, which breaks standard alignment tools like `pandas.to_string()`. Additionally, emojis often occupy two display cells. For accessible CLI output, redundant cues (color + symbols/emojis) ensure information is conveyed to color-blind users, but require manual padding calculations for perfect visual alignment.
**Action:** Use manual iteration with calculated padding (accounting for emoji/ANSI width) when formatting colorized CLI tables.
