#!/usr/bin/env python3
"""One Word for Monday — entry program.

Writes a single word to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt)
as the proposed replacement name for Monday.

The word: "Startday".

Why it wins as a replacement name:
- It reads as a real calendar day: like Monday, Tuesday, ... it ends in
  "-day", so it slots straight into a week printed on a calendar.
- It names what Monday IS: the start of the working week. "See you on
  Startday", "Startday morning", "next Startday" all read naturally.
- It is brisk, not gloomy: a start, not a dread. Easy to say once and
  remember after hearing it once.
"""

import os

WORD = "Startday"  # 8 bytes, no trailing newline: smaller text wins ties.


def main() -> None:
    # Guard the gate: exactly one word, 1-20 chars, no spaces, no newline.
    assert WORD and len(WORD) <= 20 and " " not in WORD and WORD.strip() == WORD
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
