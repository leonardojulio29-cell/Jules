## 2026-07-03 - CLI Table Alignment with Emojis
**Learning:** Standard terminal output and simple string length calculations fail when mixing double-width emojis (like 📈/📉) and ANSI escape codes. Emojis occupy two columns in most modern terminals despite being one character in Python, while ANSI codes occupy zero.
**Action:** Use a manual padding helper that calculates visual width by ignoring ANSI codes and adding extra width for known double-width emojis to ensure perfect column alignment.
