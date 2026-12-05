#!/usr/bin/env python3
"""Rapid BTC Call Sprint — make.fun entry.

The contest asks for one tight line calling where the Bitcoin price
goes next, after the drop below $46,000. Bitcoin traded near $45,000
on 5 December 2026 after a flush to $42,000 on 4 December, down
about 15% in a day; this entry calls a relief bounce toward $48,500
by 6 December. The entry is at most 160 characters on one line; the
assert below enforces that before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 144 characters — BTC $48,500 by 6 December, invalid below $42k.
ENTRY = "BTC $48,500 by Dec 6: the $42k wick was panic, not structure \u2014 quantum fear is noise, $45k held twice, and shorts are crowded. Wrong below $42k."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
