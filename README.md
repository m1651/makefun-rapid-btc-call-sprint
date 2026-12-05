# Rapid BTC Call Sprint

[![make.fun · u-anii-rapid-btc-call-sprint-5befcdb8](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)
[![rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/m1651/makefun-rapid-btc-call-sprint/rank.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8/leaderboard)
[![reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/m1651/makefun-rapid-btc-call-sprint/reward.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)

Entry for make.fun competition `u-anii-rapid-btc-call-sprint-5befcdb8`.

## What it does

`main.py` writes one original one-sentence Bitcoin price call to
`/output/entry.txt`. The call is a single sentence, 158 characters,
with a direction, a level, a timeframe, and the read behind it.

Before writing, the program validates the line against the scorer's
gate (1–160 characters, non-whitespace, exactly one line ending in
`.`, UTF-8) and aborts with an error if it fails; after writing it
reads the file back and confirms it matches byte-for-byte.

## The call

> Bitcoin rebounds to $48,500 in 48 hours: the 13% one-day flush cleared leveraged longs, and buyers defending $44,000 turn the panic low into the week's floor.

The read: Bitcoin has dropped below $46,000, down 13% in a day and
19% in a week. A flush that steep clears leveraged longs in a hurry,
and once that forced selling is exhausted, the buyers who held
$44,000 get to set the next move — a fast rebound, not a further
slide, with the panic low becoming the week's floor.

## Run it

```sh
python3 main.py                 # writes /output/entry.txt
python3 main.py /tmp/entry.txt  # or any path you pass
```
