# Paper results

Updated 2026-12-27 12:32 UTC. 5133 windows traded. No real money.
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
| 5m, 4 min left, 85-95c, 08-12 UTC | 77 | 71 | +$3.16 | 56 | +$0.73 |  | +$10.65 | +$13.74 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 248 | 169 | +$1.71 | 166 | -$4.36 |  | +$4.50 | +$2.12 |
| 5m underdog, 2 min left, 25-40c | 305 | 94 | +$6.68 | 200 | -$4.13 |  | -$1.56 | +$26.14 |
| 5m volatility gap 3 sigma, 4 min left | 90 | 85 | +$5.63 | 68 | +$3.96 |  | +$30.17 | +$30.54 |
| 15m momentum, 11 min left | 972 | 588 | -$7.20 | 819 | -$25.27 |  | -$56.90 | -$74.59 |
| 15m fade, 1 min left | 91 | 36 | +$10.41 | 68 | +$12.92 |  | -$21.32 | -$52.21 |
| 15m BTC-only model, 2 min left, 12c edge | 213 | 57 | -$12.98 | 156 | -$52.98 |  | -$21.13 | -$25.10 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 456 | 403 | +$15.27 | 361 | +$9.77 |  | +$58.90 | +$74.93 |
| 5m buy the 15c dip, sell +10% | 3517 | 2556 | -$393.47 | 3001 | -$575.86 |  | -$1125.33 | -$1700.07 |
| JUMP, sell when bid beats model [Up] | 1359 | 928 | -$28.48 | 961 | -$27.72 | -$78.86 | -$100.95 | -$128.52 |
| JUMP, sell when bid beats model [No] | 1350 | 848 | +$1.31 | 997 | -$12.73 | +$21.64 | +$12.36 | +$30.42 |
| JUMP, sell when bid beats model [Both] | 2340 | 1558 | -$25.10 | 1762 | -$30.46 | -$49.83 | -$87.50 | -$105.16 |
| JUMP, sell +50% / -50% [Up] | 1359 | 968 | -$25.39 | 961 | -$36.89 | -$79.81 | -$58.19 | -$98.78 |
| JUMP, sell +50% / -50% [No] | 1350 | 991 | +$1.58 | 997 | -$3.28 | +$19.38 | +$35.43 | +$31.95 |
| JUMP, sell +50% / -50% [Both] | 2340 | 1716 | -$17.65 | 1762 | -$29.64 | -$50.91 | -$3.78 | -$72.92 |
| JUMP, hold to end [Up] | 1365 | 1060 | -$54.08 | 966 | -$50.44 | -$158.46 | -$222.53 | -$240.37 |
| JUMP, hold to end [No] | 1358 | 1091 | +$8.03 | 1000 | +$7.15 | +$49.31 | +$81.88 | +$41.11 |
| JUMP, hold to end [Both] | 2351 | 1886 | -$38.23 | 1769 | -$42.24 | -$99.65 | -$104.02 | -$173.83 |
| JUMP any second, sell when bid beats model [Up] | 2545 | 1398 | -$39.25 | 2533 | -$92.79 | -$43.96 | -$104.33 | -$162.29 |
| JUMP any second, sell when bid beats model [No] | 2501 | 1150 | -$29.69 | 2486 | -$92.40 | -$28.07 | -$83.06 | -$69.47 |
| JUMP any second, sell when bid beats model [Both] | 3634 | 1980 | -$51.54 | 3619 | -$118.10 | -$42.11 | -$178.68 | -$206.30 |
| stream copy: lock at 92%+ | 3249 | 3007 | -$9.70 | 3227 | -$15.88 |  | -$33.44 | -$44.32 |
| stream copy: 92%+ or call at 1:00 | 3826 | 3419 | -$26.98 | 3787 | -$26.90 |  | -$72.14 | -$114.59 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 718 | 676 | +$5.89 | 567 | +$4.95 |  | +$12.17 | +$26.49 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 713 | 508 | +$2.19 | 563 | +$0.58 |  | +$0.22 | +$8.01 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 713 | 589 | +$4.50 | 563 | +$0.40 |  | +$11.75 | +$19.33 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 713 | 667 | +$4.21 | 563 | +$2.94 |  | +$1.75 | +$17.61 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 713 | 606 | +$8.60 | 563 | +$3.98 |  | +$29.02 | +$39.51 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 713 | 648 | +$8.02 | 563 | +$4.07 |  | +$23.05 | +$37.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 713 | 670 | +$5.17 | 563 | +$4.10 |  | +$7.68 | +$22.84 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 713 | 508 | +$2.16 | 563 | +$0.58 |  | +$0.06 | +$7.85 |
| SL 5m, 3 min left, fav 90-97c, no stop | 575 | 544 | +$10.01 | 508 | +$9.71 |  | +$41.33 | +$47.03 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 571 | 404 | +$4.13 | 506 | +$3.39 |  | +$11.18 | +$16.16 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 571 | 477 | +$9.37 | 506 | +$6.53 |  | +$28.78 | +$42.55 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 571 | 536 | +$8.71 | 506 | +$9.80 |  | +$37.05 | +$40.87 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 571 | 466 | +$9.18 | 506 | +$7.49 |  | +$29.77 | +$41.33 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 571 | 510 | +$8.57 | 506 | +$8.00 |  | +$25.92 | +$39.20 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 571 | 539 | +$9.76 | 506 | +$9.39 |  | +$39.29 | +$45.72 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 571 | 404 | +$4.13 | 506 | +$3.39 |  | +$11.18 | +$16.16 |
| SL 15m, 3 min left, fav 90-97c, no stop | 217 | 201 | -$1.56 | 187 | -$1.90 |  | -$14.43 | -$8.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 216 | 148 | +$0.10 | 187 | +$0.89 |  | -$1.97 | -$1.35 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 216 | 173 | -$0.29 | 187 | -$0.26 |  | -$1.35 | -$3.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 216 | 198 | -$0.28 | 187 | -$0.23 |  | -$5.64 | -$2.68 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 216 | 169 | -$2.12 | 187 | -$2.51 |  | -$13.43 | -$13.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 216 | 186 | -$1.58 | 187 | -$1.32 |  | -$7.03 | -$9.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 216 | 199 | -$0.63 | 187 | -$1.25 |  | -$10.11 | -$4.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 216 | 148 | +$0.10 | 187 | +$0.89 |  | -$1.97 | -$1.35 |
| SL 15m, 5 min left, fav 90-97c, no stop | 240 | 231 | +$7.40 | 217 | +$6.41 |  | +$29.25 | +$35.57 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 238 | 169 | +$3.17 | 215 | +$1.62 |  | +$8.19 | +$12.68 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 238 | 200 | +$4.32 | 215 | +$3.61 |  | +$13.62 | +$21.50 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 238 | 225 | +$6.11 | 215 | +$5.02 |  | +$20.47 | +$28.77 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 238 | 190 | +$3.10 | 215 | +$2.64 |  | +$6.03 | +$13.08 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 238 | 215 | +$5.58 | 215 | +$4.48 |  | +$18.88 | +$25.84 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 238 | 225 | +$6.21 | 215 | +$4.68 |  | +$20.88 | +$29.26 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 238 | 169 | +$3.17 | 215 | +$1.62 |  | +$8.19 | +$12.68 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7498 | 3655 | -$626.12 |
| rest: favorite 70-90c | 4065 | 2885 | -$212.34 |
| rest: 3c under model | 7338 | 3494 | -$650.32 |
| rest: 15m at best bid | 2568 | 1283 | -$131.37 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 31700 | $153660.80 | -$11690.80 | 132320 | 101c |
| pair bot: bid and 2c under | 52829 | $261597.90 | -$19717.90 | 229130 | 102c |
| pair bot: tight balance | 26066 | $131592.30 | -$9372.30 | 115890 | 104c |
| pair bot: all window, no balancing | 165710 | $715201.00 | -$65911.00 | 629890 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 27 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$12.92 | 37 | -$24.99 | 31 | +$37.91 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.80 | 269 | +$7.61 | 237 | +$2.20 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.77 | 200 | +$6.60 | 161 | +$3.17 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.71 | 271 | +$7.89 | 237 | +$1.82 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.39 | 269 | +$7.38 | 237 | +$2.01 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.00 | 269 | +$4.18 | 237 | +$3.82 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.49 | 269 | +$2.48 | 237 | +$5.01 | holding up |
| JUMP, hold to end [No] | +$7.15 | 500 | -$2.34 | 500 | +$9.49 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.53 | 269 | +$2.27 | 237 | +$4.26 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$6.41 | 108 | +$1.23 | 109 | +$5.18 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$5.02 | 107 | +$0.77 | 108 | +$4.26 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$4.95 | 289 | +$1.79 | 278 | +$3.16 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.68 | 107 | +$0.64 | 108 | +$4.04 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$4.48 | 107 | +$2.09 | 108 | +$2.39 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.10 | 288 | +$2.13 | 275 | +$1.97 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.07 | 288 | +$3.06 | 275 | +$1.01 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.98 | 288 | +$3.37 | 275 | +$0.61 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.96 | 33 | +$2.71 | 35 | +$1.25 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$3.61 | 107 | +$1.39 | 108 | +$2.23 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.39 | 269 | +$1.05 | 237 | +$2.34 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.39 | 269 | +$1.05 | 237 | +$2.34 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.94 | 288 | +$1.33 | 275 | +$1.61 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.64 | 107 | +$1.37 | 108 | +$1.27 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.62 | 107 | +$0.58 | 108 | +$1.04 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.62 | 107 | +$0.58 | 108 | +$1.04 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.23 | 51 | +$0.98 | 55 | +$0.25 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.89 | 86 | +$0.57 | 101 | +$0.32 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.89 | 86 | +$0.57 | 101 | +$0.32 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.73 | 31 | +$0.72 | 25 | +$0.02 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.58 | 288 | +$1.05 | 275 | -$0.47 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.58 | 288 | +$1.05 | 275 | -$0.47 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.40 | 288 | +$0.78 | 275 | -$0.38 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.23 | 86 | -$0.33 | 101 | +$0.10 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.26 | 86 | +$0.03 | 101 | -$0.29 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.25 | 86 | -$1.19 | 101 | -$0.06 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.32 | 86 | -$0.55 | 101 | -$0.77 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.72 | 38 | -$0.20 | 34 | -$1.53 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.90 | 86 | -$1.44 | 101 | -$0.47 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$2.51 | 86 | -$0.37 | 101 | -$2.14 | losing |
| JUMP, sell +50% / -50% [No] | -$3.28 | 499 | -$2.40 | 498 | -$0.87 | losing |
| 5m underdog, 2 min left, 25-40c | -$4.13 | 91 | +$8.13 | 109 | -$12.26 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.36 | 76 | -$0.28 | 90 | -$4.07 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$12.73 | 499 | -$3.54 | 498 | -$9.19 | losing |
| stream copy: lock at 92%+ | -$15.88 | 1630 | -$12.53 | 1597 | -$3.35 | losing |
| 15m momentum, 11 min left | -$25.27 | 416 | -$14.51 | 403 | -$10.76 | losing |
| stream copy: 92%+ or call at 1:00 | -$26.90 | 1897 | -$18.45 | 1890 | -$8.46 | losing |
| JUMP, sell when bid beats model [Up] | -$27.72 | 472 | -$28.20 | 489 | +$0.48 | losing |
| JUMP, sell +50% / -50% [Both] | -$29.64 | 862 | -$19.10 | 900 | -$10.53 | losing |
| JUMP, sell when bid beats model [Both] | -$30.46 | 862 | -$21.87 | 900 | -$8.58 | losing |
| JUMP, sell +50% / -50% [Up] | -$36.89 | 472 | -$26.11 | 489 | -$10.78 | losing |
| JUMP, hold to end [Both] | -$42.24 | 865 | -$23.39 | 904 | -$18.85 | losing |
| JUMP, hold to end [Up] | -$50.44 | 474 | -$32.91 | 492 | -$17.53 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$52.98 | 74 | -$29.21 | 82 | -$23.78 | losing |
| JUMP any second, sell when bid beats model [No] | -$92.40 | 1261 | -$34.89 | 1225 | -$57.51 | losing |
| JUMP any second, sell when bid beats model [Up] | -$92.79 | 1279 | -$69.98 | 1254 | -$22.82 | losing |
| JUMP any second, sell when bid beats model [Both] | -$118.10 | 1811 | -$73.57 | 1808 | -$44.53 | losing |
| 5m buy the 15c dip, sell +10% | -$575.86 | 1502 | -$267.26 | 1499 | -$308.60 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 735 | 481 | +$26.47 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 546 | 360 | +$8.48 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 724 | 477 | +$24.88 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 538 | 360 | +$14.46 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 674 | 469 | +$43.54 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 504 | 353 | +$26.80 | -$14.90 | -$1.62 |
