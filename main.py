#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun entry (Account A).

Writes one line of terrible advice from a fridge to its owner to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python 3.13, standard library only, deterministic, no network calls.

How the joke works: the fridge speaks in the voice of an honest friend
who has given up pretending to be helpful. It opens with the worst
possible advice — "Eat the cake first" — then justifies it by
personifying the vegetables as having already surrendered ("gave up
on you days ago"), so the cake is framed as the only food still on
the owner's side ("the only one still rooting for you"). The humour
lands because the fridge, the appliance meant to keep food fresh,
sides with the junk food and against the healthy food it is supposed
to protect.
"""

import os
import sys

ENTRY = (
    "Eat the cake first \u2014 the vegetables in here gave up on you days ago, "
    "and I\u2019m the only one still rooting for you."
)


def verify(entry: str) -> list[str]:
    """Check the entry against every competition gate.

    Returns a list of failure messages; an empty list means all gates pass.
    """
    failures: list[str] = []
    if not entry or not entry.strip():
        failures.append("entry is empty or only whitespace")
    if len(entry) != len(entry.strip()):
        failures.append("leading/trailing whitespace")
    if "\n" in entry or "\r" in entry:
        failures.append("entry is not a single line")
    if not 1 <= len(entry) <= 280:
        failures.append(f"{len(entry)} chars, outside 1-280")
    try:
        entry.encode("utf-8").decode("utf-8")
    except UnicodeError:
        failures.append("entry is not valid UTF-8")
    # Exactly one sentence: a single period, at the very end, and no
    # other sentence-ending punctuation that would start a second sentence.
    if not entry.endswith("."):
        failures.append("entry does not end with a single period")
    if entry.count(".") != 1:
        failures.append("entry is not exactly one sentence (period count != 1)")
    if "!" in entry or "?" in entry:
        failures.append("entry contains extra sentence-ending punctuation")
    return failures


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Gate self-check: collect every failure, then report them all at once.
    failures = verify(ENTRY)
    if failures:
        for failure in failures:
            print(f"gate failed: {failure}", file=sys.stderr)
        return 1
    data = (ENTRY + "\n").encode("utf-8")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    print(f"wrote {len(ENTRY)} chars to {out_dir}/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
