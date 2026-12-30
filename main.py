#!/usr/bin/env python3
"""Print the guest-book entry kept beside this script."""

from pathlib import Path

# Resolve so the entry is found beside this file from any working directory.
ENTRY = Path(__file__).resolve().parent / "entry.txt"


def main():
    try:
        text = ENTRY.read_text(encoding="utf-8")
    except FileNotFoundError:
        raise SystemExit(f"Guest book entry not found: {ENTRY}") from None
    print(text, end="" if text.endswith("\n") else "\n")


if __name__ == "__main__":
    main()
