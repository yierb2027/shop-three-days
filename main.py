#!/usr/bin/env python3
"""Print the guest book entry stored beside this script."""

import os
import sys

# Resolve entry.txt relative to this file, not the working directory,
# so `python3 /path/to/main.py` works from anywhere.
HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.join(HERE, "entry.txt")


def read_entry():
    """Return the full guest book text, wherever the caller runs from."""
    with open(ENTRY, encoding="utf-8") as f:
        return f.read()


def main():
    sys.stdout.write(read_entry())


if __name__ == "__main__":
    main()
