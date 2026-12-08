"""Solana lowest-price prediction entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: a single predicted
lowest SOL price in USD for the next 24 hours, plus a short reason.
The call is fixed at build time from live CoinGecko data checked
2026-12-08 ~21:48 WIB: SOL $59.44, -2.2% in 24h, 24h low $58.78,
24h high $62.13, price sitting at fresh 6-hour lows.
"""

import os

ENTRY = (
    "SOL bottoms at $57.90 in the next 24 hours - the 24-hour low is "
    "under siege as SOL prints fresh 6-hour lows on a -2.2% slide."
)


def main():
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
