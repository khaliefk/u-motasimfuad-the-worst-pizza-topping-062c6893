#!/usr/bin/env python3
"""The Worst Pizza Topping — one funny line pitching a terrible pizza topping.

Writes a single line (1-200 chars, UTF-8, one line) to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "New from our kitchen: the Wet Sock Supreme, a pizza topped with one damp "
    "gym sock, baked until it sighs. Crunchy at the edges, haunted in the middle."
)


def validate(text):
    """The gate: 1-200 chars, UTF-8, one line, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, must be 1-200")
    # Round-trip check: the bytes we write must decode back to the same text.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not clean UTF-8")
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"wrote {len(entry)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
