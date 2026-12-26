# Paper results

Updated 2026-12-26 10:24 UTC. 4714 windows traded. No real money.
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
| 5m, 4 min left, 85-95c, 08-12 UTC | 71 | 66 | +$3.45 | 50 | +$1.04 |  | +$13.29 | +$15.32 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 232 | 154 | -$4.66 | 155 | -$8.83 |  | -$24.74 | -$29.20 |
| 5m underdog, 2 min left, 25-40c | 283 | 88 | +$10.34 | 182 | -$1.97 |  | +$5.41 | +$34.12 |
| 5m volatility gap 3 sigma, 4 min left | 79 | 74 | +$3.59 | 60 | +$2.54 |  | +$20.27 | +$20.35 |
| 15m momentum, 11 min left | 893 | 544 | -$3.33 | 755 | -$20.00 |  | -$36.02 | -$58.85 |
| 15m fade, 1 min left | 84 | 34 | +$12.85 | 62 | +$12.31 |  | -$16.86 | -$47.75 |
| 15m BTC-only model, 2 min left, 12c edge | 193 | 48 | -$38.04 | 145 | -$55.63 |  | -$63.23 | -$81.63 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 425 | 375 | +$13.50 | 334 | +$8.37 |  | +$52.28 | +$66.42 |
| 5m buy the 15c dip, sell +10% | 3226 | 2333 | -$388.49 | 2758 | -$539.88 |  | -$1117.84 | -$1683.23 |
| JUMP, sell when bid beats model [Up] | 1236 | 845 | -$25.13 | 866 | -$23.81 | -$67.44 | -$78.78 | -$107.53 |
| JUMP, sell when bid beats model [No] | 1239 | 786 | +$4.83 | 908 | -$11.55 | +$21.05 | +$18.65 | +$39.81 |
| JUMP, sell when bid beats model [Both] | 2141 | 1433 | -$18.60 | 1599 | -$25.30 | -$37.68 | -$60.41 | -$76.49 |
| JUMP, sell +50% / -50% [Up] | 1236 | 883 | -$18.92 | 866 | -$32.03 | -$63.08 | -$27.23 | -$63.74 |
| JUMP, sell +50% / -50% [No] | 1239 | 918 | +$8.15 | 908 | -$1.89 | +$21.46 | +$48.67 | +$48.61 |
| JUMP, sell +50% / -50% [Both] | 2141 | 1580 | -$6.65 | 1599 | -$24.91 | -$34.56 | +$27.00 | -$23.09 |
| JUMP, hold to end [Up] | 1242 | 965 | -$49.35 | 871 | -$45.37 | -$137.12 | -$184.21 | -$211.55 |
| JUMP, hold to end [No] | 1247 | 1009 | +$13.48 | 911 | +$9.99 | +$55.11 | +$88.12 | +$62.95 |
| JUMP, hold to end [Both] | 2152 | 1736 | -$23.49 | 1606 | -$32.62 | -$65.51 | -$42.88 | -$99.21 |
| JUMP any second, sell when bid beats model [Up] | 2321 | 1280 | -$31.29 | 2310 | -$79.82 | -$38.25 | -$89.54 | -$119.47 |
| JUMP any second, sell when bid beats model [No] | 2298 | 1063 | -$22.79 | 2284 | -$81.50 | -$13.77 | -$82.37 | -$63.65 |
| JUMP any second, sell when bid beats model [Both] | 3338 | 1834 | -$35.13 | 3325 | -$97.34 | -$21.96 | -$157.26 | -$158.99 |
| stream copy: lock at 92%+ | 3004 | 2780 | -$9.23 | 2985 | -$15.36 |  | -$35.19 | -$44.23 |
| stream copy: 92%+ or call at 1:00 | 3513 | 3147 | -$18.07 | 3479 | -$17.38 |  | -$44.11 | -$74.96 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 660 | 622 | +$6.16 | 527 | +$6.41 |  | +$15.20 | +$28.09 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 657 | 464 | +$1.52 | 524 | +$0.84 |  | -$4.85 | +$3.59 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 657 | 543 | +$4.30 | 524 | +$1.23 |  | +$9.30 | +$18.48 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 657 | 615 | +$4.35 | 524 | +$4.27 |  | +$4.29 | +$18.53 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 657 | 560 | +$7.98 | 524 | +$4.58 |  | +$24.35 | +$36.19 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 657 | 596 | +$7.33 | 524 | +$4.58 |  | +$21.61 | +$34.19 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 657 | 618 | +$5.50 | 524 | +$5.60 |  | +$11.05 | +$24.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 657 | 464 | +$1.49 | 524 | +$0.84 |  | -$5.01 | +$3.43 |
| SL 5m, 3 min left, fav 90-97c, no stop | 540 | 511 | +$9.33 | 476 | +$9.26 |  | +$40.25 | +$43.86 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 536 | 377 | +$3.16 | 474 | +$2.57 |  | +$8.89 | +$12.15 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 536 | 447 | +$8.21 | 474 | +$6.11 |  | +$24.32 | +$37.32 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 536 | 503 | +$8.03 | 474 | +$9.35 |  | +$36.07 | +$37.70 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 536 | 437 | +$8.02 | 474 | +$6.46 |  | +$26.32 | +$36.26 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 536 | 478 | +$7.78 | 474 | +$7.52 |  | +$21.50 | +$35.22 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 536 | 506 | +$9.09 | 474 | +$8.94 |  | +$38.21 | +$42.55 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 536 | 377 | +$3.16 | 474 | +$2.57 |  | +$8.89 | +$12.15 |
| SL 15m, 3 min left, fav 90-97c, no stop | 196 | 182 | -$0.82 | 169 | -$1.00 |  | -$9.71 | -$4.99 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 196 | 136 | +$0.96 | 169 | +$1.17 |  | -$0.20 | +$1.51 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 196 | 157 | +$0.08 | 169 | -$0.36 |  | +$0.02 | -$1.31 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 196 | 181 | +$1.19 | 169 | +$1.16 |  | +$0.06 | +$4.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 196 | 153 | -$1.09 | 169 | -$1.45 |  | -$8.88 | -$8.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 196 | 169 | -$1.12 | 169 | -$1.18 |  | -$5.52 | -$6.89 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 196 | 181 | +$0.13 | 169 | -$0.34 |  | -$5.29 | -$0.37 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 196 | 136 | +$0.96 | 169 | +$1.17 |  | -$0.20 | +$1.51 |
| SL 15m, 5 min left, fav 90-97c, no stop | 220 | 211 | +$5.90 | 200 | +$5.09 |  | +$21.76 | +$28.08 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 218 | 152 | +$2.29 | 198 | +$0.73 |  | +$5.91 | +$8.52 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 218 | 181 | +$3.11 | 198 | +$2.29 |  | +$8.41 | +$15.55 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 218 | 205 | +$4.61 | 198 | +$3.71 |  | +$12.98 | +$21.28 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 218 | 172 | +$2.06 | 198 | +$1.53 |  | +$1.93 | +$8.01 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 218 | 195 | +$4.09 | 198 | +$3.16 |  | +$11.39 | +$18.35 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 218 | 205 | +$4.71 | 198 | +$3.36 |  | +$13.38 | +$21.77 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 218 | 152 | +$2.29 | 198 | +$0.73 |  | +$5.91 | +$8.52 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6878 | 3349 | -$584.43 |
| rest: favorite 70-90c | 3731 | 2651 | -$190.05 |
| rest: 3c under model | 6728 | 3198 | -$607.71 |
| rest: 15m at best bid | 2358 | 1178 | -$120.35 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 29116 | $141111.70 | -$10841.70 | 121630 | 101c |
| pair bot: bid and 2c under | 48513 | $240116.60 | -$18226.60 | 210400 | 102c |
| pair bot: tight balance | 23916 | $120734.70 | -$8674.70 | 106330 | 104c |
| pair bot: all window, no balancing | 152275 | $657355.80 | -$60115.80 | 579370 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 27 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$12.31 | 34 | -$22.92 | 28 | +$35.23 | watch: only one half is positive |
| JUMP, hold to end [No] | +$9.99 | 449 | -$0.54 | 462 | +$10.53 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.35 | 257 | +$6.58 | 217 | +$2.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.26 | 259 | +$6.86 | 217 | +$2.40 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.94 | 257 | +$6.35 | 217 | +$2.59 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.37 | 189 | +$5.74 | 145 | +$2.63 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$7.52 | 257 | +$3.15 | 217 | +$4.37 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.46 | 257 | +$1.93 | 217 | +$4.53 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.41 | 264 | +$2.24 | 263 | +$4.17 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.11 | 257 | +$2.01 | 217 | +$4.10 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.60 | 263 | +$2.58 | 261 | +$3.02 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.09 | 103 | +$0.97 | 97 | +$4.12 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.58 | 263 | +$3.28 | 261 | +$1.30 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.58 | 263 | +$4.11 | 261 | +$0.46 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.27 | 263 | +$2.55 | 261 | +$1.72 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.71 | 102 | +$0.51 | 96 | +$3.20 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.36 | 102 | +$0.38 | 96 | +$2.98 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.16 | 102 | +$1.83 | 96 | +$1.33 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.57 | 257 | +$0.48 | 217 | +$2.08 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.57 | 257 | +$0.48 | 217 | +$2.08 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.54 | 31 | +$2.50 | 29 | +$0.05 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.29 | 102 | +$1.13 | 96 | +$1.17 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.53 | 102 | +$1.11 | 96 | +$0.42 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.51 | 45 | +$1.61 | 51 | -$0.10 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.23 | 263 | +$1.22 | 261 | +$0.01 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.17 | 77 | +$1.02 | 92 | +$0.15 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.17 | 77 | +$1.02 | 92 | +$0.15 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.16 | 77 | -$0.44 | 92 | +$1.60 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.04 | 30 | +$0.54 | 20 | +$0.50 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.84 | 263 | +$1.30 | 261 | -$0.46 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.84 | 263 | +$1.30 | 261 | -$0.46 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.73 | 102 | +$0.53 | 96 | +$0.20 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.73 | 102 | +$0.53 | 96 | +$0.20 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.34 | 77 | -$0.75 | 92 | +$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.36 | 77 | -$0.12 | 92 | -$0.24 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.00 | 77 | -$1.00 | 92 | +$0.01 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 36 | +$0.74 | 30 | -$1.82 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.18 | 77 | -$0.61 | 92 | -$0.58 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.45 | 77 | -$0.58 | 92 | -$0.88 | losing |
| JUMP, sell +50% / -50% [No] | -$1.89 | 448 | -$4.31 | 460 | +$2.42 | losing |
| 5m underdog, 2 min left, 25-40c | -$1.97 | 86 | +$13.38 | 96 | -$15.35 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.83 | 72 | -$0.64 | 83 | -$8.19 | losing |
| JUMP, sell when bid beats model [No] | -$11.55 | 448 | -$3.21 | 460 | -$8.34 | losing |
| stream copy: lock at 92%+ | -$15.36 | 1509 | -$15.78 | 1476 | +$0.43 | losing |
| stream copy: 92%+ or call at 1:00 | -$17.38 | 1745 | -$19.61 | 1734 | +$2.22 | losing |
| 15m momentum, 11 min left | -$20.00 | 381 | -$10.99 | 374 | -$9.00 | losing |
| JUMP, sell when bid beats model [Up] | -$23.81 | 435 | -$29.69 | 431 | +$5.88 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.91 | 785 | -$24.40 | 814 | -$0.51 | losing |
| JUMP, sell when bid beats model [Both] | -$25.30 | 785 | -$24.92 | 814 | -$0.38 | losing |
| JUMP, sell +50% / -50% [Up] | -$32.03 | 435 | -$27.54 | 431 | -$4.49 | losing |
| JUMP, hold to end [Both] | -$32.62 | 788 | -$25.69 | 818 | -$6.93 | losing |
| JUMP, hold to end [Up] | -$45.37 | 437 | -$37.58 | 434 | -$7.78 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$55.63 | 69 | -$23.93 | 76 | -$31.70 | losing |
| JUMP any second, sell when bid beats model [Up] | -$79.82 | 1177 | -$69.27 | 1133 | -$10.55 | losing |
| JUMP any second, sell when bid beats model [No] | -$81.50 | 1156 | -$25.69 | 1128 | -$55.82 | losing |
| JUMP any second, sell when bid beats model [Both] | -$97.34 | 1666 | -$65.00 | 1659 | -$32.33 | losing |
| 5m buy the 15c dip, sell +10% | -$539.88 | 1379 | -$247.51 | 1379 | -$292.37 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 686 | 450 | +$28.09 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 505 | 334 | +$9.00 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 676 | 447 | +$27.76 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 497 | 334 | +$14.98 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 630 | 439 | +$45.80 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 467 | 328 | +$28.73 | -$14.90 | -$1.62 |
