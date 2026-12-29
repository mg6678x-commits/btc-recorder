# Paper results

Updated 2026-12-29 06:47 UTC. 5809 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 146 | 135 | +$0.46 | 124 | +$0.52 |  | +$1.24 | +$1.48 |
| 15m, 3 min left, 90-95c, BTC $50+ | 98 | 90 | -$0.54 | 80 | -$1.13 |  | +$0.75 | -$3.16 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 82 | 76 | +$3.87 | 61 | +$1.42 |  | +$14.02 | +$17.31 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 280 | 190 | +$1.02 | 187 | -$5.21 |  | +$12.56 | +$5.61 |
| 5m underdog, 2 min left, 25-40c | 341 | 105 | +$5.23 | 224 | -$6.70 |  | -$10.31 | +$16.83 |
| 5m volatility gap 3 sigma, 4 min left | 98 | 92 | +$5.30 | 76 | +$3.59 |  | +$27.45 | +$28.72 |
| 15m momentum, 11 min left | 1091 | 668 | +$3.57 | 923 | -$20.44 |  | -$16.24 | -$35.71 |
| 15m fade, 1 min left | 101 | 41 | +$7.58 | 75 | +$10.89 |  | -$27.18 | -$58.07 |
| 15m BTC-only model, 2 min left, 12c edge | 242 | 67 | +$17.35 | 177 | -$22.39 |  | +$35.19 | +$26.75 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 504 | 449 | +$19.58 | 403 | +$13.20 |  | +$77.57 | +$96.15 |
| 5m buy the 15c dip, sell +10% | 3981 | 2889 | -$449.03 | 3406 | -$669.18 |  | -$1287.04 | -$1948.14 |
| JUMP, sell when bid beats model [Up] | 1539 | 1063 | -$25.51 | 1095 | -$30.37 | -$69.17 | -$93.16 | -$115.78 |
| JUMP, sell when bid beats model [No] | 1532 | 967 | -$1.13 | 1131 | -$17.20 | +$13.01 | +$3.27 | +$16.85 |
| JUMP, sell when bid beats model [Both] | 2664 | 1789 | -$25.02 | 2003 | -$37.24 | -$49.74 | -$72.49 | -$102.57 |
| JUMP, sell +50% / -50% [Up] | 1539 | 1109 | -$21.40 | 1095 | -$40.45 | -$65.78 | -$42.76 | -$81.29 |
| JUMP, sell +50% / -50% [No] | 1532 | 1121 | -$4.83 | 1131 | -$8.79 | +$1.80 | +$7.04 | +$0.38 |
| JUMP, sell +50% / -50% [Both] | 2664 | 1963 | -$19.14 | 2003 | -$36.99 | -$51.17 | +$1.15 | -$80.98 |
| JUMP, hold to end [Up] | 1545 | 1209 | -$53.40 | 1100 | -$52.88 | -$155.17 | -$225.24 | -$239.83 |
| JUMP, hold to end [No] | 1541 | 1231 | -$4.35 | 1135 | -$0.99 | +$28.03 | +$45.16 | -$15.57 |
| JUMP, hold to end [Both] | 2676 | 2149 | -$46.51 | 2011 | -$49.74 | -$112.85 | -$122.45 | -$215.07 |
| JUMP any second, sell when bid beats model [Up] | 2870 | 1581 | -$44.18 | 2857 | -$104.50 | -$45.15 | -$107.21 | -$164.17 |
| JUMP any second, sell when bid beats model [No] | 2823 | 1307 | -$37.95 | 2805 | -$106.26 | -$34.69 | -$90.47 | -$89.11 |
| JUMP any second, sell when bid beats model [Both] | 4113 | 2256 | -$54.04 | 4097 | -$128.36 | -$42.83 | -$179.32 | -$191.04 |
| stream copy: lock at 92%+ | 3679 | 3406 | -$10.86 | 3655 | -$15.48 |  | -$43.65 | -$49.57 |
| stream copy: 92%+ or call at 1:00 | 4332 | 3869 | -$30.92 | 4288 | -$27.50 |  | -$86.88 | -$132.76 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 805 | 754 | +$2.34 | 644 | +$0.79 |  | -$4.45 | +$8.98 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 800 | 564 | +$0.57 | 640 | -$2.32 |  | -$2.52 | +$4.12 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 800 | 655 | +$2.96 | 640 | -$1.44 |  | +$10.37 | +$12.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 800 | 745 | +$1.08 | 640 | -$0.81 |  | -$13.76 | +$2.22 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 800 | 675 | +$7.25 | 640 | +$2.02 |  | +$26.14 | +$33.08 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 800 | 723 | +$6.64 | 640 | +$1.73 |  | +$16.56 | +$29.98 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 800 | 748 | +$1.80 | 640 | +$0.02 |  | -$8.47 | +$6.26 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 800 | 564 | +$0.54 | 640 | -$2.32 |  | -$2.68 | +$3.96 |
| SL 5m, 3 min left, fav 90-97c, no stop | 653 | 619 | +$12.68 | 575 | +$12.79 |  | +$52.38 | +$60.20 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 649 | 460 | +$5.25 | 573 | +$4.44 |  | +$15.16 | +$21.60 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 649 | 545 | +$11.63 | 573 | +$8.77 |  | +$37.12 | +$53.30 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 649 | 610 | +$11.02 | 573 | +$12.48 |  | +$45.65 | +$52.20 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 649 | 533 | +$11.12 | 573 | +$9.82 |  | +$39.16 | +$51.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 649 | 583 | +$11.48 | 573 | +$10.64 |  | +$36.69 | +$53.50 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 649 | 613 | +$12.00 | 573 | +$11.98 |  | +$47.52 | +$56.67 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 649 | 460 | +$5.25 | 573 | +$4.44 |  | +$15.16 | +$21.60 |
| SL 15m, 3 min left, fav 90-97c, no stop | 247 | 228 | -$2.43 | 214 | -$2.06 |  | -$18.95 | -$13.41 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 246 | 162 | -$1.19 | 214 | -$0.58 |  | -$5.12 | -$5.82 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 246 | 192 | -$1.77 | 214 | -$2.49 |  | -$6.85 | -$11.14 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 246 | 225 | -$1.00 | 214 | -$0.26 |  | -$9.43 | -$6.55 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 246 | 187 | -$4.41 | 214 | -$4.85 |  | -$20.79 | -$23.81 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 246 | 210 | -$2.67 | 214 | -$1.97 |  | -$11.85 | -$15.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 246 | 226 | -$1.41 | 214 | -$1.33 |  | -$14.16 | -$8.41 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 246 | 162 | -$1.19 | 214 | -$0.58 |  | -$5.12 | -$5.82 |
| SL 15m, 5 min left, fav 90-97c, no stop | 270 | 261 | +$9.40 | 246 | +$8.29 |  | +$39.28 | +$45.60 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 268 | 189 | +$3.08 | 244 | +$1.91 |  | +$8.54 | +$12.79 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 268 | 226 | +$5.03 | 244 | +$4.58 |  | +$16.83 | +$24.87 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 268 | 255 | +$8.12 | 244 | +$6.91 |  | +$30.50 | +$38.80 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 268 | 212 | +$2.89 | 244 | +$2.71 |  | +$6.22 | +$12.11 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 268 | 242 | +$6.46 | 244 | +$5.66 |  | +$21.58 | +$29.95 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 268 | 255 | +$8.22 | 244 | +$6.56 |  | +$30.91 | +$39.29 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 268 | 189 | +$3.08 | 244 | +$1.91 |  | +$8.54 | +$12.79 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8488 | 4138 | -$728.88 |
| rest: favorite 70-90c | 4588 | 3259 | -$238.32 |
| rest: 3c under model | 8307 | 3956 | -$760.49 |
| rest: 15m at best bid | 2906 | 1452 | -$152.68 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 35683 | $173014.60 | -$13454.60 | 148630 | 101c |
| pair bot: bid and 2c under | 59415 | $294258.00 | -$22468.00 | 257410 | 103c |
| pair bot: tight balance | 29350 | $148199.40 | -$10669.40 | 130380 | 104c |
| pair bot: all window, no balancing | 186625 | $804811.70 | -$74591.70 | 708100 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 18 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$13.20 | 216 | +$7.08 | 187 | +$6.12 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.79 | 290 | +$7.16 | 285 | +$5.63 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.48 | 288 | +$6.97 | 285 | +$5.51 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.98 | 288 | +$6.65 | 285 | +$5.33 | holding up |
| 15m fade, 1 min left | +$10.89 | 40 | -$26.46 | 35 | +$37.35 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.64 | 288 | +$4.44 | 285 | +$6.20 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.82 | 288 | +$2.51 | 285 | +$7.30 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.77 | 288 | +$1.94 | 285 | +$6.84 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$8.29 | 124 | +$2.21 | 122 | +$6.08 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$6.91 | 123 | +$1.74 | 121 | +$5.16 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.56 | 123 | +$1.62 | 121 | +$4.94 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.66 | 123 | +$2.23 | 121 | +$3.43 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.58 | 123 | +$1.53 | 121 | +$3.05 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$4.44 | 288 | +$0.84 | 285 | +$3.59 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$4.44 | 288 | +$0.84 | 285 | +$3.59 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.59 | 39 | +$3.63 | 37 | -$0.04 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.71 | 123 | +$1.70 | 121 | +$1.00 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.02 | 330 | +$3.51 | 310 | -$1.48 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.91 | 123 | +$0.17 | 121 | +$1.74 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.91 | 123 | +$0.17 | 121 | +$1.74 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.73 | 330 | +$2.98 | 310 | -$1.25 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.42 | 34 | +$1.19 | 27 | +$0.22 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.79 | 331 | +$1.65 | 313 | -$0.86 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.52 | 61 | +$0.60 | 63 | -$0.08 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.02 | 330 | +$1.98 | 310 | -$1.96 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.26 | 101 | -$0.25 | 113 | -$0.01 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.58 | 101 | -$0.54 | 113 | -$0.04 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.58 | 101 | -$0.54 | 113 | -$0.04 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.81 | 330 | +$1.22 | 310 | -$2.02 | losing |
| JUMP, hold to end [No] | -$0.99 | 561 | +$1.49 | 574 | -$2.48 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.13 | 45 | -$0.81 | 35 | -$0.31 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.33 | 101 | -$1.46 | 113 | +$0.13 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$1.44 | 330 | +$1.23 | 310 | -$2.67 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.97 | 101 | -$2.03 | 113 | +$0.06 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.06 | 101 | -$2.45 | 113 | +$0.39 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.32 | 330 | +$1.76 | 310 | -$4.08 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.32 | 330 | +$1.76 | 310 | -$4.08 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.49 | 101 | -$1.01 | 113 | -$1.48 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$4.85 | 101 | -$1.47 | 113 | -$3.38 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$5.21 | 92 | -$2.97 | 95 | -$2.24 | losing |
| 5m underdog, 2 min left, 25-40c | -$6.70 | 105 | -$2.87 | 119 | -$3.83 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$8.79 | 559 | -$1.42 | 572 | -$7.37 | losing |
| stream copy: lock at 92%+ | -$15.48 | 1829 | -$19.06 | 1826 | +$3.58 | losing |
| JUMP, sell when bid beats model [No] | -$17.20 | 559 | -$5.27 | 572 | -$11.93 | losing |
| 15m momentum, 11 min left | -$20.44 | 460 | -$3.87 | 463 | -$16.57 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$22.39 | 92 | -$29.30 | 85 | +$6.91 | losing |
| stream copy: 92%+ or call at 1:00 | -$27.50 | 2139 | -$30.92 | 2149 | +$3.42 | losing |
| JUMP, sell when bid beats model [Up] | -$30.37 | 526 | -$26.12 | 569 | -$4.25 | losing |
| JUMP, sell +50% / -50% [Both] | -$36.99 | 969 | -$18.00 | 1034 | -$19.00 | losing |
| JUMP, sell when bid beats model [Both] | -$37.24 | 969 | -$20.23 | 1034 | -$17.01 | losing |
| JUMP, sell +50% / -50% [Up] | -$40.45 | 526 | -$27.31 | 569 | -$13.14 | losing |
| JUMP, hold to end [Both] | -$49.74 | 974 | -$18.70 | 1037 | -$31.04 | losing |
| JUMP, hold to end [Up] | -$52.88 | 530 | -$33.71 | 570 | -$19.17 | losing |
| JUMP any second, sell when bid beats model [Up] | -$104.50 | 1423 | -$84.51 | 1434 | -$19.99 | losing |
| JUMP any second, sell when bid beats model [No] | -$106.26 | 1423 | -$42.30 | 1382 | -$63.97 | losing |
| JUMP any second, sell when bid beats model [Both] | -$128.36 | 2043 | -$80.54 | 2054 | -$47.82 | losing |
| 5m buy the 15c dip, sell +10% | -$669.18 | 1693 | -$310.72 | 1713 | -$358.46 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 817 | 536 | +$29.07 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 610 | 405 | +$9.10 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 806 | 532 | +$27.48 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 602 | 405 | +$15.09 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 751 | 523 | +$48.88 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 565 | 398 | +$30.57 | -$14.90 | -$1.62 |
