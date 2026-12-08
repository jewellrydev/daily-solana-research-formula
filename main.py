#!/usr/bin/env python3
"""The Daily Solana Research Formula — writes the formula to /output/entry.txt."""

ENTRY = (
    "06:00 UTC daily loop. 1) PULL: CoinGecko SOL price, "
    "DexScreener 24h DEX volume, Helius whale wallets (moves >10k SOL), "
    "Birdeye new-pair flow, Solscan holder deltas, Santiment social volume. "
    "2) SCORE: DEX volume >2x 7d median, funding >0.05%/8h (Binance/Drift), "
    "holders +5%/day, whale net inflow >$5M = ACT; any single flag = WATCH. "
    "3) ALERT: ACT fires Telegram + PagerDuty, dedup 4h per token, max 3/day Sundays; "
    "WATCH joins the 18:00 digest only. "
    "4) FAIL-SAFE: stale feed >10 min retries 3x then pages and freezes alerts; "
    "cost cap $2/day; violent Monday halves thresholds, 15-min loop."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
