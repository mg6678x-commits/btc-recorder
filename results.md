# Paper results

Updated 2026-12-23 01:57 UTC. 3427 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 10 | 0 | -$10.20 | 7 | -$7.46 |  | -$10.20 | -$10.20 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 86 | 80 | +$0.72 | 70 | +$0.33 |  | +$3.77 | +$3.11 |
| 15m, 3 min left, 90-95c, BTC $50+ | 68 | 62 | -$0.84 | 53 | -$1.15 |  | +$0.81 | -$4.55 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 49 | 46 | +$2.79 | 35 | +$1.31 |  | +$11.78 | +$12.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 160 | 106 | -$3.09 | 106 | -$3.65 |  | -$20.17 | -$17.57 |
| 5m underdog, 2 min left, 25-40c | 209 | 64 | +$8.86 | 132 | -$3.09 |  | +$9.85 | +$37.54 |
| 5m volatility gap 3 sigma, 4 min left | 56 | 53 | +$3.26 | 43 | +$3.09 |  | +$16.37 | +$18.79 |
| 15m momentum, 11 min left | 650 | 401 | +$13.05 | 548 | -$3.02 |  | +$13.33 | +$33.49 |
| 15m fade, 1 min left | 68 | 29 | -$27.22 | 49 | -$29.17 |  | -$51.90 | -$77.49 |
| 15m BTC-only model, 2 min left, 12c edge | 145 | 39 | -$21.55 | 106 | -$27.20 |  | -$41.01 | -$57.38 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 321 | 287 | +$13.43 | 252 | +$8.56 |  | +$47.71 | +$65.73 |
| 5m buy the 15c dip, sell +10% | 2337 | 1700 | -$264.51 | 1995 | -$361.93 |  | -$750.22 | -$1132.60 |
| JUMP, sell when bid beats model [Up] | 872 | 580 | -$27.69 | 616 | -$28.04 | -$82.82 | -$84.25 | -$118.90 |
| JUMP, sell when bid beats model [No] | 928 | 591 | +$5.78 | 668 | -$7.91 | +$22.65 | +$24.55 | +$35.12 |
| JUMP, sell when bid beats model [Both] | 1552 | 1023 | -$21.47 | 1152 | -$24.83 | -$55.81 | -$77.37 | -$86.46 |
| JUMP, sell +50% / -50% [Up] | 872 | 611 | -$18.75 | 616 | -$28.97 | -$74.42 | -$27.25 | -$68.15 |
| JUMP, sell +50% / -50% [No] | 928 | 689 | +$7.28 | 668 | -$2.40 | +$20.97 | +$44.52 | +$40.73 |
| JUMP, sell +50% / -50% [Both] | 1552 | 1137 | -$6.35 | 1152 | -$20.55 | -$44.80 | +$28.36 | -$16.57 |
| JUMP, hold to end [Up] | 877 | 671 | -$44.12 | 620 | -$42.33 | -$138.95 | -$162.77 | -$203.70 |
| JUMP, hold to end [No] | 934 | 756 | +$5.26 | 671 | +$2.73 | +$41.33 | +$57.02 | +$22.37 |
| JUMP, hold to end [Both] | 1560 | 1252 | -$22.89 | 1158 | -$25.83 | -$68.44 | -$43.97 | -$99.22 |
| JUMP any second, sell when bid beats model [Up] | 1693 | 908 | -$48.04 | 1684 | -$84.68 | -$76.89 | -$103.77 | -$159.56 |
| JUMP any second, sell when bid beats model [No] | 1691 | 788 | -$8.30 | 1681 | -$51.04 | +$8.25 | -$38.47 | -$29.27 |
| JUMP any second, sell when bid beats model [Both] | 2427 | 1317 | -$46.15 | 2416 | -$89.72 | -$44.93 | -$132.45 | -$162.96 |
| stream copy: lock at 92%+ | 2176 | 2006 | -$15.91 | 2164 | -$19.54 |  | -$49.99 | -$74.28 |
| stream copy: 92%+ or call at 1:00 | 2549 | 2272 | -$26.00 | 2529 | -$27.86 |  | -$59.13 | -$109.21 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 498 | 466 | +$0.63 | 401 | +$0.82 |  | -$9.91 | +$0.86 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 496 | 355 | +$1.57 | 399 | +$1.66 |  | -$5.11 | +$3.87 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 496 | 410 | +$2.23 | 399 | +$0.61 |  | +$3.80 | +$8.57 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 496 | 461 | -$0.14 | 399 | -$0.22 |  | -$14.86 | -$3.41 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 496 | 427 | +$5.37 | 399 | +$2.68 |  | +$14.68 | +$23.70 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 496 | 447 | +$2.71 | 399 | +$1.37 |  | +$2.58 | +$11.61 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 496 | 464 | +$1.01 | 399 | +$1.09 |  | -$8.36 | +$2.78 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 496 | 355 | +$1.53 | 399 | +$1.66 |  | -$5.28 | +$3.71 |
| SL 5m, 3 min left, fav 90-97c, no stop | 381 | 364 | +$10.46 | 330 | +$10.28 |  | +$46.31 | +$50.55 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 377 | 265 | +$2.04 | 328 | +$1.84 |  | +$5.03 | +$8.40 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 377 | 311 | +$4.54 | 328 | +$3.82 |  | +$7.79 | +$19.53 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 377 | 357 | +$9.11 | 328 | +$10.09 |  | +$41.48 | +$44.29 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 377 | 303 | +$4.98 | 328 | +$4.67 |  | +$15.01 | +$21.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 377 | 336 | +$5.62 | 328 | +$6.64 |  | +$12.88 | +$24.76 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 377 | 359 | +$10.02 | 328 | +$9.77 |  | +$43.28 | +$48.26 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 377 | 265 | +$2.04 | 328 | +$1.84 |  | +$5.03 | +$8.40 |
| SL 15m, 3 min left, fav 90-97c, no stop | 143 | 131 | -$2.63 | 121 | -$3.13 |  | -$16.77 | -$13.81 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 143 | 99 | +$0.70 | 121 | -$0.18 |  | +$0.13 | +$0.88 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 143 | 115 | -$0.09 | 121 | -$1.23 |  | -$0.11 | -$1.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 143 | 131 | -$0.25 | 121 | -$0.87 |  | -$5.18 | -$2.00 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 143 | 112 | -$0.87 | 121 | -$1.74 |  | -$7.32 | -$6.73 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 143 | 123 | -$1.39 | 121 | -$2.00 |  | -$5.97 | -$7.64 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 143 | 131 | -$1.54 | 121 | -$2.15 |  | -$11.34 | -$8.38 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 143 | 99 | +$0.70 | 121 | -$0.18 |  | +$0.13 | +$0.88 |
| SL 15m, 5 min left, fav 90-97c, no stop | 159 | 151 | +$2.56 | 146 | +$2.43 |  | +$5.88 | +$11.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 158 | 111 | +$1.75 | 145 | +$0.78 |  | +$5.18 | +$7.15 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 158 | 132 | +$2.34 | 145 | +$2.16 |  | +$6.35 | +$12.06 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 158 | 148 | +$2.65 | 145 | +$2.46 |  | +$5.63 | +$11.71 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 158 | 127 | +$2.44 | 145 | +$2.32 |  | +$5.50 | +$10.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 158 | 143 | +$3.48 | 145 | +$2.91 |  | +$9.83 | +$15.50 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 158 | 148 | +$2.53 | 145 | +$1.97 |  | +$4.95 | +$11.11 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 158 | 111 | +$1.75 | 145 | +$0.78 |  | +$5.18 | +$7.15 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4991 | 2427 | -$454.75 |
| rest: favorite 70-90c | 2751 | 1932 | -$171.49 |
| rest: 3c under model | 4887 | 2322 | -$449.60 |
| rest: 15m at best bid | 1714 | 856 | -$80.13 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 21159 | $102621.20 | -$8071.20 | 88380 | 101c |
| pair bot: bid and 2c under | 35249 | $174566.80 | -$13676.80 | 152660 | 103c |
| pair bot: tight balance | 17364 | $87710.00 | -$6450.00 | 77140 | 104c |
| pair bot: all window, no balancing | 110916 | $479413.70 | -$42633.70 | 423510 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 15 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.28 | 190 | +$2.38 | 140 | +$7.90 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.09 | 189 | +$2.01 | 139 | +$8.07 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.77 | 189 | +$1.82 | 139 | +$7.95 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.56 | 142 | +$5.74 | 110 | +$2.82 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$6.64 | 189 | +$0.55 | 139 | +$6.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$4.67 | 189 | +$1.07 | 139 | +$3.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$3.82 | 189 | +$0.72 | 139 | +$3.11 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.09 | 22 | +$1.60 | 21 | +$1.49 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.91 | 70 | +$0.34 | 75 | +$2.57 | holding up |
| JUMP, hold to end [No] | +$2.73 | 322 | -$1.35 | 349 | +$4.08 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.68 | 184 | +$2.90 | 215 | -$0.22 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.46 | 70 | -$0.80 | 75 | +$3.26 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.43 | 71 | -$0.33 | 75 | +$2.77 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.32 | 70 | +$0.15 | 75 | +$2.17 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.16 | 70 | -$0.26 | 75 | +$2.42 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.97 | 70 | -$0.92 | 75 | +$2.89 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.84 | 189 | +$0.74 | 139 | +$1.10 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.84 | 189 | +$0.74 | 139 | +$1.10 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.66 | 184 | +$1.36 | 215 | +$0.29 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.66 | 184 | +$1.36 | 215 | +$0.29 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.37 | 184 | +$1.80 | 215 | -$0.43 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.31 | 23 | -$0.29 | 12 | +$1.60 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.09 | 184 | -$0.91 | 215 | +$2.00 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.82 | 184 | -$1.27 | 217 | +$2.09 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.78 | 70 | -$0.08 | 75 | +$0.86 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.78 | 70 | -$0.08 | 75 | +$0.86 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.61 | 184 | +$0.59 | 215 | +$0.01 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.33 | 35 | +$2.92 | 35 | -$2.59 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.18 | 50 | +$0.69 | 71 | -$0.87 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.18 | 50 | +$0.69 | 71 | -$0.87 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.22 | 184 | -$0.64 | 215 | +$0.42 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.87 | 50 | +$1.83 | 71 | -$2.70 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.15 | 29 | +$2.34 | 24 | -$3.50 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.23 | 50 | -$0.05 | 71 | -$1.18 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.74 | 50 | +$0.06 | 71 | -$1.81 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.00 | 50 | +$0.24 | 71 | -$2.24 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.15 | 50 | +$1.70 | 71 | -$3.85 | losing |
| JUMP, sell +50% / -50% [No] | -$2.40 | 321 | -$8.05 | 347 | +$5.66 | losing |
| 15m momentum, 11 min left | -$3.02 | 275 | -$0.74 | 273 | -$2.28 | losing |
| 5m underdog, 2 min left, 25-40c | -$3.09 | 70 | +$6.21 | 62 | -$9.30 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.13 | 50 | +$1.65 | 71 | -$4.78 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.65 | 57 | -$3.74 | 49 | +$0.08 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$7.91 | 321 | -$4.84 | 347 | -$3.07 | losing |
| stream copy: lock at 92%+ | -$19.54 | 1096 | -$17.17 | 1068 | -$2.36 | losing |
| JUMP, sell +50% / -50% [Both] | -$20.55 | 561 | -$24.63 | 591 | +$4.09 | losing |
| JUMP, sell when bid beats model [Both] | -$24.83 | 561 | -$20.48 | 591 | -$4.35 | losing |
| JUMP, hold to end [Both] | -$25.83 | 562 | -$19.14 | 596 | -$6.69 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$27.20 | 49 | -$20.17 | 57 | -$7.03 | losing |
| stream copy: 92%+ or call at 1:00 | -$27.86 | 1266 | -$18.27 | 1263 | -$9.59 | losing |
| JUMP, sell when bid beats model [Up] | -$28.04 | 311 | -$23.54 | 305 | -$4.50 | losing |
| JUMP, sell +50% / -50% [Up] | -$28.97 | 311 | -$22.58 | 305 | -$6.38 | losing |
| 15m fade, 1 min left | -$29.17 | 21 | -$14.10 | 28 | -$15.07 | losing |
| JUMP, hold to end [Up] | -$42.33 | 311 | -$24.13 | 309 | -$18.21 | losing |
| JUMP any second, sell when bid beats model [No] | -$51.04 | 851 | -$21.95 | 830 | -$29.09 | losing |
| JUMP any second, sell when bid beats model [Up] | -$84.68 | 841 | -$48.53 | 843 | -$36.15 | losing |
| JUMP any second, sell when bid beats model [Both] | -$89.72 | 1206 | -$47.35 | 1210 | -$42.38 | losing |
| 5m buy the 15c dip, sell +10% | -$361.93 | 990 | -$195.91 | 1005 | -$166.02 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 512 | 340 | +$25.44 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 376 | 252 | +$6.76 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 503 | 337 | +$24.10 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 369 | 252 | +$11.70 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 467 | 332 | +$40.34 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 345 | 247 | +$21.77 | -$12.52 | -$1.62 |
