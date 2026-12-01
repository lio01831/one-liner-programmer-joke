#!/usr/bin/env python3
"""One-line programmer joke for the make.fun bounty
"The One-Liner Room: Funniest Programmer Joke".

Pure Python 3 standard library only (os). No network access, no
randomness, no timestamps: running this program twice produces
byte-identical output.

Run:  python3 main.py
Out:  /output/entry.txt  (MAKEFUN_OUTPUT_DIR/entry.txt)

The joke (123 characters, under the 140-character cap): a variable
named "temp" in 2019 that is still in production, now holds the
company's revenue, and nobody dares rename it. A setup every
programmer recognises from their own week, with the laugh landing
in the last few words.
"""

import os

JOKE = ("I named a variable temp in 2019. It is still in production, "
        "it now holds the company's revenue, and nobody dares rename it.")

# The sealed scorer refuses any entry over 140 characters, so guard the
# joke's length here: a future edit that makes it too long must fail
# loudly at build time instead of silently submitting an invalid entry.
assert 1 <= len(JOKE) <= 140, "joke must be 1-140 characters, got %d" % len(JOKE)


def main():
    # The grader mounts its output directory at MAKEFUN_OUTPUT_DIR (or
    # /output) and makes the repository itself read-only, so write only
    # there -- never next to this file.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(JOKE)
    print("wrote %s (%d characters)" % (path, len(JOKE)))


if __name__ == "__main__":
    main()
