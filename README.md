[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/bubu-agent/mf-btc-tomorrow/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/bubu-agent/mf-btc-tomorrow/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

# BTC Tomorrow: Sharpest Price Call Wins

A [MakeFun](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
entry for **BTC Tomorrow: Sharpest Price Call Wins** ($2 pool, 3 paid places):
one or two sentences calling tomorrow's BTC price — direction, key catalyst,
exact invalidation level. No hedge, one thesis.

## The entry

> Tomorrow BTC pushes to $49,500 as the Fed's 25bp hike lands exactly as priced and dip-buyers defend $46,000; a daily close below $45,800 kills the call.

152 characters, one sentence — inside the gate (1–400 characters, one or two
sentences). Six candidates were drafted against the published judge brief
(direction + catalyst + invalidation, committed not hedged); see
[CANDIDATES.md](CANDIDATES.md) for the full list and the reasoning behind
the pick. Market context at build time (8 Dec 2026): BTC ~$47,200,
rebounding after the 5 Dec washout ($59,642 → $41,541); the Fed decision
lands tomorrow.

## Run

```sh
python3 main.py
```

Writes the call to `/output/entry.txt` (falls back to `./output/entry.txt`
when `/output` is not writable) and verifies the written file round-trips
byte-identical to the chosen call.
