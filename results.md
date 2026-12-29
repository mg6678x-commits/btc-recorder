# Paper results

Updated 2026-12-29 04:46 UTC. 5775 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 145 | 135 | +$1.46 | 123 | +$1.53 |  | +$4.25 | +$6.48 |
| 15m, 3 min left, 90-95c, BTC $50+ | 98 | 90 | -$0.54 | 80 | -$1.13 |  | +$0.75 | -$3.16 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 82 | 76 | +$3.87 | 61 | +$1.42 |  | +$14.02 | +$17.31 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 272 | 187 | +$4.98 | 182 | -$2.85 |  | +$18.78 | +$17.88 |
| 5m underdog, 2 min left, 25-40c | 341 | 105 | +$5.23 | 224 | -$6.70 |  | -$10.31 | +$16.83 |
| 5m volatility gap 3 sigma, 4 min left | 98 | 92 | +$5.30 | 76 | +$3.59 |  | +$27.45 | +$28.72 |
| 15m momentum, 11 min left | 1083 | 663 | +$4.15 | 915 | -$19.68 |  | -$17.71 | -$33.16 |
| 15m fade, 1 min left | 100 | 40 | +$7.55 | 74 | +$10.87 |  | -$27.24 | -$58.13 |
| 15m BTC-only model, 2 min left, 12c edge | 240 | 67 | +$19.38 | 175 | -$20.29 |  | +$39.24 | +$31.82 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 499 | 444 | +$19.03 | 398 | +$12.71 |  | +$74.84 | +$93.42 |
| 5m buy the 15c dip, sell +10% | 3957 | 2872 | -$445.01 | 3386 | -$663.46 |  | -$1273.47 | -$1928.07 |
| JUMP, sell when bid beats model [Up] | 1528 | 1053 | -$26.25 | 1084 | -$30.82 | -$72.50 | -$94.66 | -$119.26 |
| JUMP, sell when bid beats model [No] | 1522 | 960 | -$1.80 | 1126 | -$17.32 | +$11.28 | +$1.71 | +$15.14 |
| JUMP, sell when bid beats model [Both] | 2645 | 1773 | -$26.71 | 1988 | -$38.37 | -$54.79 | -$79.56 | -$110.64 |
| JUMP, sell +50% / -50% [Up] | 1528 | 1098 | -$22.99 | 1084 | -$40.87 | -$69.97 | -$49.82 | -$89.18 |
| JUMP, sell +50% / -50% [No] | 1522 | 1113 | -$5.34 | 1126 | -$9.27 | +$0.90 | +$6.74 | -$2.24 |
| JUMP, sell +50% / -50% [Both] | 2645 | 1946 | -$20.67 | 1988 | -$38.48 | -$55.39 | -$4.98 | -$88.32 |
| JUMP, hold to end [Up] | 1534 | 1199 | -$53.49 | 1089 | -$52.88 | -$157.85 | -$223.47 | -$240.04 |
| JUMP, hold to end [No] | 1531 | 1222 | -$5.58 | 1130 | -$2.43 | +$25.84 | +$39.12 | -$22.37 |
| JUMP, hold to end [Both] | 2657 | 2131 | -$48.77 | 1996 | -$52.18 | -$118.36 | -$134.10 | -$226.26 |
| JUMP any second, sell when bid beats model [Up] | 2854 | 1571 | -$43.97 | 2841 | -$104.28 | -$47.00 | -$103.91 | -$161.35 |
| JUMP any second, sell when bid beats model [No] | 2809 | 1300 | -$39.02 | 2791 | -$107.34 | -$38.04 | -$93.32 | -$92.65 |
| JUMP any second, sell when bid beats model [Both] | 4089 | 2240 | -$56.14 | 4073 | -$130.32 | -$49.26 | -$184.23 | -$200.34 |
| stream copy: lock at 92%+ | 3656 | 3384 | -$11.84 | 3632 | -$16.32 |  | -$47.38 | -$54.42 |
| stream copy: 92%+ or call at 1:00 | 4307 | 3845 | -$32.69 | 4263 | -$29.64 |  | -$92.77 | -$141.08 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 801 | 750 | +$2.07 | 640 | +$0.50 |  | -$5.78 | +$7.65 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 796 | 563 | +$1.45 | 636 | -$1.58 |  | -$1.64 | +$5.00 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 796 | 653 | +$3.69 | 636 | -$0.70 |  | +$11.64 | +$15.66 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 796 | 741 | +$0.82 | 636 | -$1.10 |  | -$15.09 | +$0.90 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 796 | 673 | +$7.66 | 636 | +$2.19 |  | +$26.72 | +$34.97 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 796 | 720 | +$7.07 | 636 | +$2.08 |  | +$19.20 | +$32.22 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 796 | 744 | +$1.54 | 636 | -$0.28 |  | -$9.80 | +$4.93 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 796 | 563 | +$1.42 | 636 | -$1.58 |  | -$1.81 | +$4.83 |
| SL 5m, 3 min left, fav 90-97c, no stop | 652 | 618 | +$12.63 | 574 | +$12.74 |  | +$52.12 | +$59.94 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 648 | 459 | +$5.19 | 572 | +$4.39 |  | +$14.95 | +$21.35 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 648 | 544 | +$11.57 | 572 | +$8.72 |  | +$36.86 | +$53.04 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 648 | 609 | +$10.97 | 572 | +$12.43 |  | +$45.40 | +$51.94 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 648 | 532 | +$11.06 | 572 | +$9.77 |  | +$38.90 | +$51.48 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 648 | 582 | +$11.43 | 572 | +$10.59 |  | +$36.44 | +$53.24 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 648 | 612 | +$11.95 | 572 | +$11.93 |  | +$47.26 | +$56.42 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 648 | 459 | +$5.19 | 572 | +$4.39 |  | +$14.95 | +$21.35 |
| SL 15m, 3 min left, fav 90-97c, no stop | 245 | 227 | -$1.54 | 212 | -$1.16 |  | -$16.06 | -$8.84 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 244 | 161 | -$1.19 | 212 | -$0.36 |  | -$5.02 | -$5.71 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 244 | 191 | -$1.58 | 212 | -$2.27 |  | -$6.38 | -$10.31 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 244 | 224 | -$0.11 | 212 | +$0.64 |  | -$6.54 | -$1.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 244 | 186 | -$4.05 | 212 | -$4.47 |  | -$19.95 | -$22.62 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 244 | 209 | -$2.34 | 212 | -$1.56 |  | -$10.64 | -$13.53 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 244 | 225 | -$0.51 | 212 | -$0.43 |  | -$11.27 | -$3.84 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 244 | 161 | -$1.19 | 212 | -$0.36 |  | -$5.02 | -$5.71 |
| SL 15m, 5 min left, fav 90-97c, no stop | 269 | 260 | +$9.36 | 245 | +$8.25 |  | +$39.08 | +$45.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 267 | 189 | +$3.25 | 243 | +$2.07 |  | +$8.71 | +$13.13 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 267 | 225 | +$4.99 | 243 | +$4.54 |  | +$16.75 | +$24.71 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 267 | 254 | +$8.08 | 243 | +$6.87 |  | +$30.29 | +$38.60 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 267 | 211 | +$2.84 | 243 | +$2.67 |  | +$6.18 | +$12.03 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 267 | 241 | +$6.42 | 243 | +$5.62 |  | +$21.50 | +$29.75 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 267 | 254 | +$8.18 | 243 | +$6.52 |  | +$30.70 | +$39.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 267 | 189 | +$3.25 | 243 | +$2.07 |  | +$8.71 | +$13.13 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8440 | 4115 | -$724.79 |
| rest: favorite 70-90c | 4562 | 3242 | -$234.63 |
| rest: 3c under model | 8260 | 3934 | -$754.18 |
| rest: 15m at best bid | 2888 | 1443 | -$150.48 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 35483 | $172038.20 | -$13398.20 | 147810 | 101c |
| pair bot: bid and 2c under | 59077 | $292617.50 | -$22347.50 | 255950 | 103c |
| pair bot: tight balance | 29194 | $147414.20 | -$10594.20 | 129700 | 104c |
| pair bot: all window, no balancing | 185559 | $800225.20 | -$74125.20 | 704030 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 19 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.74 | 288 | +$8.13 | 286 | +$4.61 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.71 | 213 | +$6.71 | 185 | +$6.00 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.43 | 286 | +$7.88 | 286 | +$4.55 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.93 | 286 | +$7.62 | 286 | +$4.31 | holding up |
| 15m fade, 1 min left | +$10.87 | 40 | -$26.46 | 34 | +$37.33 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.59 | 286 | +$4.85 | 286 | +$5.75 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.77 | 286 | +$2.78 | 286 | +$6.99 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.72 | 286 | +$2.20 | 286 | +$6.53 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$8.25 | 123 | +$2.05 | 122 | +$6.20 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$6.87 | 122 | +$1.59 | 121 | +$5.28 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.52 | 122 | +$1.46 | 121 | +$5.06 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.62 | 122 | +$2.08 | 121 | +$3.54 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.54 | 122 | +$1.38 | 121 | +$3.16 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.39 | 286 | +$0.94 | 286 | +$3.45 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.39 | 286 | +$0.94 | 286 | +$3.45 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.59 | 39 | +$3.63 | 37 | -$0.04 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.67 | 122 | +$1.55 | 121 | +$1.12 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.19 | 327 | +$3.97 | 309 | -$1.77 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.08 | 327 | +$3.53 | 309 | -$1.45 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.07 | 122 | +$0.02 | 121 | +$2.05 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.07 | 122 | +$0.02 | 121 | +$2.05 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.53 | 61 | +$0.60 | 62 | +$0.92 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.42 | 34 | +$1.19 | 27 | +$0.22 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.64 | 101 | -$0.25 | 111 | +$0.89 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.50 | 328 | +$2.54 | 312 | -$2.04 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.28 | 327 | +$2.88 | 309 | -$3.15 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.36 | 101 | -$0.54 | 111 | +$0.17 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.36 | 101 | -$0.54 | 111 | +$0.17 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.43 | 101 | -$1.46 | 111 | +$1.03 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.70 | 327 | +$1.60 | 309 | -$2.30 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.10 | 327 | +$2.11 | 309 | -$3.21 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.13 | 45 | -$0.81 | 35 | -$0.31 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.16 | 101 | -$2.45 | 111 | +$1.29 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.56 | 101 | -$2.03 | 111 | +$0.47 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.58 | 327 | +$1.95 | 309 | -$3.53 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.58 | 327 | +$1.95 | 309 | -$3.53 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.27 | 101 | -$1.01 | 111 | -$1.26 | losing |
| JUMP, hold to end [No] | -$2.43 | 559 | +$1.34 | 571 | -$3.77 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.85 | 92 | -$2.97 | 90 | +$0.12 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$4.47 | 101 | -$1.47 | 111 | -$2.99 | losing |
| 5m underdog, 2 min left, 25-40c | -$6.70 | 103 | -$4.47 | 121 | -$2.23 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$9.27 | 557 | -$1.58 | 569 | -$7.69 | losing |
| stream copy: lock at 92%+ | -$16.32 | 1814 | -$17.90 | 1818 | +$1.58 | losing |
| JUMP, sell when bid beats model [No] | -$17.32 | 557 | -$5.42 | 569 | -$11.90 | losing |
| 15m momentum, 11 min left | -$19.68 | 458 | -$10.99 | 457 | -$8.68 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$20.29 | 91 | -$28.24 | 84 | +$7.95 | losing |
| stream copy: 92%+ or call at 1:00 | -$29.64 | 2124 | -$29.76 | 2139 | +$0.12 | losing |
| JUMP, sell when bid beats model [Up] | -$30.82 | 523 | -$25.98 | 561 | -$4.84 | losing |
| JUMP, sell when bid beats model [Both] | -$38.37 | 965 | -$20.16 | 1023 | -$18.20 | losing |
| JUMP, sell +50% / -50% [Both] | -$38.48 | 965 | -$17.93 | 1023 | -$20.55 | losing |
| JUMP, sell +50% / -50% [Up] | -$40.87 | 523 | -$27.17 | 561 | -$13.70 | losing |
| JUMP, hold to end [Both] | -$52.18 | 970 | -$18.07 | 1026 | -$34.11 | losing |
| JUMP, hold to end [Up] | -$52.88 | 527 | -$33.02 | 562 | -$19.87 | losing |
| JUMP any second, sell when bid beats model [Up] | -$104.28 | 1414 | -$84.82 | 1427 | -$19.46 | losing |
| JUMP any second, sell when bid beats model [No] | -$107.34 | 1416 | -$43.05 | 1375 | -$64.29 | losing |
| JUMP any second, sell when bid beats model [Both] | -$130.32 | 2030 | -$81.88 | 2043 | -$48.45 | losing |
| 5m buy the 15c dip, sell +10% | -$663.46 | 1682 | -$304.26 | 1704 | -$359.20 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 812 | 531 | +$28.52 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 605 | 400 | +$8.61 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 801 | 527 | +$26.93 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 597 | 400 | +$14.60 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 746 | 518 | +$48.33 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 560 | 393 | +$30.08 | -$14.90 | -$1.62 |
