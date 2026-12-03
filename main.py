#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Bitcoin Prediction Price Tomorrow".
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

TEXT = "Bitcoin closes Dec 6 at $54,850. The Dec 3 capitulation (-12.6% to a $50,855 low) flushed $1.79B in liquidations into the $52,884 realized-price floor, so forced selling is spent and short-covering lifts the close; a fresh quantum-security headline is the risk that breaks it.\n"
MAX_CHARS = 280


def main() -> None:
    body = TEXT.rstrip("\n")
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry exceeds the gate limit")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(TEXT.encode("utf-8"))
    if target.read_bytes() != TEXT.encode("utf-8"):
        raise ValueError("written entry does not match the intended text")


if __name__ == "__main__":
    main()
