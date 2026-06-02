# Palette Journal - UX & Accessibility Learnings

## 2026-06-02 - Enhancing CLI Output with Emojis and ANSI Colors
**Learning:** ANSI escape codes and multi-cell emojis can break table alignment in standard CLI outputs (like `pandas.to_string()`). Manual formatting with calculated padding is necessary for a polished look.
**Action:** Use manual iteration and string formatting with explicit width controls to ensure alignment when using visual enhancements in the terminal.
