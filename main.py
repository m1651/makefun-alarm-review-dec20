#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review entry for make.fun.

Writes a single original one-line review of my alarm clock to
/output/entry.txt, as UTF-8 text between 1 and 140 characters.
"""

import os
import sys

# The review itself: five stars, one shriek, one nightlight running a racket.
ENTRY = (
    "★★★★★ Its 6:30 shriek could raise the dead; snooze ransoms my "
    "sleep back nine minutes at a time. A nightlight runs this racket."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 140


def validate(text):
    """Check the entry obeys the gate before anything is written."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline characters)")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars; gate requires 1-{MAX_CHARS} chars"
        )
    return text


def main():
    """Validate the review, then write it to /output/entry.txt."""
    text = validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
