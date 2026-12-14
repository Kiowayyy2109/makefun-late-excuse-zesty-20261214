#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse.

Writes one single-sentence excuse to /output/entry.txt. The joke is a
relationship, not a malfunction: the alarm clock is not broken, it is
in couples therapy with its owner and chose silence this morning --
so the excuse is really "we are working through some things", and
the punch lands on the last word.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my alarm clock and I are in couples therapy, "
    "and this morning it chose silence."
)


def check(line: str) -> str:
    """Guard the sealed gate locally: UTF-8 text, 1-160 characters,
    not only white space, and exactly one sentence (one full stop,
    at the end) so the judge reads a single-line excuse."""
    assert line.strip(), "entry must not be only white space"
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars, gate is 1-160"
    assert line.endswith(".") and line.count(".") == 1, "must be one sentence"
    line.encode("utf-8")  # raises if not encodable
    return line


def main() -> None:
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
