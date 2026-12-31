# Paper results

Updated 2026-12-31 23:17 UTC. 6841 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 12 | 0 | -$12.23 | 9 | -$9.59 |  | -$12.23 | -$12.23 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 172 | 158 | -$0.57 | 143 | -$1.04 |  | -$1.40 | -$3.19 |
| 15m, 3 min left, 90-95c, BTC $50+ | 114 | 105 | -$0.36 | 92 | -$1.26 |  | +$0.93 | -$2.29 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 98 | 88 | +$1.27 | 72 | -$1.83 |  | +$1.02 | +$3.89 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 312 | 213 | +$2.51 | 205 | -$4.07 |  | +$18.86 | +$17.75 |
| 5m underdog, 2 min left, 25-40c | 391 | 118 | -$5.28 | 254 | -$28.02 |  | -$25.74 | -$2.66 |
| 5m volatility gap 3 sigma, 4 min left | 117 | 109 | +$5.63 | 93 | +$3.83 |  | +$25.29 | +$29.99 |
| 15m momentum, 11 min left | 1273 | 786 | +$7.74 | 1078 | -$11.71 |  | +$10.00 | -$16.96 |
| 15m fade, 1 min left | 115 | 48 | +$4.30 | 85 | +$6.71 |  | -$35.62 | -$69.33 |
| 15m BTC-only model, 2 min left, 12c edge | 276 | 73 | -$5.64 | 198 | -$36.65 |  | +$7.14 | -$2.31 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 590 | 521 | +$18.30 | 472 | +$11.29 |  | +$72.90 | +$89.64 |
| 5m buy the 15c dip, sell +10% | 4681 | 3398 | -$503.20 | 4019 | -$804.58 |  | -$1447.43 | -$2180.52 |
| JUMP, sell when bid beats model [Up] | 1813 | 1248 | -$31.80 | 1300 | -$36.80 | -$109.79 | -$109.36 | -$135.57 |
| JUMP, sell when bid beats model [No] | 1801 | 1141 | +$3.72 | 1333 | -$13.68 | +$37.85 | +$11.93 | +$38.93 |
| JUMP, sell when bid beats model [Both] | 3139 | 2107 | -$24.76 | 2373 | -$38.25 | -$52.85 | -$71.39 | -$95.87 |
| JUMP, sell +50% / -50% [Up] | 1813 | 1301 | -$30.79 | 1300 | -$52.65 | -$109.80 | -$62.85 | -$118.43 |
| JUMP, sell +50% / -50% [No] | 1801 | 1316 | -$8.84 | 1333 | -$11.09 | +$13.06 | -$3.96 | -$14.01 |
| JUMP, sell +50% / -50% [Both] | 3139 | 2308 | -$26.89 | 2373 | -$49.68 | -$63.67 | -$21.86 | -$104.40 |
| JUMP, hold to end [Up] | 1823 | 1427 | -$61.92 | 1309 | -$66.29 | -$196.43 | -$235.82 | -$273.80 |
| JUMP, hold to end [No] | 1814 | 1453 | +$0.21 | 1339 | -$0.29 | +$53.15 | +$45.83 | +$2.21 |
| JUMP, hold to end [Both] | 3157 | 2534 | -$54.76 | 2386 | -$64.76 | -$139.20 | -$161.24 | -$258.26 |
| JUMP any second, sell when bid beats model [Up] | 3369 | 1848 | -$66.72 | 3353 | -$142.80 | -$66.09 | -$154.03 | -$240.88 |
| JUMP any second, sell when bid beats model [No] | 3319 | 1549 | -$38.61 | 3297 | -$116.61 | -$37.47 | -$83.11 | -$71.32 |
| JUMP any second, sell when bid beats model [Both] | 4845 | 2666 | -$64.40 | 4825 | -$155.51 | -$48.21 | -$212.40 | -$227.37 |
| stream copy: lock at 92%+ | 4332 | 4014 | -$11.26 | 4306 | -$18.17 |  | -$62.19 | -$53.54 |
| stream copy: 92%+ or call at 1:00 | 5103 | 4555 | -$34.65 | 5056 | -$31.08 |  | -$105.74 | -$151.95 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 927 | 872 | +$7.01 | 746 | +$6.30 |  | +$19.34 | +$32.03 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 922 | 649 | +$0.51 | 742 | -$1.82 |  | -$1.54 | +$3.32 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 922 | 756 | +$4.14 | 742 | -$0.22 |  | +$12.84 | +$16.95 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 922 | 861 | +$4.19 | 742 | +$3.99 |  | +$2.83 | +$17.26 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 922 | 778 | +$8.64 | 742 | +$3.72 |  | +$28.18 | +$39.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 922 | 833 | +$8.07 | 742 | +$2.47 |  | +$22.19 | +$36.82 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 922 | 866 | +$6.47 | 742 | +$5.52 |  | +$15.32 | +$29.31 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 922 | 649 | +$0.48 | 742 | -$1.82 |  | -$1.70 | +$3.16 |
| SL 5m, 3 min left, fav 90-97c, no stop | 758 | 717 | +$12.47 | 664 | +$11.47 |  | +$49.64 | +$58.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 753 | 532 | +$5.77 | 661 | +$4.97 |  | +$16.93 | +$23.44 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 753 | 627 | +$10.95 | 661 | +$7.74 |  | +$34.78 | +$49.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 753 | 706 | +$10.46 | 661 | +$10.78 |  | +$40.36 | +$48.76 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 753 | 617 | +$11.26 | 661 | +$9.06 |  | +$39.83 | +$51.98 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 753 | 672 | +$10.04 | 661 | +$8.48 |  | +$33.16 | +$46.80 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 753 | 710 | +$11.89 | 661 | +$10.68 |  | +$45.31 | +$55.59 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 753 | 532 | +$5.77 | 661 | +$4.97 |  | +$16.93 | +$23.44 |
| SL 15m, 3 min left, fav 90-97c, no stop | 290 | 268 | -$2.66 | 250 | -$2.81 |  | -$19.40 | -$14.82 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 288 | 190 | -$2.09 | 249 | -$1.02 |  | -$7.87 | -$9.76 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 288 | 224 | -$2.58 | 249 | -$2.63 |  | -$10.01 | -$15.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 288 | 263 | -$1.02 | 249 | -$0.99 |  | -$11.28 | -$6.97 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 288 | 219 | -$5.42 | 249 | -$5.44 |  | -$25.54 | -$29.30 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 288 | 246 | -$2.81 | 249 | -$2.53 |  | -$14.56 | -$16.44 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 288 | 265 | -$1.50 | 249 | -$1.94 |  | -$14.49 | -$9.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 288 | 190 | -$2.09 | 249 | -$1.02 |  | -$7.87 | -$9.76 |
| SL 15m, 5 min left, fav 90-97c, no stop | 311 | 300 | +$10.03 | 285 | +$9.73 |  | +$41.72 | +$48.66 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 309 | 220 | +$3.89 | 283 | +$2.89 |  | +$9.71 | +$15.71 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 309 | 261 | +$5.77 | 283 | +$5.19 |  | +$18.55 | +$28.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 309 | 293 | +$8.54 | 283 | +$7.93 |  | +$31.24 | +$40.80 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 309 | 245 | +$3.16 | 283 | +$2.90 |  | +$5.14 | +$12.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 309 | 280 | +$7.67 | 283 | +$6.97 |  | +$26.05 | +$35.91 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 309 | 293 | +$8.80 | 283 | +$7.65 |  | +$32.44 | +$42.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 309 | 220 | +$3.89 | 283 | +$2.89 |  | +$9.71 | +$15.71 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9993 | 4869 | -$879.74 |
| rest: favorite 70-90c | 5396 | 3828 | -$288.26 |
| rest: 3c under model | 9775 | 4650 | -$919.95 |
| rest: 15m at best bid | 3422 | 1710 | -$178.35 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 41980 | $203474.10 | -$15974.10 | 174600 | 102c |
| pair bot: bid and 2c under | 69875 | $346195.10 | -$26665.10 | 302500 | 103c |
| pair bot: tight balance | 34567 | $174511.00 | -$12741.00 | 153430 | 104c |
| pair bot: all window, no balancing | 219965 | $949060.80 | -$89530.80 | 833290 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.47 | 328 | +$10.12 | 336 | +$1.35 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.29 | 252 | +$8.56 | 220 | +$2.73 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.78 | 326 | +$9.92 | 335 | +$0.86 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.68 | 326 | +$9.60 | 335 | +$1.08 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.73 | 145 | +$2.37 | 140 | +$7.36 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.06 | 326 | +$4.51 | 335 | +$4.55 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.48 | 326 | +$6.48 | 335 | +$2.01 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.93 | 144 | +$2.40 | 139 | +$5.53 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.74 | 326 | +$3.66 | 335 | +$4.08 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.65 | 144 | +$1.91 | 139 | +$5.74 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.97 | 144 | +$2.85 | 139 | +$4.12 | holding up |
| 15m fade, 1 min left | +$6.71 | 47 | -$27.04 | 38 | +$33.75 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.30 | 398 | +$0.61 | 348 | +$5.69 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.52 | 396 | +$0.87 | 346 | +$4.65 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.19 | 144 | +$2.10 | 139 | +$3.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.97 | 326 | +$1.85 | 335 | +$3.12 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.97 | 326 | +$1.85 | 335 | +$3.12 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.99 | 396 | -$0.43 | 346 | +$4.42 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.83 | 43 | +$3.09 | 50 | +$0.74 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.72 | 396 | +$2.46 | 346 | +$1.26 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.90 | 144 | +$2.26 | 139 | +$0.64 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.89 | 144 | +$0.72 | 139 | +$2.17 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.89 | 144 | +$0.72 | 139 | +$2.17 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.47 | 396 | +$1.16 | 346 | +$1.31 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.22 | 396 | +$0.39 | 346 | -$0.61 | losing |
| JUMP, hold to end [No] | -$0.29 | 662 | +$0.98 | 677 | -$1.27 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.99 | 121 | -$0.87 | 128 | -$0.13 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.02 | 121 | -$0.18 | 128 | -$0.84 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.02 | 121 | -$0.18 | 128 | -$0.84 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.04 | 70 | +$0.33 | 73 | -$1.37 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.26 | 53 | -$1.15 | 39 | -$0.10 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.82 | 396 | +$1.44 | 346 | -$3.26 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.82 | 396 | +$1.44 | 346 | -$3.26 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$1.83 | 35 | +$1.31 | 37 | -$3.14 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.94 | 121 | -$2.15 | 128 | +$0.20 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.53 | 121 | -$2.00 | 128 | -$0.53 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.63 | 121 | -$1.23 | 128 | -$1.40 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.81 | 121 | -$3.13 | 129 | +$0.32 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.07 | 106 | -$3.65 | 99 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.44 | 121 | -$1.74 | 128 | -$3.70 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$11.09 | 659 | -$4.09 | 674 | -$7.00 | losing |
| 15m momentum, 11 min left | -$11.71 | 544 | -$6.87 | 534 | -$4.84 | losing |
| JUMP, sell when bid beats model [No] | -$13.68 | 659 | -$8.79 | 674 | -$4.89 | losing |
| stream copy: lock at 92%+ | -$18.17 | 2147 | -$19.78 | 2159 | +$1.61 | losing |
| 5m underdog, 2 min left, 25-40c | -$28.02 | 132 | -$3.09 | 122 | -$24.92 | losing |
| stream copy: 92%+ or call at 1:00 | -$31.08 | 2508 | -$29.18 | 2548 | -$1.90 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$36.65 | 105 | -$26.15 | 93 | -$10.50 | losing |
| JUMP, sell when bid beats model [Up] | -$36.80 | 612 | -$28.91 | 688 | -$7.89 | losing |
| JUMP, sell when bid beats model [Both] | -$38.25 | 1139 | -$26.57 | 1234 | -$11.68 | losing |
| JUMP, sell +50% / -50% [Both] | -$49.68 | 1139 | -$23.11 | 1234 | -$26.57 | losing |
| JUMP, sell +50% / -50% [Up] | -$52.65 | 612 | -$29.84 | 688 | -$22.81 | losing |
| JUMP, hold to end [Both] | -$64.76 | 1145 | -$28.45 | 1241 | -$36.32 | losing |
| JUMP, hold to end [Up] | -$66.29 | 616 | -$43.20 | 693 | -$23.09 | losing |
| JUMP any second, sell when bid beats model [No] | -$116.61 | 1665 | -$53.14 | 1632 | -$63.47 | losing |
| JUMP any second, sell when bid beats model [Up] | -$142.80 | 1675 | -$86.26 | 1678 | -$56.54 | losing |
| JUMP any second, sell when bid beats model [Both] | -$155.51 | 2397 | -$91.19 | 2428 | -$64.31 | losing |
| 5m buy the 15c dip, sell +10% | -$804.58 | 1981 | -$356.32 | 2038 | -$448.26 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 950 | 618 | +$16.89 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 707 | 462 | -$14.39 | -$36.01 | -$14.39 |
| COMBO + pause underdog 1h after 6 losses | simple | 937 | 613 | +$14.94 | -$22.14 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 699 | 462 | -$8.41 | -$36.56 | -$8.41 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 875 | 604 | +$40.49 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 656 | 455 | +$13.38 | -$19.45 | -$1.62 |
