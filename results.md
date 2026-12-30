# Paper results

Updated 2026-12-30 21:04 UTC. 6421 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 12 | 0 | -$12.23 | 9 | -$9.59 |  | -$12.23 | -$12.23 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 161 | 147 | -$1.53 | 135 | -$1.85 |  | -$6.12 | -$7.95 |
| 15m, 3 min left, 90-95c, BTC $50+ | 108 | 99 | -$0.84 | 88 | -$1.63 |  | -$1.28 | -$4.70 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 92 | 83 | +$1.71 | 69 | -$0.99 |  | +$3.56 | +$6.22 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 296 | 200 | -$0.41 | 198 | -$6.10 |  | +$13.02 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 371 | 113 | -$0.71 | 242 | -$15.40 |  | -$17.40 | +$6.69 |
| 5m volatility gap 3 sigma, 4 min left | 106 | 99 | +$5.07 | 84 | +$3.47 |  | +$25.05 | +$27.35 |
| 15m momentum, 11 min left | 1202 | 735 | +$2.05 | 1017 | -$21.16 |  | -$4.53 | -$47.13 |
| 15m fade, 1 min left | 111 | 45 | +$3.43 | 83 | +$7.27 |  | -$36.40 | -$70.11 |
| 15m BTC-only model, 2 min left, 12c edge | 262 | 71 | +$5.29 | 190 | -$29.51 |  | +$19.83 | +$10.38 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 551 | 486 | +$17.07 | 442 | +$10.83 |  | +$67.64 | +$83.92 |
| 5m buy the 15c dip, sell +10% | 4398 | 3196 | -$480.93 | 3766 | -$753.09 |  | -$1372.94 | -$2079.68 |
| JUMP, sell when bid beats model [Up] | 1703 | 1172 | -$29.37 | 1217 | -$33.52 | -$95.33 | -$95.20 | -$120.03 |
| JUMP, sell when bid beats model [No] | 1691 | 1062 | -$2.66 | 1253 | -$21.34 | +$23.86 | -$0.31 | +$11.16 |
| JUMP, sell when bid beats model [Both] | 2944 | 1971 | -$26.54 | 2224 | -$40.48 | -$47.06 | -$74.47 | -$101.57 |
| JUMP, sell +50% / -50% [Up] | 1703 | 1220 | -$29.59 | 1217 | -$48.17 | -$103.34 | -$55.97 | -$111.30 |
| JUMP, sell +50% / -50% [No] | 1691 | 1229 | -$13.95 | 1253 | -$16.42 | -$3.43 | -$19.33 | -$37.55 |
| JUMP, sell +50% / -50% [Both] | 2944 | 2160 | -$28.88 | 2224 | -$47.74 | -$68.71 | -$18.61 | -$114.61 |
| JUMP, hold to end [Up] | 1711 | 1341 | -$54.31 | 1224 | -$57.45 | -$166.52 | -$202.78 | -$235.08 |
| JUMP, hold to end [No] | 1702 | 1360 | -$3.66 | 1258 | +$0.92 | +$42.00 | +$37.48 | -$16.46 |
| JUMP, hold to end [Both] | 2959 | 2378 | -$47.85 | 2234 | -$51.67 | -$111.47 | -$135.76 | -$224.25 |
| JUMP any second, sell when bid beats model [Up] | 3173 | 1736 | -$60.30 | 3158 | -$129.25 | -$63.51 | -$130.66 | -$209.25 |
| JUMP any second, sell when bid beats model [No] | 3121 | 1441 | -$43.59 | 3102 | -$116.69 | -$38.01 | -$94.00 | -$98.70 |
| JUMP any second, sell when bid beats model [Both] | 4549 | 2490 | -$65.66 | 4532 | -$149.60 | -$54.05 | -$205.41 | -$223.42 |
| stream copy: lock at 92%+ | 4057 | 3758 | -$10.76 | 4032 | -$16.48 |  | -$51.15 | -$50.60 |
| stream copy: 92%+ or call at 1:00 | 4789 | 4273 | -$31.61 | 4743 | -$28.94 |  | -$86.08 | -$137.18 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 882 | 828 | +$4.80 | 707 | +$4.52 |  | +$8.98 | +$21.08 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 877 | 615 | +$0.28 | 703 | -$1.42 |  | -$3.24 | +$1.51 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 877 | 717 | +$3.20 | 703 | -$0.72 |  | +$9.45 | +$12.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 877 | 818 | +$2.95 | 703 | +$2.84 |  | -$4.22 | +$11.22 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 877 | 740 | +$7.85 | 703 | +$3.37 |  | +$25.94 | +$35.48 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 877 | 793 | +$8.40 | 703 | +$3.57 |  | +$22.37 | +$38.29 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 877 | 822 | +$4.27 | 703 | +$3.75 |  | +$4.95 | +$18.36 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 877 | 615 | +$0.25 | 703 | -$1.42 |  | -$3.40 | +$1.34 |
| SL 5m, 3 min left, fav 90-97c, no stop | 717 | 680 | +$13.96 | 628 | +$13.47 |  | +$56.50 | +$66.33 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 712 | 502 | +$5.41 | 625 | +$5.63 |  | +$15.59 | +$22.07 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 712 | 594 | +$10.95 | 625 | +$8.31 |  | +$33.97 | +$50.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 712 | 669 | +$11.60 | 625 | +$12.48 |  | +$45.46 | +$54.70 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 712 | 583 | +$10.83 | 625 | +$9.58 |  | +$37.91 | +$50.23 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 712 | 636 | +$10.18 | 625 | +$9.21 |  | +$32.60 | +$47.56 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 712 | 673 | +$13.21 | 625 | +$12.56 |  | +$51.30 | +$62.46 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 712 | 502 | +$5.41 | 625 | +$5.63 |  | +$15.59 | +$22.07 |
| SL 15m, 3 min left, fav 90-97c, no stop | 272 | 250 | -$3.93 | 235 | -$3.96 |  | -$25.75 | -$21.17 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 271 | 178 | -$1.52 | 235 | -$0.67 |  | -$6.54 | -$6.98 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 271 | 212 | -$1.77 | 235 | -$2.57 |  | -$8.01 | -$11.52 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 271 | 247 | -$1.81 | 235 | -$1.64 |  | -$14.78 | -$10.85 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 271 | 207 | -$4.81 | 235 | -$5.09 |  | -$23.05 | -$26.21 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 271 | 231 | -$3.13 | 235 | -$2.70 |  | -$14.94 | -$17.93 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 271 | 248 | -$2.70 | 235 | -$3.02 |  | -$20.53 | -$15.18 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 271 | 178 | -$1.52 | 235 | -$0.67 |  | -$6.54 | -$6.98 |
| SL 15m, 5 min left, fav 90-97c, no stop | 296 | 287 | +$11.09 | 272 | +$9.93 |  | +$47.70 | +$54.02 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 294 | 208 | +$3.38 | 270 | +$2.42 |  | +$7.99 | +$13.25 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 294 | 249 | +$5.71 | 270 | +$5.06 |  | +$18.57 | +$28.15 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 294 | 280 | +$8.97 | 270 | +$7.73 |  | +$34.05 | +$42.99 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 294 | 233 | +$2.90 | 270 | +$2.54 |  | +$4.29 | +$11.74 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 294 | 267 | +$7.34 | 270 | +$6.44 |  | +$25.06 | +$34.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 294 | 280 | +$9.21 | 270 | +$7.60 |  | +$35.15 | +$44.18 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 294 | 208 | +$3.38 | 270 | +$2.42 |  | +$7.99 | +$13.25 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9383 | 4574 | -$818.54 |
| rest: favorite 70-90c | 5072 | 3593 | -$277.32 |
| rest: 3c under model | 9178 | 4368 | -$846.75 |
| rest: 15m at best bid | 3212 | 1605 | -$167.45 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 39489 | $191463.50 | -$14763.50 | 164430 | 101c |
| pair bot: bid and 2c under | 65863 | $326300.80 | -$24770.80 | 285330 | 103c |
| pair bot: tight balance | 32519 | $164125.20 | -$11785.20 | 144420 | 104c |
| pair bot: all window, no balancing | 206771 | $892826.40 | -$82466.40 | 785360 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 21 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.47 | 314 | +$8.94 | 314 | +$4.54 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.56 | 312 | +$8.42 | 313 | +$4.13 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.48 | 312 | +$8.74 | 313 | +$3.74 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.83 | 238 | +$8.54 | 204 | +$2.28 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$9.93 | 135 | +$2.76 | 137 | +$7.17 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.58 | 312 | +$3.33 | 313 | +$6.25 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.21 | 312 | +$5.30 | 313 | +$3.91 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.31 | 312 | +$2.48 | 313 | +$5.83 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.73 | 134 | +$2.30 | 136 | +$5.43 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.60 | 134 | +$2.17 | 136 | +$5.43 | holding up |
| 15m fade, 1 min left | +$7.27 | 44 | -$27.05 | 39 | +$34.31 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.44 | 134 | +$2.79 | 136 | +$3.65 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.63 | 312 | +$0.87 | 313 | +$4.76 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.63 | 312 | +$0.87 | 313 | +$4.76 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.06 | 134 | +$2.09 | 136 | +$2.97 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$4.52 | 376 | +$0.91 | 331 | +$3.61 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.75 | 375 | +$1.24 | 328 | +$2.50 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.57 | 375 | +$1.91 | 328 | +$1.66 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.47 | 40 | +$3.76 | 44 | -$0.28 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.37 | 375 | +$3.80 | 328 | -$0.43 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.84 | 375 | -$0.06 | 328 | +$2.90 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.54 | 134 | +$2.26 | 136 | +$0.29 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.42 | 134 | +$0.42 | 136 | +$1.99 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.42 | 134 | +$0.42 | 136 | +$1.99 | holding up |
| JUMP, hold to end [No] | +$0.92 | 625 | +$0.15 | 633 | +$0.77 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.67 | 115 | -$0.27 | 120 | -$0.40 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.67 | 115 | -$0.27 | 120 | -$0.40 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.72 | 375 | +$1.30 | 328 | -$2.02 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.99 | 34 | +$1.19 | 35 | -$2.19 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.42 | 375 | +$1.83 | 328 | -$3.26 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.42 | 375 | +$1.83 | 328 | -$3.26 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.63 | 51 | -$1.35 | 37 | -$0.28 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.64 | 115 | -$0.34 | 120 | -$1.30 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.85 | 68 | +$0.13 | 67 | -$1.98 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.57 | 115 | -$1.27 | 120 | -$1.31 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.70 | 115 | -$1.96 | 120 | -$0.74 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$3.02 | 115 | -$1.55 | 120 | -$1.47 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.96 | 115 | -$2.53 | 120 | -$1.43 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.09 | 115 | -$1.68 | 120 | -$3.40 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.10 | 106 | -$3.65 | 92 | -$2.45 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| 5m underdog, 2 min left, 25-40c | -$15.40 | 122 | +$4.39 | 120 | -$19.79 | losing |
| JUMP, sell +50% / -50% [No] | -$16.42 | 623 | -$2.17 | 630 | -$14.26 | losing |
| stream copy: lock at 92%+ | -$16.48 | 2017 | -$19.02 | 2015 | +$2.54 | losing |
| 15m momentum, 11 min left | -$21.16 | 512 | -$8.61 | 505 | -$12.55 | losing |
| JUMP, sell when bid beats model [No] | -$21.34 | 623 | -$4.42 | 630 | -$16.91 | losing |
| stream copy: 92%+ or call at 1:00 | -$28.94 | 2359 | -$31.54 | 2384 | +$2.60 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$29.51 | 98 | -$28.23 | 92 | -$1.28 | losing |
| JUMP, sell when bid beats model [Up] | -$33.52 | 585 | -$29.98 | 632 | -$3.54 | losing |
| JUMP, sell when bid beats model [Both] | -$40.48 | 1079 | -$23.93 | 1145 | -$16.55 | losing |
| JUMP, sell +50% / -50% [Both] | -$47.74 | 1079 | -$21.76 | 1145 | -$25.98 | losing |
| JUMP, sell +50% / -50% [Up] | -$48.17 | 585 | -$30.56 | 632 | -$17.61 | losing |
| JUMP, hold to end [Both] | -$51.67 | 1084 | -$27.52 | 1150 | -$24.14 | losing |
| JUMP, hold to end [Up] | -$57.45 | 589 | -$42.17 | 635 | -$15.28 | losing |
| JUMP any second, sell when bid beats model [No] | -$116.69 | 1571 | -$45.55 | 1531 | -$71.14 | losing |
| JUMP any second, sell when bid beats model [Up] | -$129.25 | 1575 | -$86.76 | 1583 | -$42.49 | losing |
| JUMP any second, sell when bid beats model [Both] | -$149.60 | 2256 | -$84.69 | 2276 | -$64.91 | losing |
| 5m buy the 15c dip, sell +10% | -$753.09 | 1868 | -$343.73 | 1898 | -$409.36 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 892 | 579 | +$20.38 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 666 | 437 | -$2.09 | -$26.50 | -$4.88 |
| COMBO + pause underdog 1h after 6 losses | simple | 880 | 575 | +$19.80 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 658 | 437 | +$3.90 | -$27.06 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 822 | 566 | +$42.35 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 618 | 430 | +$22.53 | -$14.90 | -$1.62 |
