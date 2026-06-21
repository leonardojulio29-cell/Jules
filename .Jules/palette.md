## 2026-06-21 - Emoji Padding in CLI Tables
**Learning:** When mixing ANSI escape codes and multi-cell emojis in CLI tables, standard padding functions fail because they count characters rather than visible cells. Manual padding based on visible width is required to maintain alignment.
**Action:** Use manual padding (e.g., `" " * (target_width - visible_width)`) when displaying emojis in fixed-width terminal columns.
