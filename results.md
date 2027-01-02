# Paper results

Updated 2027-01-02 09:43 UTC. 7359 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), and every column charges the full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 13 | 0 | -$13.84 | 10 | -$10.66 |  | -$13.84 | -$13.84 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 180 | 166 | -$0.61 | 150 | -$0.49 |  | -$1.05 | -$3.27 |
| 15m, 3 min left, 90-95c, BTC $50+ | 115 | 106 | -$0.70 | 93 | -$1.17 |  | -$0.45 | -$3.92 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 107 | 97 | +$1.90 | 79 | -$0.78 |  | +$4.76 | +$7.16 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 342 | 235 | -$0.94 | 229 | -$4.06 |  | +$11.34 | +$3.70 |
| 5m underdog, 2 min left, 25-40c | 418 | 125 | -$25.65 | 273 | -$30.81 |  | -$55.08 | -$36.15 |
| 5m volatility gap 3 sigma, 4 min left | 128 | 119 | +$5.50 | 102 | +$4.11 |  | +$25.10 | +$29.43 |
| 15m momentum, 11 min left | 1351 | 832 | -$26.63 | 1145 | -$19.98 |  | -$73.29 | -$143.94 |
| 15m fade, 1 min left | 126 | 53 | -$1.38 | 93 | +$10.78 |  | -$47.51 | -$86.94 |
| 15m BTC-only model, 2 min left, 12c edge | 296 | 77 | -$23.97 | 215 | -$41.30 |  | -$14.59 | -$23.09 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.20 | 1 | +$0.32 |  | -$0.38 | -$0.38 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 628 | 553 | +$13.65 | 504 | +$10.88 |  | +$55.02 | +$66.98 |
| 5m buy the 15c dip, sell +10% | 5015 | 3467 | -$872.41 | 4310 | -$848.26 |  | -$2354.92 | -$3710.40 |
| JUMP, sell when bid beats model [Up] | 1936 | 1326 | -$62.86 | 1376 | -$37.55 | -$194.30 | -$183.21 | -$252.26 |
| JUMP, sell when bid beats model [No] | 1928 | 1213 | -$28.14 | 1415 | -$12.60 | -$36.32 | -$61.85 | -$77.06 |
| JUMP, sell when bid beats model [Both] | 3353 | 2239 | -$75.43 | 2515 | -$37.03 | -$180.48 | -$202.53 | -$306.48 |
| JUMP, sell +50% / -50% [Up] | 1936 | 1382 | -$66.01 | 1376 | -$53.40 | -$202.94 | -$157.49 | -$260.95 |
| JUMP, sell +50% / -50% [No] | 1928 | 1412 | -$33.14 | 1415 | -$8.40 | -$44.00 | -$76.60 | -$122.75 |
| JUMP, sell +50% / -50% [Both] | 3353 | 2464 | -$72.03 | 2515 | -$44.47 | -$177.63 | -$164.43 | -$301.50 |
| JUMP, hold to end [Up] | 1948 | 1517 | -$89.96 | 1385 | -$68.21 | -$272.23 | -$323.47 | -$398.34 |
| JUMP, hold to end [No] | 1942 | 1555 | -$20.22 | 1421 | -$0.55 | +$4.03 | -$24.48 | -$89.44 |
| JUMP, hold to end [Both] | 3374 | 2701 | -$95.75 | 2528 | -$63.97 | -$250.84 | -$311.16 | -$444.05 |
| JUMP any second, sell when bid beats model [Up] | 3610 | 1967 | -$157.05 | 3595 | -$159.33 | -$184.21 | -$323.06 | -$527.25 |
| JUMP any second, sell when bid beats model [No] | 3571 | 1645 | -$133.27 | 3548 | -$127.07 | -$164.81 | -$257.98 | -$334.83 |
| JUMP any second, sell when bid beats model [Both] | 5201 | 2846 | -$179.99 | 5182 | -$174.38 | -$200.09 | -$441.27 | -$595.83 |
| stream copy: lock at 92%+ | 4647 | 4303 | -$30.92 | 4620 | -$22.43 |  | -$140.71 | -$151.36 |
| stream copy: 92%+ or call at 1:00 | 5487 | 4892 | -$61.92 | 5438 | -$34.18 |  | -$208.19 | -$286.63 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 993 | 932 | +$2.00 | 800 | +$6.08 |  | +$2.27 | +$8.55 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 987 | 698 | -$4.49 | 796 | -$0.82 |  | -$15.31 | -$18.49 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 987 | 808 | -$1.20 | 796 | +$0.70 |  | -$5.61 | -$8.57 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 987 | 920 | -$0.09 | 796 | +$4.27 |  | -$14.03 | -$3.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 987 | 833 | +$4.70 | 796 | +$4.74 |  | +$14.64 | +$20.11 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 987 | 889 | +$2.29 | 796 | +$1.86 |  | +$4.26 | +$9.36 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 987 | 925 | +$1.36 | 796 | +$5.31 |  | -$2.23 | +$5.30 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 987 | 698 | -$4.52 | 796 | -$0.82 |  | -$15.47 | -$18.65 |
| SL 5m, 3 min left, fav 90-97c, no stop | 834 | 784 | +$5.75 | 727 | +$9.99 |  | +$26.65 | +$26.52 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 828 | 573 | -$1.03 | 724 | +$2.91 |  | -$0.10 | -$2.78 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 828 | 678 | +$2.69 | 724 | +$4.73 |  | +$12.78 | +$21.95 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 828 | 769 | +$2.45 | 724 | +$7.51 |  | +$17.62 | +$10.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 828 | 667 | +$2.37 | 724 | +$6.15 |  | +$17.33 | +$23.01 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 828 | 727 | +$1.42 | 724 | +$4.95 |  | +$12.21 | +$14.98 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 828 | 775 | +$4.14 | 724 | +$8.30 |  | +$22.04 | +$18.29 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 828 | 573 | -$1.03 | 724 | +$2.91 |  | -$0.10 | -$2.78 |
| SL 15m, 3 min left, fav 90-97c, no stop | 310 | 286 | -$4.28 | 266 | -$3.70 |  | -$27.43 | -$22.90 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 308 | 204 | -$4.33 | 265 | -$1.36 |  | -$12.44 | -$17.84 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 308 | 239 | -$5.08 | 265 | -$3.30 |  | -$17.39 | -$27.27 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 308 | 281 | -$2.57 | 265 | -$1.71 |  | -$19.07 | -$14.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 308 | 236 | -$7.14 | 265 | -$5.63 |  | -$30.47 | -$37.46 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 308 | 263 | -$4.59 | 265 | -$3.11 |  | -$21.24 | -$25.23 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 308 | 283 | -$3.09 | 265 | -$2.75 |  | -$22.29 | -$17.06 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 308 | 204 | -$4.33 | 265 | -$1.36 |  | -$12.44 | -$17.84 |
| SL 15m, 5 min left, fav 90-97c, no stop | 332 | 319 | +$8.23 | 306 | +$8.94 |  | +$31.11 | +$39.47 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 330 | 231 | +$1.28 | 304 | +$1.23 |  | +$3.78 | +$6.07 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 330 | 275 | +$2.74 | 304 | +$4.08 |  | +$8.45 | +$14.17 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 330 | 312 | +$7.00 | 304 | +$7.54 |  | +$22.06 | +$32.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 330 | 258 | +$0.23 | 304 | +$1.56 |  | -$2.10 | +$1.59 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 330 | 297 | +$5.41 | 304 | +$6.13 |  | +$17.22 | +$25.27 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 330 | 312 | +$7.11 | 304 | +$7.12 |  | +$22.55 | +$33.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 330 | 231 | +$1.28 | 304 | +$1.23 |  | +$3.78 | +$6.07 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 10754 | 5242 | -$956.88 |
| rest: favorite 70-90c | 5792 | 4110 | -$312.09 |
| rest: 3c under model | 10521 | 5008 | -$1009.11 |
| rest: 15m at best bid | 3681 | 1839 | -$197.33 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 45001 | $218118.30 | -$17088.30 | 187090 | 102c |
| pair bot: bid and 2c under | 74870 | $370906.80 | -$28646.80 | 324010 | 103c |
| pair bot: tight balance | 37053 | $187041.30 | -$13631.30 | 164470 | 104c |
| pair bot: all window, no balancing | 235647 | $1016446.60 | -$96506.60 | 891370 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 19 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.88 | 261 | +$10.02 | 243 | +$0.86 | holding up |
| 15m fade, 1 min left | +$10.78 | 51 | -$29.92 | 42 | +$40.70 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.99 | 361 | +$11.64 | 366 | -$1.64 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$8.94 | 155 | +$3.06 | 151 | +$5.88 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.30 | 359 | +$11.12 | 365 | -$2.82 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.54 | 154 | +$2.41 | 150 | +$5.12 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.51 | 359 | +$11.53 | 365 | -$4.02 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.12 | 154 | +$1.94 | 150 | +$5.18 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.15 | 359 | +$5.58 | 365 | +$0.57 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.13 | 154 | +$2.49 | 150 | +$3.64 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.08 | 424 | +$0.23 | 376 | +$5.85 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.31 | 422 | +$0.49 | 374 | +$4.82 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$4.95 | 359 | +$8.64 | 365 | -$3.69 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.74 | 422 | +$2.70 | 374 | +$2.04 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$4.73 | 359 | +$4.61 | 365 | +$0.11 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.27 | 422 | -$0.72 | 374 | +$4.99 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$4.11 | 45 | +$3.32 | 57 | +$0.79 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.08 | 154 | +$1.59 | 150 | +$2.48 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.91 | 359 | +$1.70 | 365 | +$1.21 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.91 | 359 | +$1.70 | 365 | +$1.21 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.86 | 422 | +$1.08 | 374 | +$0.78 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.56 | 154 | +$1.54 | 150 | +$0.03 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.23 | 154 | +$0.56 | 150 | +$0.67 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.23 | 154 | +$0.56 | 150 | +$0.67 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.70 | 422 | +$0.48 | 374 | +$0.22 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.49 | 75 | +$0.76 | 75 | -$1.26 | losing |
| JUMP, hold to end [No] | -$0.55 | 706 | +$0.93 | 715 | -$1.48 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.78 | 38 | +$1.81 | 41 | -$2.59 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.82 | 422 | +$1.99 | 374 | -$2.82 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.82 | 422 | +$1.99 | 374 | -$2.82 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.17 | 54 | -$1.08 | 39 | -$0.09 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.36 | 128 | -$0.10 | 137 | -$1.26 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.36 | 128 | -$0.10 | 137 | -$1.26 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.71 | 128 | -$0.34 | 137 | -$1.38 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.75 | 128 | -$1.61 | 137 | -$1.14 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$3.11 | 128 | -$2.62 | 137 | -$0.49 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$3.30 | 128 | -$1.33 | 137 | -$1.96 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.70 | 128 | -$2.60 | 138 | -$1.11 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.06 | 122 | -$8.11 | 107 | +$4.04 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.63 | 128 | -$1.79 | 137 | -$3.84 | losing |
| JUMP, sell +50% / -50% [No] | -$8.40 | 703 | -$4.37 | 712 | -$4.03 | losing |
| near close underdog 5m | -$10.66 | 7 | -$7.46 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$12.60 | 703 | -$10.63 | 712 | -$1.96 | losing |
| 15m momentum, 11 min left | -$19.98 | 579 | +$2.76 | 566 | -$22.74 | losing |
| stream copy: lock at 92%+ | -$22.43 | 2297 | -$16.76 | 2323 | -$5.67 | losing |
| 5m underdog, 2 min left, 25-40c | -$30.81 | 139 | -$6.44 | 134 | -$24.37 | losing |
| stream copy: 92%+ or call at 1:00 | -$34.18 | 2684 | -$26.55 | 2754 | -$7.63 | losing |
| JUMP, sell when bid beats model [Both] | -$37.03 | 1216 | -$28.74 | 1299 | -$8.28 | losing |
| JUMP, sell when bid beats model [Up] | -$37.55 | 652 | -$28.71 | 724 | -$8.84 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$41.30 | 114 | -$32.31 | 101 | -$8.99 | losing |
| JUMP, sell +50% / -50% [Both] | -$44.47 | 1216 | -$24.52 | 1299 | -$19.94 | losing |
| JUMP, sell +50% / -50% [Up] | -$53.40 | 652 | -$29.72 | 724 | -$23.69 | losing |
| JUMP, hold to end [Both] | -$63.97 | 1223 | -$31.02 | 1305 | -$32.94 | losing |
| JUMP, hold to end [Up] | -$68.21 | 657 | -$41.73 | 728 | -$26.48 | losing |
| JUMP any second, sell when bid beats model [No] | -$127.07 | 1780 | -$62.78 | 1768 | -$64.29 | losing |
| JUMP any second, sell when bid beats model [Up] | -$159.33 | 1788 | -$76.11 | 1807 | -$83.22 | losing |
| JUMP any second, sell when bid beats model [Both] | -$174.38 | 2564 | -$91.23 | 2618 | -$83.14 | losing |
| 5m buy the 15c dip, sell +10% | -$848.26 | 2119 | -$372.38 | 2191 | -$475.89 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 1014 | 656 | -$7.97 | -$39.70 | -$10.09 |
| COMBO: 5m underdog, else early exit | realistic | 757 | 493 | -$17.72 | -$41.98 | -$20.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 1000 | 651 | -$8.41 | -$40.31 | -$10.53 |
| COMBO + pause underdog 1h after 6 losses | realistic | 747 | 492 | -$13.20 | -$41.50 | -$13.34 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 933 | 641 | +$21.37 | -$18.83 | -$2.73 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 700 | 485 | +$12.79 | -$23.32 | -$1.62 |

## Live vs paper, same dates only

Dec 29 17:17 UTC (first real bet) to Jan 02 07:11 UTC. About $1 a bet, full fee everywhere. Paper also covers windows live skipped (calm markets, rule B after Dec 30, downtime).

| Rule | Real bets | Real $ | Paper, same bets $ | Orders missed | Paper $ on missed | Paper, all windows | Paper $, all windows |
|---|---|---|---|---|---|---|---|
| A | 42 | +$0.61 | +$0.61 | 10 | +$0.38 | 111 | -$1.49 |
| B | 22 | -$1.22 | -$1.40 | 1 | +$0.05 | 157 | -$6.70 |

Real total: -$0.62.

## Rule A buy limit test: 1c vs 2c over the price seen (paper only)

Realistic fills. 'Extra' = trades only the 2c limit caught.

| Period | 1c trades | 1c $ | 2c trades | 2c $ | Extra trades | Extra wins | Extra $ |
|---|---|---|---|---|---|---|---|
| All data | 504 | +$10.88 | 568 | +$12.84 | 64 | 59 | +$1.96 |
| Since live | 93 | -$0.77 | 102 | -$0.94 | 9 | 8 | -$0.17 |
