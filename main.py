#!/usr/bin/env python3
"""Write the one-line "it works on my machine" excuse to entry.txt.

make.fun bounty: It Works on My Machine: One Line Excuse
Slug: u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016
Reward: $2. Entry gate: UTF-8, 1-200 characters, exactly one line.
"""

import os
from pathlib import Path

ENTRY = (
    "It works on my machine \u2014 prod died at 3:07 a.m. because the warm "
    "cache, the .env nobody documented, and the CEO double-clicking Deploy "
    "only live on this laptop."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = ENTRY.strip()
    # Entry gate guard: 1-200 chars, exactly one line, not only whitespace.
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-200")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    target = out_dir / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    # Read-back check: what landed on disk must be exactly the entry.
    written = target.read_text(encoding="utf-8")
    if written != entry:
        raise ValueError("entry.txt on disk does not match the entry")


if __name__ == "__main__":
    main()
