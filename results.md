# Paper results

Updated 2026-12-26 22:28 UTC. 4907 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 117 | 110 | +$2.38 | 98 | +$1.70 |  | +$11.17 | +$11.31 |
| 15m, 3 min left, 90-95c, BTC $50+ | 85 | 78 | -$0.44 | 67 | -$1.01 |  | +$1.98 | -$2.58 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 73 | 68 | +$3.77 | 52 | +$1.38 |  | +$14.89 | +$16.92 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 232 | 154 | -$4.66 | 155 | -$8.83 |  | -$24.74 | -$29.20 |
| 5m underdog, 2 min left, 25-40c | 292 | 90 | +$7.19 | 189 | -$5.32 |  | +$1.25 | +$29.96 |
| 5m volatility gap 3 sigma, 4 min left | 83 | 78 | +$4.06 | 63 | +$2.90 |  | +$22.34 | +$22.72 |
| 15m momentum, 11 min left | 926 | 565 | -$0.54 | 783 | -$20.32 |  | -$35.76 | -$55.78 |
| 15m fade, 1 min left | 85 | 34 | +$11.83 | 63 | +$11.24 |  | -$17.88 | -$48.77 |
| 15m BTC-only model, 2 min left, 12c edge | 203 | 53 | -$21.77 | 150 | -$56.94 |  | -$32.15 | -$44.24 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 435 | 385 | +$14.88 | 342 | +$9.60 |  | +$59.03 | +$73.33 |
| 5m buy the 15c dip, sell +10% | 3361 | 2441 | -$384.70 | 2867 | -$546.44 |  | -$1106.65 | -$1667.55 |
| JUMP, sell when bid beats model [Up] | 1299 | 889 | -$24.47 | 920 | -$25.99 | -$69.97 | -$87.65 | -$109.22 |
| JUMP, sell when bid beats model [No] | 1292 | 813 | +$1.33 | 951 | -$14.48 | +$17.33 | +$9.47 | +$32.08 |
| JUMP, sell when bid beats model [Both] | 2240 | 1493 | -$22.02 | 1685 | -$30.75 | -$45.75 | -$70.87 | -$89.51 |
| JUMP, sell +50% / -50% [Up] | 1299 | 928 | -$21.18 | 920 | -$35.14 | -$71.18 | -$44.59 | -$77.51 |
| JUMP, sell +50% / -50% [No] | 1292 | 951 | +$3.02 | 951 | -$4.86 | +$16.66 | +$36.92 | +$38.65 |
| JUMP, sell +50% / -50% [Both] | 2240 | 1647 | -$12.70 | 1685 | -$29.87 | -$45.66 | +$14.03 | -$48.25 |
| JUMP, hold to end [Up] | 1305 | 1015 | -$50.06 | 925 | -$49.54 | -$149.01 | -$199.81 | -$218.66 |
| JUMP, hold to end [No] | 1300 | 1047 | +$9.31 | 954 | +$8.94 | +$50.20 | +$77.19 | +$45.30 |
| JUMP, hold to end [Both] | 2251 | 1812 | -$28.00 | 1692 | -$38.29 | -$78.72 | -$65.41 | -$123.87 |
| JUMP any second, sell when bid beats model [Up] | 2426 | 1331 | -$36.24 | 2414 | -$88.32 | -$45.24 | -$101.97 | -$142.17 |
| JUMP any second, sell when bid beats model [No] | 2392 | 1104 | -$24.68 | 2378 | -$87.11 | -$22.54 | -$78.90 | -$62.20 |
| JUMP any second, sell when bid beats model [Both] | 3474 | 1896 | -$47.22 | 3460 | -$112.52 | -$38.03 | -$176.18 | -$191.26 |
| stream copy: lock at 92%+ | 3116 | 2884 | -$9.02 | 3096 | -$15.23 |  | -$26.73 | -$41.04 |
| stream copy: 92%+ or call at 1:00 | 3658 | 3272 | -$22.46 | 3623 | -$22.92 |  | -$47.85 | -$91.38 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 690 | 651 | +$7.09 | 548 | +$6.72 |  | +$19.15 | +$32.63 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 686 | 490 | +$2.74 | 544 | +$1.64 |  | +$1.16 | +$9.51 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 686 | 569 | +$5.21 | 544 | +$1.51 |  | +$14.15 | +$22.86 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 686 | 643 | +$5.25 | 544 | +$4.57 |  | +$8.13 | +$22.97 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 686 | 586 | +$8.79 | 544 | +$4.73 |  | +$28.96 | +$40.06 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 686 | 624 | +$8.47 | 544 | +$5.08 |  | +$26.66 | +$39.84 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 686 | 646 | +$6.37 | 544 | +$5.86 |  | +$14.73 | +$29.03 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 686 | 490 | +$2.70 | 544 | +$1.64 |  | +$0.99 | +$9.34 |
| SL 5m, 3 min left, fav 90-97c, no stop | 555 | 526 | +$10.51 | 489 | +$10.44 |  | +$46.12 | +$49.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 551 | 389 | +$3.65 | 487 | +$3.26 |  | +$10.50 | +$14.38 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 551 | 461 | +$8.97 | 487 | +$6.85 |  | +$27.46 | +$41.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 551 | 518 | +$9.21 | 487 | +$10.53 |  | +$41.84 | +$43.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 551 | 451 | +$8.89 | 487 | +$7.34 |  | +$29.98 | +$40.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 551 | 493 | +$8.95 | 487 | +$8.70 |  | +$27.28 | +$41.10 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 551 | 521 | +$10.26 | 487 | +$10.12 |  | +$44.08 | +$48.42 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 551 | 389 | +$3.65 | 487 | +$3.26 |  | +$10.50 | +$14.38 |
| SL 15m, 3 min left, fav 90-97c, no stop | 201 | 187 | -$0.51 | 174 | -$0.63 |  | -$8.14 | -$3.42 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 201 | 140 | +$1.07 | 174 | +$1.38 |  | -$0.28 | +$1.97 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 201 | 161 | +$0.07 | 174 | -$0.10 |  | -$0.57 | -$1.49 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 201 | 186 | +$1.51 | 174 | +$1.53 |  | +$1.63 | +$6.48 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 201 | 158 | -$0.77 | 174 | -$1.09 |  | -$7.47 | -$6.78 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 201 | 174 | -$0.81 | 174 | -$0.81 |  | -$3.94 | -$5.32 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 201 | 186 | +$0.44 | 174 | +$0.02 |  | -$3.72 | +$1.21 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 201 | 140 | +$1.07 | 174 | +$1.38 |  | -$0.28 | +$1.97 |
| SL 15m, 5 min left, fav 90-97c, no stop | 227 | 218 | +$6.39 | 207 | +$5.60 |  | +$24.20 | +$30.52 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 225 | 159 | +$2.77 | 205 | +$1.24 |  | +$8.11 | +$10.96 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 225 | 188 | +$3.60 | 205 | +$2.80 |  | +$10.85 | +$17.99 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 225 | 212 | +$5.10 | 205 | +$4.21 |  | +$15.41 | +$23.71 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 225 | 179 | +$2.55 | 205 | +$2.04 |  | +$4.14 | +$10.45 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 225 | 202 | +$4.57 | 205 | +$3.67 |  | +$13.83 | +$20.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 225 | 212 | +$5.20 | 205 | +$3.86 |  | +$15.82 | +$24.20 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 225 | 159 | +$2.77 | 205 | +$1.24 |  | +$8.11 | +$10.96 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7164 | 3490 | -$606.66 |
| rest: favorite 70-90c | 3888 | 2761 | -$199.74 |
| rest: 3c under model | 7012 | 3337 | -$632.98 |
| rest: 15m at best bid | 2454 | 1226 | -$126.20 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 30356 | $147118.00 | -$11168.00 | 126780 | 101c |
| pair bot: bid and 2c under | 50568 | $250340.60 | -$18840.60 | 219340 | 102c |
| pair bot: tight balance | 24965 | $126014.40 | -$9014.40 | 111010 | 104c |
| pair bot: all window, no balancing | 158649 | $684899.00 | -$62569.00 | 603530 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 30 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$11.24 | 36 | -$25.05 | 27 | +$36.30 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.53 | 263 | +$7.06 | 224 | +$3.47 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.44 | 265 | +$7.35 | 224 | +$3.10 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.12 | 263 | +$6.83 | 224 | +$3.29 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.60 | 192 | +$6.15 | 150 | +$3.45 | holding up |
| JUMP, hold to end [No] | +$8.94 | 475 | -$2.21 | 479 | +$11.15 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.70 | 263 | +$3.63 | 224 | +$5.07 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.34 | 263 | +$2.07 | 224 | +$5.27 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.85 | 263 | +$2.16 | 224 | +$4.69 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.72 | 274 | +$1.97 | 274 | +$4.75 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.86 | 273 | +$2.30 | 271 | +$3.56 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.60 | 107 | +$1.19 | 100 | +$4.41 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$5.08 | 273 | +$3.31 | 271 | +$1.77 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.73 | 273 | +$4.06 | 271 | +$0.67 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.57 | 273 | +$2.28 | 271 | +$2.29 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$4.21 | 106 | +$0.73 | 99 | +$3.49 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.86 | 106 | +$0.60 | 99 | +$3.26 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.67 | 106 | +$2.05 | 99 | +$1.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.26 | 263 | +$0.74 | 224 | +$2.52 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.26 | 263 | +$0.74 | 224 | +$2.52 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.90 | 32 | +$2.57 | 31 | +$0.33 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.80 | 106 | +$1.35 | 99 | +$1.45 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.04 | 106 | +$1.33 | 99 | +$0.71 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.70 | 49 | +$1.92 | 49 | -$0.22 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.64 | 273 | +$1.23 | 271 | +$0.41 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.64 | 273 | +$1.23 | 271 | +$0.41 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.53 | 84 | +$0.06 | 90 | +$1.47 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.51 | 273 | +$1.39 | 271 | +$0.12 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.38 | 84 | +$0.64 | 90 | +$0.74 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.38 | 84 | +$0.64 | 90 | +$0.74 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.38 | 31 | +$0.72 | 21 | +$0.66 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.24 | 106 | +$0.54 | 99 | +$0.69 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.24 | 106 | +$0.54 | 99 | +$0.69 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.02 | 84 | -$0.25 | 90 | +$0.28 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.10 | 84 | +$0.38 | 90 | -$0.48 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.63 | 84 | -$0.50 | 90 | -$0.12 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.81 | 84 | -$0.11 | 90 | -$0.71 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.01 | 37 | +$0.81 | 30 | -$1.82 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.09 | 84 | -$0.24 | 90 | -$0.85 | losing |
| JUMP, sell +50% / -50% [No] | -$4.86 | 474 | -$3.02 | 477 | -$1.83 | losing |
| 5m underdog, 2 min left, 25-40c | -$5.32 | 88 | +$11.27 | 101 | -$16.60 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.83 | 76 | -$0.28 | 79 | -$8.54 | losing |
| JUMP, sell when bid beats model [No] | -$14.48 | 474 | -$4.85 | 477 | -$9.63 | losing |
| stream copy: lock at 92%+ | -$15.23 | 1570 | -$14.57 | 1526 | -$0.65 | losing |
| 15m momentum, 11 min left | -$20.32 | 399 | -$10.64 | 384 | -$9.68 | losing |
| stream copy: 92%+ or call at 1:00 | -$22.92 | 1818 | -$18.03 | 1805 | -$4.89 | losing |
| JUMP, sell when bid beats model [Up] | -$25.99 | 449 | -$28.25 | 471 | +$2.25 | losing |
| JUMP, sell +50% / -50% [Both] | -$29.87 | 822 | -$19.88 | 863 | -$9.98 | losing |
| JUMP, sell when bid beats model [Both] | -$30.75 | 822 | -$24.33 | 863 | -$6.42 | losing |
| JUMP, sell +50% / -50% [Up] | -$35.14 | 449 | -$25.18 | 471 | -$9.96 | losing |
| JUMP, hold to end [Both] | -$38.29 | 825 | -$23.10 | 867 | -$15.18 | losing |
| JUMP, hold to end [Up] | -$49.54 | 451 | -$35.02 | 474 | -$14.52 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$56.94 | 71 | -$26.03 | 79 | -$30.91 | losing |
| JUMP any second, sell when bid beats model [No] | -$87.11 | 1206 | -$30.66 | 1172 | -$56.45 | losing |
| JUMP any second, sell when bid beats model [Up] | -$88.32 | 1224 | -$69.37 | 1190 | -$18.95 | losing |
| JUMP any second, sell when bid beats model [Both] | -$112.52 | 1734 | -$72.05 | 1726 | -$40.47 | losing |
| 5m buy the 15c dip, sell +10% | -$546.44 | 1440 | -$255.88 | 1427 | -$290.57 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 704 | 461 | +$26.16 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 519 | 342 | +$6.70 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 693 | 457 | +$24.57 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 511 | 342 | +$12.69 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 648 | 451 | +$45.04 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 481 | 337 | +$27.66 | -$14.90 | -$1.62 |
