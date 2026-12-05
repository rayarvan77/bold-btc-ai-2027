#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in
2027 to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line stakes two checkable claims for 2027:
  1. Bitcoin ships its first AI-designed quantum-resistant upgrade.
  2. BTC closes the year above $150,000, doubling from its
     $43,573 panic low of early December 2026.

Context for the call: in early December 2026 Bitcoin crashed below
$50,000 to about $43,573 on fears that AI could one day crack
encryption. This line bets the opposite direction of that panic:
AI helps Bitcoin defend itself, and the price more than doubles.

Python 3.13 standard library only. Deterministic, no network,
no randomness, no wall-clock time.
"""

import os

ENTRY = (
    "By 31 December 2027, Bitcoin ships its first AI-designed "
    "quantum-resistant upgrade and closes the year above $150,000 "
    "\u2014 more than triple its $43,573 panic low."
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 180
    # characters, not only white space, a single line.
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, must be 1-180"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert "Bitcoin" in ENTRY and "AI" in ENTRY and "2027" in ENTRY
    assert "$150,000" in ENTRY and "$43,573" in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

    # Round-trip check: what landed on disk must be exactly the line
    # the gate will read (trailing newline aside).
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    assert written == ENTRY + "\n", "round-trip mismatch"
    assert 1 <= len(written.rstrip("\n")) <= 180

    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
