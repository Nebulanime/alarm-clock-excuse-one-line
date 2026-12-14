"""Write the bounty entry to /output/entry.txt.

Entry for the make.fun bounty "The Funniest One-Line Excuse Your Alarm
Clock Gave for Not Waking You": one line, at most 200 characters, no
trailing newline.
"""

import os
import sys

ENTRY = (
    "I did ring \u2014 you folded me into a dream about a fire drill, "
    "evacuated in your sleep, and still didn't wake up. "
    "I'm a clock, not a siren with legs."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(entry):
    """Raise ValueError if the entry breaks the bounty rules."""
    if not entry:
        raise ValueError("entry must not be empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")


def write_entry(path):
    """Create the parent directory and write the entry verbatim."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


def main():
    validate(ENTRY)
    write_entry(OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
