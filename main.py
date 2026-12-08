#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes one practical AI workflow formula for automating daily Solana
market research and alerting to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Standard library only, fully deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "1. 06:00 UTC cron runs research.py: pull SOL price/vol (CoinGecko, "
    "Binance WS), on-chain (Helius RPC, Birdeye), sentiment (LunarCrush, "
    "X API). 2. Score tokens: 24h change, volume z-score, whale flow, "
    "holders; flag only z>2 AND volume >2x its 7d average. 3. GPT-4o-mini "
    "ranks flags, writes 5-line brief to Notion. 4. Alerts: Telegram bot "
    "for flags, PagerDuty for z>4 or -15% in 1h; dedupe token+signal for "
    "6h, quiet hours 00-06 UTC except -25% crash. 5. Resilience: on 429 "
    "back off 60s x3, cache the last good snapshot, cap API spend $5/day; "
    "on any empty feed page loudly and keep yesterday's brief."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
