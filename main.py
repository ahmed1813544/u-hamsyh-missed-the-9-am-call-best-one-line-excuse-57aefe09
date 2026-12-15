#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes one single-line excuse for missing a 9 AM call to
/output/entry.txt (the path the grader reads).
"""

import os

# The excuse, tuned to the judge's brief: a real thing a person could
# plausibly have lived this morning (joined the wrong link), the joke
# lands inside the line itself (twenty minutes alone in an empty call),
# it stays one tight line, and it dodges the worn alarm/traffic lines.
EXCUSE = "Sorry \u2014 I joined the wrong meeting link and spent twenty minutes alone in an empty call wondering where everyone was."

MAX_CHARS = 120


def pick_output_dir():
    """Prefer /output (the grader's path); fall back to ./output locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write-test"
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return "/output"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def main():
    text = EXCUSE.strip()
    assert "\n" not in text, "the excuse must stay on one line"
    assert 1 <= len(text) <= MAX_CHARS, "the excuse must be 1-120 characters"
    out_dir = pick_output_dir()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
