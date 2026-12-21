#!/usr/bin/env python3
"""Write one funny line: the excuse the cat gave for knocking it over.

The program writes a single line (1-280 chars, UTF-8, one line only) to
/output/entry.txt. Deterministic, stdlib-only, no network.
"""

import os

ENTRY = (
    "Your mug was sitting in my sunbeam, so I gave it a one-way trip "
    "to the floor \u2014 gravity just signed the delivery note."
)


def main() -> None:
    # Self-check the gate: one line, 1-280 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 280, "line must be 1-280 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "line must be one line"
    assert ENTRY.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
