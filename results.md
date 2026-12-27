# Paper results

Updated 2026-12-27 18:34 UTC. 5229 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 129 | 121 | +$2.25 | 109 | +$1.47 |  | +$9.78 | +$10.59 |
| 15m, 3 min left, 90-95c, BTC $50+ | 91 | 83 | -$1.06 | 73 | -$1.62 |  | -$1.79 | -$5.75 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 77 | 71 | +$3.16 | 56 | +$0.73 |  | +$10.65 | +$13.74 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 248 | 169 | +$1.71 | 166 | -$4.36 |  | +$4.50 | +$2.12 |
| 5m underdog, 2 min left, 25-40c | 312 | 97 | +$8.71 | 206 | -$0.94 |  | -$1.03 | +$27.15 |
| 5m volatility gap 3 sigma, 4 min left | 91 | 85 | +$4.62 | 69 | +$2.95 |  | +$25.15 | +$25.52 |
| 15m momentum, 11 min left | 987 | 601 | -$2.57 | 829 | -$23.52 |  | -$38.89 | -$52.34 |
| 15m fade, 1 min left | 91 | 36 | +$10.41 | 68 | +$12.92 |  | -$21.32 | -$52.21 |
| 15m BTC-only model, 2 min left, 12c edge | 218 | 59 | -$6.66 | 160 | -$45.78 |  | -$12.12 | -$17.09 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 458 | 405 | +$15.52 | 363 | +$9.99 |  | +$60.11 | +$76.15 |
| 5m buy the 15c dip, sell +10% | 3584 | 2607 | -$398.04 | 3054 | -$583.39 |  | -$1158.47 | -$1728.77 |
| JUMP, sell when bid beats model [Up] | 1386 | 947 | -$28.84 | 983 | -$29.31 | -$78.56 | -$104.15 | -$131.15 |
| JUMP, sell when bid beats model [No] | 1377 | 864 | +$0.57 | 1020 | -$15.15 | +$19.04 | +$10.45 | +$27.73 |
| JUMP, sell when bid beats model [Both] | 2388 | 1589 | -$26.52 | 1801 | -$34.52 | -$52.24 | -$87.27 | -$107.54 |
| JUMP, sell +50% / -50% [Up] | 1386 | 990 | -$24.39 | 983 | -$37.60 | -$74.18 | -$55.01 | -$94.58 |
| JUMP, sell +50% / -50% [No] | 1377 | 1008 | -$1.46 | 1020 | -$8.08 | +$13.09 | +$26.05 | +$17.55 |
| JUMP, sell +50% / -50% [Both] | 2388 | 1751 | -$19.37 | 1801 | -$34.57 | -$50.75 | -$5.98 | -$78.64 |
| JUMP, hold to end [Up] | 1392 | 1083 | -$53.23 | 988 | -$50.82 | -$151.47 | -$220.82 | -$236.60 |
| JUMP, hold to end [No] | 1385 | 1109 | +$4.09 | 1023 | +$2.81 | +$42.19 | +$65.25 | +$21.33 |
| JUMP, hold to end [Both] | 2399 | 1923 | -$40.49 | 1808 | -$46.00 | -$97.10 | -$115.66 | -$185.87 |
| JUMP any second, sell when bid beats model [Up] | 2597 | 1429 | -$35.46 | 2584 | -$90.43 | -$38.97 | -$97.60 | -$148.95 |
| JUMP any second, sell when bid beats model [No] | 2542 | 1169 | -$28.80 | 2526 | -$93.06 | -$26.85 | -$79.39 | -$60.38 |
| JUMP any second, sell when bid beats model [Both] | 3703 | 2020 | -$47.86 | 3688 | -$115.68 | -$37.98 | -$172.43 | -$188.67 |
| stream copy: lock at 92%+ | 3309 | 3061 | -$11.90 | 3286 | -$16.77 |  | -$39.56 | -$54.80 |
| stream copy: 92%+ or call at 1:00 | 3898 | 3482 | -$27.97 | 3858 | -$26.79 |  | -$70.76 | -$118.28 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 734 | 691 | +$5.94 | 581 | +$4.92 |  | +$11.62 | +$26.64 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 729 | 516 | +$1.33 | 577 | -$0.56 |  | -$2.04 | +$3.95 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 729 | 599 | +$3.33 | 577 | -$0.31 |  | +$10.11 | +$14.46 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 729 | 682 | +$4.26 | 577 | +$2.91 |  | +$1.20 | +$17.76 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 729 | 619 | +$8.26 | 577 | +$3.63 |  | +$28.11 | +$37.59 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 729 | 662 | +$7.70 | 577 | +$3.59 |  | +$22.46 | +$35.62 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 729 | 685 | +$5.22 | 577 | +$4.07 |  | +$7.13 | +$22.99 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 729 | 516 | +$1.30 | 577 | -$0.56 |  | -$2.20 | +$3.79 |
| SL 5m, 3 min left, fav 90-97c, no stop | 586 | 554 | +$9.96 | 518 | +$9.79 |  | +$40.06 | +$46.75 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 582 | 410 | +$4.04 | 516 | +$3.24 |  | +$10.86 | +$15.73 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 582 | 485 | +$9.17 | 516 | +$6.65 |  | +$26.98 | +$41.37 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 582 | 546 | +$8.84 | 516 | +$10.02 |  | +$36.68 | +$41.49 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 582 | 473 | +$9.10 | 516 | +$7.96 |  | +$29.18 | +$40.92 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 582 | 520 | +$8.98 | 516 | +$8.48 |  | +$26.71 | +$41.21 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 582 | 549 | +$9.83 | 516 | +$9.53 |  | +$38.60 | +$46.01 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 582 | 410 | +$4.04 | 516 | +$3.24 |  | +$10.86 | +$15.73 |
| SL 15m, 3 min left, fav 90-97c, no stop | 220 | 204 | -$1.32 | 190 | -$1.66 |  | -$13.46 | -$7.58 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 219 | 149 | -$0.10 | 190 | +$0.82 |  | -$2.35 | -$1.74 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 219 | 175 | -$0.35 | 190 | -$0.35 |  | -$1.93 | -$3.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 219 | 201 | -$0.04 | 190 | +$0.02 |  | -$4.68 | -$1.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 219 | 171 | -$2.21 | 190 | -$2.57 |  | -$14.15 | -$14.34 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 219 | 189 | -$1.34 | 190 | -$1.08 |  | -$6.06 | -$8.13 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 219 | 202 | -$0.39 | 190 | -$1.01 |  | -$9.14 | -$3.05 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 219 | 149 | -$0.10 | 190 | +$0.82 |  | -$2.35 | -$1.74 |
| SL 15m, 5 min left, fav 90-97c, no stop | 244 | 235 | +$7.66 | 221 | +$6.64 |  | +$30.57 | +$36.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 242 | 173 | +$3.43 | 219 | +$1.85 |  | +$9.40 | +$14.00 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 242 | 204 | +$4.58 | 219 | +$3.84 |  | +$14.94 | +$22.82 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 242 | 229 | +$6.38 | 219 | +$5.26 |  | +$21.79 | +$30.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 242 | 194 | +$3.36 | 219 | +$2.87 |  | +$7.24 | +$14.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 242 | 219 | +$5.85 | 219 | +$4.71 |  | +$20.20 | +$27.16 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 242 | 229 | +$6.47 | 219 | +$4.91 |  | +$22.20 | +$30.58 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 242 | 173 | +$3.43 | 219 | +$1.85 |  | +$9.40 | +$14.00 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7641 | 3726 | -$634.98 |
| rest: favorite 70-90c | 4139 | 2942 | -$209.32 |
| rest: 3c under model | 7480 | 3564 | -$656.63 |
| rest: 15m at best bid | 2616 | 1307 | -$133.58 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 32299 | $156638.90 | -$12058.90 | 134810 | 101c |
| pair bot: bid and 2c under | 53842 | $266714.90 | -$20244.90 | 233510 | 103c |
| pair bot: tight balance | 26556 | $134099.10 | -$9619.10 | 118050 | 104c |
| pair bot: all window, no balancing | 168815 | $728438.40 | -$67628.40 | 641120 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 27 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$12.92 | 39 | -$25.44 | 29 | +$38.36 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.02 | 273 | +$7.88 | 243 | +$2.14 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.99 | 202 | +$6.81 | 161 | +$3.18 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.79 | 275 | +$8.16 | 243 | +$1.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.53 | 273 | +$7.65 | 243 | +$1.88 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.48 | 273 | +$4.45 | 243 | +$4.03 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.96 | 273 | +$2.44 | 243 | +$5.52 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.65 | 273 | +$2.19 | 243 | +$4.46 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$6.64 | 109 | +$1.30 | 112 | +$5.34 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$5.26 | 108 | +$0.84 | 111 | +$4.42 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$4.92 | 292 | +$1.97 | 289 | +$2.95 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.91 | 108 | +$0.71 | 111 | +$4.20 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$4.71 | 108 | +$2.16 | 111 | +$2.55 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.07 | 291 | +$2.31 | 286 | +$1.76 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$3.84 | 108 | +$1.46 | 111 | +$2.39 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.63 | 291 | +$3.55 | 286 | +$0.07 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.59 | 291 | +$3.24 | 286 | +$0.35 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.24 | 273 | +$0.99 | 243 | +$2.24 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.24 | 273 | +$0.99 | 243 | +$2.24 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.95 | 33 | +$2.71 | 36 | +$0.24 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.91 | 291 | +$1.51 | 286 | +$1.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.87 | 108 | +$1.44 | 111 | +$1.43 | holding up |
| JUMP, hold to end [No] | +$2.81 | 512 | -$1.97 | 511 | +$4.78 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.85 | 108 | +$0.65 | 111 | +$1.20 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.85 | 108 | +$0.65 | 111 | +$1.20 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.47 | 52 | +$1.06 | 57 | +$0.41 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.82 | 88 | +$0.71 | 102 | +$0.12 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.82 | 88 | +$0.71 | 102 | +$0.12 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.73 | 31 | +$0.72 | 25 | +$0.02 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.02 | 88 | -$0.19 | 102 | +$0.21 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.31 | 291 | +$0.96 | 286 | -$1.27 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.35 | 88 | +$0.17 | 102 | -$0.52 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.56 | 291 | +$1.23 | 286 | -$1.78 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.56 | 291 | +$1.23 | 286 | -$1.78 | losing |
| 5m underdog, 2 min left, 25-40c | -$0.94 | 93 | +$6.03 | 113 | -$6.97 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.01 | 88 | -$1.05 | 102 | +$0.04 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.08 | 88 | -$0.40 | 102 | -$0.67 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.62 | 38 | -$0.20 | 35 | -$1.42 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.66 | 88 | -$1.30 | 102 | -$0.36 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$2.57 | 88 | -$0.23 | 102 | -$2.35 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.36 | 76 | -$0.28 | 90 | -$4.07 | losing |
| JUMP, sell +50% / -50% [No] | -$8.08 | 510 | -$2.24 | 510 | -$5.83 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$15.15 | 510 | -$3.93 | 510 | -$11.22 | losing |
| stream copy: lock at 92%+ | -$16.77 | 1656 | -$11.93 | 1630 | -$4.84 | losing |
| 15m momentum, 11 min left | -$23.52 | 421 | -$16.08 | 408 | -$7.44 | losing |
| stream copy: 92%+ or call at 1:00 | -$26.79 | 1933 | -$20.60 | 1925 | -$6.19 | losing |
| JUMP, sell when bid beats model [Up] | -$29.31 | 479 | -$27.20 | 504 | -$2.11 | losing |
| JUMP, sell when bid beats model [Both] | -$34.52 | 880 | -$21.26 | 921 | -$13.26 | losing |
| JUMP, sell +50% / -50% [Both] | -$34.57 | 880 | -$17.81 | 921 | -$16.76 | losing |
| JUMP, sell +50% / -50% [Up] | -$37.60 | 479 | -$24.97 | 504 | -$12.62 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$45.78 | 78 | -$30.02 | 82 | -$15.76 | losing |
| JUMP, hold to end [Both] | -$46.00 | 884 | -$23.96 | 924 | -$22.04 | losing |
| JUMP, hold to end [Up] | -$50.82 | 482 | -$33.00 | 506 | -$17.83 | losing |
| JUMP any second, sell when bid beats model [Up] | -$90.43 | 1296 | -$72.08 | 1288 | -$18.35 | losing |
| JUMP any second, sell when bid beats model [No] | -$93.06 | 1287 | -$34.99 | 1239 | -$58.07 | losing |
| JUMP any second, sell when bid beats model [Both] | -$115.68 | 1846 | -$72.29 | 1842 | -$43.39 | losing |
| 5m buy the 15c dip, sell +10% | -$583.39 | 1534 | -$273.57 | 1520 | -$309.82 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 744 | 486 | +$28.74 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 554 | 365 | +$11.89 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 733 | 482 | +$27.15 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 546 | 365 | +$17.87 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 683 | 474 | +$45.81 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 512 | 358 | +$30.21 | -$14.90 | -$1.62 |
