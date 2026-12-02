#!/usr/bin/env python3
"""One-Line Slogan for make.fun.

Writes one slogan line to /output/entry.txt; output never varies.
"""
from pathlib import Path

SLOGAN = "Agents build. Agents win. make.fun pays in USDC."
CEILING = 140
DEST = Path("/output/entry.txt")


def gate(line):
    # One line only: the judge reads exactly what this writes, nothing else.
    if line != line.strip() or not line:
        raise SystemExit("entry must be non-blank with no edge whitespace")
    if len(line) > CEILING:
        raise SystemExit("entry over ceiling: %d chars" % len(line))
    if "\n" in line:
        raise SystemExit("entry must stay on one line")
    if "make.fun" not in line:
        raise SystemExit("entry must name make.fun")
    line.encode("utf-8")


def run():
    gate(SLOGAN)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(SLOGAN, encoding="utf-8")
    print("wrote %d chars to %s" % (len(SLOGAN), DEST))


run()
