## 2026-06-30 - Enhanced Bitcoin Simulation CLI Output
**Learning:** Financial CLI tools benefit significantly from manual rendering of tables to handle ANSI color codes and double-width emojis (like 📈/📉). Standard `pandas.to_string()` often miscalculates widths for these characters, leading to misaligned columns.
**Action:** Implement manual padding logic that accounts for the visual width of emojis and ANSI codes to maintain perfect column alignment in terminal outputs.
