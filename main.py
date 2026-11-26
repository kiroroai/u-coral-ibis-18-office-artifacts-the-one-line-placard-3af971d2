#!/usr/bin/env python3
"""Office Artifacts: The One-Line Placard.

Writes a single-line museum placard for an ordinary office object,
presented as an ancient artifact, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). One line, at most 180 characters.
"""

import os

PLACARD = (
    "Ritual Stapler, c. 1997. Pressed steel. Bound covenants none dared read; "
    "jammed only when the gods were tired. Donated by the Dept. of Meetings "
    "That Could Have Been Emails."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(PLACARD + "\n")


if __name__ == "__main__":
    main()
