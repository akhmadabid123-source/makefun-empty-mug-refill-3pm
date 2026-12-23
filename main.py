#!/usr/bin/env python3
"""A 3 PM text from an empty desk mug begging for a refill.

Shared pretence first, refill plea and punchline last.
"""
import os

ENTRY = (
    "3pm. I'm empty, you're rereading the same line, and we're both "
    "pretending this is productivity. Refill me and we'll lie better."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
