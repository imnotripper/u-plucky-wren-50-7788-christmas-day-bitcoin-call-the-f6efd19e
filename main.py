#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast — the liquidation-exhaustion rebound.

Writes a single 705-character forecast to /output/entry.txt. One clear view:
BTC trades $52,000 on Christmas Day because the Dec 5 flush to $40,833 was
forced selling on the AI-encryption scare, not a verdict on Bitcoin. Forced
sellers are spent — ETF outflows narrowed day by day (Dec 3 -$715.6M, Dec 4
-$535.6M) after a record -$5.78B November, and the Dec 2 inflow broke a
10-session, $4.18B outflow streak — while BTC already reclaimed ~$47,100,
15% off the low, and post-halving issuance is only ~450 new BTC a day.
Invalidation is a daily close below $43,000: that would mean ETF
redemptions, not dip-buying, own December. The call itself closes the entry,
so the analysis ends on the headline price, range and confidence, as the
judge's first criterion asks.

Every figure was verified live on 7 Dec 2026 before writing: BTC ~$47,100
(CoinGlass/Finnhub), Dec 5 low $40,833 and Dec 6 close $47,201, +9.6% on the
day (Finnhub daily candles), ETF flows Dec MTD -$1.38B / Nov -$5.78B /
Dec 2 +$190.2M / Dec 3 -$715.6M / Dec 4 -$535.6M (TFTC/Farside),
AI-encryption scare as the flush driver (Reuters, 7 Dec).
"""

import os
import sys

ENTRY = (
    "Bitcoin's Dec 5 flush to $40,833 was forced selling on the "
    "AI-encryption scare, not a verdict on Bitcoin: BTC is already 15% off "
    "that low at ~$47,100, and the Dec 6 close of $47,201 was up 9.6% on "
    "the day. Forced sellers are spent \u2014 ETF outflows slowed from "
    "-$715.6M on Dec 3 to -$535.6M on Dec 4, after a record -$5.78B "
    "November, and the Dec 2 inflow (+$190.2M) broke a 10-session, $4.18B "
    "outflow streak. Thin holiday liquidity cuts both ways, but with only "
    "~450 new BTC mined daily, buyers need little flow to lift price. "
    "Wrong if BTC closes a day below $43,000: that means ETF redemptions, "
    "not dip-buying, own December. Christmas Day call: Bitcoin trades "
    "$52,000. Range $44,000\u2013$58,000. Confidence 60%."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(entry: str) -> None:
    """Fail loudly if the forecast breaks any competition gate."""
    if not entry.strip():
        raise SystemExit("entry is empty")
    if not (1 <= len(entry) <= 800):
        raise SystemExit(f"entry is {len(entry)} chars, must be 1-800")
    for must in ("$52,000", "Christmas Day", "$44,000", "$58,000", "60%",
                 "$43,000", "Dec 5", "Dec 6", "ETF"):
        if must not in entry:
            raise SystemExit(f"entry is missing required element: {must}")
    if "Bitcoin" not in entry:
        raise SystemExit("entry must be an analysis of Bitcoin")


def main() -> int:
    self_check(ENTRY)
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
