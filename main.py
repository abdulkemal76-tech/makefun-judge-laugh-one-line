#!/usr/bin/env python3
"""Make the Judge Laugh in One Line — entry program.

Writes the single final joke line to /output/entry.txt.
The line is a one-liner about a toaster: a familiar kitchen object,
one specific time anchor (6:42 a.m.), and the laugh lands on the
last two words. Standard library only.
"""

from pathlib import Path

ENTRY = "My toaster has two settings: toast, and a 6:42 a.m. audition for the smoke alarm."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def validate(line: str) -> str:
    """A valid entry is one line of 1-200 characters, not only whitespace."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if "\n" in stripped:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in stripped):
        raise ValueError("entry holds a control character")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry is {len(stripped)} chars, over the {MAX_CHARS} limit")
    return stripped


def main() -> None:
    line = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    # Read it back and confirm the file holds exactly the line we validated.
    written = OUTPUT_PATH.read_text(encoding="utf-8").rstrip("\n")
    if written != line:
        raise ValueError("verification failed: file content differs from the entry")
    print(f"Wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
