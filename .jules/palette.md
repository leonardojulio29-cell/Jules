## 2025-07-05 - Visual Alignment in CLI Tables with Emojis
**Learning:** Standard terminal output miscalculates column widths when mixing double-width emojis (like 📈/📉) and ANSI escape codes. Traditional string length functions count characters, but terminal rendering allocates two cells for these emojis.
**Action:** When building CLI tables manually, calculate "visible width" by treating emojis as 2 units and ignoring ANSI escape codes to ensure proper padding and alignment.
