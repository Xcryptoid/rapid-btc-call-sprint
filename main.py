#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry: write one committed Bitcoin price call.

The call is a single sentence, 152 characters, naming a direction, a price
level and a timeframe that can be checked against the market later. The
numbers behind it come from the market as of 5 December 2026: Bitcoin
printed a $42,000 low on Binance late on 4 December (lowest since February
2024), bounced toward $45,000 and was back near $44,700 by 01:22 UTC, down
about 16% on the day after a $3.62 billion liquidation cascade; the average
coin sits roughly 17% below its own cost (realized price near $52,500), and
the next holder-cost concentration analysts name is $40,000.
"""

import os
import sys

ENTRY = (
    "Bitcoin breaks $40,000 before Monday's US open: the $42,000 low was "
    "a liquidation flush, not a bottom, and the average holder is already "
    "17% underwater."
)

MIN_LEN = 1
MAX_LEN = 160


def main() -> int:
    text = ENTRY.strip()
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        print(f"entry length {len(text)} outside {MIN_LEN}-{MAX_LEN}", file=sys.stderr)
        return 1
    if text.count("\n") != 0:
        print("entry must be a single line", file=sys.stderr)
        return 1
    # One clean sentence: exactly one terminal period, so the call lands as
    # a single committed statement and not as two hedged halves.
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
