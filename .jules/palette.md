## 2026-07-04 - CLI Table Alignment with Emojis
**Learning:** Mixing double-width emojis (📈/📉) and ANSI escape codes in CLI tables causes misalignment in standard renderers like `pandas.to_string()`.
**Action:** Use a manual padding helper that calculates visual width by stripping ANSI codes and accounting for double-width emojis to ensure perfectly aligned columns.
