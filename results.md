# Paper results

Updated 2026-12-25 20:19 UTC. 4489 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 113 | 106 | +$2.05 | 94 | +$1.35 |  | +$9.51 | +$9.66 |
| 15m, 3 min left, 90-95c, BTC $50+ | 84 | 77 | -$0.51 | 66 | -$1.08 |  | +$1.61 | -$2.95 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 68 | 63 | +$3.19 | 49 | +$0.94 |  | +$12.01 | +$14.03 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 216 | 143 | -$5.14 | 142 | -$7.70 |  | -$23.53 | -$30.56 |
| 5m underdog, 2 min left, 25-40c | 269 | 84 | +$11.43 | 172 | -$1.50 |  | +$10.57 | +$39.28 |
| 5m volatility gap 3 sigma, 4 min left | 75 | 71 | +$4.38 | 57 | +$3.41 |  | +$21.96 | +$24.42 |
| 15m momentum, 11 min left | 852 | 524 | +$5.09 | 722 | -$12.20 |  | -$11.74 | -$20.15 |
| 15m fade, 1 min left | 79 | 33 | +$16.42 | 59 | +$15.49 |  | -$11.25 | -$42.15 |
| 15m BTC-only model, 2 min left, 12c edge | 188 | 48 | -$32.98 | 141 | -$51.43 |  | -$56.14 | -$73.53 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 414 | 367 | +$14.58 | 326 | +$9.28 |  | +$54.30 | +$70.96 |
| 5m buy the 15c dip, sell +10% | 3071 | 2222 | -$364.18 | 2624 | -$501.20 |  | -$1042.16 | -$1572.11 |
| JUMP, sell when bid beats model [Up] | 1171 | 804 | -$19.12 | 822 | -$20.30 | -$56.22 | -$68.77 | -$85.97 |
| JUMP, sell when bid beats model [No] | 1184 | 747 | +$2.00 | 865 | -$14.01 | +$16.90 | +$11.37 | +$27.24 |
| JUMP, sell when bid beats model [Both] | 2039 | 1362 | -$17.71 | 1521 | -$24.75 | -$40.07 | -$65.52 | -$77.86 |
| JUMP, sell +50% / -50% [Up] | 1171 | 842 | -$11.02 | 822 | -$25.65 | -$50.22 | -$10.79 | -$33.59 |
| JUMP, sell +50% / -50% [No] | 1184 | 873 | +$4.04 | 865 | -$5.26 | +$16.68 | +$38.84 | +$29.39 |
| JUMP, sell +50% / -50% [Both] | 2039 | 1506 | -$3.01 | 1521 | -$20.46 | -$32.91 | +$30.67 | -$7.30 |
| JUMP, hold to end [Up] | 1177 | 920 | -$38.23 | 827 | -$37.42 | -$121.37 | -$159.62 | -$174.10 |
| JUMP, hold to end [No] | 1191 | 958 | +$4.30 | 868 | +$2.12 | +$42.89 | +$53.53 | +$18.37 |
| JUMP, hold to end [Both] | 2049 | 1654 | -$20.07 | 1528 | -$30.68 | -$67.12 | -$35.21 | -$84.98 |
| JUMP any second, sell when bid beats model [Up] | 2212 | 1225 | -$28.03 | 2201 | -$72.41 | -$35.56 | -$86.37 | -$105.08 |
| JUMP any second, sell when bid beats model [No] | 2186 | 1014 | -$22.29 | 2172 | -$77.81 | -$13.60 | -$83.06 | -$64.18 |
| JUMP any second, sell when bid beats model [Both] | 3180 | 1754 | -$35.20 | 3167 | -$92.88 | -$23.85 | -$157.56 | -$151.96 |
| stream copy: lock at 92%+ | 2860 | 2643 | -$12.89 | 2842 | -$18.68 |  | -$47.88 | -$61.96 |
| stream copy: 92%+ or call at 1:00 | 3344 | 2991 | -$20.77 | 3313 | -$20.72 |  | -$54.77 | -$88.39 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 630 | 592 | +$3.66 | 502 | +$4.33 |  | +$2.75 | +$15.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 628 | 442 | +$0.78 | 500 | +$0.38 |  | -$6.08 | +$0.74 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 628 | 519 | +$3.63 | 500 | +$0.68 |  | +$9.00 | +$15.84 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 628 | 587 | +$3.02 | 500 | +$3.38 |  | -$1.81 | +$11.93 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 628 | 535 | +$6.82 | 500 | +$3.95 |  | +$20.80 | +$30.92 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 628 | 569 | +$6.02 | 500 | +$3.70 |  | +$15.81 | +$27.81 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 628 | 590 | +$4.05 | 500 | +$4.60 |  | +$4.29 | +$17.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 628 | 442 | +$0.74 | 500 | +$0.38 |  | -$6.24 | +$0.58 |
| SL 5m, 3 min left, fav 90-97c, no stop | 515 | 488 | +$9.55 | 451 | +$9.37 |  | +$43.24 | +$45.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 511 | 363 | +$3.93 | 449 | +$3.42 |  | +$10.72 | +$16.05 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 511 | 426 | +$7.77 | 449 | +$5.77 |  | +$22.38 | +$35.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 511 | 481 | +$8.54 | 449 | +$9.44 |  | +$40.17 | +$40.61 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 511 | 416 | +$7.23 | 449 | +$6.17 |  | +$23.15 | +$32.52 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 511 | 456 | +$8.00 | 449 | +$7.80 |  | +$23.42 | +$36.70 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 511 | 483 | +$9.30 | 449 | +$9.05 |  | +$41.19 | +$43.80 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 511 | 363 | +$3.93 | 449 | +$3.42 |  | +$10.72 | +$16.05 |
| SL 15m, 3 min left, fav 90-97c, no stop | 188 | 175 | -$0.45 | 161 | -$0.73 |  | -$6.75 | -$2.99 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 188 | 131 | +$0.87 | 161 | +$0.98 |  | -$0.02 | +$1.28 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 188 | 152 | +$0.36 | 161 | -$0.31 |  | +$1.12 | +$0.30 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 188 | 174 | +$1.57 | 161 | +$1.43 |  | +$3.02 | +$6.90 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 188 | 148 | -$0.95 | 161 | -$1.47 |  | -$8.06 | -$7.43 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 188 | 163 | -$0.74 | 161 | -$0.90 |  | -$4.23 | -$4.82 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 188 | 174 | +$0.50 | 161 | -$0.08 |  | -$2.33 | +$1.63 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 188 | 131 | +$0.87 | 161 | +$0.98 |  | -$0.02 | +$1.28 |
| SL 15m, 5 min left, fav 90-97c, no stop | 213 | 205 | +$6.37 | 193 | +$5.59 |  | +$24.94 | +$30.49 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 211 | 148 | +$2.31 | 191 | +$0.77 |  | +$6.13 | +$9.07 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 211 | 175 | +$2.87 | 191 | +$2.10 |  | +$7.87 | +$14.41 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 211 | 199 | +$5.04 | 191 | +$4.18 |  | +$15.94 | +$23.48 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 211 | 167 | +$2.38 | 191 | +$1.82 |  | +$4.17 | +$9.87 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 211 | 189 | +$4.04 | 191 | +$3.30 |  | +$12.01 | +$18.21 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 211 | 199 | +$5.18 | 191 | +$3.86 |  | +$16.56 | +$24.18 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 211 | 148 | +$2.31 | 191 | +$0.77 |  | +$6.13 | +$9.07 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6548 | 3188 | -$569.68 |
| rest: favorite 70-90c | 3554 | 2527 | -$178.68 |
| rest: 3c under model | 6403 | 3042 | -$586.14 |
| rest: 15m at best bid | 2246 | 1122 | -$113.33 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 27696 | $134187.00 | -$10307.00 | 115650 | 101c |
| pair bot: bid and 2c under | 46187 | $228408.30 | -$17318.30 | 200230 | 102c |
| pair bot: tight balance | 22742 | $114749.80 | -$8259.80 | 101050 | 104c |
| pair bot: all window, no balancing | 144864 | $625116.40 | -$56576.40 | 551190 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 25 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$15.49 | 31 | -$22.24 | 28 | +$37.73 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.44 | 249 | +$6.91 | 200 | +$2.54 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.37 | 250 | +$7.28 | 201 | +$2.09 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.28 | 181 | +$6.19 | 145 | +$3.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.05 | 249 | +$6.72 | 200 | +$2.34 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$7.80 | 249 | +$3.43 | 200 | +$4.37 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.17 | 249 | +$2.28 | 200 | +$3.88 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$5.77 | 249 | +$2.29 | 200 | +$3.48 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.59 | 98 | +$0.57 | 95 | +$5.01 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.60 | 249 | +$2.67 | 251 | +$1.93 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$4.33 | 250 | +$2.36 | 252 | +$1.98 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$4.18 | 97 | +$0.11 | 94 | +$4.07 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.95 | 249 | +$4.20 | 251 | -$0.24 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.86 | 97 | -$0.02 | 94 | +$3.87 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.70 | 249 | +$3.30 | 251 | +$0.40 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.42 | 249 | +$0.76 | 200 | +$2.66 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.42 | 249 | +$0.76 | 200 | +$2.66 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.41 | 28 | +$2.07 | 29 | +$1.34 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.38 | 249 | +$2.63 | 251 | +$0.75 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.30 | 97 | +$1.43 | 94 | +$1.86 | holding up |
| JUMP, hold to end [No] | +$2.12 | 424 | -$2.09 | 444 | +$4.21 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.10 | 97 | +$0.73 | 94 | +$1.37 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.82 | 97 | +$0.82 | 94 | +$1.00 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.43 | 72 | +$0.27 | 89 | +$1.16 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.35 | 43 | +$2.47 | 51 | -$1.12 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.98 | 72 | +$0.89 | 89 | +$0.09 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.98 | 72 | +$0.89 | 89 | +$0.09 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.94 | 30 | +$0.54 | 19 | +$0.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.77 | 97 | +$0.36 | 94 | +$0.41 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.77 | 97 | +$0.36 | 94 | +$0.41 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.68 | 249 | +$1.25 | 251 | -$0.56 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.38 | 249 | +$1.55 | 251 | -$1.18 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.38 | 249 | +$1.55 | 251 | -$1.18 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.08 | 72 | -$0.05 | 89 | -$0.03 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.31 | 72 | +$0.11 | 89 | -$0.42 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.73 | 72 | -$0.30 | 89 | -$0.43 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.90 | 72 | -$0.16 | 89 | -$0.74 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 35 | +$1.74 | 31 | -$2.82 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.47 | 72 | -$0.28 | 89 | -$1.19 | losing |
| 5m underdog, 2 min left, 25-40c | -$1.50 | 81 | +$11.08 | 91 | -$12.59 | losing |
| JUMP, sell +50% / -50% [No] | -$5.26 | 423 | -$5.66 | 442 | +$0.40 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$7.70 | 65 | -$2.24 | 77 | -$5.46 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$12.20 | 361 | -$8.96 | 361 | -$3.24 | losing |
| JUMP, sell when bid beats model [No] | -$14.01 | 423 | -$5.31 | 442 | -$8.70 | losing |
| stream copy: lock at 92%+ | -$18.68 | 1434 | -$14.45 | 1408 | -$4.23 | losing |
| JUMP, sell when bid beats model [Up] | -$20.30 | 416 | -$27.40 | 406 | +$7.10 | losing |
| JUMP, sell +50% / -50% [Both] | -$20.46 | 746 | -$22.70 | 775 | +$2.24 | losing |
| stream copy: 92%+ or call at 1:00 | -$20.72 | 1656 | -$15.40 | 1657 | -$5.32 | losing |
| JUMP, sell when bid beats model [Both] | -$24.75 | 746 | -$24.52 | 775 | -$0.23 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.65 | 416 | -$24.87 | 406 | -$0.79 | losing |
| JUMP, hold to end [Both] | -$30.68 | 748 | -$23.95 | 780 | -$6.73 | losing |
| JUMP, hold to end [Up] | -$37.42 | 417 | -$34.12 | 410 | -$3.30 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$51.43 | 64 | -$20.45 | 77 | -$30.98 | losing |
| JUMP any second, sell when bid beats model [Up] | -$72.41 | 1120 | -$63.17 | 1081 | -$9.23 | losing |
| JUMP any second, sell when bid beats model [No] | -$77.81 | 1092 | -$26.64 | 1080 | -$51.17 | losing |
| JUMP any second, sell when bid beats model [Both] | -$92.88 | 1581 | -$56.57 | 1586 | -$36.31 | losing |
| 5m buy the 15c dip, sell +10% | -$501.20 | 1304 | -$242.04 | 1320 | -$259.16 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 662 | 438 | +$29.58 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 488 | 325 | +$9.65 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 652 | 435 | +$29.24 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 480 | 325 | +$15.63 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 610 | 428 | +$46.02 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 452 | 320 | +$30.18 | -$14.90 | -$1.62 |
