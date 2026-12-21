# Paper results

Updated 2026-12-21 17:47 UTC. 2943 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 77 | 72 | +$1.00 | 61 | +$0.60 |  | +$5.98 | +$4.54 |
| 15m, 3 min left, 90-95c, BTC $50+ | 60 | 55 | -$0.50 | 45 | -$0.81 |  | +$3.50 | -$2.75 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 48 | 45 | +$2.67 | 34 | +$1.19 |  | +$11.17 | +$11.78 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 138 | 91 | -$2.49 | 92 | -$2.97 |  | -$17.12 | -$13.80 |
| 5m underdog, 2 min left, 25-40c | 176 | 52 | +$4.65 | 109 | +$0.61 |  | +$10.32 | +$35.38 |
| 5m volatility gap 3 sigma, 4 min left | 51 | 49 | +$3.68 | 39 | +$3.63 |  | +$19.69 | +$20.99 |
| 15m momentum, 11 min left | 557 | 344 | +$15.92 | 465 | -$0.58 |  | +$33.73 | +$56.90 |
| 15m fade, 1 min left | 57 | 23 | -$23.55 | 41 | -$26.41 |  | -$42.48 | -$59.91 |
| 15m BTC-only model, 2 min left, 12c edge | 129 | 33 | -$22.31 | 94 | -$26.15 |  | -$36.55 | -$50.90 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 283 | 253 | +$11.75 | 220 | +$6.77 |  | +$44.13 | +$57.89 |
| 5m buy the 15c dip, sell +10% | 2007 | 1453 | -$241.11 | 1720 | -$316.64 |  | -$656.51 | -$1007.24 |
| JUMP, sell when bid beats model [Up] | 749 | 484 | -$33.24 | 538 | -$28.75 | -$102.79 | -$91.41 | -$139.20 |
| JUMP, sell when bid beats model [No] | 801 | 509 | +$7.32 | 568 | -$5.13 | +$30.15 | +$14.94 | +$37.57 |
| JUMP, sell when bid beats model [Both] | 1331 | 865 | -$24.86 | 987 | -$23.08 | -$66.41 | -$88.17 | -$104.10 |
| JUMP, sell +50% / -50% [Up] | 749 | 513 | -$23.89 | 538 | -$30.23 | -$89.68 | -$34.92 | -$88.27 |
| JUMP, sell +50% / -50% [No] | 801 | 597 | +$7.59 | 568 | -$1.75 | +$26.50 | +$29.63 | +$34.27 |
| JUMP, sell +50% / -50% [Both] | 1331 | 968 | -$11.22 | 987 | -$21.29 | -$53.95 | +$7.99 | -$40.57 |
| JUMP, hold to end [Up] | 754 | 570 | -$42.97 | 542 | -$36.54 | -$143.06 | -$142.63 | -$191.61 |
| JUMP, hold to end [No] | 805 | 651 | +$3.15 | 570 | +$0.16 | +$45.16 | +$32.11 | +$6.88 |
| JUMP, hold to end [Both] | 1337 | 1070 | -$22.25 | 992 | -$22.37 | -$64.06 | -$43.94 | -$96.51 |
| JUMP any second, sell when bid beats model [Up] | 1452 | 761 | -$58.46 | 1444 | -$89.96 | -$96.24 | -$134.99 | -$206.81 |
| JUMP any second, sell when bid beats model [No] | 1455 | 674 | -$7.96 | 1448 | -$46.41 | +$5.64 | -$35.24 | -$29.52 |
| JUMP any second, sell when bid beats model [Both] | 2081 | 1117 | -$47.91 | 2072 | -$86.97 | -$55.59 | -$147.87 | -$178.50 |
| stream copy: lock at 92%+ | 1863 | 1712 | -$19.77 | 1853 | -$22.83 |  | -$68.41 | -$94.77 |
| stream copy: 92%+ or call at 1:00 | 2188 | 1939 | -$31.95 | 2171 | -$36.91 |  | -$77.46 | -$139.01 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 422 | 396 | +$1.34 | 338 | +$0.98 |  | -$1.79 | +$4.84 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 421 | 301 | +$1.14 | 337 | +$1.54 |  | -$6.83 | +$1.22 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 421 | 350 | +$2.11 | 337 | +$0.45 |  | +$3.66 | +$7.97 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 421 | 393 | +$1.16 | 337 | +$0.55 |  | -$4.82 | +$3.62 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 421 | 364 | +$5.49 | 337 | +$2.32 |  | +$17.06 | +$24.68 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 421 | 383 | +$4.02 | 337 | +$1.71 |  | +$8.64 | +$17.27 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 421 | 395 | +$1.77 | 337 | +$1.31 |  | +$0.01 | +$7.01 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 421 | 301 | +$1.10 | 337 | +$1.54 |  | -$7.00 | +$1.05 |
| SL 5m, 3 min left, fav 90-97c, no stop | 336 | 319 | +$7.12 | 293 | +$7.41 |  | +$29.59 | +$33.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 332 | 226 | +$0.34 | 291 | +$0.88 |  | -$0.87 | +$0.52 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 332 | 268 | +$2.09 | 291 | +$1.87 |  | -$2.50 | +$7.49 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 332 | 312 | +$5.76 | 291 | +$7.21 |  | +$24.77 | +$27.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 332 | 261 | +$2.48 | 291 | +$2.76 |  | +$3.80 | +$9.61 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 332 | 293 | +$3.17 | 291 | +$4.69 |  | +$2.59 | +$12.60 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 332 | 314 | +$6.68 | 291 | +$6.90 |  | +$26.56 | +$31.54 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 332 | 226 | +$0.34 | 291 | +$0.88 |  | -$0.87 | +$0.52 |
| SL 15m, 3 min left, fav 90-97c, no stop | 120 | 110 | -$1.96 | 102 | -$2.41 |  | -$11.68 | -$10.27 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 120 | 84 | +$0.90 | 102 | -$0.50 |  | +$1.19 | +$2.33 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 120 | 97 | +$0.29 | 102 | -$0.97 |  | +$1.39 | +$0.30 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 120 | 110 | +$0.30 | 102 | -$0.21 |  | -$0.66 | +$0.97 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 120 | 93 | -$0.69 | 102 | -$1.43 |  | -$5.28 | -$5.56 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 120 | 102 | -$1.38 | 102 | -$1.99 |  | -$4.17 | -$7.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 120 | 110 | -$0.88 | 102 | -$1.42 |  | -$6.25 | -$4.84 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 120 | 84 | +$0.90 | 102 | -$0.50 |  | +$1.19 | +$2.33 |
| SL 15m, 5 min left, fav 90-97c, no stop | 135 | 128 | +$2.10 | 124 | +$2.21 |  | +$4.80 | +$9.22 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 134 | 91 | +$0.97 | 123 | +$0.17 |  | +$3.62 | +$3.57 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 134 | 110 | +$1.49 | 123 | +$1.53 |  | +$4.22 | +$8.00 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 134 | 125 | +$1.70 | 123 | +$1.74 |  | +$2.16 | +$7.10 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 134 | 105 | +$1.56 | 123 | +$1.70 |  | +$3.26 | +$6.61 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 134 | 120 | +$2.56 | 123 | +$2.23 |  | +$6.47 | +$11.01 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 134 | 125 | +$1.65 | 123 | +$1.62 |  | +$1.82 | +$6.84 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 134 | 91 | +$0.97 | 123 | +$0.17 |  | +$3.62 | +$3.57 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4283 | 2080 | -$412.10 |
| rest: favorite 70-90c | 2355 | 1658 | -$140.21 |
| rest: 3c under model | 4192 | 1989 | -$405.00 |
| rest: 15m at best bid | 1472 | 735 | -$68.23 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 18105 | $87762.80 | -$6962.80 | 75570 | 101c |
| pair bot: bid and 2c under | 30108 | $149095.20 | -$11755.20 | 130250 | 103c |
| pair bot: tight balance | 14861 | $75017.00 | -$5497.00 | 66030 | 104c |
| pair bot: all window, no balancing | 95116 | $411395.30 | -$36245.30 | 363180 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 14 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$7.41 | 160 | +$1.32 | 133 | +$6.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.21 | 160 | +$0.60 | 131 | +$6.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.90 | 160 | +$0.80 | 131 | +$6.10 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.77 | 114 | +$4.71 | 106 | +$2.06 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$4.69 | 160 | -$0.79 | 131 | +$5.48 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.63 | 16 | +$0.84 | 23 | +$2.79 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.76 | 160 | +$1.12 | 131 | +$1.64 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.32 | 159 | +$1.27 | 178 | +$1.06 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.23 | 60 | +$0.05 | 63 | +$2.18 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.21 | 61 | +$0.14 | 63 | +$2.06 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.87 | 160 | +$0.71 | 131 | +$1.15 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$1.74 | 60 | -$0.32 | 63 | +$2.06 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.71 | 159 | +$0.01 | 178 | +$1.70 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.70 | 60 | -$0.27 | 63 | +$1.97 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.62 | 60 | -$0.45 | 63 | +$2.06 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.54 | 159 | +$0.84 | 178 | +$0.70 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.54 | 159 | +$0.84 | 178 | +$0.70 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.53 | 60 | -$0.55 | 63 | +$2.08 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.31 | 159 | -$3.06 | 178 | +$4.37 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.19 | 18 | +$1.36 | 16 | -$0.17 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.98 | 159 | -$3.41 | 179 | +$4.39 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.88 | 160 | +$1.05 | 131 | -$0.17 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.88 | 160 | +$1.05 | 131 | -$0.17 | watch: only one half is positive |
| 5m underdog, 2 min left, 25-40c | +$0.61 | 63 | +$9.97 | 46 | -$9.36 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.60 | 32 | +$2.70 | 29 | -$2.10 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.55 | 159 | -$2.79 | 178 | +$3.33 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.45 | 159 | +$0.05 | 178 | +$0.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.17 | 60 | -$0.47 | 63 | +$0.64 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.17 | 60 | -$0.47 | 63 | +$0.64 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.16 | 272 | +$0.72 | 298 | -$0.56 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.21 | 45 | +$2.50 | 57 | -$2.71 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.50 | 45 | +$1.07 | 57 | -$1.57 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.50 | 45 | +$1.07 | 57 | -$1.57 | losing |
| 15m momentum, 11 min left | -$0.58 | 231 | -$2.97 | 234 | +$2.39 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.81 | 27 | +$2.22 | 18 | -$3.03 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.97 | 45 | +$0.96 | 57 | -$1.93 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.42 | 45 | +$2.43 | 57 | -$3.86 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.43 | 45 | +$0.96 | 57 | -$2.39 | losing |
| JUMP, sell +50% / -50% [No] | -$1.75 | 271 | -$5.25 | 297 | +$3.50 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.99 | 45 | +$1.57 | 57 | -$3.56 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.41 | 45 | +$2.39 | 57 | -$4.80 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.97 | 48 | -$0.78 | 44 | -$2.19 | losing |
| JUMP, sell when bid beats model [No] | -$5.13 | 271 | -$4.15 | 297 | -$0.97 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [Both] | -$21.29 | 473 | -$19.29 | 514 | -$1.99 | losing |
| JUMP, hold to end [Both] | -$22.37 | 474 | -$14.47 | 518 | -$7.89 | losing |
| stream copy: lock at 92%+ | -$22.83 | 943 | -$18.62 | 910 | -$4.22 | losing |
| JUMP, sell when bid beats model [Both] | -$23.08 | 473 | -$16.37 | 514 | -$6.71 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$26.15 | 43 | -$22.85 | 51 | -$3.29 | losing |
| 15m fade, 1 min left | -$26.41 | 17 | -$9.83 | 24 | -$16.58 | losing |
| JUMP, sell when bid beats model [Up] | -$28.75 | 265 | -$19.96 | 273 | -$8.79 | losing |
| JUMP, sell +50% / -50% [Up] | -$30.23 | 265 | -$20.06 | 273 | -$10.16 | losing |
| JUMP, hold to end [Up] | -$36.54 | 265 | -$22.71 | 277 | -$13.83 | losing |
| stream copy: 92%+ or call at 1:00 | -$36.91 | 1086 | -$19.57 | 1085 | -$17.34 | losing |
| JUMP any second, sell when bid beats model [No] | -$46.41 | 730 | -$14.35 | 718 | -$32.06 | losing |
| JUMP any second, sell when bid beats model [Both] | -$86.97 | 1033 | -$42.84 | 1039 | -$44.13 | losing |
| JUMP any second, sell when bid beats model [Up] | -$89.96 | 722 | -$49.28 | 722 | -$40.68 | losing |
| 5m buy the 15c dip, sell +10% | -$316.64 | 851 | -$169.53 | 869 | -$147.11 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 442 | 295 | +$19.72 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 322 | 218 | +$8.83 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 435 | 294 | +$21.70 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 315 | 218 | +$13.77 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 408 | 291 | +$35.34 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 300 | 216 | +$23.49 | -$12.52 | -$1.62 |
