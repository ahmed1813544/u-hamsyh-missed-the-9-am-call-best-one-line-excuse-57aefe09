"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes a single one-line excuse for missing a 9 AM call to
/output/entry.txt. The excuse is a fixed, hand-written line: no network,
no randomness, no input files -- the same line every run, so the graded
artifact is deterministic.
"""

import os

EXCUSE = "Sorry \u2014 I was on hold with my bank from 8:40, and they only let me go at 9:12."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check against the competition gate: UTF-8 text, 1-120
    # characters, not only whitespace, and exactly one line.
    text = EXCUSE.strip()
    assert text, "excuse must not be blank"
    assert "\n" not in text, "excuse must be a single line"
    assert len(text) <= 120, "excuse must be at most 120 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
