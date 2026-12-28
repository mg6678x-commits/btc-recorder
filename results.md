# Paper results

Updated 2026-12-28 18:42 UTC. 5615 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 140 | 131 | +$2.13 | 119 | +$2.30 |  | +$8.08 | +$9.91 |
| 15m, 3 min left, 90-95c, BTC $50+ | 96 | 88 | -$0.71 | 78 | -$1.28 |  | -$0.11 | -$4.01 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 82 | 76 | +$3.87 | 61 | +$1.42 |  | +$14.02 | +$17.31 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 269 | 184 | +$3.16 | 180 | -$4.31 |  | +$13.48 | +$8.76 |
| 5m underdog, 2 min left, 25-40c | 332 | 102 | +$4.57 | 218 | -$3.83 |  | -$7.92 | +$20.26 |
| 5m volatility gap 3 sigma, 4 min left | 97 | 91 | +$5.23 | 75 | +$3.53 |  | +$27.14 | +$28.41 |
| 15m momentum, 11 min left | 1056 | 647 | +$3.24 | 891 | -$18.93 |  | -$14.98 | -$32.77 |
| 15m fade, 1 min left | 99 | 39 | +$5.62 | 73 | +$8.69 |  | -$29.17 | -$60.06 |
| 15m BTC-only model, 2 min left, 12c edge | 235 | 64 | +$16.02 | 173 | -$22.93 |  | +$35.75 | +$29.34 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 484 | 430 | +$18.23 | 386 | +$12.10 |  | +$72.06 | +$89.56 |
| 5m buy the 15c dip, sell +10% | 3851 | 2794 | -$434.43 | 3294 | -$644.32 |  | -$1239.27 | -$1876.98 |
| JUMP, sell when bid beats model [Up] | 1485 | 1021 | -$25.75 | 1051 | -$30.07 | -$72.08 | -$97.00 | -$117.27 |
| JUMP, sell when bid beats model [No] | 1482 | 935 | +$1.03 | 1100 | -$16.03 | +$19.09 | +$8.16 | +$24.96 |
| JUMP, sell when bid beats model [Both] | 2568 | 1718 | -$24.75 | 1932 | -$36.96 | -$49.90 | -$80.51 | -$104.21 |
| JUMP, sell +50% / -50% [Up] | 1485 | 1066 | -$22.18 | 1051 | -$39.50 | -$68.98 | -$51.46 | -$85.77 |
| JUMP, sell +50% / -50% [No] | 1482 | 1086 | -$0.85 | 1100 | -$6.72 | +$12.73 | +$19.16 | +$16.30 |
| JUMP, sell +50% / -50% [Both] | 2568 | 1889 | -$17.23 | 1932 | -$35.30 | -$47.19 | -$0.07 | -$72.29 |
| JUMP, hold to end [Up] | 1491 | 1164 | -$52.21 | 1056 | -$52.62 | -$151.20 | -$221.38 | -$234.20 |
| JUMP, hold to end [No] | 1490 | 1192 | +$0.50 | 1103 | +$1.35 | +$37.32 | +$50.76 | -$0.27 |
| JUMP, hold to end [Both] | 2579 | 2069 | -$43.17 | 1939 | -$49.52 | -$101.56 | -$120.33 | -$199.73 |
| JUMP any second, sell when bid beats model [Up] | 2775 | 1525 | -$39.22 | 2762 | -$97.85 | -$46.30 | -$95.87 | -$148.00 |
| JUMP any second, sell when bid beats model [No] | 2737 | 1266 | -$36.46 | 2720 | -$103.21 | -$34.47 | -$91.52 | -$83.03 |
| JUMP any second, sell when bid beats model [Both] | 3975 | 2173 | -$54.13 | 3960 | -$125.81 | -$48.74 | -$185.59 | -$199.05 |
| stream copy: lock at 92%+ | 3557 | 3293 | -$10.27 | 3533 | -$14.43 |  | -$33.97 | -$46.01 |
| stream copy: 92%+ or call at 1:00 | 4188 | 3741 | -$31.22 | 4144 | -$29.85 |  | -$80.88 | -$133.60 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 775 | 727 | +$3.55 | 617 | +$2.16 |  | -$0.76 | +$14.34 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 770 | 547 | +$2.02 | 613 | -$0.60 |  | -$0.23 | +$6.85 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 770 | 632 | +$3.81 | 613 | -$0.44 |  | +$11.50 | +$16.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 770 | 718 | +$2.30 | 613 | +$0.56 |  | -$10.07 | +$7.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 770 | 653 | +$8.24 | 613 | +$3.11 |  | +$28.52 | +$37.83 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 770 | 697 | +$7.38 | 613 | +$2.37 |  | +$20.28 | +$33.54 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 770 | 721 | +$3.02 | 613 | +$1.39 |  | -$4.78 | +$11.61 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 770 | 547 | +$1.99 | 613 | -$0.60 |  | -$0.39 | +$6.69 |
| SL 5m, 3 min left, fav 90-97c, no stop | 631 | 598 | +$12.32 | 559 | +$12.81 |  | +$51.23 | +$58.45 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 627 | 442 | +$4.71 | 557 | +$3.84 |  | +$14.55 | +$19.54 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 627 | 524 | +$10.64 | 557 | +$8.02 |  | +$33.04 | +$48.42 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 627 | 589 | +$10.66 | 557 | +$12.50 |  | +$44.50 | +$50.45 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 627 | 512 | +$10.12 | 557 | +$9.35 |  | +$35.01 | +$46.81 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 627 | 562 | +$10.63 | 557 | +$10.22 |  | +$33.26 | +$49.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 627 | 592 | +$11.63 | 557 | +$12.00 |  | +$46.37 | +$54.92 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 627 | 442 | +$4.71 | 557 | +$3.84 |  | +$14.55 | +$19.54 |
| SL 15m, 3 min left, fav 90-97c, no stop | 238 | 221 | -$0.96 | 206 | -$0.46 |  | -$12.68 | -$5.87 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 237 | 158 | -$0.76 | 206 | +$0.15 |  | -$4.25 | -$4.81 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 237 | 187 | -$0.90 | 206 | -$0.86 |  | -$4.87 | -$6.92 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 237 | 218 | +$0.32 | 206 | +$1.21 |  | -$3.90 | +$0.25 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 237 | 183 | -$2.77 | 206 | -$3.02 |  | -$17.77 | -$17.63 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 237 | 204 | -$1.55 | 206 | -$0.80 |  | -$8.57 | -$9.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 237 | 219 | -$0.03 | 206 | +$0.19 |  | -$8.36 | -$1.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 237 | 158 | -$0.76 | 206 | +$0.15 |  | -$4.25 | -$4.81 |
| SL 15m, 5 min left, fav 90-97c, no stop | 261 | 252 | +$8.76 | 238 | +$7.72 |  | +$36.04 | +$42.36 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 259 | 185 | +$3.56 | 236 | +$2.17 |  | +$9.49 | +$14.43 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 259 | 220 | +$5.34 | 236 | +$4.60 |  | +$17.95 | +$26.55 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 259 | 246 | +$7.47 | 236 | +$6.34 |  | +$27.26 | +$35.56 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 259 | 207 | +$3.49 | 236 | +$3.22 |  | +$7.79 | +$14.91 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 259 | 235 | +$6.59 | 236 | +$5.50 |  | +$23.10 | +$30.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 259 | 246 | +$7.57 | 236 | +$5.99 |  | +$27.66 | +$36.05 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 259 | 185 | +$3.56 | 236 | +$2.17 |  | +$9.49 | +$14.43 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8206 | 4001 | -$701.23 |
| rest: favorite 70-90c | 4442 | 3158 | -$226.97 |
| rest: 3c under model | 8032 | 3826 | -$724.80 |
| rest: 15m at best bid | 2808 | 1403 | -$143.40 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 34594 | $167732.10 | -$13092.10 | 144240 | 101c |
| pair bot: bid and 2c under | 57590 | $285320.20 | -$21840.20 | 249600 | 103c |
| pair bot: tight balance | 28447 | $143655.90 | -$10355.90 | 126420 | 104c |
| pair bot: all window, no balancing | 180788 | $779825.70 | -$72465.70 | 686250 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 18 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.81 | 287 | +$8.07 | 272 | +$4.74 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.50 | 285 | +$7.82 | 272 | +$4.68 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.10 | 210 | +$6.30 | 176 | +$5.80 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.00 | 285 | +$7.56 | 272 | +$4.44 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.22 | 285 | +$4.79 | 272 | +$5.44 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.35 | 285 | +$2.72 | 272 | +$6.64 | holding up |
| 15m fade, 1 min left | +$8.69 | 39 | -$25.44 | 34 | +$34.13 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.02 | 285 | +$2.14 | 272 | +$5.88 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$7.72 | 120 | +$1.92 | 118 | +$5.80 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$6.34 | 119 | +$1.45 | 117 | +$4.88 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.99 | 119 | +$1.33 | 117 | +$4.66 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.50 | 119 | +$1.94 | 117 | +$3.56 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.60 | 119 | +$1.24 | 117 | +$3.36 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.84 | 285 | +$0.88 | 272 | +$2.96 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.84 | 285 | +$0.88 | 272 | +$2.96 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.53 | 38 | +$3.47 | 37 | +$0.06 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.22 | 119 | +$1.41 | 117 | +$1.81 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.11 | 315 | +$3.96 | 298 | -$0.85 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.37 | 315 | +$3.87 | 298 | -$1.49 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.30 | 59 | +$0.46 | 60 | +$1.84 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.17 | 119 | -$0.12 | 117 | +$2.29 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.17 | 119 | -$0.12 | 117 | +$2.29 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.16 | 316 | +$2.82 | 301 | -$0.66 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.42 | 33 | +$1.06 | 28 | +$0.35 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.39 | 315 | +$3.16 | 298 | -$1.77 | watch: only one half is positive |
| JUMP, hold to end [No] | +$1.35 | 542 | -$0.31 | 561 | +$1.66 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.21 | 97 | -$0.02 | 109 | +$1.23 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.56 | 315 | +$2.39 | 298 | -$1.83 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.19 | 97 | -$1.24 | 109 | +$1.43 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.15 | 97 | -$0.54 | 109 | +$0.68 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.15 | 97 | -$0.54 | 109 | +$0.68 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.44 | 315 | +$1.61 | 298 | -$2.05 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.46 | 97 | -$1.68 | 109 | +$1.21 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.60 | 315 | +$2.07 | 298 | -$2.66 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.60 | 315 | +$2.07 | 298 | -$2.66 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.80 | 97 | -$1.67 | 109 | +$0.86 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.86 | 97 | -$0.98 | 109 | +$0.12 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.28 | 44 | -$0.88 | 34 | -$0.40 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$3.02 | 97 | -$1.36 | 109 | -$1.65 | losing |
| 5m underdog, 2 min left, 25-40c | -$3.83 | 102 | -$3.42 | 116 | -$0.40 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.31 | 92 | -$2.97 | 88 | -$1.34 | losing |
| JUMP, sell +50% / -50% [No] | -$6.72 | 540 | -$2.13 | 560 | -$4.59 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$14.43 | 1767 | -$16.97 | 1766 | +$2.54 | losing |
| JUMP, sell when bid beats model [No] | -$16.03 | 540 | -$5.18 | 560 | -$10.84 | losing |
| 15m momentum, 11 min left | -$18.93 | 451 | -$11.45 | 440 | -$7.49 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$22.93 | 89 | -$26.15 | 84 | +$3.22 | losing |
| stream copy: 92%+ or call at 1:00 | -$29.85 | 2070 | -$29.48 | 2074 | -$0.37 | losing |
| JUMP, sell when bid beats model [Up] | -$30.07 | 510 | -$25.90 | 541 | -$4.18 | losing |
| JUMP, sell +50% / -50% [Both] | -$35.30 | 937 | -$18.78 | 995 | -$16.52 | losing |
| JUMP, sell when bid beats model [Both] | -$36.96 | 937 | -$20.27 | 995 | -$16.69 | losing |
| JUMP, sell +50% / -50% [Up] | -$39.50 | 510 | -$27.04 | 541 | -$12.46 | losing |
| JUMP, hold to end [Both] | -$49.52 | 941 | -$18.78 | 998 | -$30.74 | losing |
| JUMP, hold to end [Up] | -$52.62 | 513 | -$31.12 | 543 | -$21.50 | losing |
| JUMP any second, sell when bid beats model [Up] | -$97.85 | 1380 | -$80.73 | 1382 | -$17.12 | losing |
| JUMP any second, sell when bid beats model [No] | -$103.21 | 1377 | -$41.60 | 1343 | -$61.61 | losing |
| JUMP any second, sell when bid beats model [Both] | -$125.81 | 1976 | -$82.82 | 1984 | -$42.99 | losing |
| 5m buy the 15c dip, sell +10% | -$644.32 | 1636 | -$297.72 | 1658 | -$346.60 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 789 | 515 | +$27.17 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 588 | 389 | +$10.97 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 778 | 511 | +$25.58 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 580 | 389 | +$16.96 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 723 | 502 | +$46.98 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 543 | 382 | +$32.44 | -$14.90 | -$1.62 |
