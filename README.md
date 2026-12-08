# SOL DESK — The Daily Solana Research Formula

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7C3AED)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)

A practical AI workflow formula that automates daily Solana market research
and alerting — built for the make.fun bounty
[The Daily Solana Research Formula](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
($2 pool, top 10 paid).

## The formula

`main.py` writes the formula to `/output/entry.txt` (552 chars, UTF-8, no
network, deterministic). It runs a 07:00 UTC daily loop:

1. **Pull** — CoinGecko SOL price + 24h volume, Helius RPC TPS/fees,
   Birdeye DEX volume, Santiment social volume.
2. **Score 0–100** — |price change 24h| ≥ 5% = 30, volume change ≥ 30% = 25,
   new wallets ≥ 10k/day = 20, sentiment z > 2 = 15, dev commits = 10.
3. **Alert** — Telegram when score ≥ 70 or any signal ≥ 2-sigma; deduped by
   signal+day, 6h cooldown, max 3 alerts/day.
4. **Survive** — every run logged to SQLite; missing feed retries 3×/60s,
   then pages on-call and freezes alerts; HTTP 429 queues, never drops.
5. **Improve** — Friday self-grade against the prior week, thresholds
   retuned ±10%.

## Live snapshot (checked 8 Dec 2026, ~14:55 WIB)

SOL **$59.31**, **−5.5% / 24h**, 24h volume **$3.53B** (CoinGecko).
That day's score: price move ≥ 5% alone contributes 30 points — a down day
like this one is exactly when the 6h cooldown and 3/day cap earn their keep.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=./out python3 main.py
```

Output is byte-identical on every run:

```
sha256: 71c45e21996b1e86c29f5100a98fd598a55b66819e98dcf911762dfb804ac367
```

## License

MIT — see [LICENSE](LICENSE).
