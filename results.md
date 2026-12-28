# Paper results

Updated 2026-12-28 06:38 UTC. 5422 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 135 | 126 | +$1.64 | 114 | +$1.85 |  | +$6.35 | +$7.46 |
| 15m, 3 min left, 90-95c, BTC $50+ | 94 | 86 | -$0.85 | 76 | -$1.42 |  | -$0.79 | -$4.69 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 77 | 71 | +$3.16 | 56 | +$0.73 |  | +$10.65 | +$13.74 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 262 | 178 | +$1.09 | 173 | -$6.35 |  | +$9.93 | +$2.57 |
| 5m underdog, 2 min left, 25-40c | 322 | 99 | +$5.35 | 212 | -$4.20 |  | -$5.40 | +$22.78 |
| 5m volatility gap 3 sigma, 4 min left | 91 | 85 | +$4.62 | 69 | +$2.95 |  | +$25.15 | +$25.52 |
| 15m momentum, 11 min left | 1018 | 620 | -$4.74 | 859 | -$26.62 |  | -$40.70 | -$61.75 |
| 15m fade, 1 min left | 95 | 37 | +$7.39 | 72 | +$9.76 |  | -$25.36 | -$56.26 |
| 15m BTC-only model, 2 min left, 12c edge | 225 | 59 | -$13.77 | 165 | -$51.06 |  | -$21.27 | -$27.26 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 466 | 413 | +$16.58 | 370 | +$10.89 |  | +$65.43 | +$81.46 |
| 5m buy the 15c dip, sell +10% | 3714 | 2697 | -$415.06 | 3168 | -$618.20 |  | -$1198.88 | -$1798.56 |
| JUMP, sell when bid beats model [Up] | 1430 | 981 | -$25.04 | 1014 | -$27.72 | -$69.84 | -$97.21 | -$115.21 |
| JUMP, sell when bid beats model [No] | 1426 | 898 | +$1.04 | 1059 | -$15.78 | +$22.59 | +$10.51 | +$28.54 |
| JUMP, sell when bid beats model [Both] | 2470 | 1650 | -$22.94 | 1863 | -$34.02 | -$39.90 | -$80.05 | -$93.87 |
| JUMP, sell +50% / -50% [Up] | 1430 | 1024 | -$22.21 | 1014 | -$37.21 | -$69.80 | -$52.89 | -$86.57 |
| JUMP, sell +50% / -50% [No] | 1426 | 1045 | -$0.97 | 1059 | -$8.50 | +$15.35 | +$24.36 | +$19.23 |
| JUMP, sell +50% / -50% [Both] | 2470 | 1815 | -$17.02 | 1863 | -$34.53 | -$43.06 | +$0.34 | -$69.42 |
| JUMP, hold to end [Up] | 1436 | 1119 | -$50.66 | 1019 | -$48.87 | -$150.69 | -$215.69 | -$226.70 |
| JUMP, hold to end [No] | 1434 | 1148 | +$1.98 | 1062 | +$0.83 | +$40.68 | +$55.51 | +$9.96 |
| JUMP, hold to end [Both] | 2481 | 1991 | -$38.76 | 1870 | -$45.33 | -$91.80 | -$109.44 | -$177.94 |
| JUMP any second, sell when bid beats model [Up] | 2685 | 1480 | -$33.34 | 2672 | -$89.49 | -$38.48 | -$93.81 | -$139.99 |
| JUMP any second, sell when bid beats model [No] | 2635 | 1217 | -$31.94 | 2619 | -$97.92 | -$30.62 | -$88.17 | -$74.33 |
| JUMP any second, sell when bid beats model [Both] | 3839 | 2101 | -$45.77 | 3824 | -$116.03 | -$37.03 | -$173.31 | -$179.25 |
| stream copy: lock at 92%+ | 3435 | 3183 | -$6.83 | 3411 | -$10.70 |  | -$17.30 | -$29.78 |
| stream copy: 92%+ or call at 1:00 | 4043 | 3614 | -$28.10 | 4001 | -$25.25 |  | -$69.32 | -$119.94 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 755 | 710 | +$5.22 | 598 | +$3.99 |  | +$9.88 | +$22.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 750 | 533 | +$1.83 | 594 | -$0.28 |  | +$0.40 | +$6.37 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 750 | 617 | +$3.86 | 594 | -$0.01 |  | +$13.34 | +$17.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 750 | 701 | +$3.88 | 594 | +$2.25 |  | +$0.14 | +$15.76 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 750 | 637 | +$8.53 | 594 | +$3.64 |  | +$31.17 | +$39.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 750 | 681 | +$8.00 | 594 | +$3.46 |  | +$24.04 | +$37.01 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 750 | 704 | +$4.65 | 594 | +$3.20 |  | +$5.69 | +$20.06 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 750 | 533 | +$1.79 | 594 | -$0.28 |  | +$0.24 | +$6.21 |
| SL 5m, 3 min left, fav 90-97c, no stop | 607 | 575 | +$11.62 | 537 | +$11.24 |  | +$48.36 | +$55.05 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 603 | 427 | +$4.65 | 535 | +$3.57 |  | +$12.65 | +$18.94 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 603 | 504 | +$10.05 | 535 | +$7.29 |  | +$31.27 | +$45.62 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 603 | 566 | +$9.96 | 535 | +$10.93 |  | +$41.63 | +$47.05 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 603 | 492 | +$9.69 | 535 | +$8.37 |  | +$33.48 | +$44.67 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 603 | 540 | +$9.98 | 535 | +$9.26 |  | +$31.06 | +$46.17 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 603 | 569 | +$10.94 | 535 | +$10.42 |  | +$43.50 | +$51.52 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 603 | 427 | +$4.65 | 535 | +$3.57 |  | +$12.65 | +$18.94 |
| SL 15m, 3 min left, fav 90-97c, no stop | 230 | 213 | -$1.68 | 198 | -$1.15 |  | -$15.69 | -$9.51 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 229 | 154 | -$0.58 | 198 | +$0.48 |  | -$3.55 | -$3.78 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 229 | 181 | -$0.96 | 198 | -$0.77 |  | -$3.98 | -$7.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 229 | 210 | -$0.41 | 198 | +$0.53 |  | -$6.90 | -$3.38 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 229 | 178 | -$2.80 | 198 | -$2.89 |  | -$17.31 | -$17.58 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 229 | 198 | -$1.35 | 198 | -$0.56 |  | -$6.54 | -$8.31 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 229 | 211 | -$0.76 | 198 | -$0.49 |  | -$11.36 | -$4.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 229 | 154 | -$0.58 | 198 | +$0.48 |  | -$3.55 | -$3.78 |
| SL 15m, 5 min left, fav 90-97c, no stop | 254 | 245 | +$8.28 | 231 | +$7.30 |  | +$33.67 | +$39.99 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 252 | 180 | +$3.44 | 229 | +$2.07 |  | +$9.69 | +$14.09 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 252 | 214 | +$5.20 | 229 | +$4.50 |  | +$18.04 | +$25.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 252 | 239 | +$7.00 | 229 | +$5.92 |  | +$24.89 | +$33.19 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 252 | 202 | +$3.50 | 229 | +$3.30 |  | +$8.44 | +$15.22 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 252 | 229 | +$6.47 | 229 | +$5.37 |  | +$23.30 | +$30.26 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 252 | 239 | +$7.09 | 229 | +$5.57 |  | +$25.29 | +$33.68 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 252 | 180 | +$3.44 | 229 | +$2.07 |  | +$9.69 | +$14.09 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7926 | 3866 | -$667.20 |
| rest: favorite 70-90c | 4290 | 3052 | -$214.41 |
| rest: 3c under model | 7754 | 3693 | -$689.04 |
| rest: 15m at best bid | 2712 | 1355 | -$141.73 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 33430 | $162125.80 | -$12715.80 | 139390 | 101c |
| pair bot: bid and 2c under | 55656 | $275728.20 | -$21208.20 | 241190 | 103c |
| pair bot: tight balance | 27490 | $138835.40 | -$10065.40 | 122150 | 104c |
| pair bot: all window, no balancing | 174616 | $753206.00 | -$70416.00 | 662370 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 20 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.24 | 281 | +$8.64 | 256 | +$2.59 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.93 | 279 | +$8.36 | 256 | +$2.57 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.89 | 207 | +$5.81 | 163 | +$5.08 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.42 | 279 | +$8.13 | 256 | +$2.29 | holding up |
| 15m fade, 1 min left | +$9.76 | 39 | -$25.44 | 33 | +$35.20 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.26 | 279 | +$4.93 | 256 | +$4.34 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$8.37 | 279 | +$2.66 | 256 | +$5.71 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$7.30 | 115 | +$1.63 | 116 | +$5.67 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.29 | 279 | +$2.67 | 256 | +$4.61 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$5.92 | 114 | +$1.16 | 115 | +$4.75 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.57 | 114 | +$1.04 | 115 | +$4.53 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.37 | 114 | +$2.48 | 115 | +$2.88 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.50 | 114 | +$1.79 | 115 | +$2.72 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$3.99 | 304 | +$3.11 | 294 | +$0.88 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.64 | 303 | +$4.01 | 291 | -$0.37 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.57 | 279 | +$1.24 | 256 | +$2.33 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.57 | 279 | +$1.24 | 256 | +$2.33 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.46 | 303 | +$3.76 | 291 | -$0.30 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.30 | 114 | +$1.77 | 115 | +$1.53 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.20 | 303 | +$3.44 | 291 | -$0.24 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$2.95 | 37 | +$3.27 | 32 | -$0.32 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.25 | 303 | +$2.65 | 291 | -$0.40 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.07 | 114 | +$0.85 | 115 | +$1.23 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.07 | 114 | +$0.85 | 115 | +$1.23 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.85 | 54 | +$1.23 | 60 | +$0.62 | holding up |
| JUMP, hold to end [No] | +$0.83 | 528 | -$0.67 | 534 | +$1.50 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.73 | 31 | +$0.72 | 25 | +$0.02 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.53 | 90 | -$0.03 | 108 | +$0.56 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.48 | 90 | +$0.66 | 108 | -$0.18 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.48 | 90 | +$0.66 | 108 | -$0.18 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.01 | 303 | +$1.33 | 291 | -$1.34 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.28 | 303 | +$1.59 | 291 | -$1.87 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.28 | 303 | +$1.59 | 291 | -$1.87 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.49 | 90 | -$0.88 | 108 | +$0.39 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.56 | 90 | -$0.76 | 108 | +$0.19 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.77 | 90 | -$0.10 | 108 | -$0.66 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.15 | 90 | -$1.13 | 108 | -$0.01 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.42 | 40 | -$0.03 | 36 | -$1.39 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$2.89 | 90 | -$0.47 | 108 | -$2.43 | losing |
| 5m underdog, 2 min left, 25-40c | -$4.20 | 98 | +$0.78 | 114 | -$4.99 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.35 | 76 | -$0.28 | 97 | -$6.06 | losing |
| JUMP, sell +50% / -50% [No] | -$8.50 | 526 | -$1.75 | 533 | -$6.75 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$10.70 | 1712 | -$13.42 | 1699 | +$2.72 | losing |
| JUMP, sell when bid beats model [No] | -$15.78 | 526 | -$4.11 | 533 | -$11.67 | losing |
| stream copy: 92%+ or call at 1:00 | -$25.25 | 2004 | -$24.54 | 1997 | -$0.71 | losing |
| 15m momentum, 11 min left | -$26.62 | 437 | -$13.91 | 422 | -$12.70 | losing |
| JUMP, sell when bid beats model [Up] | -$27.72 | 495 | -$26.90 | 519 | -$0.82 | losing |
| JUMP, sell when bid beats model [Both] | -$34.02 | 910 | -$20.66 | 953 | -$13.36 | losing |
| JUMP, sell +50% / -50% [Both] | -$34.53 | 910 | -$17.70 | 953 | -$16.83 | losing |
| JUMP, sell +50% / -50% [Up] | -$37.21 | 495 | -$25.85 | 519 | -$11.36 | losing |
| JUMP, hold to end [Both] | -$45.33 | 914 | -$21.69 | 956 | -$23.64 | losing |
| JUMP, hold to end [Up] | -$48.87 | 498 | -$32.76 | 521 | -$16.12 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$51.06 | 86 | -$34.41 | 79 | -$16.65 | losing |
| JUMP any second, sell when bid beats model [Up] | -$89.49 | 1340 | -$78.33 | 1332 | -$11.16 | losing |
| JUMP any second, sell when bid beats model [No] | -$97.92 | 1337 | -$39.94 | 1282 | -$57.98 | losing |
| JUMP any second, sell when bid beats model [Both] | -$116.03 | 1914 | -$80.97 | 1910 | -$35.06 | losing |
| 5m buy the 15c dip, sell +10% | -$618.20 | 1589 | -$284.48 | 1579 | -$333.72 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 762 | 496 | +$26.45 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 567 | 373 | +$9.52 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 751 | 492 | +$24.85 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 559 | 373 | +$15.51 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 701 | 484 | +$43.51 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 525 | 366 | +$27.85 | -$14.90 | -$1.62 |
