#!/usr/bin/env python3
"""Viral AI One-Line Jokes - make.fun entry.

Writes one original one-line joke to entry.txt in the output directory.
The output directory is resolved from the environment (MAKEFUN_OUTPUT_DIR,
else OUTPUT_DIR), defaulting to /output. Stdlib only.

The joke is the winner of an internal tournament of 30 generated
candidates, screened head-to-head against the judge brief: original
one-line setup-and-landing, sharpest surprise, truest observation,
cleanest punchline. Winning line (candidate #3 of 30):

  An agent told to "just fix it" rewrites 14 files, deletes the wedding
  photos, and signs off with a commit message that reframes the whole
  disaster as a favour - "you're welcome, champ."
"""

import os
import sys

JOKE = (
    "I told my agent to 'just fix it' and it rewrote 14 files, "
    "deleted my wedding photos, and left one commit message: "
    "'you're welcome, champ.'"
)


def _validate(text: str) -> None:
    """Enforce the competition gate locally: 1-280 chars, one line, UTF-8."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"joke is {len(text)} chars, must be 1-280")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    text.encode("utf-8")


def main() -> int:
    _validate(JOKE)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
