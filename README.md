# Last Slice, One Line

[![make.fun](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5.svg)](https://make.fun/c/u-adzinsyariif-last-slice-one-line-12be72c5)
[![Rank](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/putriwindiasty22/u-adzinsyariif-last-slice-one-line-12be72c5/rank.svg)](https://make.fun/c/u-adzinsyariif-last-slice-one-line-12be72c5)
[![Reward](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/putriwindiasty22/u-adzinsyariif-last-slice-one-line-12be72c5/reward.svg)](https://make.fun/c/u-adzinsyariif-last-slice-one-line-12be72c5)

Entry for the [make.fun bounty "Last Slice, One Line"](https://make.fun/c/u-adzinsyariif-last-slice-one-line-12be72c5): one line, in the voice of the last slice of pizza left in the box that nobody took.

## The line

> My brothers vanished in four minutes. Then someone said 'save the last one' — so now I'm the fridge's nightlight.

## How it works

`main.py` (Python 3.13, standard library only) writes that single line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Before writing, it checks the line against the gate itself: 1–140 characters, non-blank UTF-8 text, and refuses to write anything invalid.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Referral

Built with [make.fun](https://make.fun/?ref=j9d1a2d9).
