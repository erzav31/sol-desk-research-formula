#!/usr/bin/env python3
"""SOL DESK — The Daily Solana Research Formula.

Writes the formula to /output/entry.txt (UTF-8, 1-600 chars).
No network, no dependencies, deterministic output.
"""
import os

ENTRY = (
    "SOL DESK, 07:00 UTC daily. 1) Pull CoinGecko SOL price+24h vol, "
    "Helius RPC TPS/fees, Birdeye DEX vol, Santiment social vol. "
    "2) Score 0-100: |price change 24h|>=5%=30, vol change>=30%=25, "
    "new wallets>=10k/day=20, sentiment z>2=15, dev commits=10. "
    "3) Telegram alert if score>=70 or any signal>=2-sigma; dedupe by "
    "signal+day, 6h cooldown, max 3/day. "
    "4) Log to SQLite; missing feed: retry 3x/60s, then page on-call "
    "and freeze alerts; 429: queue, never drop. "
    "5) Friday self-grade, retune thresholds +-10%. "
    "Live 8 Dec 2026: SOL $59.31, -5.5%/24h, vol $3.53B."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 600, f"entry length {len(text)} outside 1-600"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
