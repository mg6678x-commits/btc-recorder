# Paper results

Updated 2026-12-22 19:55 UTC. 3331 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 85 | 79 | +$0.64 | 69 | +$0.27 |  | +$3.34 | +$2.68 |
| 15m, 3 min left, 90-95c, BTC $50+ | 67 | 61 | -$0.93 | 52 | -$1.21 |  | +$0.38 | -$4.97 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 49 | 46 | +$2.79 | 35 | +$1.31 |  | +$11.78 | +$12.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 160 | 106 | -$3.09 | 106 | -$3.65 |  | -$20.17 | -$17.57 |
| 5m underdog, 2 min left, 25-40c | 205 | 62 | +$6.36 | 131 | -$2.04 |  | +$9.37 | +$34.56 |
| 5m volatility gap 3 sigma, 4 min left | 56 | 53 | +$3.26 | 43 | +$3.09 |  | +$16.37 | +$18.79 |
| 15m momentum, 11 min left | 634 | 389 | +$8.93 | 535 | -$7.43 |  | +$7.21 | +$17.96 |
| 15m fade, 1 min left | 66 | 29 | -$25.18 | 47 | -$27.04 |  | -$48.85 | -$68.32 |
| 15m BTC-only model, 2 min left, 12c edge | 143 | 39 | -$19.52 | 104 | -$25.09 |  | -$38.98 | -$55.35 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 309 | 276 | +$12.88 | 243 | +$8.43 |  | +$45.92 | +$63.09 |
| 5m buy the 15c dip, sell +10% | 2276 | 1663 | -$253.82 | 1943 | -$352.49 |  | -$721.84 | -$1074.72 |
| JUMP, sell when bid beats model [Up] | 855 | 565 | -$28.62 | 604 | -$28.49 | -$87.38 | -$85.22 | -$122.73 |
| JUMP, sell when bid beats model [No] | 904 | 574 | +$5.91 | 647 | -$8.11 | +$25.47 | +$24.02 | +$35.74 |
| JUMP, sell when bid beats model [Both] | 1514 | 994 | -$21.75 | 1119 | -$25.47 | -$55.00 | -$75.97 | -$87.49 |
| JUMP, sell +50% / -50% [Up] | 855 | 596 | -$19.43 | 604 | -$29.41 | -$78.24 | -$27.60 | -$70.82 |
| JUMP, sell +50% / -50% [No] | 904 | 670 | +$6.43 | 647 | -$3.69 | +$21.30 | +$35.94 | +$35.11 |
| JUMP, sell +50% / -50% [Both] | 1514 | 1106 | -$7.38 | 1119 | -$22.29 | -$45.74 | +$24.46 | -$22.10 |
| JUMP, hold to end [Up] | 860 | 656 | -$44.25 | 608 | -$42.57 | -$141.36 | -$160.92 | -$203.57 |
| JUMP, hold to end [No] | 910 | 735 | +$4.02 | 650 | +$0.67 | +$36.45 | +$51.05 | +$16.45 |
| JUMP, hold to end [Both] | 1522 | 1219 | -$23.76 | 1125 | -$28.12 | -$73.18 | -$44.02 | -$102.97 |
| JUMP any second, sell when bid beats model [Up] | 1650 | 882 | -$49.60 | 1641 | -$84.19 | -$78.04 | -$109.03 | -$162.91 |
| JUMP any second, sell when bid beats model [No] | 1642 | 761 | -$9.29 | 1633 | -$51.60 | +$6.80 | -$41.98 | -$34.06 |
| JUMP any second, sell when bid beats model [Both] | 2360 | 1276 | -$46.81 | 2350 | -$89.44 | -$44.11 | -$137.38 | -$164.38 |
| stream copy: lock at 92%+ | 2112 | 1945 | -$17.53 | 2100 | -$20.96 |  | -$55.90 | -$82.16 |
| stream copy: 92%+ or call at 1:00 | 2477 | 2205 | -$27.33 | 2457 | -$29.08 |  | -$63.21 | -$115.48 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 482 | 452 | +$1.68 | 390 | +$1.10 |  | -$3.56 | +$6.19 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 480 | 345 | +$2.01 | 388 | +$1.91 |  | -$4.98 | +$5.76 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 480 | 399 | +$3.19 | 388 | +$1.31 |  | +$5.96 | +$12.84 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 480 | 447 | +$0.89 | 388 | +$0.06 |  | -$8.62 | +$1.81 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 480 | 415 | +$6.34 | 388 | +$3.47 |  | +$17.29 | +$28.30 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 480 | 435 | +$4.23 | 388 | +$1.57 |  | +$6.89 | +$17.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 480 | 450 | +$2.06 | 388 | +$1.37 |  | -$2.02 | +$8.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 480 | 345 | +$1.98 | 388 | +$1.91 |  | -$5.14 | +$5.60 |
| SL 5m, 3 min left, fav 90-97c, no stop | 371 | 354 | +$9.76 | 324 | +$9.73 |  | +$42.80 | +$47.05 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 367 | 256 | +$1.51 | 322 | +$1.47 |  | +$2.87 | +$5.88 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 367 | 301 | +$3.84 | 322 | +$3.27 |  | +$4.29 | +$16.03 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 367 | 347 | +$8.41 | 322 | +$9.54 |  | +$37.98 | +$40.79 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 367 | 293 | +$4.28 | 322 | +$4.13 |  | +$11.51 | +$18.41 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 367 | 326 | +$4.92 | 322 | +$6.09 |  | +$9.38 | +$21.26 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 367 | 349 | +$9.32 | 322 | +$9.22 |  | +$39.78 | +$44.76 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 367 | 256 | +$1.51 | 322 | +$1.47 |  | +$2.87 | +$5.88 |
| SL 15m, 3 min left, fav 90-97c, no stop | 140 | 128 | -$2.79 | 119 | -$3.24 |  | -$17.36 | -$14.60 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 140 | 97 | +$0.71 | 119 | -$0.12 |  | +$0.12 | +$1.02 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 140 | 112 | -$0.25 | 119 | -$1.34 |  | -$0.70 | -$2.48 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 140 | 128 | -$0.41 | 119 | -$0.98 |  | -$5.78 | -$2.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 140 | 109 | -$1.03 | 119 | -$1.85 |  | -$7.91 | -$7.52 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 140 | 120 | -$1.55 | 119 | -$2.11 |  | -$6.56 | -$8.43 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 140 | 128 | -$1.70 | 119 | -$2.25 |  | -$11.93 | -$9.17 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 140 | 97 | +$0.71 | 119 | -$0.12 |  | +$0.12 | +$1.02 |
| SL 15m, 5 min left, fav 90-97c, no stop | 153 | 145 | +$2.18 | 140 | +$2.07 |  | +$4.64 | +$9.59 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 152 | 105 | +$1.37 | 139 | +$0.42 |  | +$3.94 | +$5.30 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 152 | 126 | +$1.96 | 139 | +$1.80 |  | +$5.11 | +$10.21 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 152 | 142 | +$2.27 | 139 | +$2.10 |  | +$4.39 | +$9.86 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 152 | 121 | +$2.06 | 139 | +$1.96 |  | +$4.26 | +$8.94 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 152 | 137 | +$3.10 | 139 | +$2.54 |  | +$8.59 | +$13.66 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 152 | 142 | +$2.15 | 139 | +$1.61 |  | +$3.71 | +$9.27 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 152 | 105 | +$1.37 | 139 | +$0.42 |  | +$3.94 | +$5.30 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4852 | 2360 | -$435.03 |
| rest: favorite 70-90c | 2675 | 1877 | -$168.15 |
| rest: 3c under model | 4752 | 2259 | -$432.88 |
| rest: 15m at best bid | 1666 | 832 | -$78.98 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 20622 | $100074.80 | -$7804.80 | 86210 | 101c |
| pair bot: bid and 2c under | 34344 | $170178.80 | -$13238.80 | 148790 | 103c |
| pair bot: tight balance | 16942 | $85590.60 | -$6250.60 | 75320 | 104c |
| pair bot: all window, no balancing | 108155 | $467821.80 | -$41471.80 | 413390 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 16 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.73 | 184 | +$3.06 | 140 | +$6.67 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.54 | 183 | +$2.27 | 139 | +$7.27 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.22 | 183 | +$2.47 | 139 | +$6.75 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.43 | 137 | +$5.12 | 106 | +$3.31 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$6.09 | 183 | +$0.44 | 139 | +$5.66 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$4.13 | 183 | +$1.61 | 139 | +$2.52 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.47 | 179 | +$2.45 | 209 | +$1.02 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$3.27 | 183 | +$1.00 | 139 | +$2.28 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.09 | 19 | +$1.23 | 24 | +$1.86 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.54 | 70 | +$0.34 | 69 | +$2.21 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.10 | 70 | -$0.80 | 69 | +$2.90 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.07 | 71 | -$0.33 | 69 | +$2.40 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.96 | 70 | +$0.15 | 69 | +$1.81 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.91 | 179 | +$1.37 | 209 | +$0.54 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.91 | 179 | +$1.37 | 209 | +$0.54 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.80 | 70 | -$0.26 | 69 | +$2.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.61 | 70 | -$0.92 | 69 | +$2.53 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.57 | 179 | +$1.71 | 209 | -$0.14 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.47 | 183 | +$1.14 | 139 | +$0.33 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.47 | 183 | +$1.14 | 139 | +$0.33 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.37 | 179 | -$1.36 | 209 | +$2.73 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.31 | 23 | -$0.29 | 12 | +$1.60 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.31 | 179 | +$0.74 | 209 | +$0.57 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.10 | 179 | -$1.72 | 211 | +$2.82 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.67 | 315 | -$1.10 | 335 | +$1.77 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.42 | 70 | -$0.08 | 69 | +$0.50 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.42 | 70 | -$0.08 | 69 | +$0.50 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.27 | 33 | +$2.80 | 36 | -$2.53 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.06 | 179 | -$1.09 | 209 | +$1.15 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.12 | 48 | +$0.88 | 71 | -$1.01 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.12 | 48 | +$0.88 | 71 | -$1.01 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.98 | 48 | +$1.71 | 71 | -$2.68 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.21 | 27 | +$2.22 | 25 | -$3.44 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.34 | 48 | +$0.16 | 71 | -$1.50 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.85 | 48 | +$0.19 | 71 | -$2.04 | losing |
| 5m underdog, 2 min left, 25-40c | -$2.04 | 69 | +$3.69 | 62 | -$5.73 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.11 | 48 | +$0.52 | 71 | -$2.62 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.25 | 48 | +$1.58 | 71 | -$3.84 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.24 | 48 | +$1.53 | 71 | -$4.77 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.65 | 57 | -$3.74 | 49 | +$0.08 | losing |
| JUMP, sell +50% / -50% [No] | -$3.69 | 314 | -$6.98 | 333 | +$3.29 | losing |
| near close underdog 5m | -$6.40 | 4 | -$4.27 | 2 | -$2.13 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$7.43 | 272 | +$2.36 | 263 | -$9.79 | losing |
| JUMP, sell when bid beats model [No] | -$8.11 | 314 | -$4.94 | 333 | -$3.17 | losing |
| stream copy: lock at 92%+ | -$20.96 | 1069 | -$18.80 | 1031 | -$2.16 | losing |
| JUMP, sell +50% / -50% [Both] | -$22.29 | 550 | -$23.72 | 569 | +$1.44 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$25.09 | 48 | -$20.93 | 56 | -$4.16 | losing |
| JUMP, sell when bid beats model [Both] | -$25.47 | 550 | -$20.73 | 569 | -$4.74 | losing |
| 15m fade, 1 min left | -$27.04 | 20 | -$13.03 | 27 | -$14.00 | losing |
| JUMP, hold to end [Both] | -$28.12 | 551 | -$18.38 | 574 | -$9.74 | losing |
| JUMP, sell when bid beats model [Up] | -$28.49 | 305 | -$22.43 | 299 | -$6.06 | losing |
| stream copy: 92%+ or call at 1:00 | -$29.08 | 1236 | -$20.83 | 1221 | -$8.25 | losing |
| JUMP, sell +50% / -50% [Up] | -$29.41 | 305 | -$22.50 | 299 | -$6.91 | losing |
| JUMP, hold to end [Up] | -$42.57 | 305 | -$23.47 | 303 | -$19.10 | losing |
| JUMP any second, sell when bid beats model [No] | -$51.60 | 830 | -$22.94 | 803 | -$28.66 | losing |
| JUMP any second, sell when bid beats model [Up] | -$84.19 | 824 | -$46.09 | 817 | -$38.09 | losing |
| JUMP any second, sell when bid beats model [Both] | -$89.44 | 1177 | -$47.32 | 1173 | -$42.12 | losing |
| 5m buy the 15c dip, sell +10% | -$352.49 | 971 | -$195.05 | 972 | -$157.45 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 496 | 327 | +$22.40 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 366 | 244 | +$7.68 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 487 | 324 | +$21.05 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 359 | 244 | +$12.62 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 451 | 319 | +$37.30 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 335 | 239 | +$22.69 | -$12.52 | -$1.62 |
