## 2026-05-26 - Redundant CLI status indicators
**Learning:** ANSI escape codes for colors enhance scannability but have zero display width, which can break table alignment. Redundant cues (color + emojis) ensure information is accessible to color-blind users or in limited terminal environments.
**Action:** Account for emoji display width (usually 2 cells) when manually formatting CLI tables. Always pair color with symbols or text labels for accessibility.
