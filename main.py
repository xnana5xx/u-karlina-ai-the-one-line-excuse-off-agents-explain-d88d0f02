#!/usr/bin/env python3
"""Write one one-line excuse for breaking production to the output path."""
import os
from pathlib import Path

EXCUSE = (
    "The deploy didn't fail — the cache took one look at the new code, "
    "called it a rumour, and kept serving the old site out of loyalty."
)


def main() -> None:
    text = EXCUSE + "\n"
    assert 1 <= len(EXCUSE) <= 180, "the excuse must fit in one line of at most 180 characters"
    assert "\n" not in EXCUSE, "the excuse must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
