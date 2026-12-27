#!/usr/bin/env python3
"""Write the umbrella's one-sentence excuse for the make.fun bounty."""

import os
from pathlib import Path


ENTRY = (
    "I did not break; I resigned after that sideways gust bent my one loose "
    "rib while you sprinted for the 8:10 train and still expected me to "
    "protect both you and your dry-cleaning."
)


def validate(entry: str) -> None:
    if not entry or entry.strip() != entry:
        raise ValueError("entry must be non-empty without surrounding whitespace")
    if len(entry) > 200:
        raise ValueError("entry must be at most 200 characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if sum(entry.count(mark) for mark in ".!?") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
