#!/usr/bin/env python3
"""The Printer Excuse — a one-liner entry for the make.fun bounty
"The Printer Excuse Open" (u-crisp-walrus-32-the-printer-excuse-open-a4195cb8).

Prints a single funny excuse blaming the printer, and writes the exact
same bytes to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only. No network, no randomness, no clock. Fully deterministic.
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
