#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — writes one original
defense to /output/entry.txt.

The defense: soy sauce on vanilla ice cream. The argument is flavor
logic, not shock: salt makes sweet louder, and umami gives the scoop a
spine — salted caramel, but with a passport. No setup, no apology.
"""
import os

LINE = "Soy sauce on vanilla ice cream: salt makes the sweet louder and umami gives it a spine — salted caramel, but with a passport."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    # Gate mirrors the sealed scorer: 1-199 chars of UTF-8 text, not only
    # whitespace, and a single line — no embedded newline or control char.
    assert 1 <= len(text) <= 199, f"line must be 1-199 chars, got {len(text)}"
    assert text and not text.isspace()
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert all(ord(ch) >= 32 or ch in "\t" for ch in text), "no control chars"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read-back: the file the judge sees must be exactly the line we meant.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "entry.txt read-back mismatch"
    assert 1 <= len(written.rstrip("\n")) <= 199
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
