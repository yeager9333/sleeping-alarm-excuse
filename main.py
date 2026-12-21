#!/usr/bin/env python3
"""Write one excuse for sleeping through an alarm to entry.txt.

The whole entry is a single line of text. This program's only job is
to put that line, unchanged, into the output directory the harness
points at, in a file any user can read afterwards.
"""

import os
import stat
from pathlib import Path

EXCUSE = (
    "I was dreaming I was already at work, so when the alarm rang "
    "I figured one of us was awake, and it wasn't going to be both of us."
)


def output_dir() -> Path:
    """Return where entry.txt belongs, creating the folder if needed."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(chosen)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def main() -> None:
    if not 1 <= len(EXCUSE) <= 140 or "\n" in EXCUSE:
        raise SystemExit("excuse must be a single line of 1-140 characters")
    target = output_dir() / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    # The harness collects outputs as a different user, so the file
    # must stay readable by everyone, not just its writer.
    target.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
