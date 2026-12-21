# Paper results

Updated 2026-12-21 05:43 UTC. 2748 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 7 | 0 | -$7.14 | 5 | -$5.33 |  | -$7.14 | -$7.14 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 74 | 69 | +$0.79 | 58 | +$0.41 |  | +$5.34 | +$3.55 |
| 15m, 3 min left, 90-95c, BTC $50+ | 58 | 53 | -$0.64 | 43 | -$0.93 |  | +$3.15 | -$3.37 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 44 | 41 | +$2.11 | 31 | +$0.72 |  | +$8.35 | +$8.95 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 120 | 82 | +$2.48 | 82 | -$0.20 |  | -$6.41 | +$9.21 |
| 5m underdog, 2 min left, 25-40c | 163 | 49 | +$5.54 | 99 | -$0.27 |  | +$9.49 | +$35.56 |
| 5m volatility gap 3 sigma, 4 min left | 48 | 46 | +$3.23 | 37 | +$3.27 |  | +$17.43 | +$18.74 |
| 15m momentum, 11 min left | 526 | 320 | +$2.26 | 440 | -$14.00 |  | +$5.15 | -$3.00 |
| 15m fade, 1 min left | 53 | 22 | -$20.58 | 39 | -$25.44 |  | -$35.44 | -$49.92 |
| 15m BTC-only model, 2 min left, 12c edge | 119 | 31 | -$23.28 | 87 | -$31.76 |  | -$39.02 | -$52.36 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 269 | 240 | +$10.78 | 208 | +$5.95 |  | +$39.97 | +$53.09 |
| 5m buy the 15c dip, sell +10% | 1875 | 1355 | -$228.11 | 1606 | -$288.04 |  | -$618.82 | -$946.92 |
| JUMP, sell when bid beats model [Up] | 700 | 453 | -$32.40 | 498 | -$27.70 | -$88.34 | -$87.69 | -$129.58 |
| JUMP, sell when bid beats model [No] | 750 | 475 | +$6.54 | 534 | -$5.36 | +$25.11 | +$16.50 | +$34.09 |
| JUMP, sell when bid beats model [Both] | 1242 | 808 | -$22.03 | 920 | -$22.14 | -$54.51 | -$82.32 | -$89.57 |
| JUMP, sell +50% / -50% [Up] | 700 | 480 | -$21.45 | 498 | -$26.74 | -$72.21 | -$32.57 | -$76.54 |
| JUMP, sell +50% / -50% [No] | 750 | 555 | +$4.33 | 534 | -$2.43 | +$12.84 | +$27.63 | +$19.63 |
| JUMP, sell +50% / -50% [Both] | 1242 | 901 | -$11.58 | 920 | -$18.68 | -$50.42 | +$4.55 | -$41.02 |
| JUMP, hold to end [Up] | 704 | 534 | -$39.01 | 501 | -$33.08 | -$119.94 | -$129.82 | -$171.14 |
| JUMP, hold to end [No] | 753 | 605 | -$0.60 | 536 | -$1.85 | +$31.57 | +$23.64 | -$10.88 |
| JUMP, hold to end [Both] | 1247 | 998 | -$19.64 | 924 | -$22.16 | -$50.91 | -$42.59 | -$85.77 |
| JUMP any second, sell when bid beats model [Up] | 1359 | 720 | -$50.81 | 1352 | -$78.50 | -$82.02 | -$118.48 | -$187.95 |
| JUMP any second, sell when bid beats model [No] | 1359 | 633 | -$4.50 | 1352 | -$41.19 | +$8.25 | -$25.99 | -$18.69 |
| JUMP any second, sell when bid beats model [Both] | 1942 | 1048 | -$44.45 | 1934 | -$80.62 | -$53.53 | -$139.40 | -$171.54 |
| stream copy: lock at 92%+ | 1739 | 1604 | -$11.72 | 1729 | -$14.36 |  | -$42.62 | -$56.06 |
| stream copy: 92%+ or call at 1:00 | 2043 | 1817 | -$21.57 | 2026 | -$25.73 |  | -$43.51 | -$90.96 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 389 | 368 | +$4.54 | 310 | +$2.37 |  | +$16.28 | +$21.29 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 388 | 280 | +$1.66 | 309 | +$1.75 |  | -$3.93 | +$3.97 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 388 | 326 | +$3.52 | 309 | +$1.16 |  | +$9.89 | +$15.37 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 388 | 365 | +$4.17 | 309 | +$1.94 |  | +$12.32 | +$19.15 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 388 | 339 | +$6.37 | 309 | +$3.51 |  | +$22.66 | +$29.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 388 | 358 | +$6.82 | 309 | +$3.41 |  | +$21.67 | +$31.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 388 | 367 | +$4.97 | 309 | +$2.70 |  | +$18.08 | +$23.46 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 388 | 280 | +$1.63 | 309 | +$1.75 |  | -$4.10 | +$3.80 |
| SL 5m, 3 min left, fav 90-97c, no stop | 323 | 307 | +$7.18 | 283 | +$7.72 |  | +$31.29 | +$34.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 319 | 217 | +$0.30 | 281 | +$0.90 |  | -$0.68 | +$0.68 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 319 | 259 | +$2.50 | 281 | +$2.18 |  | -$0.92 | +$9.55 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 319 | 300 | +$5.70 | 281 | +$7.47 |  | +$25.84 | +$27.31 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 319 | 250 | +$2.10 | 281 | +$2.37 |  | +$3.52 | +$8.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 319 | 282 | +$3.22 | 281 | +$4.44 |  | +$3.65 | +$13.04 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 319 | 302 | +$6.74 | 281 | +$7.21 |  | +$28.27 | +$31.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 319 | 217 | +$0.30 | 281 | +$0.90 |  | -$0.68 | +$0.68 |
| SL 15m, 3 min left, fav 90-97c, no stop | 113 | 104 | -$1.36 | 95 | -$1.78 |  | -$7.82 | -$7.11 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 113 | 79 | +$0.89 | 95 | +$0.24 |  | +$1.63 | +$2.48 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 113 | 92 | +$0.94 | 95 | -$0.26 |  | +$3.81 | +$3.73 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 113 | 104 | +$0.44 | 95 | -$0.13 |  | +$0.89 | +$1.82 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 113 | 88 | +$0.18 | 95 | -$0.84 |  | -$2.15 | -$0.95 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 113 | 97 | -$0.51 | 95 | -$0.95 |  | -$1.04 | -$2.78 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 113 | 104 | -$0.80 | 95 | -$1.35 |  | -$5.02 | -$4.32 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 113 | 79 | +$0.89 | 95 | +$0.24 |  | +$1.63 | +$2.48 |
| SL 15m, 5 min left, fav 90-97c, no stop | 126 | 120 | +$2.54 | 116 | +$1.67 |  | +$7.01 | +$11.42 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 125 | 86 | +$1.19 | 115 | +$0.89 |  | +$4.41 | +$4.72 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 125 | 103 | +$2.07 | 115 | +$1.82 |  | +$7.76 | +$10.98 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 125 | 117 | +$2.15 | 115 | +$1.20 |  | +$4.37 | +$9.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 125 | 98 | +$2.68 | 115 | +$1.81 |  | +$9.50 | +$12.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 125 | 113 | +$3.35 | 115 | +$2.52 |  | +$11.05 | +$15.02 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 125 | 117 | +$2.09 | 115 | +$1.08 |  | +$4.03 | +$9.05 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 125 | 86 | +$1.19 | 115 | +$0.89 |  | +$4.41 | +$4.72 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3996 | 1939 | -$395.58 |
| rest: favorite 70-90c | 2203 | 1559 | -$121.62 |
| rest: 3c under model | 3909 | 1852 | -$393.31 |
| rest: 15m at best bid | 1374 | 686 | -$63.51 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 16855 | $81678.40 | -$6638.40 | 70250 | 101c |
| pair bot: bid and 2c under | 27965 | $138506.20 | -$11156.20 | 120890 | 103c |
| pair bot: tight balance | 13818 | $69807.10 | -$5197.10 | 61350 | 104c |
| pair bot: all window, no balancing | 88510 | $382948.50 | -$34248.50 | 337540 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 10 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$7.72 | 151 | +$0.51 | 132 | +$7.21 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.47 | 151 | -$0.22 | 130 | +$7.69 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.21 | 151 | -$0.02 | 130 | +$7.22 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.95 | 109 | +$4.23 | 99 | +$1.72 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$4.44 | 151 | -$0.68 | 130 | +$5.11 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.51 | 150 | +$1.07 | 159 | +$2.44 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.41 | 150 | +$0.18 | 159 | +$3.24 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.27 | 14 | +$0.69 | 23 | +$2.58 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.70 | 150 | -$2.69 | 159 | +$5.40 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.52 | 58 | +$0.22 | 57 | +$2.31 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.37 | 150 | -$3.05 | 160 | +$5.42 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.37 | 151 | +$1.40 | 130 | +$0.97 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.18 | 151 | +$0.58 | 130 | +$1.60 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.94 | 150 | -$2.42 | 159 | +$4.36 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.82 | 58 | -$0.37 | 57 | +$2.19 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.81 | 58 | -$0.19 | 57 | +$2.00 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.75 | 150 | +$0.48 | 159 | +$1.27 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.75 | 150 | +$0.48 | 159 | +$1.27 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$1.67 | 59 | -$0.02 | 57 | +$1.69 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$1.20 | 58 | -$0.48 | 57 | +$1.69 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.16 | 150 | -$0.21 | 159 | +$1.37 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.08 | 58 | -$0.61 | 57 | +$1.69 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.90 | 151 | +$1.10 | 130 | -$0.20 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.90 | 151 | +$1.10 | 130 | -$0.20 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.89 | 58 | -$0.43 | 57 | +$1.31 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.89 | 58 | -$0.43 | 57 | +$1.31 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.72 | 18 | +$1.36 | 13 | -$0.65 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.41 | 30 | +$2.49 | 28 | -$2.08 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.24 | 40 | +$0.89 | 55 | -$0.66 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.24 | 40 | +$0.89 | 55 | -$0.66 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.13 | 40 | +$2.09 | 55 | -$2.22 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.20 | 48 | -$0.78 | 34 | +$0.58 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.26 | 40 | +$0.55 | 55 | -$0.81 | losing |
| 5m underdog, 2 min left, 25-40c | -$0.27 | 59 | +$10.33 | 40 | -$10.60 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.84 | 40 | +$0.78 | 55 | -$1.62 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.93 | 25 | +$2.01 | 18 | -$2.95 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.95 | 40 | +$1.16 | 55 | -$2.11 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.35 | 40 | +$2.02 | 55 | -$3.37 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.78 | 40 | +$1.98 | 55 | -$3.77 | losing |
| JUMP, hold to end [No] | -$1.85 | 249 | +$1.08 | 287 | -$2.93 | losing |
| JUMP, sell +50% / -50% [No] | -$2.43 | 248 | -$3.45 | 286 | +$1.02 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$5.36 | 248 | -$3.75 | 286 | -$1.61 | losing |
| 15m momentum, 11 min left | -$14.00 | 211 | -$1.20 | 229 | -$12.80 | losing |
| stream copy: lock at 92%+ | -$14.36 | 882 | -$14.69 | 847 | +$0.33 | losing |
| JUMP, sell +50% / -50% [Both] | -$18.68 | 435 | -$17.72 | 485 | -$0.96 | losing |
| JUMP, sell when bid beats model [Both] | -$22.14 | 435 | -$14.76 | 485 | -$7.38 | losing |
| JUMP, hold to end [Both] | -$22.16 | 436 | -$14.31 | 488 | -$7.85 | losing |
| 15m fade, 1 min left | -$25.44 | 16 | -$9.91 | 23 | -$15.53 | losing |
| stream copy: 92%+ or call at 1:00 | -$25.73 | 1011 | -$19.63 | 1015 | -$6.09 | losing |
| JUMP, sell +50% / -50% [Up] | -$26.74 | 242 | -$20.17 | 256 | -$6.57 | losing |
| JUMP, sell when bid beats model [Up] | -$27.70 | 242 | -$18.01 | 256 | -$9.69 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$31.76 | 41 | -$21.96 | 46 | -$9.80 | losing |
| JUMP, hold to end [Up] | -$33.08 | 242 | -$21.19 | 259 | -$11.88 | losing |
| JUMP any second, sell when bid beats model [No] | -$41.19 | 676 | -$14.25 | 676 | -$26.94 | losing |
| JUMP any second, sell when bid beats model [Up] | -$78.50 | 671 | -$43.80 | 681 | -$34.69 | losing |
| JUMP any second, sell when bid beats model [Both] | -$80.62 | 960 | -$38.74 | 974 | -$41.88 | losing |
| 5m buy the 15c dip, sell +10% | -$288.04 | 795 | -$161.26 | 811 | -$126.78 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 415 | 279 | +$19.63 | -$16.54 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 300 | 204 | +$7.13 | -$14.62 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 409 | 278 | +$20.60 | -$15.34 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 294 | 205 | +$14.72 | -$13.58 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 387 | 275 | +$29.16 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 282 | 202 | +$17.59 | -$12.52 | -$1.62 |
