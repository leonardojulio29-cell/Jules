## 2026-05-29 - Handling ANSI and Emojis in CLI Tables
**Learning:** ANSI escape codes for colors and multi-cell emojis have zero or non-standard display widths that break standard string padding/alignment in CLI tools (like `pandas.to_string()` or f-string padding).
**Action:** Use manual padding calculation by subtracting the logical display width of the content from the target column width, especially when mixing styles and symbols.
