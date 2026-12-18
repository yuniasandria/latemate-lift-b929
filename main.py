#!/usr/bin/env python3
"""Funniest excuse for being late to work: one line of at most 160 characters.

Writes the line to $ENTRY_OUT/entry.txt (default /output/entry.txt).
Standard library only, deterministic, no network or randomness.
"""
import os
import sys

LINE = (
    "LateMate writes boss-ready late excuses in 10 seconds: pick a tone, "
    "copy, send. 'My lift stopped at all 14 floors to collect Monday.' "
    "Download free."
)


def main():
    if not 1 <= len(LINE) <= 160:
        print("entry must be 1-160 characters, got %d" % len(LINE), file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("entry must be exactly one line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("ENTRY_OUT") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
