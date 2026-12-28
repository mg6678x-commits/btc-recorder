# Paper results

Updated 2026-12-28 14:40 UTC. 5551 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 137 | 128 | +$1.86 | 116 | +$2.08 |  | +$6.86 | +$8.57 |
| 15m, 3 min left, 90-95c, BTC $50+ | 95 | 87 | -$0.78 | 77 | -$1.34 |  | -$0.48 | -$4.38 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 82 | 76 | +$3.87 | 61 | +$1.42 |  | +$14.02 | +$17.31 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 269 | 184 | +$3.16 | 180 | -$4.31 |  | +$13.48 | +$8.76 |
| 5m underdog, 2 min left, 25-40c | 327 | 100 | +$2.61 | 215 | -$7.34 |  | -$10.18 | +$18.00 |
| 5m volatility gap 3 sigma, 4 min left | 96 | 90 | +$5.19 | 74 | +$3.48 |  | +$26.93 | +$28.20 |
| 15m momentum, 11 min left | 1044 | 636 | -$1.95 | 881 | -$24.95 |  | -$33.81 | -$57.71 |
| 15m fade, 1 min left | 97 | 38 | +$6.50 | 73 | +$8.69 |  | -$27.27 | -$58.16 |
| 15m BTC-only model, 2 min left, 12c edge | 230 | 61 | -$15.64 | 169 | -$53.74 |  | -$25.18 | -$31.17 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 479 | 425 | +$17.63 | 382 | +$11.58 |  | +$69.22 | +$86.56 |
| 5m buy the 15c dip, sell +10% | 3807 | 2757 | -$435.60 | 3254 | -$640.69 |  | -$1245.76 | -$1881.90 |
| JUMP, sell when bid beats model [Up] | 1468 | 1012 | -$22.71 | 1040 | -$27.76 | -$63.67 | -$91.11 | -$104.51 |
| JUMP, sell when bid beats model [No] | 1462 | 924 | +$1.94 | 1085 | -$14.72 | +$20.87 | +$12.22 | +$31.06 |
| JUMP, sell when bid beats model [Both] | 2537 | 1701 | -$21.35 | 1911 | -$33.28 | -$41.16 | -$70.67 | -$86.75 |
| JUMP, sell +50% / -50% [Up] | 1468 | 1056 | -$19.83 | 1040 | -$36.95 | -$62.58 | -$45.80 | -$75.57 |
| JUMP, sell +50% / -50% [No] | 1462 | 1072 | -$0.74 | 1085 | -$7.21 | +$12.99 | +$22.04 | +$18.22 |
| JUMP, sell +50% / -50% [Both] | 2537 | 1868 | -$15.59 | 1911 | -$33.57 | -$43.24 | +$7.98 | -$63.39 |
| JUMP, hold to end [Up] | 1474 | 1152 | -$49.16 | 1045 | -$49.84 | -$144.12 | -$210.18 | -$220.01 |
| JUMP, hold to end [No] | 1470 | 1177 | +$1.03 | 1088 | +$1.86 | +$35.60 | +$50.35 | +$2.76 |
| JUMP, hold to end [Both] | 2548 | 2046 | -$40.49 | 1918 | -$46.24 | -$97.33 | -$106.85 | -$185.58 |
| JUMP any second, sell when bid beats model [Up] | 2745 | 1514 | -$34.81 | 2732 | -$92.66 | -$40.65 | -$89.39 | -$139.37 |
| JUMP any second, sell when bid beats model [No] | 2702 | 1251 | -$34.94 | 2685 | -$100.99 | -$33.04 | -$89.24 | -$79.43 |
| JUMP any second, sell when bid beats model [Both] | 3932 | 2156 | -$48.16 | 3917 | -$119.37 | -$39.02 | -$177.07 | -$184.93 |
| stream copy: lock at 92%+ | 3519 | 3259 | -$8.91 | 3495 | -$13.01 |  | -$25.77 | -$38.96 |
| stream copy: 92%+ or call at 1:00 | 4140 | 3698 | -$32.34 | 4097 | -$29.56 |  | -$82.59 | -$139.10 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 769 | 722 | +$4.03 | 611 | +$2.61 |  | +$2.77 | +$16.84 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 764 | 543 | +$1.86 | 607 | -$0.45 |  | -$0.07 | +$6.27 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 764 | 628 | +$3.88 | 607 | -$0.22 |  | +$12.35 | +$16.97 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 764 | 713 | +$2.77 | 607 | +$1.01 |  | -$6.59 | +$10.03 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 764 | 649 | +$8.54 | 607 | +$3.36 |  | +$30.08 | +$39.59 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 764 | 693 | +$7.95 | 607 | +$2.96 |  | +$22.62 | +$36.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 764 | 716 | +$3.50 | 607 | +$1.84 |  | -$1.25 | +$14.11 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 764 | 543 | +$1.82 | 607 | -$0.45 |  | -$0.24 | +$6.11 |
| SL 5m, 3 min left, fav 90-97c, no stop | 626 | 593 | +$11.96 | 554 | +$12.48 |  | +$49.50 | +$56.65 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 622 | 441 | +$5.15 | 552 | +$4.37 |  | +$15.44 | +$21.27 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 622 | 520 | +$10.61 | 552 | +$7.98 |  | +$33.40 | +$48.35 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 622 | 584 | +$10.30 | 552 | +$12.17 |  | +$42.77 | +$48.66 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 622 | 508 | +$10.06 | 552 | +$9.31 |  | +$35.22 | +$46.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 622 | 558 | +$10.88 | 552 | +$10.50 |  | +$35.01 | +$50.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 622 | 587 | +$11.28 | 552 | +$11.66 |  | +$44.64 | +$53.13 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 622 | 441 | +$5.15 | 552 | +$4.37 |  | +$15.44 | +$21.27 |
| SL 15m, 3 min left, fav 90-97c, no stop | 235 | 218 | -$1.23 | 203 | -$0.68 |  | -$14.03 | -$7.22 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 234 | 157 | -$0.56 | 203 | +$0.49 |  | -$3.77 | -$4.13 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 234 | 185 | -$0.87 | 203 | -$0.63 |  | -$4.38 | -$6.74 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 234 | 215 | +$0.05 | 203 | +$1.00 |  | -$5.24 | -$1.09 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 234 | 181 | -$2.79 | 203 | -$2.98 |  | -$17.52 | -$17.60 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 234 | 202 | -$1.42 | 203 | -$0.61 |  | -$7.58 | -$8.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 234 | 216 | -$0.30 | 203 | -$0.02 |  | -$9.71 | -$2.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 234 | 157 | -$0.56 | 203 | +$0.49 |  | -$3.77 | -$4.13 |
| SL 15m, 5 min left, fav 90-97c, no stop | 258 | 249 | +$8.53 | 235 | +$7.52 |  | +$34.93 | +$41.25 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 256 | 183 | +$3.53 | 233 | +$2.15 |  | +$9.63 | +$14.30 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 256 | 217 | +$5.12 | 233 | +$4.40 |  | +$17.30 | +$25.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 256 | 243 | +$7.25 | 233 | +$6.13 |  | +$26.14 | +$34.45 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 256 | 205 | +$3.53 | 233 | +$3.26 |  | +$8.19 | +$15.11 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 256 | 232 | +$6.37 | 233 | +$5.30 |  | +$22.46 | +$29.67 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 256 | 243 | +$7.35 | 233 | +$5.79 |  | +$26.55 | +$34.94 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 256 | 183 | +$3.53 | 233 | +$2.15 |  | +$9.63 | +$14.30 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8112 | 3955 | -$696.76 |
| rest: favorite 70-90c | 4387 | 3123 | -$218.57 |
| rest: 3c under model | 7938 | 3780 | -$720.18 |
| rest: 15m at best bid | 2776 | 1387 | -$144.97 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 34164 | $165633.60 | -$13013.60 | 142340 | 101c |
| pair bot: bid and 2c under | 56815 | $281459.60 | -$21689.60 | 246080 | 103c |
| pair bot: tight balance | 28084 | $141827.90 | -$10277.90 | 124760 | 104c |
| pair bot: all window, no balancing | 178582 | $770188.60 | -$71968.60 | 677400 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.48 | 287 | +$8.07 | 267 | +$4.41 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.17 | 285 | +$7.82 | 267 | +$4.35 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.66 | 285 | +$7.56 | 267 | +$4.11 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.58 | 208 | +$5.95 | 174 | +$5.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.50 | 285 | +$4.79 | 267 | +$5.72 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.31 | 285 | +$2.72 | 267 | +$6.60 | holding up |
| 15m fade, 1 min left | +$8.69 | 39 | -$25.44 | 34 | +$34.13 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.98 | 285 | +$2.14 | 267 | +$5.85 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$7.52 | 117 | +$1.74 | 118 | +$5.78 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$6.13 | 116 | +$1.27 | 117 | +$4.86 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.79 | 116 | +$1.15 | 117 | +$4.64 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.30 | 116 | +$2.59 | 117 | +$2.70 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.40 | 116 | +$1.89 | 117 | +$2.51 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.37 | 285 | +$0.88 | 267 | +$3.49 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.37 | 285 | +$0.88 | 267 | +$3.49 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.48 | 37 | +$3.27 | 37 | +$0.21 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.36 | 312 | +$3.75 | 295 | -$0.38 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.26 | 116 | +$1.88 | 117 | +$1.38 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.96 | 312 | +$3.65 | 295 | -$0.69 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.61 | 313 | +$2.61 | 298 | -$0.00 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.15 | 116 | +$0.76 | 117 | +$1.39 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.15 | 116 | +$0.76 | 117 | +$1.39 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.08 | 58 | +$0.41 | 58 | +$1.67 | holding up |
| JUMP, hold to end [No] | +$1.86 | 537 | -$1.15 | 551 | +$3.02 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.84 | 312 | +$2.94 | 295 | -$1.11 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.42 | 31 | +$0.72 | 30 | +$0.70 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.01 | 312 | +$2.18 | 295 | -$1.17 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.00 | 96 | -$0.07 | 107 | +$1.07 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.49 | 96 | +$0.30 | 107 | +$0.19 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.49 | 96 | +$0.30 | 107 | +$0.19 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.02 | 96 | -$1.29 | 107 | +$1.26 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.22 | 312 | +$1.40 | 295 | -$1.62 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.45 | 312 | +$1.99 | 295 | -$2.43 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.45 | 312 | +$1.99 | 295 | -$2.43 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.61 | 96 | -$0.89 | 107 | +$0.29 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.63 | 96 | -$0.20 | 107 | -$0.42 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.68 | 96 | -$1.73 | 107 | +$1.05 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.34 | 43 | -$0.93 | 34 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$2.98 | 96 | -$0.78 | 107 | -$2.21 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.31 | 88 | -$3.36 | 92 | -$0.95 | losing |
| JUMP, sell +50% / -50% [No] | -$7.21 | 535 | -$2.96 | 550 | -$4.24 | losing |
| 5m underdog, 2 min left, 25-40c | -$7.34 | 100 | -$1.32 | 115 | -$6.02 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$13.01 | 1746 | -$17.38 | 1749 | +$4.37 | losing |
| JUMP, sell when bid beats model [No] | -$14.72 | 535 | -$5.69 | 550 | -$9.03 | losing |
| 15m momentum, 11 min left | -$24.95 | 445 | -$11.06 | 436 | -$13.89 | losing |
| JUMP, sell when bid beats model [Up] | -$27.76 | 504 | -$27.85 | 536 | +$0.09 | losing |
| stream copy: 92%+ or call at 1:00 | -$29.56 | 2046 | -$30.60 | 2051 | +$1.04 | losing |
| JUMP, sell when bid beats model [Both] | -$33.28 | 927 | -$22.62 | 984 | -$10.65 | losing |
| JUMP, sell +50% / -50% [Both] | -$33.57 | 927 | -$19.37 | 984 | -$14.20 | losing |
| JUMP, sell +50% / -50% [Up] | -$36.95 | 504 | -$26.89 | 536 | -$10.06 | losing |
| JUMP, hold to end [Both] | -$46.24 | 931 | -$21.79 | 987 | -$24.45 | losing |
| JUMP, hold to end [Up] | -$49.84 | 507 | -$33.40 | 538 | -$16.44 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$53.74 | 88 | -$25.13 | 81 | -$28.61 | losing |
| JUMP any second, sell when bid beats model [Up] | -$92.66 | 1365 | -$79.25 | 1367 | -$13.41 | losing |
| JUMP any second, sell when bid beats model [No] | -$100.99 | 1364 | -$41.20 | 1321 | -$59.80 | losing |
| JUMP any second, sell when bid beats model [Both] | -$119.37 | 1953 | -$80.35 | 1964 | -$39.02 | losing |
| 5m buy the 15c dip, sell +10% | -$640.69 | 1621 | -$291.74 | 1633 | -$348.95 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 780 | 509 | +$24.76 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 582 | 384 | +$7.07 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 769 | 505 | +$23.16 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 574 | 384 | +$13.05 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 714 | 496 | +$44.56 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 537 | 377 | +$28.53 | -$14.90 | -$1.62 |
