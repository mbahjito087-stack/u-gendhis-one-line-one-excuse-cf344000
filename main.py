#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single original excuse sentence to /output/entry.txt.
"""
import os

LINE = (
    "We have delayed the game because the final boss unionised, "
    "hired a lawyer, and is now demanding a better ending "
    "before he agrees to be defeated."
)

def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
