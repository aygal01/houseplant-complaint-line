#!/usr/bin/env python3
"""Houseplant's one-line complaint.

Writes one short funny text message from a houseplant that has not
been watered for a week to /output/entry.txt and prints it.
The gate requires UTF-8 text of 1 to 160 characters.
"""

import os

LINE = (
    "Day 7 without water: I drank my own tears, told the cactus "
    "all your secrets, and now we're leaving you for the neighbor's hose."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
