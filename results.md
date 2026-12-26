# Paper results

Updated 2026-12-26 12:25 UTC. 4746 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 115 | 108 | +$2.21 | 96 | +$1.51 |  | +$10.31 | +$10.46 |
| 15m, 3 min left, 90-95c, BTC $50+ | 84 | 77 | -$0.51 | 66 | -$1.08 |  | +$1.61 | -$2.95 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 73 | 68 | +$3.77 | 52 | +$1.38 |  | +$14.89 | +$16.92 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 232 | 154 | -$4.66 | 155 | -$8.83 |  | -$24.74 | -$29.20 |
| 5m underdog, 2 min left, 25-40c | 286 | 89 | +$9.57 | 184 | -$4.08 |  | +$4.64 | +$33.35 |
| 5m volatility gap 3 sigma, 4 min left | 79 | 74 | +$3.59 | 60 | +$2.54 |  | +$20.27 | +$20.35 |
| 15m momentum, 11 min left | 897 | 547 | -$3.09 | 758 | -$20.03 |  | -$36.78 | -$59.37 |
| 15m fade, 1 min left | 84 | 34 | +$12.85 | 62 | +$12.31 |  | -$16.86 | -$47.75 |
| 15m BTC-only model, 2 min left, 12c edge | 194 | 48 | -$39.06 | 146 | -$56.69 |  | -$64.25 | -$82.65 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 427 | 377 | +$13.82 | 336 | +$8.71 |  | +$53.72 | +$68.02 |
| 5m buy the 15c dip, sell +10% | 3248 | 2352 | -$386.55 | 2775 | -$538.38 |  | -$1110.73 | -$1674.09 |
| JUMP, sell when bid beats model [Up] | 1247 | 853 | -$24.86 | 876 | -$24.06 | -$66.23 | -$80.94 | -$108.00 |
| JUMP, sell when bid beats model [No] | 1248 | 793 | +$5.04 | 915 | -$11.61 | +$21.27 | +$17.68 | +$40.55 |
| JUMP, sell when bid beats model [Both] | 2158 | 1447 | -$17.22 | 1613 | -$24.64 | -$34.03 | -$58.07 | -$70.69 |
| JUMP, sell +50% / -50% [Up] | 1247 | 891 | -$19.20 | 876 | -$32.90 | -$64.04 | -$31.12 | -$66.25 |
| JUMP, sell +50% / -50% [No] | 1248 | 926 | +$8.91 | 915 | -$1.40 | +$24.26 | +$51.07 | +$52.36 |
| JUMP, sell +50% / -50% [Both] | 2158 | 1595 | -$4.92 | 1613 | -$23.91 | -$28.76 | +$34.62 | -$14.92 |
| JUMP, hold to end [Up] | 1253 | 973 | -$50.80 | 881 | -$47.31 | -$140.87 | -$192.60 | -$219.32 |
| JUMP, hold to end [No] | 1256 | 1018 | +$15.00 | 918 | +$11.29 | +$59.42 | +$95.71 | +$70.54 |
| JUMP, hold to end [Both] | 2169 | 1752 | -$21.43 | 1620 | -$31.23 | -$59.05 | -$34.08 | -$89.03 |
| JUMP any second, sell when bid beats model [Up] | 2338 | 1288 | -$31.42 | 2327 | -$80.55 | -$37.80 | -$91.79 | -$122.40 |
| JUMP any second, sell when bid beats model [No] | 2312 | 1072 | -$20.93 | 2298 | -$80.09 | -$11.92 | -$74.78 | -$55.85 |
| JUMP any second, sell when bid beats model [Both] | 3361 | 1846 | -$35.56 | 3348 | -$98.88 | -$22.14 | -$159.42 | -$163.03 |
| stream copy: lock at 92%+ | 3024 | 2799 | -$8.69 | 3005 | -$14.70 |  | -$33.12 | -$41.58 |
| stream copy: 92%+ or call at 1:00 | 3537 | 3170 | -$16.29 | 3502 | -$15.74 |  | -$35.90 | -$66.16 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 665 | 627 | +$6.48 | 530 | +$6.58 |  | +$16.78 | +$29.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 662 | 469 | +$1.84 | 527 | +$1.01 |  | -$3.47 | +$5.17 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 662 | 548 | +$4.61 | 527 | +$1.40 |  | +$10.67 | +$20.05 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 662 | 620 | +$4.66 | 527 | +$4.44 |  | +$5.86 | +$20.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 662 | 565 | +$8.30 | 527 | +$4.74 |  | +$25.72 | +$37.77 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 662 | 601 | +$7.65 | 527 | +$4.75 |  | +$23.18 | +$35.77 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 662 | 623 | +$5.82 | 527 | +$5.77 |  | +$12.62 | +$26.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 662 | 469 | +$1.81 | 527 | +$1.01 |  | -$3.64 | +$5.00 |
| SL 5m, 3 min left, fav 90-97c, no stop | 543 | 514 | +$9.64 | 479 | +$9.57 |  | +$41.78 | +$45.40 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 539 | 378 | +$3.00 | 477 | +$2.38 |  | +$8.57 | +$11.54 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 539 | 449 | +$8.10 | 477 | +$5.97 |  | +$23.72 | +$36.81 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 539 | 506 | +$8.34 | 477 | +$9.66 |  | +$37.50 | +$39.24 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 539 | 439 | +$8.02 | 477 | +$6.46 |  | +$26.24 | +$36.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 539 | 481 | +$8.08 | 477 | +$7.82 |  | +$22.94 | +$36.75 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 539 | 509 | +$9.39 | 477 | +$9.25 |  | +$39.74 | +$44.08 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 539 | 378 | +$3.00 | 477 | +$2.38 |  | +$8.57 | +$11.54 |
| SL 15m, 3 min left, fav 90-97c, no stop | 196 | 182 | -$0.82 | 169 | -$1.00 |  | -$9.71 | -$4.99 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 196 | 136 | +$0.96 | 169 | +$1.17 |  | -$0.20 | +$1.51 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 196 | 157 | +$0.08 | 169 | -$0.36 |  | +$0.02 | -$1.31 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 196 | 181 | +$1.19 | 169 | +$1.16 |  | +$0.06 | +$4.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 196 | 153 | -$1.09 | 169 | -$1.45 |  | -$8.88 | -$8.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 196 | 169 | -$1.12 | 169 | -$1.18 |  | -$5.52 | -$6.89 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 196 | 181 | +$0.13 | 169 | -$0.34 |  | -$5.29 | -$0.37 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 196 | 136 | +$0.96 | 169 | +$1.17 |  | -$0.20 | +$1.51 |
| SL 15m, 5 min left, fav 90-97c, no stop | 221 | 212 | +$6.00 | 201 | +$5.18 |  | +$22.25 | +$28.56 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 219 | 153 | +$2.38 | 199 | +$0.82 |  | +$6.20 | +$9.01 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 219 | 182 | +$3.21 | 199 | +$2.39 |  | +$8.90 | +$16.04 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 219 | 206 | +$4.71 | 199 | +$3.80 |  | +$13.46 | +$21.76 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 219 | 173 | +$2.16 | 199 | +$1.63 |  | +$2.23 | +$8.50 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 219 | 196 | +$4.18 | 199 | +$3.25 |  | +$11.87 | +$18.83 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 219 | 206 | +$4.81 | 199 | +$3.45 |  | +$13.87 | +$22.25 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 219 | 153 | +$2.38 | 199 | +$0.82 |  | +$6.20 | +$9.01 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6925 | 3372 | -$587.47 |
| rest: favorite 70-90c | 3761 | 2671 | -$193.54 |
| rest: 3c under model | 6776 | 3222 | -$610.83 |
| rest: 15m at best bid | 2374 | 1186 | -$121.09 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 29316 | $142076.30 | -$10896.30 | 122480 | 101c |
| pair bot: bid and 2c under | 48856 | $241851.90 | -$18371.90 | 211920 | 102c |
| pair bot: tight balance | 24086 | $121592.90 | -$8752.90 | 107090 | 104c |
| pair bot: all window, no balancing | 153342 | $662053.30 | -$60533.30 | 583570 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 25 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$12.31 | 35 | -$23.98 | 27 | +$36.30 | watch: only one half is positive |
| JUMP, hold to end [No] | +$11.29 | 456 | -$1.94 | 462 | +$13.23 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.66 | 258 | +$6.64 | 219 | +$3.02 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.57 | 260 | +$6.92 | 219 | +$2.64 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.25 | 258 | +$6.41 | 219 | +$2.83 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.71 | 191 | +$5.97 | 145 | +$2.74 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$7.82 | 258 | +$3.21 | 219 | +$4.61 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.58 | 268 | +$2.54 | 262 | +$4.04 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.46 | 258 | +$1.99 | 219 | +$4.47 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$5.97 | 258 | +$2.07 | 219 | +$3.90 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.77 | 267 | +$2.87 | 260 | +$2.90 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.18 | 105 | +$1.09 | 96 | +$4.09 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.75 | 267 | +$3.58 | 260 | +$1.17 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.74 | 267 | +$4.41 | 260 | +$0.34 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.44 | 267 | +$2.85 | 260 | +$1.60 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.80 | 104 | +$0.63 | 95 | +$3.17 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.45 | 104 | +$0.50 | 95 | +$2.95 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.25 | 104 | +$1.95 | 95 | +$1.30 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.54 | 32 | +$2.57 | 28 | -$0.02 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.39 | 104 | +$1.25 | 95 | +$1.14 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.38 | 258 | +$0.54 | 219 | +$1.84 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.38 | 258 | +$0.54 | 219 | +$1.84 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.63 | 104 | +$1.23 | 95 | +$0.39 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.51 | 46 | +$1.68 | 50 | -$0.17 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.40 | 267 | +$1.52 | 260 | -$0.12 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.38 | 30 | +$0.54 | 22 | +$0.84 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.17 | 78 | +$1.09 | 91 | +$0.08 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.17 | 78 | +$1.09 | 91 | +$0.08 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.16 | 78 | -$0.37 | 91 | +$1.52 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.01 | 267 | +$1.59 | 260 | -$0.58 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.01 | 267 | +$1.59 | 260 | -$0.58 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.82 | 104 | +$0.45 | 95 | +$0.38 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.82 | 104 | +$0.45 | 95 | +$0.38 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.34 | 78 | -$0.68 | 91 | +$0.34 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.36 | 78 | -$0.05 | 91 | -$0.31 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.00 | 78 | -$0.93 | 91 | -$0.07 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 36 | +$0.74 | 30 | -$1.82 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.18 | 78 | -$0.54 | 91 | -$0.65 | losing |
| JUMP, sell +50% / -50% [No] | -$1.40 | 455 | -$4.57 | 460 | +$3.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.45 | 78 | -$0.51 | 91 | -$0.95 | losing |
| 5m underdog, 2 min left, 25-40c | -$4.08 | 86 | +$13.38 | 98 | -$17.46 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.83 | 73 | -$1.67 | 82 | -$7.15 | losing |
| JUMP, sell when bid beats model [No] | -$11.61 | 455 | -$3.80 | 460 | -$7.80 | losing |
| stream copy: lock at 92%+ | -$14.70 | 1520 | -$15.01 | 1485 | +$0.31 | losing |
| stream copy: 92%+ or call at 1:00 | -$15.74 | 1757 | -$18.05 | 1745 | +$2.31 | losing |
| 15m momentum, 11 min left | -$20.03 | 385 | -$11.61 | 373 | -$8.41 | losing |
| JUMP, sell +50% / -50% [Both] | -$23.91 | 792 | -$23.65 | 821 | -$0.26 | losing |
| JUMP, sell when bid beats model [Up] | -$24.06 | 437 | -$29.67 | 439 | +$5.61 | losing |
| JUMP, sell when bid beats model [Both] | -$24.64 | 792 | -$25.44 | 821 | +$0.80 | losing |
| JUMP, hold to end [Both] | -$31.23 | 795 | -$25.10 | 825 | -$6.13 | losing |
| JUMP, sell +50% / -50% [Up] | -$32.90 | 437 | -$26.61 | 439 | -$6.30 | losing |
| JUMP, hold to end [Up] | -$47.31 | 439 | -$36.23 | 442 | -$11.09 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$56.69 | 70 | -$24.97 | 76 | -$31.72 | losing |
| JUMP any second, sell when bid beats model [No] | -$80.09 | 1164 | -$26.11 | 1134 | -$53.98 | losing |
| JUMP any second, sell when bid beats model [Up] | -$80.55 | 1181 | -$70.19 | 1146 | -$10.36 | losing |
| JUMP any second, sell when bid beats model [Both] | -$98.88 | 1674 | -$66.02 | 1674 | -$32.86 | losing |
| 5m buy the 15c dip, sell +10% | -$538.38 | 1389 | -$245.39 | 1386 | -$292.99 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 690 | 452 | +$27.48 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 508 | 335 | +$7.05 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 679 | 448 | +$25.89 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 500 | 335 | +$13.04 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 634 | 442 | +$46.36 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 470 | 330 | +$28.01 | -$14.90 | -$1.62 |
