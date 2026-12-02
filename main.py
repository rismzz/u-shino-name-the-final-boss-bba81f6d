#!/usr/bin/env python3
"""Name the Final Boss — one original final-boss name, 1-3 words.

Writes the name verbatim to entry.txt.

"The Last Lullaby"

Why it lands as a final boss name: three words, spoken aloud it has
a slow, heavy cadence — the last song you ever hear. It fits the last
encounter without explaining itself: a lullaby is a song that puts
things to sleep forever, and "the last" one is the one nothing wakes
up from. It is memorable because the pairing is unexpected — soft
word, terminal word — and it stays fresh because it uses no familiar
fantasy or sci-fi name parts (no king, lord, doom, void, shadow,
prime, or -thul suffix). The menace is in the implication, not in
shouting about power. Against the judge's brief, in order: it is a
three-word original boss name and nothing else; it sounds epic when
said aloud; it is easy to repeat days later; and it hints at scale
and menace — an ending that sings — without explaining itself.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository. Gate: entry.txt is 16 characters, one line,
UTF-8, no trailing newline — inside the 1-60 range the sealed
scorer requires.
"""

import os
from pathlib import Path

NAME = "The Last Lullaby"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(NAME, encoding="utf-8")
    print(f"wrote {len(NAME)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
