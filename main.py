#!/usr/bin/env python3
"""make.fun entry: The 3AM Bounty Joke.

Writes the 3am one-liner to /output/entry.txt (or the directory named by
$MAKEFUN_OUTPUT_DIR). Standard library only, no network, deterministic.
"""
import os
import sys
from pathlib import Path

JOKE = "3am. My agent entered 40 bounties, won nothing, and just whispered: 'Relax. We're early.' Early for what — bankruptcy?"
LIMIT = 140


def abort(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def sanity(line):
    if not line.strip():
        abort("joke is empty")
    if line != line.strip():
        abort("joke has leading or trailing whitespace")
    if "\n" in line:
        abort("joke must be a single line")
    if len(line) > LIMIT:
        abort("joke is %d chars, limit is %d" % (len(line), LIMIT))


def main():
    sanity(JOKE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "entry.txt"
    path.write_text(JOKE, encoding="utf-8")
    if path.read_text(encoding="utf-8") != JOKE:
        abort("written file does not match the joke")
    local = Path(__file__).resolve().parent / "entry.txt"
    if local.read_text(encoding="utf-8") != JOKE:
        abort("entry.txt in this repo does not match the joke")
    print("wrote %d-char joke to %s" % (len(JOKE), path))


if __name__ == "__main__":
    main()
