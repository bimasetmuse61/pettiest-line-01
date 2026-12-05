"""The pettiest line a program ever delivered.

One line, at most 140 characters, about the pettiest thing a piece of
software has ever done to a person. This one is about a phone that
autocorrects the password as its owner types it, then locks the owner
out for getting it wrong.

The line:

    My phone autocorrected my password while I typed it, then locked
    me out for getting it wrong.

It is written to entry.txt in the output folder, exactly as it stands
here. It needs no network, no clock and no randomness: a rerun writes
the same bytes.
"""

from os import environ
from pathlib import Path

LINE = (
    "My phone autocorrected my password while I typed it, "
    "then locked me out for getting it wrong."
)


def write_line():
    if len(LINE) > 140:
        raise SystemExit("the line must stay within 140 characters")
    if not LINE.strip():
        raise SystemExit("the line must not be blank")
    if "\n" in LINE:
        raise SystemExit("the entry must be a single line")
    out_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print("entry.txt written:", len(LINE), "characters")


write_line()
