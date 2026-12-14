#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late to /output/entry.txt.

Deterministic, standard library only. The gate requires UTF-8 text of
1 to 140 characters, not only white space. The judge weighs, in order:
a real sendable excuse for being late, funniness on first read,
believability, a specific voice, and glanceable readability.
"""

import os

# Improved: a morning-scramble excuse built as a rule of three. The
# opening carries an ETA, as a real message sent while running behind
# would. Two lost objects are literal and believable ("my left shoe"
# is the specific, lived detail); the third is abstract, and the
# tightened closing twist implies the abstract one is still missing.
ENTRY = (
    "Sorry, 10 minutes late \u2014 I couldn't find my keys, my left shoe, "
    "or my dignity, and only two turned up."
)


def check(text: str) -> None:
    """Assert the gate constraints before anything is written."""
    assert isinstance(text, str)
    assert text == text.strip(), "no leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "one line only"
    assert 1 <= len(text) <= 140, f"length {len(text)} outside 1..140"
    assert text.strip(), "not only whitespace"
    text.encode("utf-8")  # must be UTF-8 encodable


def main() -> None:
    check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
        print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")
    except OSError:
        os.makedirs("./out", exist_ok=True)
        with open("./out/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
        print(f"wrote ./out/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
