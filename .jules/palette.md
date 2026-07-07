## 2026-07-03 - CLI Table Alignment with Emojis and ANSI Codes
**Learning:** Mixing double-width emojis (📉/📈) and ANSI escape codes in CLI tables breaks alignment in standard renderers (like pandas.to_string). Accurate alignment requires a manual padding helper that calculates visual width by stripping ANSI codes and adding 1 for each double-width emoji.
**Action:** Use a custom `pad(text, width)` helper for CLI tables when combining styling and emojis to ensure consistent visual column widths.
