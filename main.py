#!/usr/bin/env python3
"""The Honest Excuse — one line, checked against the gate before it ships.

The excuse is assembled from a tiny confession ledger: each entry is a
weekday and what actually ate it. Joining the ledger keeps the joke's
structure visible in the code instead of hiding it in one long string.
"""

import os
import sys

# (day, what really happened to it)
LEDGER = [
    ("Monday", "I was confident"),
    ("Tuesday", "I was in meetings about it"),
    ("Wednesday", "a 'quick question' became the real project"),
    ("Thursday", "I learned Friday was a hope, not a plan"),
]

CLOSER = "it's 80% done, and the other 20% is the part that works"


def compose() -> str:
    spent = ", ".join(f"{day} {fate}" for day, fate in LEDGER)
    return f"Sorry — {spent}; {CLOSER}."


def gate_check(text: str) -> str:
    """Fail loudly rather than ship an entry the sealed scorer rejects."""
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters; gate allows 1-280")
    text.encode("utf-8")  # must be encodable as UTF-8
    return text


def main(argv: list[str]) -> int:
    destination = argv[1] if len(argv) > 1 else "/output/entry.txt"
    entry = gate_check(compose())
    parent = os.path.dirname(os.path.abspath(destination))
    os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry)
    print(f"wrote {len(entry)} characters to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
