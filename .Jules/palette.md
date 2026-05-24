## 2025-05-15 - Accessible and Scannable CLI Tables
**Learning:** In CLI environments, using redundant cues (colors + emojis/symbols) ensures that information is accessible to users who are color-blind or using terminals with limited color support. However, ANSI escape codes and emojis complicate manual table alignment because ANSI codes have zero display width while emojis often occupy two cells.
**Action:** Always calculate manual padding when using ANSI codes and emojis in tables, accounting for the specific display width of symbols (e.g., 🟢/🔴) to maintain visual integrity across columns.
