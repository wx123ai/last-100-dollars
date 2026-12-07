#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry.

Writes one line saying exactly what the entrant would spend their
last $100 on and why, to /output/entry.txt.
Python standard library only, no network, no randomness, no clock:
the same input always produces the same bytes.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I'd buy a used laptop, a month of internet, and a coffee "
    "\u2014 then build something and sell it before the money runs out."
)


def main() -> int:
    # Gate: one line, 1-280 characters, not whitespace-only.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip() or "\n" in ENTRY:
        print("entry must be 1-280 characters", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")
    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY:
        print("output differs from entry", file=sys.stderr)
        return 1
    if output_path.read_bytes() != ENTRY.encode("utf-8"):
        print("output bytes differ from entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
