# Paper results

Updated 2026-12-27 10:31 UTC. 5101 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 126 | 118 | +$2.00 | 106 | +$1.23 |  | +$8.81 | +$9.37 |
| 15m, 3 min left, 90-95c, BTC $50+ | 90 | 82 | -$1.15 | 72 | -$1.72 |  | -$2.08 | -$6.24 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 75 | 69 | +$2.89 | 54 | +$0.48 |  | +$10.00 | +$12.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 248 | 169 | +$1.71 | 166 | -$4.36 |  | +$4.50 | +$2.12 |
| 5m underdog, 2 min left, 25-40c | 303 | 93 | +$4.37 | 198 | -$6.19 |  | -$3.88 | +$23.82 |
| 5m volatility gap 3 sigma, 4 min left | 90 | 85 | +$5.63 | 68 | +$3.96 |  | +$30.17 | +$30.54 |
| 15m momentum, 11 min left | 965 | 584 | -$6.16 | 813 | -$25.17 |  | -$54.58 | -$69.21 |
| 15m fade, 1 min left | 91 | 36 | +$10.41 | 68 | +$12.92 |  | -$21.32 | -$52.21 |
| 15m BTC-only model, 2 min left, 12c edge | 213 | 57 | -$12.98 | 156 | -$52.98 |  | -$21.13 | -$25.10 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 453 | 400 | +$14.86 | 358 | +$9.36 |  | +$57.67 | +$72.85 |
| 5m buy the 15c dip, sell +10% | 3494 | 2543 | -$386.05 | 2982 | -$567.47 |  | -$1110.53 | -$1668.52 |
| JUMP, sell when bid beats model [Up] | 1353 | 924 | -$27.87 | 956 | -$27.59 | -$76.81 | -$98.61 | -$125.71 |
| JUMP, sell when bid beats model [No] | 1341 | 840 | +$0.05 | 989 | -$13.82 | +$18.82 | +$7.64 | +$24.61 |
| JUMP, sell when bid beats model [Both] | 2325 | 1546 | -$25.75 | 1749 | -$31.41 | -$50.59 | -$87.77 | -$108.06 |
| JUMP, sell +50% / -50% [Up] | 1353 | 964 | -$24.89 | 956 | -$36.72 | -$78.19 | -$56.41 | -$96.53 |
| JUMP, sell +50% / -50% [No] | 1341 | 982 | -$0.23 | 989 | -$4.95 | +$14.90 | +$27.85 | +$22.90 |
| JUMP, sell +50% / -50% [Both] | 2325 | 1703 | -$18.96 | 1749 | -$31.14 | -$53.77 | -$9.37 | -$79.30 |
| JUMP, hold to end [Up] | 1359 | 1055 | -$54.18 | 961 | -$50.10 | -$156.38 | -$220.24 | -$240.56 |
| JUMP, hold to end [No] | 1349 | 1082 | +$6.22 | 992 | +$5.47 | +$44.84 | +$72.83 | +$32.06 |
| JUMP, hold to end [Both] | 2336 | 1872 | -$40.14 | 1756 | -$43.58 | -$102.05 | -$111.50 | -$183.32 |
| JUMP any second, sell when bid beats model [Up] | 2528 | 1391 | -$36.40 | 2516 | -$89.80 | -$38.25 | -$100.18 | -$147.43 |
| JUMP any second, sell when bid beats model [No] | 2487 | 1141 | -$31.26 | 2472 | -$93.72 | -$30.36 | -$86.58 | -$76.64 |
| JUMP any second, sell when bid beats model [Both] | 3611 | 1967 | -$50.96 | 3596 | -$117.41 | -$39.41 | -$180.62 | -$202.46 |
| stream copy: lock at 92%+ | 3230 | 2989 | -$10.12 | 3208 | -$16.33 |  | -$34.65 | -$46.31 |
| stream copy: 92%+ or call at 1:00 | 3802 | 3397 | -$28.43 | 3763 | -$28.28 |  | -$73.15 | -$121.58 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 716 | 674 | +$5.75 | 566 | +$4.89 |  | +$11.43 | +$25.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 711 | 506 | +$2.04 | 562 | +$0.52 |  | -$0.52 | +$7.27 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 711 | 587 | +$4.35 | 562 | +$0.34 |  | +$11.01 | +$18.59 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 711 | 665 | +$4.07 | 562 | +$2.88 |  | +$1.01 | +$16.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 711 | 604 | +$8.46 | 562 | +$3.92 |  | +$28.28 | +$38.77 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 711 | 646 | +$7.88 | 562 | +$4.01 |  | +$22.31 | +$36.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 711 | 668 | +$5.03 | 562 | +$4.04 |  | +$6.94 | +$22.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 711 | 506 | +$2.01 | 562 | +$0.52 |  | -$0.68 | +$7.11 |
| SL 5m, 3 min left, fav 90-97c, no stop | 570 | 540 | +$10.56 | 503 | +$10.34 |  | +$45.40 | +$49.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 566 | 401 | +$4.12 | 501 | +$3.63 |  | +$11.33 | +$16.47 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 566 | 474 | +$9.49 | 501 | +$7.18 |  | +$29.28 | +$43.50 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 566 | 532 | +$9.26 | 501 | +$10.44 |  | +$41.12 | +$43.75 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 566 | 463 | +$9.15 | 501 | +$7.40 |  | +$29.94 | +$41.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 566 | 507 | +$9.70 | 501 | +$9.24 |  | +$30.03 | +$44.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 566 | 535 | +$10.31 | 501 | +$10.02 |  | +$43.35 | +$48.59 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 566 | 401 | +$4.12 | 501 | +$3.63 |  | +$11.33 | +$16.47 |
| SL 15m, 3 min left, fav 90-97c, no stop | 217 | 201 | -$1.56 | 187 | -$1.90 |  | -$14.43 | -$8.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 216 | 148 | +$0.10 | 187 | +$0.89 |  | -$1.97 | -$1.35 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 216 | 173 | -$0.29 | 187 | -$0.26 |  | -$1.35 | -$3.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 216 | 198 | -$0.28 | 187 | -$0.23 |  | -$5.64 | -$2.68 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 216 | 169 | -$2.12 | 187 | -$2.51 |  | -$13.43 | -$13.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 216 | 186 | -$1.58 | 187 | -$1.32 |  | -$7.03 | -$9.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 216 | 199 | -$0.63 | 187 | -$1.25 |  | -$10.11 | -$4.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 216 | 148 | +$0.10 | 187 | +$0.89 |  | -$1.97 | -$1.35 |
| SL 15m, 5 min left, fav 90-97c, no stop | 239 | 230 | +$7.34 | 217 | +$6.41 |  | +$28.94 | +$35.26 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 237 | 168 | +$3.10 | 215 | +$1.62 |  | +$8.00 | +$12.37 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 237 | 199 | +$4.25 | 215 | +$3.61 |  | +$13.31 | +$21.19 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 237 | 224 | +$6.05 | 215 | +$5.02 |  | +$20.16 | +$28.46 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 237 | 189 | +$3.04 | 215 | +$2.64 |  | +$5.84 | +$12.77 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 237 | 214 | +$5.52 | 215 | +$4.48 |  | +$18.57 | +$25.53 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 237 | 224 | +$6.15 | 215 | +$4.68 |  | +$20.56 | +$28.95 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 237 | 168 | +$3.10 | 215 | +$1.62 |  | +$8.00 | +$12.37 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7451 | 3632 | -$626.13 |
| rest: favorite 70-90c | 4043 | 2868 | -$213.13 |
| rest: 3c under model | 7292 | 3472 | -$646.29 |
| rest: 15m at best bid | 2552 | 1275 | -$130.89 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 31525 | $152834.80 | -$11644.80 | 131630 | 101c |
| pair bot: bid and 2c under | 52545 | $260190.80 | -$19620.80 | 227940 | 102c |
| pair bot: tight balance | 25941 | $130962.60 | -$9322.60 | 115360 | 104c |
| pair bot: all window, no balancing | 164795 | $711351.10 | -$65411.10 | 626770 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 25 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$12.92 | 37 | -$24.99 | 31 | +$37.91 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.44 | 268 | +$7.50 | 233 | +$2.93 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.34 | 270 | +$7.79 | 233 | +$2.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.02 | 268 | +$7.28 | 233 | +$2.75 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.36 | 199 | +$6.45 | 159 | +$2.91 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.24 | 268 | +$4.07 | 233 | +$5.16 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.40 | 268 | +$2.38 | 233 | +$5.02 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.18 | 268 | +$2.17 | 233 | +$5.01 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$6.41 | 108 | +$1.23 | 109 | +$5.18 | holding up |
| JUMP, hold to end [No] | +$5.47 | 497 | -$1.75 | 495 | +$7.22 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$5.02 | 107 | +$0.77 | 108 | +$4.26 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$4.89 | 285 | +$1.60 | 281 | +$3.30 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.68 | 107 | +$0.64 | 108 | +$4.04 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$4.48 | 107 | +$2.09 | 108 | +$2.39 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.04 | 284 | +$1.93 | 278 | +$2.11 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.01 | 284 | +$3.55 | 278 | +$0.46 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.96 | 33 | +$2.71 | 35 | +$1.25 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.92 | 284 | +$4.06 | 278 | -$0.13 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.63 | 268 | +$0.94 | 233 | +$2.68 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.63 | 268 | +$0.94 | 233 | +$2.68 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$3.61 | 107 | +$1.39 | 108 | +$2.23 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.88 | 284 | +$1.90 | 278 | +$0.98 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.64 | 107 | +$1.37 | 108 | +$1.27 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.62 | 107 | +$0.58 | 108 | +$1.04 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.62 | 107 | +$0.58 | 108 | +$1.04 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.23 | 50 | +$0.91 | 56 | +$0.32 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.89 | 85 | +$0.50 | 102 | +$0.39 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.89 | 85 | +$0.50 | 102 | +$0.39 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.52 | 284 | +$1.25 | 278 | -$0.73 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.52 | 284 | +$1.25 | 278 | -$0.73 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.48 | 31 | +$0.72 | 23 | -$0.24 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.34 | 284 | +$1.23 | 278 | -$0.90 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.23 | 85 | -$0.40 | 102 | +$0.17 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.26 | 85 | -$0.04 | 102 | -$0.22 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.25 | 85 | -$1.26 | 102 | +$0.01 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.32 | 85 | -$0.62 | 102 | -$0.70 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.72 | 38 | -$0.20 | 34 | -$1.53 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.90 | 85 | -$1.51 | 102 | -$0.39 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$2.51 | 85 | -$0.44 | 102 | -$2.07 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.36 | 76 | -$0.28 | 90 | -$4.07 | losing |
| JUMP, sell +50% / -50% [No] | -$4.95 | 496 | -$1.93 | 493 | -$3.02 | losing |
| 5m underdog, 2 min left, 25-40c | -$6.19 | 91 | +$8.13 | 107 | -$14.32 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$13.82 | 496 | -$3.50 | 493 | -$10.32 | losing |
| stream copy: lock at 92%+ | -$16.33 | 1621 | -$13.11 | 1587 | -$3.22 | losing |
| 15m momentum, 11 min left | -$25.17 | 412 | -$13.84 | 401 | -$11.33 | losing |
| JUMP, sell when bid beats model [Up] | -$27.59 | 469 | -$27.74 | 487 | +$0.15 | losing |
| stream copy: 92%+ or call at 1:00 | -$28.28 | 1887 | -$19.69 | 1876 | -$8.59 | losing |
| JUMP, sell +50% / -50% [Both] | -$31.14 | 857 | -$19.11 | 892 | -$12.03 | losing |
| JUMP, sell when bid beats model [Both] | -$31.41 | 857 | -$21.85 | 892 | -$9.57 | losing |
| JUMP, sell +50% / -50% [Up] | -$36.72 | 469 | -$25.69 | 487 | -$11.03 | losing |
| JUMP, hold to end [Both] | -$43.58 | 860 | -$24.14 | 896 | -$19.44 | losing |
| JUMP, hold to end [Up] | -$50.10 | 471 | -$33.23 | 490 | -$16.88 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$52.98 | 74 | -$29.21 | 82 | -$23.78 | losing |
| JUMP any second, sell when bid beats model [Up] | -$89.80 | 1272 | -$69.77 | 1244 | -$20.03 | losing |
| JUMP any second, sell when bid beats model [No] | -$93.72 | 1256 | -$34.62 | 1216 | -$59.11 | losing |
| JUMP any second, sell when bid beats model [Both] | -$117.41 | 1801 | -$74.44 | 1795 | -$42.97 | losing |
| 5m buy the 15c dip, sell +10% | -$567.47 | 1493 | -$265.19 | 1489 | -$302.28 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 730 | 477 | +$23.74 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 541 | 356 | +$6.00 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 719 | 473 | +$22.15 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 533 | 356 | +$11.99 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 671 | 466 | +$43.12 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 501 | 350 | +$26.39 | -$14.90 | -$1.62 |
