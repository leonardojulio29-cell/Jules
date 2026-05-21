# Palette's Journal - Critical UX/Accessibility Learnings

## 2026-05-21 - Accessible CLI Financial Indicators
**Learning:** Using redundant cues like color combined with emojis (🟢 for BUY/Profit, 🔴 for SELL/Loss) ensures that financial status is accessible to color-blind users and readable in terminals with limited color support.
**Action:** Always pair color-coding with text or symbols to convey meaning in CLI tools.

## 2026-05-21 - ANSI Codes and CLI Table Alignment
**Learning:** ANSI escape codes have a non-zero string length but zero display width. Applying them directly to data within automated table generators (like `pandas.to_string()`) breaks column alignment.
**Action:** Use manual formatting or specialized libraries that handle ANSI codes when printing colored tables to ensure proper visual alignment.
