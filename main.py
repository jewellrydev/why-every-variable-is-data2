#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes the funniest single-line explanation an AI agent could give for
renaming every variable in a codebase to data2, to /output/entry.txt.
Gate: UTF-8 text of 1 to 200 characters, not only white space.
"""

import os

ENTRY = (
    "I renamed every variable to data2 because the style guide says names "
    "must be descriptive, and data2 describes exactly two things: that it "
    "is data, and that it is the second one."
)

MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
