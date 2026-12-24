# Paper results

Updated 2026-12-24 14:09 UTC. 4006 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 11 | 0 | -$11.21 | 8 | -$8.53 |  | -$11.21 | -$11.21 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 96 | 90 | +$1.63 | 80 | +$1.22 |  | +$8.29 | +$7.63 |
| 15m, 3 min left, 90-95c, BTC $50+ | 70 | 64 | -$0.68 | 55 | -$0.97 |  | +$1.61 | -$3.75 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 65 | 60 | +$2.77 | 47 | +$0.70 |  | +$9.87 | +$11.90 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 197 | 132 | -$1.87 | 130 | -$4.48 |  | -$12.40 | -$13.35 |
| 5m underdog, 2 min left, 25-40c | 238 | 71 | +$1.29 | 151 | -$10.45 |  | -$3.81 | +$24.83 |
| 5m volatility gap 3 sigma, 4 min left | 66 | 63 | +$4.77 | 50 | +$3.86 |  | +$23.88 | +$26.34 |
| 15m momentum, 11 min left | 762 | 469 | +$10.10 | 640 | -$8.18 |  | -$1.50 | +$5.76 |
| 15m fade, 1 min left | 76 | 32 | -$30.52 | 56 | -$31.31 |  | -$58.19 | -$88.07 |
| 15m BTC-only model, 2 min left, 12c edge | 171 | 43 | -$39.31 | 130 | -$42.82 |  | -$59.86 | -$77.25 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 368 | 329 | +$15.73 | 287 | +$10.06 |  | +$54.34 | +$76.65 |
| 5m buy the 15c dip, sell +10% | 2735 | 1982 | -$312.82 | 2340 | -$427.69 |  | -$881.36 | -$1346.15 |
| JUMP, sell when bid beats model [Up] | 1049 | 718 | -$20.14 | 729 | -$20.77 | -$58.43 | -$65.47 | -$87.82 |
| JUMP, sell when bid beats model [No] | 1052 | 668 | +$3.24 | 758 | -$13.95 | +$23.36 | +$17.89 | +$23.87 |
| JUMP, sell when bid beats model [Both] | 1819 | 1217 | -$17.95 | 1341 | -$25.93 | -$38.01 | -$64.22 | -$73.98 |
| JUMP, sell +50% / -50% [Up] | 1049 | 752 | -$11.39 | 729 | -$24.50 | -$55.96 | -$8.87 | -$35.82 |
| JUMP, sell +50% / -50% [No] | 1052 | 777 | +$3.38 | 758 | -$8.44 | +$19.55 | +$30.62 | +$22.94 |
| JUMP, sell +50% / -50% [Both] | 1819 | 1343 | -$3.48 | 1341 | -$23.60 | -$33.82 | +$39.79 | -$2.19 |
| JUMP, hold to end [Up] | 1055 | 820 | -$41.28 | 734 | -$37.06 | -$130.68 | -$172.62 | -$193.84 |
| JUMP, hold to end [No] | 1058 | 854 | +$4.39 | 761 | -$1.12 | +$45.46 | +$44.33 | +$18.28 |
| JUMP, hold to end [Both] | 1828 | 1476 | -$20.39 | 1348 | -$29.59 | -$61.41 | -$30.13 | -$81.35 |
| JUMP any second, sell when bid beats model [Up] | 1986 | 1095 | -$25.48 | 1977 | -$66.55 | -$42.45 | -$72.96 | -$81.25 |
| JUMP any second, sell when bid beats model [No] | 1947 | 896 | -$25.15 | 1935 | -$74.25 | -$15.55 | -$72.56 | -$79.69 |
| JUMP any second, sell when bid beats model [Both] | 2835 | 1552 | -$38.39 | 2824 | -$87.72 | -$36.93 | -$142.27 | -$150.41 |
| stream copy: lock at 92%+ | 2548 | 2355 | -$11.60 | 2535 | -$16.21 |  | -$33.04 | -$53.46 |
| stream copy: 92%+ or call at 1:00 | 2982 | 2664 | -$23.26 | 2955 | -$22.91 |  | -$49.09 | -$97.74 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 569 | 533 | +$1.03 | 455 | +$1.28 |  | -$7.85 | +$2.68 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 567 | 405 | +$1.76 | 453 | +$1.50 |  | -$3.78 | +$4.39 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 567 | 470 | +$3.10 | 453 | +$1.15 |  | +$6.61 | +$12.46 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 567 | 528 | +$0.38 | 453 | +$0.33 |  | -$12.46 | -$1.02 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 567 | 487 | +$6.42 | 453 | +$3.53 |  | +$17.89 | +$28.63 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 567 | 513 | +$4.06 | 453 | +$2.26 |  | +$7.63 | +$18.14 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 567 | 531 | +$1.41 | 453 | +$1.55 |  | -$6.30 | +$4.60 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 567 | 405 | +$1.73 | 453 | +$1.50 |  | -$3.95 | +$4.22 |
| SL 5m, 3 min left, fav 90-97c, no stop | 456 | 435 | +$11.80 | 396 | +$11.94 |  | +$53.13 | +$56.81 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 452 | 318 | +$2.50 | 394 | +$2.35 |  | +$3.74 | +$9.26 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 452 | 376 | +$6.54 | 394 | +$5.46 |  | +$15.96 | +$28.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 452 | 428 | +$10.69 | 394 | +$11.92 |  | +$49.57 | +$51.82 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 452 | 367 | +$6.64 | 394 | +$6.30 |  | +$20.13 | +$29.52 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 452 | 405 | +$8.26 | 394 | +$9.24 |  | +$24.36 | +$37.37 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 452 | 430 | +$11.35 | 394 | +$11.43 |  | +$50.10 | +$54.51 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 452 | 318 | +$2.50 | 394 | +$2.35 |  | +$3.74 | +$9.26 |
| SL 15m, 3 min left, fav 90-97c, no stop | 166 | 154 | -$1.11 | 142 | -$1.73 |  | -$9.15 | -$6.20 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 166 | 117 | +$1.25 | 142 | +$0.34 |  | +$1.09 | +$3.31 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 166 | 135 | +$0.42 | 142 | -$0.97 |  | +$1.01 | +$0.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 166 | 154 | +$1.27 | 142 | +$0.53 |  | +$2.43 | +$5.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 166 | 132 | -$0.33 | 142 | -$1.33 |  | -$5.89 | -$4.27 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 166 | 144 | -$1.06 | 142 | -$1.75 |  | -$4.29 | -$6.17 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 166 | 154 | -$0.02 | 142 | -$0.75 |  | -$3.72 | -$0.77 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 166 | 117 | +$1.25 | 142 | +$0.34 |  | +$1.09 | +$3.31 |
| SL 15m, 5 min left, fav 90-97c, no stop | 186 | 178 | +$4.65 | 169 | +$4.10 |  | +$16.32 | +$21.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 185 | 131 | +$2.38 | 168 | +$1.17 |  | +$6.99 | +$9.82 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 185 | 155 | +$2.98 | 168 | +$2.40 |  | +$8.73 | +$15.16 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 185 | 174 | +$4.12 | 168 | +$3.46 |  | +$12.14 | +$18.95 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 185 | 148 | +$2.45 | 168 | +$2.32 |  | +$5.07 | +$10.55 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 185 | 167 | +$4.05 | 168 | +$3.53 |  | +$13.05 | +$18.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 185 | 174 | +$3.97 | 168 | +$2.99 |  | +$11.35 | +$18.25 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 185 | 131 | +$2.38 | 168 | +$1.17 |  | +$6.99 | +$9.82 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5840 | 2842 | -$514.65 |
| rest: favorite 70-90c | 3192 | 2258 | -$179.76 |
| rest: 3c under model | 5713 | 2714 | -$529.84 |
| rest: 15m at best bid | 2004 | 1001 | -$93.04 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 24738 | $119946.10 | -$9376.10 | 103230 | 101c |
| pair bot: bid and 2c under | 41137 | $203660.20 | -$15810.20 | 178180 | 103c |
| pair bot: tight balance | 20271 | $102368.10 | -$7508.10 | 90040 | 104c |
| pair bot: all window, no balancing | 129327 | $558206.70 | -$51046.70 | 492070 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 15 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.94 | 222 | +$4.97 | 174 | +$6.97 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.92 | 221 | +$4.60 | 173 | +$7.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.43 | 221 | +$4.41 | 173 | +$7.02 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.06 | 165 | +$5.88 | 122 | +$4.18 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.24 | 221 | +$1.12 | 173 | +$8.12 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.30 | 221 | +$1.27 | 173 | +$5.03 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$5.46 | 221 | +$1.23 | 173 | +$4.23 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$4.10 | 82 | -$0.62 | 87 | +$4.72 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.86 | 26 | +$1.85 | 24 | +$2.01 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.53 | 81 | +$0.24 | 87 | +$3.29 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.53 | 222 | +$3.60 | 231 | -$0.07 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.46 | 81 | -$1.08 | 87 | +$4.54 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.99 | 81 | -$1.21 | 87 | +$4.19 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.40 | 81 | -$0.46 | 87 | +$2.86 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.35 | 221 | +$0.13 | 173 | +$2.22 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.35 | 221 | +$0.13 | 173 | +$2.22 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.32 | 81 | -$0.15 | 87 | +$2.47 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.26 | 222 | +$3.10 | 231 | -$0.84 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.55 | 222 | +$0.61 | 231 | +$0.94 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.50 | 222 | +$1.26 | 231 | +$0.25 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.50 | 222 | +$1.26 | 231 | +$0.25 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.28 | 223 | +$0.29 | 232 | +$0.99 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.22 | 39 | +$3.26 | 41 | -$2.04 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.17 | 81 | -$0.24 | 87 | +$1.41 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.17 | 81 | -$0.24 | 87 | +$1.41 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.15 | 222 | +$1.27 | 231 | -$0.11 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.70 | 23 | -$0.29 | 24 | +$0.99 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.53 | 62 | +$0.65 | 80 | -$0.12 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.34 | 62 | +$0.81 | 80 | -$0.47 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.34 | 62 | +$0.81 | 80 | -$0.47 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.33 | 222 | +$0.88 | 231 | -$0.55 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.75 | 62 | +$0.41 | 80 | -$1.16 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.97 | 33 | +$2.68 | 22 | -$3.65 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.97 | 62 | -$0.19 | 80 | -$0.79 | losing |
| JUMP, hold to end [No] | -$1.12 | 373 | -$2.27 | 388 | +$1.15 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.33 | 62 | -$0.65 | 80 | -$0.68 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.73 | 62 | +$0.22 | 80 | -$1.95 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.75 | 62 | -$0.34 | 80 | -$1.41 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.48 | 65 | -$2.24 | 65 | -$2.24 | losing |
| 15m momentum, 11 min left | -$8.18 | 323 | -$7.68 | 317 | -$0.50 | losing |
| JUMP, sell +50% / -50% [No] | -$8.44 | 372 | -$7.48 | 386 | -$0.96 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| 5m underdog, 2 min left, 25-40c | -$10.45 | 76 | +$3.74 | 75 | -$14.19 | losing |
| JUMP, sell when bid beats model [No] | -$13.95 | 372 | -$2.17 | 386 | -$11.78 | losing |
| stream copy: lock at 92%+ | -$16.21 | 1294 | -$11.07 | 1241 | -$5.14 | losing |
| JUMP, sell when bid beats model [Up] | -$20.77 | 359 | -$23.50 | 370 | +$2.73 | losing |
| stream copy: 92%+ or call at 1:00 | -$22.91 | 1484 | -$8.90 | 1471 | -$14.01 | losing |
| JUMP, sell +50% / -50% [Both] | -$23.60 | 650 | -$23.38 | 691 | -$0.21 | losing |
| JUMP, sell +50% / -50% [Up] | -$24.50 | 359 | -$23.93 | 370 | -$0.57 | losing |
| JUMP, sell when bid beats model [Both] | -$25.93 | 650 | -$19.08 | 691 | -$6.85 | losing |
| JUMP, hold to end [Both] | -$29.59 | 651 | -$21.35 | 697 | -$8.24 | losing |
| 15m fade, 1 min left | -$31.31 | 27 | -$20.48 | 29 | -$10.83 | losing |
| JUMP, hold to end [Up] | -$37.06 | 359 | -$28.47 | 375 | -$8.58 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$42.82 | 58 | -$16.61 | 72 | -$26.21 | losing |
| JUMP any second, sell when bid beats model [Up] | -$66.55 | 993 | -$50.27 | 984 | -$16.28 | losing |
| JUMP any second, sell when bid beats model [No] | -$74.25 | 981 | -$19.03 | 954 | -$55.22 | losing |
| JUMP any second, sell when bid beats model [Both] | -$87.72 | 1413 | -$46.35 | 1411 | -$41.37 | losing |
| 5m buy the 15c dip, sell +10% | -$427.69 | 1161 | -$218.80 | 1179 | -$208.90 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 585 | 387 | +$20.59 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 428 | 285 | +$1.48 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 575 | 384 | +$20.25 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 420 | 285 | +$7.46 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 537 | 379 | +$38.81 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 394 | 280 | +$19.91 | -$14.90 | -$1.62 |
