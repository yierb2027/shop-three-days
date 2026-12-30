"""Keep a Shop Open for Three Days: copy entry.txt to the output dir."""

import os
from pathlib import Path

ENTRY_NAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000


def read_entry(src: Path) -> str:
    if not src.is_file():
        raise SystemExit(f"missing entry file: {src}")
    text = src.read_text(encoding="utf-8")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry.txt length must be {MIN_CHARS}..{MAX_CHARS} chars, "
            f"got {len(text)}"
        )
    return text


def main() -> None:
    src = Path(__file__).resolve().parent / ENTRY_NAME
    text = read_entry(src)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / ENTRY_NAME
    dest.write_text(text, encoding="utf-8")
    print(f"wrote {dest} ({len(text)} chars)")


if __name__ == "__main__":
    main()
