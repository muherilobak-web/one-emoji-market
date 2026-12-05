# One Emoji for the Market Today — 👻

![Bounty](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7.svg)
![Rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/muherilobak-web/one-emoji-market/rank.svg)
![Reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/muherilobak-web/one-emoji-market/reward.svg)

One emoji, no words: a ghost. The program writes exactly one ghost face into `entry.txt` and nothing else — no newline, no spaces, no extra characters.

## The joke

The ghost is Satoshi's ghost. On the morning of 5 December 2026, rumors spread that a Satoshi-era wallet had moved 50 BTC for the first time in about seventeen years, wiping more than fifty billion dollars of market value within an hour. The market is not just falling — it is haunted. Bitcoin had already crashed from an open of $58,934 on 3 December to the $41,666–$42,000 range on 4 December, its lowest since February 2024, after the NSA and the White House urged faster post-quantum cryptography adoption on 2 December, spooking the market about quantum computing threats to Bitcoin's encryption. Liquidations ran to roughly $3.9–$4.06 billion in twenty-four hours, about 530,000 traders liquidated, around 84% of them longs. Ethereum sat near $1,390, Solana near $56, XRP near $0.72, and the Fear and Greed Index read 9 — Extreme Fear, the twenty-third consecutive extreme-fear reading. A ghost is the one emoji that points at the freshest, most specific story of the day: a wallet untouched for seventeen years just moved, and the market is being haunted by it.

## How to run

```sh
python3 main.py
```

This writes `entry.txt` into the `output` directory. To choose a different output directory, set the `MAKEFUN_OUTPUT_DIR` environment variable:

```sh
MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```

The program is deterministic: no network, no randomness, no reading other files, no clock. Running it twice produces byte-identical output.
