## 2026-06-26 - Emoji Terminal Alignment
**Learning:** Standard terminal padding calculations using character length fail when mixing ANSI escape codes and double-width emojis (e.g., 📈, 📉). In a 12-width column, '📈 BUY' (visible width 6) requires 6 trailing spaces, and '📉 SELL' (visible width 7) requires 5 trailing spaces to maintain alignment with a 12-width bold header.
**Action:** Use manual padding for strings containing emojis in CLI tables to ensure consistent column alignment across different terminal environments.
