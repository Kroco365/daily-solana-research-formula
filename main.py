#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun program/v1 entry.

Writes one deterministic text (472 chars) to /output/entry.txt.
Python 3.13, stdlib only, no network. Running it twice produces
byte-identical output: the text is a fixed constant, no time, no randomness.
"""

import os

ENTRY = (
    "Daily 07:00 UTC cron. 1) Dexscreener API: rank Solana pairs by 24h volume, "
    "keep liquidity >=$50k. 2) Solana RPC + Solscan: mint + freeze authority None, "
    "top-10 holders <50%. 3) GMGN: holder growth, smart-money inflows. "
    "4) Alert when volume >3x 7d avg and liquidity rising; else log only. "
    "5) Telegram: one alert per mint per 24h, dedup by mint+signal hash. "
    "6) Retry 3x with backoff; missing data skips the token and logs it; "
    "rate-limit pauses 60s; crash pages via Telegram."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
