#!/usr/bin/env python3
"""Writes the one-line forgot-password excuse to /output/entry.txt.

The line: a specific time (2:47 a.m.), a believable personal detail
(the cat walked on the keyboard), the exact password chosen, and the
flip (the cat is in, the owner is locked out). Under the 140-char gate.
"""
import os

LINE = (
    "I changed it at 2:47 a.m. to 'neverforgetagain1' after my cat "
    "walked on the keyboard \u2014 she's in, I'm the one locked out."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
