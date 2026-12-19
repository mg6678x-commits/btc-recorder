# Paper results

Updated 2026-12-19 07:28 UTC. 2009 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 6 | 0 | -$6.12 | 4 | -$4.27 |  | -$6.12 | -$6.12 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 50 | 50 | +$4.30 | 39 | +$3.26 |  | +$20.53 | +$20.53 |
| 15m, 3 min left, 90-95c, BTC $50+ | 44 | 44 | +$3.73 | 33 | +$2.68 |  | +$17.78 | +$17.78 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 35 | 32 | +$1.03 | 23 | -$0.29 |  | +$3.30 | +$3.57 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 99 | 66 | -$0.17 | 65 | -$2.24 |  | -$4.55 | -$1.84 |
| 5m underdog, 2 min left, 25-40c | 127 | 41 | +$14.09 | 75 | +$4.79 |  | +$20.92 | +$46.29 |
| 5m volatility gap 3 sigma, 4 min left | 35 | 34 | +$2.75 | 26 | +$1.85 |  | +$16.55 | +$16.55 |
| 15m momentum, 11 min left | 391 | 234 | +$3.29 | 320 | -$7.54 |  | +$18.39 | -$1.58 |
| 15m fade, 1 min left | 33 | 13 | -$11.47 | 26 | -$19.42 |  | -$21.40 | -$33.84 |
| 15m BTC-only model, 2 min left, 12c edge | 82 | 23 | -$7.47 | 58 | -$16.61 |  | -$16.76 | -$28.06 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 208 | 189 | +$11.07 | 163 | +$6.47 |  | +$44.03 | +$55.26 |
| 5m buy the 15c dip, sell +10% | 1356 | 973 | -$183.15 | 1156 | -$217.70 |  | -$508.18 | -$761.59 |
| JUMP, sell when bid beats model [Up] | 505 | 322 | -$28.86 | 358 | -$23.89 | -$89.15 | -$76.81 | -$114.78 |
| JUMP, sell when bid beats model [No] | 526 | 335 | +$8.31 | 370 | -$2.02 | +$23.61 | +$18.71 | +$38.57 |
| JUMP, sell when bid beats model [Both] | 877 | 569 | -$16.86 | 647 | -$19.32 | -$58.77 | -$70.51 | -$63.52 |
| JUMP, sell +50% / -50% [Up] | 505 | 342 | -$19.61 | 358 | -$24.32 | -$75.17 | -$42.60 | -$73.71 |
| JUMP, sell +50% / -50% [No] | 526 | 384 | -$2.41 | 370 | -$7.00 | +$0.98 | +$7.34 | -$5.60 |
| JUMP, sell +50% / -50% [Both] | 877 | 629 | -$16.34 | 647 | -$23.29 | -$68.64 | -$36.22 | -$71.07 |
| JUMP, hold to end [Up] | 506 | 377 | -$37.53 | 358 | -$28.86 | -$119.14 | -$125.43 | -$165.11 |
| JUMP, hold to end [No] | 527 | 424 | -$1.33 | 371 | -$1.33 | +$16.14 | +$20.89 | -$9.05 |
| JUMP, hold to end [Both] | 879 | 699 | -$21.85 | 648 | -$20.80 | -$74.86 | -$53.86 | -$101.80 |
| JUMP any second, sell when bid beats model [Up] | 995 | 533 | -$31.73 | 988 | -$49.11 | -$55.16 | -$88.24 | -$126.96 |
| JUMP any second, sell when bid beats model [No] | 980 | 471 | +$7.41 | 977 | -$19.87 | +$16.93 | +$6.73 | +$22.27 |
| JUMP any second, sell when bid beats model [Both] | 1413 | 779 | -$23.54 | 1407 | -$46.46 | -$27.23 | -$97.08 | -$89.85 |
| stream copy: lock at 92%+ | 1292 | 1192 | -$7.20 | 1288 | -$9.34 |  | -$24.55 | -$35.43 |
| stream copy: 92%+ or call at 1:00 | 1490 | 1335 | -$7.30 | 1478 | -$7.17 |  | -$1.65 | -$28.33 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 277 | 261 | +$2.18 | 222 | +$0.22 |  | +$7.91 | +$9.80 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 276 | 197 | +$2.04 | 221 | +$1.19 |  | +$2.72 | +$7.09 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 276 | 233 | +$3.80 | 221 | +$1.20 |  | +$16.34 | +$17.55 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 276 | 260 | +$2.78 | 221 | +$0.81 |  | +$10.65 | +$12.83 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 276 | 243 | +$6.04 | 221 | +$3.53 |  | +$24.70 | +$28.80 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 276 | 256 | +$5.94 | 221 | +$3.03 |  | +$22.56 | +$27.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 276 | 260 | +$2.59 | 221 | +$0.54 |  | +$9.61 | +$11.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 276 | 197 | +$2.04 | 221 | +$1.19 |  | +$2.72 | +$7.09 |
| SL 5m, 3 min left, fav 90-97c, no stop | 255 | 241 | +$3.97 | 222 | +$4.97 |  | +$16.44 | +$18.34 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 252 | 168 | -$0.35 | 221 | +$0.13 |  | -$2.29 | -$1.68 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 252 | 202 | +$1.19 | 221 | +$1.23 |  | -$3.72 | +$3.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 252 | 235 | +$2.32 | 221 | +$4.60 |  | +$10.17 | +$10.62 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 252 | 195 | +$0.78 | 221 | +$1.27 |  | +$0.37 | +$2.39 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 252 | 218 | -$0.26 | 221 | +$1.12 |  | -$10.84 | -$4.03 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 252 | 237 | +$3.46 | 221 | +$4.41 |  | +$13.09 | +$15.72 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 252 | 168 | -$0.35 | 221 | +$0.13 |  | -$2.29 | -$1.68 |
| SL 15m, 3 min left, fav 90-97c, no stop | 74 | 70 | +$1.26 | 62 | +$0.22 |  | +$3.76 | +$5.33 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 74 | 55 | +$1.41 | 62 | +$0.81 |  | +$3.17 | +$5.31 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 74 | 61 | +$0.97 | 62 | -$0.19 |  | +$4.50 | +$4.26 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 74 | 70 | +$1.69 | 62 | +$0.65 |  | +$5.88 | +$7.44 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 74 | 58 | +$0.58 | 62 | -$0.65 |  | +$2.04 | +$1.65 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 74 | 64 | +$0.31 | 62 | -$0.34 |  | +$4.26 | +$1.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 74 | 70 | +$1.55 | 62 | +$0.41 |  | +$5.21 | +$6.77 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 74 | 55 | +$1.41 | 62 | +$0.81 |  | +$3.17 | +$5.31 |
| SL 15m, 5 min left, fav 90-97c, no stop | 88 | 82 | -$0.03 | 82 | -$0.62 |  | -$5.81 | -$1.39 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 87 | 56 | +$0.21 | 81 | -$0.24 |  | +$1.72 | +$0.19 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 87 | 67 | +$0.12 | 81 | -$0.46 |  | -$0.10 | +$1.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 87 | 79 | -$0.42 | 81 | -$1.08 |  | -$8.45 | -$3.51 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 87 | 63 | +$0.77 | 81 | -$0.15 |  | +$2.52 | +$3.03 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 87 | 75 | +$0.79 | 81 | +$0.24 |  | -$1.76 | +$2.20 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 87 | 79 | -$0.47 | 81 | -$1.21 |  | -$8.79 | -$3.77 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 87 | 56 | +$0.21 | 81 | -$0.24 |  | +$1.72 | +$0.19 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2912 | 1409 | -$320.14 |
| rest: favorite 70-90c | 1602 | 1146 | -$70.93 |
| rest: 3c under model | 2856 | 1353 | -$327.86 |
| rest: 15m at best bid | 1004 | 501 | -$44.40 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 12311 | $59554.10 | -$4654.10 | 51330 | 101c |
| pair bot: bid and 2c under | 20479 | $101054.70 | -$7684.70 | 88630 | 102c |
| pair bot: tight balance | 10072 | $50740.90 | -$3550.90 | 44660 | 104c |
| pair bot: all window, no balancing | 64391 | $278368.50 | -$23788.50 | 246390 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 17 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.47 | 81 | +$3.09 | 82 | +$3.37 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$4.97 | 112 | +$1.01 | 110 | +$3.96 | holding up |
| 5m underdog, 2 min left, 25-40c | +$4.79 | 40 | +$9.55 | 35 | -$4.76 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$4.60 | 112 | +$0.28 | 109 | +$4.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.41 | 112 | +$0.48 | 109 | +$3.93 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.53 | 105 | +$0.67 | 116 | +$2.85 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$3.26 | 24 | +$2.08 | 15 | +$1.18 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.03 | 105 | +$0.79 | 116 | +$2.23 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.68 | 19 | +$1.60 | 14 | +$1.08 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$1.85 | 11 | +$0.22 | 15 | +$1.63 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.27 | 112 | +$0.67 | 109 | +$0.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.23 | 112 | +$0.75 | 109 | +$0.48 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.20 | 105 | +$0.94 | 116 | +$0.25 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.19 | 105 | +$0.74 | 116 | +$0.45 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.19 | 105 | +$0.74 | 116 | +$0.45 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.12 | 112 | +$0.26 | 109 | +$0.86 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.81 | 32 | +$0.52 | 30 | +$0.29 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.81 | 32 | +$0.52 | 30 | +$0.29 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.81 | 105 | -$1.49 | 116 | +$2.30 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.65 | 32 | +$1.59 | 30 | -$0.94 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.54 | 105 | -$1.76 | 116 | +$2.30 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.41 | 32 | +$1.52 | 30 | -$1.11 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.24 | 47 | +$0.07 | 34 | +$0.17 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.22 | 32 | +$1.48 | 30 | -$1.26 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.22 | 105 | -$2.11 | 117 | +$2.34 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.13 | 112 | +$1.16 | 109 | -$1.03 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.13 | 112 | +$1.16 | 109 | -$1.03 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.15 | 47 | -$0.36 | 34 | +$0.21 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.19 | 32 | +$0.04 | 30 | -$0.23 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.24 | 47 | -$0.37 | 34 | +$0.13 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.24 | 47 | -$0.37 | 34 | +$0.13 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.29 | 11 | +$0.60 | 12 | -$0.89 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.34 | 32 | +$0.66 | 30 | -$1.00 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.46 | 47 | -$0.77 | 34 | +$0.31 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.62 | 48 | -$0.75 | 34 | +$0.13 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.65 | 32 | +$0.28 | 30 | -$0.93 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$1.08 | 47 | -$0.58 | 34 | -$0.50 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.21 | 47 | -$0.58 | 34 | -$0.62 | losing |
| JUMP, hold to end [No] | -$1.33 | 184 | +$2.44 | 187 | -$3.77 | losing |
| JUMP, sell when bid beats model [No] | -$2.02 | 184 | +$0.91 | 186 | -$2.92 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.24 | 36 | -$2.51 | 29 | +$0.26 | losing |
| near close underdog 5m | -$4.27 | 3 | -$3.20 | 1 | -$1.07 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$7.00 | 184 | +$0.37 | 186 | -$7.37 | losing |
| stream copy: 92%+ or call at 1:00 | -$7.17 | 733 | -$13.15 | 745 | +$5.97 | losing |
| 15m momentum, 11 min left | -$7.54 | 155 | +$9.99 | 165 | -$17.52 | losing |
| stream copy: lock at 92%+ | -$9.34 | 646 | -$10.49 | 642 | +$1.15 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$16.61 | 27 | -$10.70 | 31 | -$5.92 | losing |
| JUMP, sell when bid beats model [Both] | -$19.32 | 320 | -$2.81 | 327 | -$16.51 | losing |
| 15m fade, 1 min left | -$19.42 | 10 | -$4.72 | 16 | -$14.69 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$19.87 | 499 | -$5.37 | 478 | -$14.50 | losing |
| JUMP, hold to end [Both] | -$20.80 | 320 | -$4.47 | 328 | -$16.33 | losing |
| JUMP, sell +50% / -50% [Both] | -$23.29 | 320 | -$8.25 | 327 | -$15.03 | losing |
| JUMP, sell when bid beats model [Up] | -$23.89 | 173 | -$7.79 | 185 | -$16.10 | losing |
| JUMP, sell +50% / -50% [Up] | -$24.32 | 173 | -$13.47 | 185 | -$10.85 | losing |
| JUMP, hold to end [Up] | -$28.86 | 173 | -$11.13 | 185 | -$17.73 | losing |
| JUMP any second, sell when bid beats model [Both] | -$46.46 | 702 | -$17.71 | 705 | -$28.75 | losing |
| JUMP any second, sell when bid beats model [Up] | -$49.11 | 479 | -$28.31 | 509 | -$20.80 | losing |
| 5m buy the 15c dip, sell +10% | -$217.70 | 584 | -$124.65 | 572 | -$93.05 | losing |
