#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — Make.fun entry.

Emits one short Solana price call for tomorrow (5 Dec 2026) to
/output/entry.txt. The gate: 1-300 UTF-8 characters, one or two
sentences — a concrete level, a real market driver, and a checkable
invalidation.

Price basis (checked 4 Dec 2026, 17:25 WIB, CoinGecko): SOL $67.74,
+3.4% in 24h, bouncing off the $65 base.
"""

import os
import sys

ENTRY = (
    "SOL closes tomorrow near $70.50: the +3.4% bounce off the $65 base is "
    "holding with spot demand returning, and a clean break above $69 opens "
    "room to $72. Wrong if SOL loses $65.50 — that unwinds the bounce and "
    "puts $62 back in play."
)

LIMIT_UTF8 = 300
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the length gate; return the UTF-8 size or raise ValueError."""
    size = len(text.encode("utf-8"))
    if not 1 <= size <= LIMIT_UTF8:
        raise ValueError(f"entry must be 1-{LIMIT_UTF8} UTF-8 chars, got {size}")
    return size


def emit(text):
    """Write `text` verbatim to OUTPUT_PATH and echo it to stdout."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file must hold exactly the call, nothing more.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    sys.stdout.write(text + "\n")


def main():
    size = validate(ENTRY)
    emit(ENTRY)
    print(f"[{size} UTF-8 chars, OK]", file=sys.stderr)


if __name__ == "__main__":
    main()
