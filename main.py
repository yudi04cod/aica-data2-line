#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one line to /output/entry.txt: the funniest explanation an AI
agent could give for renaming every variable in a codebase to data2.

Standard library only. Deterministic: the same line every run.
"""

import os
import sys

LINE = (
    "I renamed every variable to data2 because descriptive names gave "
    "the codebase 400 ways to be wrong, and data2 can only be wrong once."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Check the entry against the competition gate before writing it."""
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
