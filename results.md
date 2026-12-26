# Paper results

Updated 2026-12-26 14:25 UTC. 4778 windows traded. No real money.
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
| 5m underdog, 2 min left, 25-40c | 287 | 89 | +$8.56 | 185 | -$5.13 |  | +$2.62 | +$31.33 |
| 5m volatility gap 3 sigma, 4 min left | 80 | 75 | +$3.69 | 61 | +$2.64 |  | +$20.56 | +$20.84 |
| 15m momentum, 11 min left | 904 | 551 | -$3.16 | 764 | -$21.15 |  | -$36.52 | -$60.16 |
| 15m fade, 1 min left | 84 | 34 | +$12.85 | 62 | +$12.31 |  | -$16.86 | -$47.75 |
| 15m BTC-only model, 2 min left, 12c edge | 196 | 49 | -$39.76 | 147 | -$56.33 |  | -$65.97 | -$84.37 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 428 | 378 | +$13.91 | 337 | +$8.80 |  | +$54.20 | +$68.51 |
| 5m buy the 15c dip, sell +10% | 3269 | 2370 | -$384.23 | 2793 | -$539.35 |  | -$1104.83 | -$1663.08 |
| JUMP, sell when bid beats model [Up] | 1258 | 862 | -$23.67 | 885 | -$23.94 | -$64.80 | -$81.03 | -$103.32 |
| JUMP, sell when bid beats model [No] | 1255 | 798 | +$5.60 | 918 | -$10.66 | +$23.27 | +$18.78 | +$42.76 |
| JUMP, sell when bid beats model [Both] | 2173 | 1458 | -$16.73 | 1625 | -$23.57 | -$33.02 | -$56.58 | -$68.56 |
| JUMP, sell +50% / -50% [Up] | 1258 | 900 | -$18.74 | 885 | -$33.21 | -$64.05 | -$32.65 | -$64.81 |
| JUMP, sell +50% / -50% [No] | 1255 | 931 | +$9.00 | 918 | -$0.45 | +$25.78 | +$49.71 | +$52.17 |
| JUMP, sell +50% / -50% [Both] | 2173 | 1606 | -$5.27 | 1625 | -$23.27 | -$29.30 | +$34.55 | -$16.50 |
| JUMP, hold to end [Up] | 1264 | 982 | -$50.65 | 890 | -$48.19 | -$142.10 | -$196.74 | -$219.84 |
| JUMP, hold to end [No] | 1263 | 1023 | +$14.20 | 921 | +$12.24 | +$60.06 | +$91.40 | +$65.96 |
| JUMP, hold to end [Both] | 2184 | 1763 | -$23.34 | 1632 | -$31.16 | -$62.05 | -$38.01 | -$97.54 |
| JUMP any second, sell when bid beats model [Up] | 2355 | 1299 | -$30.59 | 2344 | -$80.45 | -$38.10 | -$93.73 | -$124.64 |
| JUMP any second, sell when bid beats model [No] | 2327 | 1078 | -$21.23 | 2313 | -$81.03 | -$12.81 | -$74.91 | -$58.42 |
| JUMP any second, sell when bid beats model [Both] | 3384 | 1858 | -$35.97 | 3371 | -$100.44 | -$22.86 | -$159.04 | -$163.53 |
| stream copy: lock at 92%+ | 3041 | 2816 | -$7.36 | 3022 | -$13.45 |  | -$26.57 | -$34.95 |
| stream copy: 92%+ or call at 1:00 | 3561 | 3194 | -$11.59 | 3526 | -$11.84 |  | -$12.46 | -$42.64 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 671 | 633 | +$6.80 | 534 | +$6.79 |  | +$18.39 | +$31.28 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 667 | 474 | +$2.11 | 530 | +$1.17 |  | -$2.12 | +$6.52 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 667 | 553 | +$4.88 | 530 | +$1.56 |  | +$12.02 | +$21.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 667 | 625 | +$4.93 | 530 | +$4.60 |  | +$7.21 | +$21.45 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 667 | 570 | +$8.57 | 530 | +$4.90 |  | +$27.07 | +$39.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 667 | 606 | +$7.92 | 530 | +$4.91 |  | +$24.54 | +$37.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 667 | 628 | +$6.09 | 530 | +$5.93 |  | +$13.97 | +$27.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 667 | 474 | +$2.08 | 530 | +$1.17 |  | -$2.29 | +$6.36 |
| SL 5m, 3 min left, fav 90-97c, no stop | 549 | 520 | +$10.09 | 483 | +$9.96 |  | +$44.01 | +$47.63 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 545 | 384 | +$3.45 | 481 | +$2.77 |  | +$10.20 | +$13.45 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 545 | 455 | +$8.55 | 481 | +$6.36 |  | +$25.35 | +$39.01 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 545 | 512 | +$8.79 | 481 | +$10.05 |  | +$39.73 | +$41.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 545 | 445 | +$8.47 | 481 | +$6.85 |  | +$27.87 | +$38.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 545 | 487 | +$8.53 | 481 | +$8.21 |  | +$25.17 | +$38.99 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 545 | 515 | +$9.84 | 481 | +$9.63 |  | +$41.97 | +$46.31 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 545 | 384 | +$3.45 | 481 | +$2.77 |  | +$10.20 | +$13.45 |
| SL 15m, 3 min left, fav 90-97c, no stop | 197 | 183 | -$0.77 | 170 | -$0.90 |  | -$9.46 | -$4.73 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 197 | 137 | +$1.01 | 170 | +$1.27 |  | -$0.04 | +$1.77 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 197 | 158 | +$0.13 | 170 | -$0.27 |  | +$0.18 | -$1.05 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 197 | 182 | +$1.25 | 170 | +$1.25 |  | +$0.32 | +$5.16 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 197 | 154 | -$1.03 | 170 | -$1.36 |  | -$8.73 | -$8.10 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 197 | 170 | -$1.07 | 170 | -$1.09 |  | -$5.26 | -$6.63 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 197 | 182 | +$0.18 | 170 | -$0.25 |  | -$5.04 | -$0.11 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 197 | 137 | +$1.01 | 170 | +$1.27 |  | -$0.04 | +$1.77 |
| SL 15m, 5 min left, fav 90-97c, no stop | 222 | 213 | +$6.04 | 202 | +$5.24 |  | +$22.45 | +$28.77 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 220 | 154 | +$2.42 | 200 | +$0.88 |  | +$6.36 | +$9.21 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 220 | 183 | +$3.25 | 200 | +$2.45 |  | +$9.10 | +$16.24 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 220 | 207 | +$4.75 | 200 | +$3.86 |  | +$13.66 | +$21.97 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 220 | 174 | +$2.20 | 200 | +$1.69 |  | +$2.39 | +$8.70 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 220 | 197 | +$4.22 | 200 | +$3.31 |  | +$12.08 | +$19.04 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 220 | 207 | +$4.85 | 200 | +$3.51 |  | +$14.07 | +$22.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 220 | 154 | +$2.42 | 200 | +$0.88 |  | +$6.36 | +$9.21 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6975 | 3397 | -$593.82 |
| rest: favorite 70-90c | 3788 | 2691 | -$193.55 |
| rest: 3c under model | 6826 | 3247 | -$618.42 |
| rest: 15m at best bid | 2390 | 1194 | -$122.58 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 29531 | $143114.20 | -$10954.20 | 123380 | 101c |
| pair bot: bid and 2c under | 49206 | $243596.40 | -$18466.40 | 213440 | 102c |
| pair bot: tight balance | 24262 | $122476.30 | -$8806.30 | 107880 | 104c |
| pair bot: all window, no balancing | 154387 | $666529.20 | -$60869.20 | 587520 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 27 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$12.31 | 35 | -$23.98 | 27 | +$36.30 | watch: only one half is positive |
| JUMP, hold to end [No] | +$12.24 | 460 | -$2.21 | 461 | +$14.45 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.05 | 259 | +$6.73 | 222 | +$3.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.96 | 261 | +$7.02 | 222 | +$2.94 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.63 | 259 | +$6.50 | 222 | +$3.13 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.80 | 191 | +$5.97 | 146 | +$2.83 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.21 | 259 | +$3.30 | 222 | +$4.91 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.85 | 259 | +$1.74 | 222 | +$5.11 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.79 | 269 | +$2.69 | 265 | +$4.10 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.36 | 259 | +$1.83 | 222 | +$4.53 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.93 | 268 | +$3.03 | 262 | +$2.91 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.24 | 106 | +$1.13 | 96 | +$4.11 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.91 | 268 | +$3.73 | 262 | +$1.18 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.90 | 268 | +$4.14 | 262 | +$0.77 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.60 | 268 | +$3.00 | 262 | +$1.60 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.86 | 105 | +$0.67 | 95 | +$3.19 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.51 | 105 | +$0.54 | 95 | +$2.97 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.31 | 105 | +$1.99 | 95 | +$1.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.77 | 259 | +$0.40 | 222 | +$2.37 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.77 | 259 | +$0.40 | 222 | +$2.37 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.64 | 32 | +$2.57 | 29 | +$0.07 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.45 | 105 | +$1.29 | 95 | +$1.16 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.69 | 105 | +$1.27 | 95 | +$0.41 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.56 | 268 | +$1.26 | 262 | +$0.30 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.51 | 47 | +$1.74 | 49 | -$0.23 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.38 | 30 | +$0.54 | 22 | +$0.84 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.27 | 79 | +$0.94 | 91 | +$0.33 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.27 | 79 | +$0.94 | 91 | +$0.33 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.25 | 79 | -$0.31 | 91 | +$1.56 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.17 | 268 | +$1.38 | 262 | -$0.21 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.17 | 268 | +$1.38 | 262 | -$0.21 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.88 | 105 | +$0.48 | 95 | +$0.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.88 | 105 | +$0.48 | 95 | +$0.40 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.25 | 79 | -$0.62 | 91 | +$0.37 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.27 | 79 | +$0.01 | 91 | -$0.28 | losing |
| JUMP, sell +50% / -50% [No] | -$0.45 | 459 | -$4.57 | 459 | +$4.11 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.90 | 79 | -$0.87 | 91 | -$0.03 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 36 | +$0.74 | 30 | -$1.82 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.09 | 79 | -$0.48 | 91 | -$0.61 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.36 | 79 | -$0.60 | 91 | -$0.76 | losing |
| 5m underdog, 2 min left, 25-40c | -$5.13 | 86 | +$13.38 | 99 | -$18.51 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.83 | 76 | -$0.28 | 79 | -$8.54 | losing |
| JUMP, sell when bid beats model [No] | -$10.66 | 459 | -$3.74 | 459 | -$6.92 | losing |
| stream copy: 92%+ or call at 1:00 | -$11.84 | 1768 | -$16.33 | 1758 | +$4.49 | losing |
| stream copy: lock at 92%+ | -$13.45 | 1528 | -$14.30 | 1494 | +$0.85 | losing |
| 15m momentum, 11 min left | -$21.15 | 386 | -$10.79 | 378 | -$10.36 | losing |
| JUMP, sell +50% / -50% [Both] | -$23.27 | 799 | -$21.95 | 826 | -$1.32 | losing |
| JUMP, sell when bid beats model [Both] | -$23.57 | 799 | -$23.58 | 826 | +$0.01 | losing |
| JUMP, sell when bid beats model [Up] | -$23.94 | 441 | -$28.60 | 444 | +$4.66 | losing |
| JUMP, hold to end [Both] | -$31.16 | 802 | -$23.23 | 830 | -$7.92 | losing |
| JUMP, sell +50% / -50% [Up] | -$33.21 | 441 | -$25.70 | 444 | -$7.51 | losing |
| JUMP, hold to end [Up] | -$48.19 | 443 | -$35.15 | 447 | -$13.04 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$56.33 | 70 | -$24.97 | 77 | -$31.36 | losing |
| JUMP any second, sell when bid beats model [Up] | -$80.45 | 1190 | -$72.72 | 1154 | -$7.73 | losing |
| JUMP any second, sell when bid beats model [No] | -$81.03 | 1173 | -$28.21 | 1140 | -$52.82 | losing |
| JUMP any second, sell when bid beats model [Both] | -$100.44 | 1685 | -$68.48 | 1686 | -$31.97 | losing |
| 5m buy the 15c dip, sell +10% | -$539.35 | 1398 | -$245.90 | 1395 | -$293.45 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 692 | 453 | +$26.57 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 510 | 336 | +$6.10 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 681 | 449 | +$24.97 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 502 | 336 | +$12.08 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 636 | 443 | +$45.45 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 472 | 331 | +$27.05 | -$14.90 | -$1.62 |
