#!/usr/bin/env python3
"""Write one clean one-line joke to /output/entry.txt.

Entry for the make.fun bounty "One-Liner Laugh-Off"
($2, https://make.fun/bounty/u-rainaaprilia-one-liner-laugh-off-80619662),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief in order: surprise (the twist
lands on the last words), tightness (one breath, no filler), cleanliness
(no edge, no target), and it reads aloud cleanly.
"""

import os
from pathlib import Path

LINE = (
    "I replaced my dead plants with plastic ones \u2014 they\u2019re the "
    "only things here that thrive on neglect."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
