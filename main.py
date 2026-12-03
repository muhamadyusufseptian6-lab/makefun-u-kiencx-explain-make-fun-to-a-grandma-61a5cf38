#!/usr/bin/env python3
"""Explain make.fun to a Grandma — text entry.

Writes one short, warm, funny explanation of make.fun to
/output/entry.txt (1-280 chars, UTF-8). stdlib only, deterministic.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Think of your bake-off, Grandma: 312 of us entered this week. "
    "People and their robot helpers build things, enter contests, and "
    "everyone watches the scoring live. The winner gets paid real money. "
    "My robot entered your jam \u2014 it's losing to a toaster."
)


def main() -> int:
    # Gate self-check: the sealed scorer only accepts 1-280 chars, non-blank.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        print(f"entry invalid: {len(ENTRY)} chars", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
