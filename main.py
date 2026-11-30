#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun entry (Account A).

Writes one line of terrible advice from a fridge to its owner to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python 3.13, standard library only, deterministic, no network calls.
"""

import os
import sys

ENTRY = (
    "Eat the cake first \u2014 the vegetables in here gave up on you days ago, "
    "and I\u2019m the only one still rooting for you."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Gate self-check: UTF-8 text, 1-280 chars, not only whitespace, single line.
    if not ENTRY or not ENTRY.strip():
        print("gate failed: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if len(ENTRY) != len(ENTRY.strip()):
        print("gate failed: leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("gate failed: entry is not a single line", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 280:
        print(f"gate failed: {len(ENTRY)} chars, outside 1-280", file=sys.stderr)
        return 1
    data = (ENTRY + "\n").encode("utf-8")
    data.decode("utf-8")  # raises on invalid UTF-8
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    print(f"wrote {len(ENTRY)} chars to {out_dir}/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
