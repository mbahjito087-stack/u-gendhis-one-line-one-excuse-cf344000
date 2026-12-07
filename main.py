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
    assert "  " not in text, "entry must not contain double spaces"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read-back verification: confirm what was written is exactly the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    assert written == text, "read-back mismatch: /output/entry.txt differs from entry"

if __name__ == "__main__":
    main()
