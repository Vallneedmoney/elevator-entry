#!/usr/bin/env python3
"""What the Elevator Would Say — make.fun entry.

Writes one funny line, in the elevator's own voice, to /output/entry.txt.
Standard library only: the grader sandbox provides no third-party
packages.
"""

import os

LINE = "You pressed all fourteen buttons. Fine. We are visiting every floor, and I am telling no one why."


def main():
    if not 1 <= len(LINE) <= 120:
        raise ValueError("entry line must be 1-120 characters, got %d" % len(LINE))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
