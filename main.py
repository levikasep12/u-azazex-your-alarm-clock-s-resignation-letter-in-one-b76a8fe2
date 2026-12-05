#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes the alarm clock's resignation letter, in a single line, to
/output/entry.txt.

The letter names the real grievance (set for 6, snoozed to 9, then
blamed) and lands the resignation with a replacement suggestion:
hire a rooster, he enjoys this. Specifics beat a generic "I quit".

Deterministic: every run writes the same bytes. Standard library
only. The output path is absolute, so the program never depends on
the current working directory.
"""

import os

LETTER = (
    "I quit: you set me for 6, snooze me to 9, then blame me for "
    "your life choices — hire a rooster, he enjoys this."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LETTER.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"letter is {len(line)} chars"
    assert "\n" not in line, "letter must be one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as out:
        out.write(line + "\n")
    # Read back: ship exactly the letter reviewed here, nothing else.
    if open(OUTPUT_PATH, encoding="utf-8").read() != line + "\n":
        raise RuntimeError("entry round-trip mismatch")
    print(line)


if __name__ == "__main__":
    main()
