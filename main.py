#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one committed Bitcoin price call.

Bitcoin has just dropped below $46,000, down 13% in a day and 19% in a
week. This program writes a single tight sentence calling where the
price goes next: direction, level, timeframe, and the read behind it.

The call: after a flush that steep, the forced selling is the event,
not the trend. A 13% one-day drop clears leveraged longs in a hurry,
and once that selling is exhausted the buyers who held $44,000 get to
set the next move. So the call is a fast rebound, not a further slide:
back to $48,500 within 48 hours, with the panic low becoming the
week's floor rather than the start of a leg down.

The program validates the line against the scorer's gate before it
writes anything: 1 to 160 characters, a single line, not only white
space, ending in a full stop. It then reads the file back and confirms
the bytes on disk match the validated line exactly.
"""

import os
import sys

# The call, built from its parts so each piece is checkable on its own.
DIRECTION = "rebounds"
TARGET = "$48,500"
TIMEFRAME = "in 48 hours"
SIGNAL = "the 13% one-day flush cleared leveraged longs"
SUPPORT = "buyers defending $44,000"
OUTCOME = "turn the panic low into the week's floor"

MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"


def build_call() -> str:
    """Assemble the single-sentence call from its committed parts."""
    return (
        f"Bitcoin {DIRECTION} to {TARGET} {TIMEFRAME}: "
        f"{SIGNAL}, and {SUPPORT} {OUTCOME}."
    )


def validate(call: str) -> None:
    """Enforce the scorer's gate; abort loudly on any violation."""
    if not call or not call.strip():
        raise ValueError("call is empty or only white space")
    if len(call) > MAX_CHARS:
        raise ValueError(f"call is {len(call)} chars, over the {MAX_CHARS} cap")
    if "\n" in call or "\r" in call:
        raise ValueError("call must be a single line")
    if call != call.strip():
        raise ValueError("call has leading or trailing white space")
    if not call.endswith("."):
        raise ValueError("call must end in a full stop")


def main(argv: list) -> int:
    """Write the validated call to /output/entry.txt (or argv[1])."""
    output = argv[1] if len(argv) > 1 else os.environ.get(
        "ENTRY_OUTPUT", DEFAULT_OUTPUT
    )
    call = build_call()
    validate(call)
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="") as handle:
        handle.write(call)
    with open(output, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != call:
        raise ValueError("round-trip check failed: file differs from call")
    print(f"wrote {len(call)} chars to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
