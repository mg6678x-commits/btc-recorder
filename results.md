# Paper results

Updated 2026-12-22 03:51 UTC. 3103 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 81 | 75 | +$0.25 | 65 | -$0.17 |  | +$1.95 | +$0.73 |
| 15m, 3 min left, 90-95c, BTC $50+ | 63 | 57 | -$1.32 | 48 | -$1.65 |  | -$1.00 | -$6.92 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 48 | 45 | +$2.67 | 34 | +$1.19 |  | +$11.17 | +$11.78 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 138 | 91 | -$2.49 | 92 | -$2.97 |  | -$17.12 | -$13.80 |
| 5m underdog, 2 min left, 25-40c | 182 | 53 | +$2.13 | 115 | -$2.13 |  | +$5.77 | +$30.83 |
| 5m volatility gap 3 sigma, 4 min left | 51 | 49 | +$3.68 | 39 | +$3.63 |  | +$19.69 | +$20.99 |
| 15m momentum, 11 min left | 588 | 362 | +$10.99 | 493 | -$3.75 |  | +$21.74 | +$30.94 |
| 15m fade, 1 min left | 60 | 25 | -$24.14 | 43 | -$27.09 |  | -$44.09 | -$62.12 |
| 15m BTC-only model, 2 min left, 12c edge | 135 | 35 | -$25.33 | 97 | -$27.18 |  | -$41.03 | -$56.39 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 299 | 267 | +$12.40 | 234 | +$8.00 |  | +$44.62 | +$60.85 |
| 5m buy the 15c dip, sell +10% | 2117 | 1535 | -$248.10 | 1812 | -$331.46 |  | -$693.69 | -$1046.74 |
| JUMP, sell when bid beats model [Up] | 796 | 518 | -$32.14 | 572 | -$29.45 | -$96.34 | -$94.40 | -$138.07 |
| JUMP, sell when bid beats model [No] | 840 | 535 | +$6.81 | 595 | -$5.29 | +$24.52 | +$16.23 | +$34.97 |
| JUMP, sell when bid beats model [Both] | 1406 | 918 | -$24.38 | 1041 | -$23.97 | -$66.91 | -$87.63 | -$101.06 |
| JUMP, sell +50% / -50% [Up] | 796 | 549 | -$22.05 | 572 | -$29.42 | -$85.44 | -$33.29 | -$81.59 |
| JUMP, sell +50% / -50% [No] | 840 | 625 | +$7.25 | 595 | -$2.28 | +$20.75 | +$29.54 | +$32.41 |
| JUMP, sell +50% / -50% [Both] | 1406 | 1025 | -$8.79 | 1041 | -$20.31 | -$52.82 | +$13.31 | -$29.76 |
| JUMP, hold to end [Up] | 801 | 607 | -$44.57 | 576 | -$39.30 | -$144.78 | -$158.81 | -$203.32 |
| JUMP, hold to end [No] | 844 | 682 | +$2.23 | 597 | -$1.32 | +$34.89 | +$29.36 | +$2.91 |
| JUMP, hold to end [Both] | 1412 | 1130 | -$24.47 | 1046 | -$25.01 | -$74.75 | -$47.21 | -$104.72 |
| JUMP any second, sell when bid beats model [Up] | 1536 | 817 | -$51.45 | 1528 | -$85.04 | -$86.53 | -$112.77 | -$176.75 |
| JUMP any second, sell when bid beats model [No] | 1529 | 708 | -$11.07 | 1522 | -$50.56 | +$4.14 | -$43.93 | -$41.11 |
| JUMP any second, sell when bid beats model [Both] | 2194 | 1183 | -$47.31 | 2185 | -$88.17 | -$51.30 | -$142.69 | -$166.86 |
| stream copy: lock at 92%+ | 1967 | 1809 | -$19.66 | 1956 | -$22.59 |  | -$68.62 | -$93.92 |
| stream copy: 92%+ or call at 1:00 | 2307 | 2046 | -$33.62 | 2289 | -$38.16 |  | -$94.12 | -$147.87 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 451 | 423 | +$1.19 | 362 | +$0.67 |  | -$4.13 | +$3.96 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 450 | 321 | +$0.81 | 361 | +$0.91 |  | -$7.08 | +$0.25 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 450 | 374 | +$2.32 | 361 | +$0.55 |  | +$4.18 | +$8.89 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 450 | 420 | +$1.01 | 361 | +$0.23 |  | -$7.16 | +$2.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 450 | 390 | +$6.17 | 361 | +$3.24 |  | +$18.92 | +$27.88 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 450 | 410 | +$4.70 | 361 | +$1.93 |  | +$10.40 | +$20.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 450 | 422 | +$1.63 | 361 | +$1.00 |  | -$2.33 | +$6.13 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 450 | 321 | +$0.78 | 361 | +$0.91 |  | -$7.24 | +$0.09 |
| SL 5m, 3 min left, fav 90-97c, no stop | 354 | 337 | +$8.50 | 308 | +$8.52 |  | +$36.50 | +$40.75 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 350 | 241 | +$0.65 | 306 | +$0.77 |  | -$0.15 | +$1.74 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 350 | 285 | +$2.91 | 306 | +$2.38 |  | +$0.25 | +$11.42 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 350 | 330 | +$7.15 | 306 | +$8.33 |  | +$31.68 | +$34.49 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 350 | 277 | +$3.23 | 306 | +$3.19 |  | +$6.87 | +$13.20 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 350 | 310 | +$3.99 | 306 | +$5.20 |  | +$5.34 | +$16.65 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 350 | 332 | +$8.06 | 306 | +$8.01 |  | +$33.48 | +$38.45 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 350 | 241 | +$0.65 | 306 | +$0.77 |  | -$0.15 | +$1.74 |
| SL 15m, 3 min left, fav 90-97c, no stop | 130 | 119 | -$2.40 | 110 | -$2.92 |  | -$14.45 | -$12.56 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 130 | 90 | +$0.51 | 110 | -$0.66 |  | -$0.38 | +$0.29 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 130 | 103 | -$0.53 | 110 | -$1.66 |  | -$1.16 | -$3.76 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 130 | 119 | -$0.14 | 110 | -$0.73 |  | -$3.43 | -$1.31 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 130 | 100 | -$1.24 | 110 | -$2.07 |  | -$8.00 | -$8.47 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 130 | 111 | -$1.67 | 110 | -$2.35 |  | -$6.18 | -$8.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 130 | 119 | -$1.32 | 110 | -$1.93 |  | -$9.02 | -$7.13 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 130 | 90 | +$0.51 | 110 | -$0.66 |  | -$0.38 | +$0.29 |
| SL 15m, 5 min left, fav 90-97c, no stop | 141 | 134 | +$2.42 | 130 | +$2.50 |  | +$5.84 | +$10.79 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 140 | 96 | +$1.13 | 129 | +$0.32 |  | +$4.27 | +$4.30 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 140 | 116 | +$1.81 | 129 | +$1.83 |  | +$5.26 | +$9.57 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 140 | 131 | +$2.03 | 129 | +$2.04 |  | +$3.20 | +$8.67 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 140 | 111 | +$1.88 | 129 | +$2.00 |  | +$4.30 | +$8.19 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 140 | 126 | +$2.88 | 129 | +$2.53 |  | +$7.51 | +$12.58 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 140 | 131 | +$1.98 | 129 | +$1.91 |  | +$2.86 | +$8.41 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 140 | 96 | +$1.13 | 129 | +$0.32 |  | +$4.27 | +$4.30 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4515 | 2193 | -$437.55 |
| rest: favorite 70-90c | 2477 | 1744 | -$147.42 |
| rest: 3c under model | 4421 | 2098 | -$433.09 |
| rest: 15m at best bid | 1552 | 775 | -$74.80 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 19127 | $92736.60 | -$7286.60 | 79910 | 101c |
| pair bot: bid and 2c under | 31789 | $157437.10 | -$12347.10 | 137550 | 103c |
| pair bot: tight balance | 15696 | $79250.40 | -$5840.40 | 69750 | 104c |
| pair bot: all window, no balancing | 100239 | $433450.30 | -$38320.30 | 382730 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 13 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$8.52 | 170 | +$1.91 | 138 | +$6.61 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$8.33 | 170 | +$1.19 | 136 | +$7.14 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.01 | 170 | +$1.39 | 136 | +$6.62 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.00 | 123 | +$5.90 | 111 | +$2.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$5.20 | 170 | -$0.20 | 136 | +$5.39 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.63 | 17 | +$0.99 | 22 | +$2.64 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.24 | 169 | +$1.94 | 192 | +$1.29 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$3.19 | 170 | +$1.46 | 136 | +$1.74 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.53 | 65 | +$0.02 | 64 | +$2.50 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.50 | 66 | -$0.65 | 64 | +$3.15 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.38 | 170 | +$0.97 | 136 | +$1.41 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.04 | 65 | -$1.11 | 64 | +$3.15 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.00 | 65 | -$0.16 | 64 | +$2.16 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.93 | 169 | +$0.69 | 192 | +$1.24 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.91 | 65 | -$1.24 | 64 | +$3.15 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.83 | 65 | -$0.58 | 64 | +$2.40 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.19 | 18 | +$1.36 | 16 | -$0.17 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.00 | 169 | -$2.39 | 192 | +$3.38 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.91 | 169 | +$0.54 | 192 | +$0.38 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.91 | 169 | +$0.54 | 192 | +$0.38 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.77 | 170 | +$1.31 | 136 | -$0.54 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.77 | 170 | +$1.31 | 136 | -$0.54 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.67 | 169 | -$2.74 | 193 | +$3.40 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.55 | 169 | +$0.18 | 192 | +$0.37 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.32 | 65 | -$0.40 | 64 | +$0.72 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.32 | 65 | -$0.40 | 64 | +$0.72 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.23 | 169 | -$2.11 | 192 | +$2.34 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | -$0.17 | 32 | +$2.70 | 33 | -$2.87 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.66 | 45 | +$1.07 | 65 | -$1.73 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.66 | 45 | +$1.07 | 65 | -$1.73 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.73 | 45 | +$2.50 | 65 | -$3.23 | losing |
| JUMP, hold to end [No] | -$1.32 | 285 | -$0.67 | 312 | -$0.65 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.65 | 27 | +$2.22 | 21 | -$3.88 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.66 | 45 | +$0.96 | 65 | -$2.61 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.93 | 45 | +$2.43 | 65 | -$4.37 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$2.07 | 45 | +$0.96 | 65 | -$3.04 | losing |
| 5m underdog, 2 min left, 25-40c | -$2.13 | 63 | +$9.97 | 52 | -$12.10 | losing |
| JUMP, sell +50% / -50% [No] | -$2.28 | 284 | -$6.92 | 311 | +$4.64 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.35 | 45 | +$1.57 | 65 | -$3.92 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.92 | 45 | +$2.39 | 65 | -$5.31 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.97 | 48 | -$0.78 | 44 | -$2.19 | losing |
| 15m momentum, 11 min left | -$3.75 | 249 | +$6.59 | 244 | -$10.34 | losing |
| JUMP, sell when bid beats model [No] | -$5.29 | 284 | -$5.11 | 311 | -$0.18 | losing |
| near close underdog 5m | -$6.40 | 4 | -$4.27 | 2 | -$2.13 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [Both] | -$20.31 | 503 | -$20.36 | 538 | +$0.05 | losing |
| stream copy: lock at 92%+ | -$22.59 | 1001 | -$20.02 | 955 | -$2.56 | losing |
| JUMP, sell when bid beats model [Both] | -$23.97 | 503 | -$17.36 | 538 | -$6.60 | losing |
| JUMP, hold to end [Both] | -$25.01 | 504 | -$15.69 | 542 | -$9.32 | losing |
| 15m fade, 1 min left | -$27.09 | 17 | -$9.83 | 26 | -$17.25 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$27.18 | 44 | -$23.92 | 53 | -$3.25 | losing |
| JUMP, sell +50% / -50% [Up] | -$29.42 | 282 | -$19.46 | 290 | -$9.96 | losing |
| JUMP, sell when bid beats model [Up] | -$29.45 | 282 | -$20.00 | 290 | -$9.44 | losing |
| stream copy: 92%+ or call at 1:00 | -$38.16 | 1152 | -$21.75 | 1137 | -$16.41 | losing |
| JUMP, hold to end [Up] | -$39.30 | 282 | -$22.55 | 294 | -$16.76 | losing |
| JUMP any second, sell when bid beats model [No] | -$50.56 | 771 | -$16.55 | 751 | -$34.01 | losing |
| JUMP any second, sell when bid beats model [Up] | -$85.04 | 766 | -$46.87 | 762 | -$38.17 | losing |
| JUMP any second, sell when bid beats model [Both] | -$88.17 | 1097 | -$43.23 | 1088 | -$44.94 | losing |
| 5m buy the 15c dip, sell +10% | -$331.46 | 909 | -$183.33 | 903 | -$148.13 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 463 | 309 | +$17.69 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 341 | 231 | +$7.16 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 456 | 308 | +$19.67 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 334 | 231 | +$12.10 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 429 | 305 | +$33.30 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 319 | 229 | +$21.83 | -$12.52 | -$1.62 |
