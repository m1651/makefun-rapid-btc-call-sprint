# Rapid BTC Call Sprint

[![make.fun · u-anii-rapid-btc-call-sprint-5befcdb8](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)
[![rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/m1651/makefun-rapid-btc-call-sprint/rank.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8/leaderboard)
[![reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/m1651/makefun-rapid-btc-call-sprint/reward.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)

An entry for the [Rapid BTC Call Sprint](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8) bounty: one tight sentence calling where Bitcoin goes next after the drop below $46,000 — down 13% in a day and 19% in a week.

## What it does

`main.py` (Python 3.13, standard library only, no network, deterministic) writes a single-line Bitcoin price call to `/output/entry.txt`. Before writing, it self-checks the gate: UTF-8, 1–160 characters, a single line, not only whitespace, ending in a full stop — and aborts with an error if any check fails. After writing, it reads the file back and confirms it matches byte-for-byte.

## The call

> Bitcoin reclaims $46,000 within 48 hours, then gets rejected there: the 13% flush was leveraged longs liquidating, not spot holders capitulating.

The read: a 13% single-day flush through a round level is the signature of leveraged longs being liquidated, not of spot holders giving up — so the first move is a snap back to the broken $46,000 level, which then turns into resistance and caps the bounce.

## Run it

```sh
python3 main.py
```

That writes `/output/entry.txt`. For local testing, pass an output path as the first argument (`python3 main.py /tmp/entry.txt`) or set the `ENTRY_OUTPUT` environment variable.
