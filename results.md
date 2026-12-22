# Paper results

Updated 2026-12-22 15:54 UTC. 3266 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 8 | 0 | -$8.16 | 6 | -$6.40 |  | -$8.16 | -$8.16 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 84 | 78 | +$0.52 | 68 | +$0.13 |  | +$2.73 | +$2.07 |
| 15m, 3 min left, 90-95c, BTC $50+ | 66 | 60 | -$1.05 | 51 | -$1.35 |  | -$0.22 | -$5.58 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 49 | 46 | +$2.79 | 35 | +$1.31 |  | +$11.78 | +$12.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 160 | 106 | -$3.09 | 106 | -$3.65 |  | -$20.17 | -$17.57 |
| 5m underdog, 2 min left, 25-40c | 200 | 60 | +$4.96 | 127 | -$0.86 |  | +$7.57 | +$33.77 |
| 5m volatility gap 3 sigma, 4 min left | 55 | 52 | +$3.03 | 42 | +$2.85 |  | +$15.67 | +$17.64 |
| 15m momentum, 11 min left | 620 | 379 | +$5.47 | 522 | -$10.44 |  | +$9.59 | +$4.95 |
| 15m fade, 1 min left | 64 | 28 | -$24.20 | 46 | -$27.05 |  | -$46.85 | -$63.38 |
| 15m BTC-only model, 2 min left, 12c edge | 141 | 39 | -$17.50 | 102 | -$23.03 |  | -$34.94 | -$50.30 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 306 | 274 | +$13.28 | 240 | +$8.76 |  | +$48.89 | +$65.26 |
| 5m buy the 15c dip, sell +10% | 2233 | 1632 | -$248.07 | 1908 | -$349.59 |  | -$699.37 | -$1049.97 |
| JUMP, sell when bid beats model [Up] | 840 | 552 | -$30.00 | 596 | -$30.56 | -$88.65 | -$91.93 | -$129.37 |
| JUMP, sell when bid beats model [No] | 893 | 569 | +$7.12 | 641 | -$7.71 | +$27.53 | +$25.62 | +$40.37 |
| JUMP, sell when bid beats model [Both] | 1490 | 977 | -$22.63 | 1105 | -$27.14 | -$57.73 | -$81.23 | -$91.26 |
| JUMP, sell +50% / -50% [Up] | 840 | 583 | -$20.70 | 596 | -$31.39 | -$78.90 | -$33.52 | -$76.80 |
| JUMP, sell +50% / -50% [No] | 893 | 665 | +$9.38 | 641 | -$2.03 | +$27.01 | +$41.93 | +$45.17 |
| JUMP, sell +50% / -50% [Both] | 1490 | 1089 | -$6.40 | 1105 | -$22.60 | -$44.22 | +$23.93 | -$18.60 |
| JUMP, hold to end [Up] | 845 | 642 | -$46.17 | 600 | -$44.64 | -$145.28 | -$167.09 | -$212.84 |
| JUMP, hold to end [No] | 898 | 728 | +$7.80 | 644 | +$3.37 | +$44.42 | +$61.76 | +$32.77 |
| JUMP, hold to end [Both] | 1497 | 1199 | -$22.86 | 1111 | -$27.49 | -$73.94 | -$42.06 | -$98.38 |
| JUMP any second, sell when bid beats model [Up] | 1619 | 863 | -$51.00 | 1610 | -$85.24 | -$82.79 | -$108.06 | -$168.86 |
| JUMP any second, sell when bid beats model [No] | 1610 | 747 | -$7.28 | 1603 | -$49.30 | +$8.40 | -$39.22 | -$31.52 |
| JUMP any second, sell when bid beats model [Both] | 2313 | 1250 | -$44.89 | 2304 | -$87.46 | -$43.61 | -$132.58 | -$156.03 |
| stream copy: lock at 92%+ | 2070 | 1908 | -$15.48 | 2058 | -$18.76 |  | -$46.42 | -$72.52 |
| stream copy: 92%+ or call at 1:00 | 2428 | 2161 | -$26.90 | 2409 | -$29.22 |  | -$61.24 | -$113.94 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 475 | 446 | +$2.14 | 383 | +$1.53 |  | -$0.43 | +$8.59 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 473 | 340 | +$1.77 | 381 | +$1.86 |  | -$4.91 | +$4.70 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 473 | 394 | +$3.23 | 381 | +$1.45 |  | +$7.14 | +$13.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 473 | 441 | +$1.34 | 381 | +$0.49 |  | -$5.54 | +$4.16 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 473 | 410 | +$6.66 | 381 | +$3.76 |  | +$19.67 | +$30.09 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 473 | 430 | +$4.56 | 381 | +$1.87 |  | +$9.26 | +$19.53 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 473 | 444 | +$2.52 | 381 | +$1.80 |  | +$1.11 | +$10.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 473 | 340 | +$1.73 | 381 | +$1.86 |  | -$5.07 | +$4.53 |
| SL 5m, 3 min left, fav 90-97c, no stop | 365 | 348 | +$9.32 | 319 | +$9.35 |  | +$40.58 | +$44.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 361 | 250 | +$1.06 | 317 | +$1.08 |  | +$0.65 | +$3.66 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 361 | 295 | +$3.40 | 317 | +$2.89 |  | +$2.07 | +$13.81 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 361 | 341 | +$7.96 | 317 | +$9.15 |  | +$35.76 | +$38.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 361 | 287 | +$3.83 | 317 | +$3.74 |  | +$9.29 | +$16.19 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 361 | 320 | +$4.48 | 317 | +$5.71 |  | +$7.16 | +$19.04 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 361 | 343 | +$8.87 | 317 | +$8.83 |  | +$37.56 | +$42.54 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 361 | 250 | +$1.06 | 317 | +$1.08 |  | +$0.65 | +$3.66 |
| SL 15m, 3 min left, fav 90-97c, no stop | 137 | 126 | -$1.94 | 116 | -$2.42 |  | -$12.54 | -$10.23 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 137 | 96 | +$0.84 | 116 | -$0.16 |  | +$0.51 | +$1.82 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 137 | 110 | -$0.07 | 116 | -$1.16 |  | +$0.76 | -$1.48 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 137 | 126 | +$0.33 | 116 | -$0.23 |  | -$1.52 | +$1.02 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 137 | 107 | -$0.78 | 116 | -$1.58 |  | -$6.09 | -$6.14 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 137 | 118 | -$1.21 | 116 | -$1.86 |  | -$4.27 | -$6.59 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 137 | 126 | -$0.85 | 116 | -$1.44 |  | -$7.11 | -$4.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 137 | 96 | +$0.84 | 116 | -$0.16 |  | +$0.51 | +$1.82 |
| SL 15m, 5 min left, fav 90-97c, no stop | 149 | 142 | +$2.98 | 137 | +$2.96 |  | +$8.65 | +$13.60 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 148 | 102 | +$1.33 | 136 | +$0.42 |  | +$4.09 | +$5.07 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 148 | 123 | +$2.04 | 136 | +$1.98 |  | +$5.88 | +$10.60 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 148 | 139 | +$2.59 | 136 | +$2.50 |  | +$6.02 | +$11.49 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 148 | 118 | +$2.13 | 136 | +$2.13 |  | +$5.03 | +$9.32 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 148 | 134 | +$3.44 | 136 | +$2.98 |  | +$10.33 | +$15.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 148 | 139 | +$2.54 | 136 | +$2.37 |  | +$5.67 | +$11.23 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 148 | 102 | +$1.33 | 136 | +$0.42 |  | +$4.09 | +$5.07 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4754 | 2311 | -$431.65 |
| rest: favorite 70-90c | 2617 | 1838 | -$161.75 |
| rest: 3c under model | 4655 | 2211 | -$428.58 |
| rest: 15m at best bid | 1634 | 816 | -$78.15 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 20176 | $97929.90 | -$7629.90 | 84320 | 101c |
| pair bot: bid and 2c under | 33587 | $166421.70 | -$12911.70 | 145400 | 103c |
| pair bot: tight balance | 16575 | $83730.40 | -$6100.40 | 73650 | 104c |
| pair bot: all window, no balancing | 105928 | $458152.30 | -$40752.30 | 404730 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 16 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.35 | 181 | +$2.85 | 138 | +$6.49 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.15 | 180 | +$2.06 | 137 | +$7.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.83 | 180 | +$2.26 | 137 | +$6.58 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.76 | 133 | +$5.52 | 107 | +$3.24 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$5.71 | 180 | +$0.22 | 137 | +$5.48 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.76 | 175 | +$2.31 | 206 | +$1.45 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$3.74 | 180 | +$1.62 | 137 | +$2.12 | holding up |
| JUMP, hold to end [No] | +$3.37 | 310 | -$2.84 | 334 | +$6.22 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.98 | 68 | +$0.24 | 68 | +$2.75 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.96 | 69 | -$0.43 | 68 | +$3.39 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.89 | 180 | +$1.21 | 137 | +$1.68 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.85 | 17 | +$0.99 | 25 | +$1.86 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.50 | 68 | -$0.89 | 68 | +$3.39 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.37 | 68 | -$1.02 | 68 | +$3.39 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.13 | 68 | +$0.05 | 68 | +$2.08 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.98 | 68 | -$0.36 | 68 | +$2.34 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.87 | 175 | +$1.06 | 206 | +$0.81 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.86 | 175 | +$0.91 | 206 | +$0.95 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.86 | 175 | +$0.91 | 206 | +$0.95 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.80 | 175 | -$2.01 | 206 | +$3.81 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.53 | 175 | -$2.37 | 208 | +$3.90 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.45 | 175 | +$0.55 | 206 | +$0.90 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.31 | 19 | +$0.35 | 16 | +$0.96 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.08 | 180 | +$1.14 | 137 | -$0.06 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.08 | 180 | +$1.14 | 137 | -$0.06 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.49 | 175 | -$1.74 | 206 | +$2.23 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.42 | 68 | -$0.18 | 68 | +$0.60 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.42 | 68 | -$0.18 | 68 | +$0.60 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.13 | 32 | +$2.70 | 36 | -$2.57 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.16 | 46 | +$0.99 | 70 | -$1.15 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.16 | 46 | +$0.99 | 70 | -$1.15 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.23 | 46 | +$1.57 | 70 | -$1.80 | losing |
| 5m underdog, 2 min left, 25-40c | -$0.86 | 65 | +$7.87 | 62 | -$8.74 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.16 | 46 | +$0.33 | 70 | -$1.50 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.35 | 27 | +$2.22 | 24 | -$3.58 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.44 | 46 | +$1.44 | 70 | -$2.88 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.58 | 46 | +$0.36 | 70 | -$1.94 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.86 | 46 | +$0.95 | 70 | -$2.81 | losing |
| JUMP, sell +50% / -50% [No] | -$2.03 | 309 | -$8.50 | 332 | +$6.48 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.42 | 46 | +$1.39 | 70 | -$3.81 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.65 | 57 | -$3.74 | 49 | +$0.08 | losing |
| near close underdog 5m | -$6.40 | 4 | -$4.27 | 2 | -$2.13 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$7.71 | 309 | -$5.10 | 332 | -$2.61 | losing |
| 15m momentum, 11 min left | -$10.44 | 266 | +$3.12 | 256 | -$13.56 | losing |
| stream copy: lock at 92%+ | -$18.76 | 1051 | -$20.08 | 1007 | +$1.32 | losing |
| JUMP, sell +50% / -50% [Both] | -$22.60 | 539 | -$24.29 | 566 | +$1.68 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$23.03 | 48 | -$20.93 | 54 | -$2.10 | losing |
| 15m fade, 1 min left | -$27.05 | 20 | -$13.03 | 26 | -$14.02 | losing |
| JUMP, sell when bid beats model [Both] | -$27.14 | 539 | -$20.55 | 566 | -$6.60 | losing |
| JUMP, hold to end [Both] | -$27.49 | 540 | -$18.81 | 571 | -$8.68 | losing |
| stream copy: 92%+ or call at 1:00 | -$29.22 | 1213 | -$21.29 | 1196 | -$7.93 | losing |
| JUMP, sell when bid beats model [Up] | -$30.56 | 299 | -$22.08 | 297 | -$8.47 | losing |
| JUMP, sell +50% / -50% [Up] | -$31.39 | 299 | -$21.55 | 297 | -$9.85 | losing |
| JUMP, hold to end [Up] | -$44.64 | 299 | -$22.15 | 301 | -$22.49 | losing |
| JUMP any second, sell when bid beats model [No] | -$49.30 | 815 | -$20.03 | 788 | -$29.28 | losing |
| JUMP any second, sell when bid beats model [Up] | -$85.24 | 809 | -$45.87 | 801 | -$39.37 | losing |
| JUMP any second, sell when bid beats model [Both] | -$87.46 | 1155 | -$46.46 | 1149 | -$41.00 | losing |
| 5m buy the 15c dip, sell +10% | -$349.59 | 955 | -$192.50 | 953 | -$157.09 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 488 | 323 | +$21.39 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 359 | 241 | +$9.20 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 479 | 320 | +$20.05 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 352 | 241 | +$14.13 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 443 | 315 | +$36.29 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 328 | 236 | +$24.21 | -$12.52 | -$1.62 |
