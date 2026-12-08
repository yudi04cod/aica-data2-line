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


def check_length(text: str) -> None:
    """Enforce the competition's 200-character ceiling (boundary inclusive)."""
    length = len(text)
    if length > MAX_CHARS:
        raise ValueError(
            f"entry is {length} characters, over the {MAX_CHARS} limit"
        )
    if length == MAX_CHARS:
        # Exactly at the ceiling is allowed, but flag it so a future
        # one-character edit cannot silently push the entry over.
        sys.stderr.write("warning: entry is exactly at the 200-char limit\n")


def validate(text: str) -> None:
    """Check the entry against the competition gate before writing it."""
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    check_length(text)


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
