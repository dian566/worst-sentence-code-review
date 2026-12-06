#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — writes one line to /output/entry.txt.

One line: the single worst sentence someone could hear in a code review,
said as the line itself, with no setup or explanation.
"""

import os

ENTRY = "I merged it before CI finished because the red X felt more like a suggestion than a verdict."
MAX_LEN = 280

def validate(entry):
    """The gate requires UTF-8 text of 1 to 280 characters, not only whitespace."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 content
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    return entry

def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)

if __name__ == "__main__":
    main()
