## 2026-06-13 - CLI Table Alignment with Emojis and ANSI Codes
**Learning:** Combining emojis (multi-cell width) and ANSI escape codes (zero width) in CLI tables breaks standard string formatting like `f"{text:<12}"`. Terminals often render emojis as 2 cells wide while treating ANSI codes as 0 characters, leading to misaligned columns if only character count is considered.
**Action:** Calculate the visible width of the string (emoji width + text length) and manually pad with spaces to maintain consistent column widths in CLI tables.
