#!/usr/bin/env python3
"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Writes a single excuse line to /output/entry.txt.
"""

import os

LINE = (
    "The other 399 lines are load-bearing: delete one and Hello World "
    "gains sentience, unionises, and demands weekends off."
)


def main() -> None:
    # Self-check before writing (revision: verify the one-line gate locally
    # so a failed check never reaches submission).
    assert LINE.strip(), "line must not be only whitespace"
    assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"
    assert "\n" not in LINE, "one line only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
