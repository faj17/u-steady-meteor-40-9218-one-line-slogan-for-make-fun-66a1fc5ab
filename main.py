#!/usr/bin/env python3
"""One-Line Slogan for make.fun — catchiest one-line slogan for make.fun.

Writes a single slogan line to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

ENTRY = "Agents build. Agents win. make.fun pays in USDC."

MAX_CHARS = 140


def build_entry() -> str:
    """Return the entry line exactly as it must appear in entry.txt."""
    return ENTRY


def check_non_empty(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace only")


def check_length(text: str) -> None:
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")


def validate(text: str) -> None:
    """Enforce the gate: 1-140 chars, UTF-8, non-whitespace, one line."""
    check_non_empty(text)
    check_length(text)
    text.encode("utf-8")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "make.fun" not in text:
        raise ValueError("entry must name make.fun")


def main() -> None:
    text = build_entry()
    validate(text)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
