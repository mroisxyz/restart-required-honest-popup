"""Writes one brutally honest restart-popup line (<= 199 chars) to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Restart Required to Install Updates: 40 tabs open, 0 saved, and 1 update that could have "
    "waited until you weren't three lines from finishing. Restart now?"
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
