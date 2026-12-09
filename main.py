#!/usr/bin/env python3
"""Dog's Yelp Review entry runner.

Reads the single dog review from entry.txt beside this file and hands
the exact text to the make.fun harness through /output/entry.txt.
"""

import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(BASE, "entry.txt")
TARGET = "/output/entry.txt"


def fetch_review():
    with open(SOURCE, encoding="utf-8") as handle:
        line = handle.read().strip()
    if not line or "\n" in line:
        sys.exit("entry.txt must hold exactly one non-empty line")
    if len(line) > 200:
        sys.exit("entry exceeds the 200-character cap")
    return line


def main():
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(fetch_review())


if __name__ == "__main__":
    main()
