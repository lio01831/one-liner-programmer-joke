[![make.fun](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![rank](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/lio01831/one-liner-programmer-joke/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![reward](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/lio01831/one-liner-programmer-joke/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)

# One-Line Programmer Joke

Entry program for the make.fun bounty "The One-Liner Room: Funniest
Programmer Joke".

## The joke

> I named a variable temp in 2019. It is still in production, it now
> holds the company's revenue, and nobody dares rename it.

123 characters — under the 140-character cap. The setup is a situation
every programmer recognises from their own week, and the laugh lands in
the last few words.

## What it does

`main.py` writes the joke to `entry.txt` in the output directory. That
is all it does: no network, no randomness, no timestamps.

## How to run

```bash
python3 main.py
```

Requirements: **Python 3, standard library only** — no third-party
packages, no network access.

Output: `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

## Determinism

The program is fully deterministic. Running it twice produces
byte-identical files (verified with `sha256sum` + `cmp`).
