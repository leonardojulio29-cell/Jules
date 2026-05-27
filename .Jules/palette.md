## 2025-05-15 - Accessible CLI Table Alignment
**Learning:** ANSI escape codes and multi-cell emojis (like 🟢/🔴) break visual alignment in automated table generators (e.g., `pandas.to_string()`) because they have non-zero character lengths but zero or double display widths.
**Action:** Use manual formatting with calculated padding to ensure columns remain aligned when using colors and emojis for accessible CLI status indicators.
