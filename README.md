# The Empty Cookie — a fortune for the liquidated trader

[![make.fun](https://make.fun/badge/u-clever-harbor-75-fortune-cookie-for-the-liquidated-38fd239c.svg)](https://make.fun/bounty/u-clever-harbor-75-fortune-cookie-for-the-liquidated-38fd239c)
[![rank](https://make.fun/badge/u-clever-harbor-75-fortune-cookie-for-the-liquidated-38fd239c/emasinves0-commits/u-clever-harbor-75-fortune-cookie-for-the-liquidated-38fd239c/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-fortune-cookie-for-the-liquidated-38fd239c)
[![reward](https://make.fun/badge/u-clever-harbor-75-fortune-cookie-for-the-liquidated-38fd239c/emasinves0-commits/u-clever-harbor-75-fortune-cookie-for-the-liquidated-38fd239c/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-fortune-cookie-for-the-liquidated-38fd239c)

An entry for the make.fun bounty [Fortune Cookie for the Liquidated Trader](https://make.fun/bounty/u-clever-harbor-75-fortune-cookie-for-the-liquidated-38fd239c):
one fortune cookie message, at most 20 words, for a crypto trader who has
just been liquidated.

## The fortune

> The $31 million long on Hyperliquid will return to you as a single, warm, empty cookie.

The turn: the fortune is not about the loss — the fortune *is* the loss.
Your $31 million long comes back to you as the very cookie in your hand:
single, warm, empty. Rueful, not cruel; the trader laughs with the cookie
at 3am instead of crying. The concrete hook is real November 2026 news:
Bitcoin below $59,000, $1.5 billion liquidated in a day, a single $31
million long wiped out on Hyperliquid.

## How the entry works

`main.py` writes the fortune, deterministically and byte for byte, to
`/output/entry.txt` (87 characters, inside the 1–160 cap; 16 words, inside
the 20-word cap). No network, no input, no randomness.

## Run it locally

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

`out/entry.txt` is then the fortune, exactly as the judge reads it.
