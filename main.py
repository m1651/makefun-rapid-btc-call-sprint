#!/usr/bin/env python3
"""Rapid BTC Call Sprint — writes one tight Bitcoin price call to /output/entry.txt.

Python 3.13, standard library only, no network, fully deterministic.
The call is a fixed string: direction, level, timeframe, and the read behind it.
"""

import os
import sys

CALL = (
    "Bitcoin reclaims $46,000 within 48 hours, then gets rejected there: "
    "the 13% flush was leveraged longs liquidating, not spot holders capitulating."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_CHARS = 160


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not text:
        raise SystemExit("error: call is empty")
    if not text.strip():
        raise SystemExit("error: call is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("error: call must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"error: call is {len(text)} characters, over the {MAX_CHARS} cap"
        )
    if len(text.encode("utf-8")) > MAX_CHARS:
        raise SystemExit("error: call exceeds the cap in UTF-8 bytes")
    if not text.endswith("."):
        raise SystemExit("error: call must end in a full stop")


def main(argv: list[str]) -> int:
    output = argv[1] if len(argv) > 1 else os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    validate(CALL)
    encoded = CALL.encode("utf-8")
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "wb") as f:
        f.write(encoded)
    # Read back and confirm byte-for-byte before reporting success.
    with open(output, "rb") as f:
        written = f.read()
    if written != encoded:
        raise SystemExit("error: read-back mismatch, entry not written correctly")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
