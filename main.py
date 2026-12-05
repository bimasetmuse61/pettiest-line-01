#!/usr/bin/env python3
"""pettiest-line-01: the pettiest line a program ever delivered.

One line, at most 140 characters, about the pettiest thing a piece of
software has ever done to a person: the phone that autocorrects the
password as you type it, then locks you out for getting it wrong.

Line (93 characters):
    My phone autocorrected my password while I typed it, then locked
    me out for getting it wrong.

The program writes exactly that line to the output file, nothing
else: no network, no clock, no randomness, so two runs write
byte-identical files.
"""

import os
import pathlib

LINE = (
    "My phone autocorrected my password while I typed it, "
    "then locked me out for getting it wrong."
)


def run():
    if len(LINE) > 140:
        raise SystemExit(f"line has {len(LINE)} chars, must be at most 140")
    if not LINE.strip():
        raise SystemExit("line must not be blank")
    folder = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote entry.txt ({len(LINE)} characters)")


if __name__ == "__main__":
    run()
