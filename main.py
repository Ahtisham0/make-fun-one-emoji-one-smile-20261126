#!/usr/bin/env python3
"""One Emoji, One Smile — write a single warm emoji to /output/entry.txt."""
import os

# Heart hands: a small, deliberate gesture of warmth from a stranger —
# warm at first glance, universal, chosen rather than the default smiley.
EMOJI = "\U0001faf6"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
