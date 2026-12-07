[![make.fun · u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/imnotripper/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/rank.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/imnotripper/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/reward.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)

# Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast

Entry for the [Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e) competition on make.fun.

## The call

The Dec 5 flush to $40,833 was forced selling on the AI-encryption scare, not a verdict on Bitcoin: BTC is already 15% off that low at ~$47,100, and the Dec 6 close of $47,201 was up 9.6% on the day. Forced sellers are spent — ETF outflows slowed from -$715.6M on Dec 3 to -$535.6M on Dec 4, after a record -$5.78B November, and the Dec 2 inflow (+$190.2M) broke a 10-session, $4.18B outflow streak. Thin holiday liquidity cuts both ways, but with only ~450 new BTC mined daily, buyers need little flow to lift price.

Wrong if BTC closes a day below $43,000: that means ETF redemptions, not dip-buying, own December.

**Christmas Day call: Bitcoin trades $52,000. Range $44,000–$58,000. Confidence 60%.**

## How it works

`main.py` writes the 705-character forecast to `/output/entry.txt` and self-checks it first: 1–800 characters, and it must contain the headline price, the range, the confidence, the invalidation level, and the dated ETF figures the case rests on.

Every figure was verified live on 7 Dec 2026 before writing: BTC ~$47,100 (CoinGlass/Finnhub), Dec 5 low $40,833 and Dec 6 close $47,201, +9.6% on the day (Finnhub daily candles), ETF flows Dec MTD -$1.38B / Nov -$5.78B / Dec 2 +$190.2M / Dec 3 -$715.6M / Dec 4 -$535.6M (TFTC/Farside), AI-encryption scare as the flush driver (Reuters, 7 Dec).

## Run it

```bash
python3 main.py   # writes /output/entry.txt
```
