#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes the formula (a practical AI workflow for automating daily Solana
market research and alerting) to /output/entry.txt.

The entry is a single deterministic text of 1-600 UTF-8 characters, as the
bounty gate requires. No network access, no randomness: every run produces
the exact same bytes, so the sealed scorer and the pairwise judge always
see the same formula.
"""

import os
import sys

ENTRY = (
    "DAILY SOL FORMULA: 1) INGEST 00:00 UTC: CoinGecko price/vol, Birdeye DEX vol, "
    "Helius tx/wallets, DefiLlama TVL, Santiment sentiment to Postgres. "
    "2) SCORE 00:30: GPT-4o-mini: momentum+sentiment+on-chain = 0-100, regime "
    "quiet|volatile; quiet Sunday: report only, no alerts unless P0. "
    "3) ALERT P0: SOL >5%/1h, whale>$1M, vol>2.5x 30d median to Telegram instantly. "
    "P1: funding>0.1%/8h, TVL +-10%/24h to Discord, 1h cooldown. "
    "4) DEDUP: Redis key, 4h TTL, re-alert only if worse. "
    "5) OPS: rate-limit backoff, retry x3, cache fallback, $5/day cap, "
    "06:00 heartbeat; silent 30m = P0 'pipeline down'."
)


def main() -> int:
    text = ENTRY
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 600):
        print(f"entry length {len(text)} chars is outside 1-600", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars ({len(encoded)} bytes) to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
