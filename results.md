# Paper results

Updated 2026-12-26 06:22 UTC. 4650 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 114 | 107 | +$2.10 | 95 | +$1.41 |  | +$9.77 | +$9.91 |
| 15m, 3 min left, 90-95c, BTC $50+ | 84 | 77 | -$0.51 | 66 | -$1.08 |  | +$1.61 | -$2.95 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 68 | 63 | +$3.19 | 49 | +$0.94 |  | +$12.01 | +$14.03 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 227 | 151 | -$4.13 | 150 | -$8.37 |  | -$24.65 | -$26.57 |
| 5m underdog, 2 min left, 25-40c | 280 | 88 | +$13.39 | 180 | +$0.13 |  | +$8.46 | +$37.17 |
| 5m volatility gap 3 sigma, 4 min left | 77 | 72 | +$3.43 | 59 | +$2.44 |  | +$20.00 | +$19.60 |
| 15m momentum, 11 min left | 880 | 538 | -$1.18 | 744 | -$19.73 |  | -$29.07 | -$46.97 |
| 15m fade, 1 min left | 83 | 34 | +$13.85 | 62 | +$12.31 |  | -$15.86 | -$46.75 |
| 15m BTC-only model, 2 min left, 12c edge | 192 | 48 | -$37.04 | 145 | -$55.63 |  | -$62.23 | -$80.63 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 419 | 371 | +$14.43 | 331 | +$9.05 |  | +$53.57 | +$70.23 |
| 5m buy the 15c dip, sell +10% | 3182 | 2304 | -$379.39 | 2722 | -$528.14 |  | -$1091.47 | -$1641.33 |
| JUMP, sell when bid beats model [Up] | 1216 | 834 | -$22.83 | 853 | -$23.59 | -$62.15 | -$79.60 | -$104.48 |
| JUMP, sell when bid beats model [No] | 1221 | 774 | +$4.41 | 892 | -$11.35 | +$19.67 | +$18.96 | +$38.50 |
| JUMP, sell when bid beats model [Both] | 2109 | 1413 | -$17.88 | 1574 | -$25.28 | -$38.16 | -$59.74 | -$77.24 |
| JUMP, sell +50% / -50% [Up] | 1216 | 872 | -$15.84 | 853 | -$30.55 | -$57.59 | -$25.53 | -$57.18 |
| JUMP, sell +50% / -50% [No] | 1221 | 903 | +$6.96 | 892 | -$2.28 | +$18.30 | +$47.40 | +$42.94 |
| JUMP, sell +50% / -50% [Both] | 2109 | 1558 | -$4.71 | 1574 | -$23.39 | -$32.96 | +$29.80 | -$14.60 |
| JUMP, hold to end [Up] | 1222 | 953 | -$44.78 | 858 | -$42.48 | -$127.64 | -$179.26 | -$204.76 |
| JUMP, hold to end [No] | 1229 | 992 | +$10.39 | 895 | +$7.46 | +$51.53 | +$74.34 | +$47.55 |
| JUMP, hold to end [Both] | 2120 | 1711 | -$22.65 | 1581 | -$31.92 | -$63.63 | -$35.99 | -$95.15 |
| JUMP any second, sell when bid beats model [Up] | 2290 | 1264 | -$30.33 | 2279 | -$77.47 | -$36.60 | -$88.82 | -$117.42 |
| JUMP any second, sell when bid beats model [No] | 2268 | 1051 | -$22.14 | 2254 | -$80.01 | -$12.73 | -$80.06 | -$61.00 |
| JUMP any second, sell when bid beats model [Both] | 3295 | 1813 | -$35.70 | 3282 | -$96.55 | -$23.62 | -$154.97 | -$156.76 |
| stream copy: lock at 92%+ | 2961 | 2738 | -$11.41 | 2942 | -$17.35 |  | -$44.84 | -$55.08 |
| stream copy: 92%+ or call at 1:00 | 3465 | 3102 | -$18.86 | 3432 | -$21.40 |  | -$45.58 | -$78.75 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 652 | 614 | +$5.62 | 521 | +$6.03 |  | +$12.46 | +$25.35 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 649 | 458 | +$1.50 | 518 | +$0.72 |  | -$4.03 | +$3.66 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 649 | 537 | +$4.37 | 518 | +$1.12 |  | +$10.87 | +$19.04 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 649 | 607 | +$3.80 | 518 | +$3.89 |  | +$1.55 | +$15.79 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 649 | 553 | +$7.66 | 518 | +$4.47 |  | +$23.12 | +$34.62 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 649 | 588 | +$6.78 | 518 | +$4.20 |  | +$18.87 | +$31.45 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 649 | 610 | +$4.96 | 518 | +$5.22 |  | +$8.31 | +$22.01 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 649 | 458 | +$1.47 | 518 | +$0.72 |  | -$4.20 | +$3.50 |
| SL 5m, 3 min left, fav 90-97c, no stop | 535 | 506 | +$8.81 | 471 | +$8.63 |  | +$38.77 | +$41.33 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 531 | 375 | +$3.50 | 469 | +$3.01 |  | +$9.37 | +$13.62 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 531 | 443 | +$8.10 | 469 | +$6.07 |  | +$24.27 | +$37.00 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 531 | 499 | +$7.84 | 469 | +$8.72 |  | +$35.85 | +$36.98 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 531 | 433 | +$7.81 | 469 | +$6.76 |  | +$26.09 | +$35.48 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 531 | 474 | +$7.84 | 469 | +$7.48 |  | +$21.80 | +$35.77 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 531 | 501 | +$8.57 | 469 | +$8.31 |  | +$36.72 | +$40.02 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 531 | 375 | +$3.50 | 469 | +$3.01 |  | +$9.37 | +$13.62 |
| SL 15m, 3 min left, fav 90-97c, no stop | 191 | 178 | -$0.25 | 164 | -$0.43 |  | -$5.75 | -$1.99 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 191 | 133 | +$0.90 | 164 | +$1.08 |  | -$0.14 | +$1.39 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 191 | 154 | +$0.29 | 164 | -$0.26 |  | +$0.63 | -$0.07 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 191 | 177 | +$1.77 | 164 | +$1.72 |  | +$4.03 | +$7.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 191 | 150 | -$1.01 | 164 | -$1.44 |  | -$8.55 | -$7.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 191 | 165 | -$0.93 | 164 | -$1.00 |  | -$5.31 | -$5.77 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 191 | 177 | +$0.70 | 164 | +$0.22 |  | -$1.32 | +$2.64 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 191 | 133 | +$0.90 | 164 | +$1.08 |  | -$0.14 | +$1.39 |
| SL 15m, 5 min left, fav 90-97c, no stop | 218 | 209 | +$5.65 | 198 | +$4.88 |  | +$20.70 | +$26.84 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 216 | 150 | +$2.04 | 196 | +$0.52 |  | +$5.59 | +$7.71 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 216 | 179 | +$2.87 | 196 | +$2.08 |  | +$7.35 | +$14.32 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 216 | 203 | +$4.37 | 196 | +$3.50 |  | +$11.91 | +$20.04 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 216 | 170 | +$1.81 | 196 | +$1.32 |  | +$1.61 | +$6.95 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 216 | 193 | +$3.84 | 196 | +$2.95 |  | +$10.33 | +$17.11 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 216 | 203 | +$4.46 | 196 | +$3.15 |  | +$12.32 | +$20.53 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 216 | 150 | +$2.04 | 196 | +$0.52 |  | +$5.59 | +$7.71 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6785 | 3304 | -$585.82 |
| rest: favorite 70-90c | 3679 | 2617 | -$183.61 |
| rest: 3c under model | 6636 | 3154 | -$607.53 |
| rest: 15m at best bid | 2326 | 1162 | -$117.35 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 28699 | $139084.70 | -$10684.70 | 119830 | 101c |
| pair bot: bid and 2c under | 47814 | $236628.30 | -$17988.30 | 207290 | 102c |
| pair bot: tight balance | 23556 | $118908.10 | -$8558.10 | 104690 | 104c |
| pair bot: all window, no balancing | 150139 | $648104.70 | -$58984.70 | 571290 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 25 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$12.31 | 33 | -$21.87 | 29 | +$34.18 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.05 | 189 | +$5.74 | 142 | +$3.31 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$8.72 | 255 | +$7.29 | 214 | +$1.43 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$8.63 | 257 | +$7.78 | 214 | +$0.85 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.31 | 255 | +$7.10 | 214 | +$1.21 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$7.48 | 255 | +$3.81 | 214 | +$3.66 | holding up |
| JUMP, hold to end [No] | +$7.46 | 445 | -$1.52 | 450 | +$8.98 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.76 | 255 | +$2.67 | 214 | +$4.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.07 | 255 | +$2.67 | 214 | +$3.39 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.03 | 261 | +$2.01 | 260 | +$4.02 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.22 | 260 | +$2.34 | 258 | +$2.88 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$4.88 | 103 | +$0.97 | 95 | +$3.91 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.47 | 260 | +$3.88 | 258 | +$0.59 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.20 | 260 | +$3.04 | 258 | +$1.15 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.89 | 260 | +$2.31 | 258 | +$1.58 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.50 | 102 | +$0.51 | 94 | +$2.99 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.15 | 102 | +$0.38 | 94 | +$2.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.01 | 255 | +$1.15 | 214 | +$1.86 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.01 | 255 | +$1.15 | 214 | +$1.86 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.95 | 102 | +$1.83 | 94 | +$1.12 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.44 | 30 | +$2.29 | 29 | +$0.15 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.08 | 102 | +$1.13 | 94 | +$0.95 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.72 | 74 | -$0.68 | 90 | +$2.40 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.41 | 44 | +$1.46 | 51 | -$0.05 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.32 | 102 | +$1.11 | 94 | +$0.21 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.12 | 260 | +$0.99 | 258 | +$0.13 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.08 | 74 | +$0.78 | 90 | +$0.30 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.08 | 74 | +$0.78 | 90 | +$0.30 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.94 | 30 | +$0.54 | 19 | +$0.40 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.72 | 260 | +$1.06 | 258 | -$0.34 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.72 | 260 | +$1.06 | 258 | -$0.34 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.52 | 102 | +$0.53 | 94 | -$0.01 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.52 | 102 | +$0.53 | 94 | -$0.01 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.22 | 74 | -$0.99 | 90 | +$1.21 | watch: only one half is positive |
| 5m underdog, 2 min left, 25-40c | +$0.13 | 83 | +$8.97 | 97 | -$8.84 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.26 | 74 | -$0.36 | 90 | +$0.10 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.43 | 74 | -$1.24 | 90 | +$0.81 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.00 | 74 | -$0.85 | 90 | -$0.16 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 36 | +$0.74 | 30 | -$1.82 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.44 | 74 | -$0.82 | 90 | -$0.62 | losing |
| JUMP, sell +50% / -50% [No] | -$2.28 | 444 | -$5.15 | 448 | +$2.86 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.37 | 65 | -$2.24 | 85 | -$6.13 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$11.35 | 444 | -$4.19 | 448 | -$7.16 | losing |
| stream copy: lock at 92%+ | -$17.35 | 1486 | -$15.12 | 1456 | -$2.23 | losing |
| 15m momentum, 11 min left | -$19.73 | 377 | -$10.12 | 367 | -$9.61 | losing |
| stream copy: 92%+ or call at 1:00 | -$21.40 | 1719 | -$18.55 | 1713 | -$2.85 | losing |
| JUMP, sell +50% / -50% [Both] | -$23.39 | 778 | -$24.30 | 796 | +$0.92 | losing |
| JUMP, sell when bid beats model [Up] | -$23.59 | 431 | -$28.97 | 422 | +$5.39 | losing |
| JUMP, sell when bid beats model [Both] | -$25.28 | 778 | -$25.07 | 796 | -$0.20 | losing |
| JUMP, sell +50% / -50% [Up] | -$30.55 | 431 | -$26.71 | 422 | -$3.84 | losing |
| JUMP, hold to end [Both] | -$31.92 | 781 | -$26.44 | 800 | -$5.48 | losing |
| JUMP, hold to end [Up] | -$42.48 | 433 | -$37.46 | 425 | -$5.02 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$55.63 | 67 | -$23.62 | 78 | -$32.01 | losing |
| JUMP any second, sell when bid beats model [Up] | -$77.47 | 1156 | -$64.54 | 1123 | -$12.93 | losing |
| JUMP any second, sell when bid beats model [No] | -$80.01 | 1139 | -$26.61 | 1115 | -$53.40 | losing |
| JUMP any second, sell when bid beats model [Both] | -$96.55 | 1640 | -$60.53 | 1642 | -$36.02 | losing |
| 5m buy the 15c dip, sell +10% | -$528.14 | 1356 | -$249.26 | 1366 | -$278.88 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 677 | 446 | +$32.07 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 500 | 332 | +$11.78 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 667 | 443 | +$31.74 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 492 | 332 | +$17.76 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 624 | 435 | +$46.73 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 464 | 326 | +$29.40 | -$14.90 | -$1.62 |
