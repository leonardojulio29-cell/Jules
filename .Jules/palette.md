## 2026-06-22 - [CLI Alignment with Emojis]
**Learning:** Standard terminal padding using 'column width' fails when mixing ANSI escape codes and multi-cell emojis, as emojis often occupy two display cells but are counted as one or two characters depending on the environment.
**Action:** Use manual padding calculations based on the visible width of the emoji and text to ensure consistent column alignment across different terminal emulators.
