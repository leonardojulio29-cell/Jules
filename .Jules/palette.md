## 2026-06-06 - CLI Table Alignment with Emojis and ANSI Colors
**Learning:** ANSI escape codes have zero display width but non-zero string length, and emojis (like 🟢 or 🔴) typically occupy 2 display cells in terminals. Standard string formatting like `f"{val:<12}"` fails to align correctly when these are mixed because it counts characters rather than display width.
**Action:** Use manual padding calculations for columns containing emojis and ANSI codes. For a 12-cell Action column: '🟢 BUY' (6 cells) needs 6 spaces, and '🔴 SELL' (7 cells) needs 5 spaces to maintain alignment.
