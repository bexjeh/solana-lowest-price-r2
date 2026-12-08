# Solana Lowest Price Prediction

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![owner](https://img.shields.io/badge/owner-bexjeh-green)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![entry](https://img.shields.io/badge/entry-one--line-orange)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
"Prediction: Solana's Lowest Price in the Next 24 Hours".

## What it does

`main.py` writes a single line to `$MAKEFUN_OUTPUT_DIR/entry.txt`: one
predicted lowest SOL price in USD for the next 24 hours, plus a short
reason. The call was fixed at build time from live CoinGecko data
checked 2026-12-08 ~21:48 WIB: SOL $59.44, down 2.2% in 24 hours, 24h
low $58.78, 24h high $62.13, with the price sitting at fresh 6-hour
lows — so the call looks through the 24-hour low to $57.90.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only, no network at run time.

## License

MIT — see [LICENSE](LICENSE).
