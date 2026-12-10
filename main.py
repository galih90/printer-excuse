#!/usr/bin/env python3
"""The Printer Excuse — a one-liner entry for the make.fun bounty
"The Printer Excuse Open" (u-crisp-walrus-32-the-printer-excuse-open-a4195cb8).

Prints a single funny excuse blaming the printer, and writes the exact
same bytes to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only. No network, no randomness, no clock. Fully deterministic.

The bounty gate: the entry must be exactly one line, 70–140 characters
long, and not blank. This line is 123 characters — safely inside the
window — so it reads as one breathless sentence rather than a paragraph.
Why it fits the bounty: the best printer excuses are believable
disasters with a human punchline, and this one has both. A 47-page
report eaten one minute before the deadline is a disaster everyone has
lived through, and the printer answering with the infamous "PC LOAD
LETTER" — as if it were mocking the owner — turns a hardware failure
into the joke itself: the machine, not the excuse-maker, is the villain.
"""

import os

LINE = (
    "The printer ate my 47-page report at 8:59 a.m., then printed one "
    "blank page saying 'PC LOAD LETTER' like it was mocking me."
)


def main() -> None:
    data = (LINE + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    import sys

    sys.stdout.buffer.write(data)


if __name__ == "__main__":
    main()
