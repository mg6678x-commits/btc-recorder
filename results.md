# Paper results

Updated 2026-12-28 20:43 UTC. 5647 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 141 | 132 | +$2.23 | 120 | +$2.38 |  | +$8.57 | +$10.40 |
| 15m, 3 min left, 90-95c, BTC $50+ | 97 | 89 | -$0.61 | 79 | -$1.20 |  | +$0.38 | -$3.53 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 82 | 76 | +$3.87 | 61 | +$1.42 |  | +$14.02 | +$17.31 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 269 | 184 | +$3.16 | 180 | -$4.31 |  | +$13.48 | +$8.76 |
| 5m underdog, 2 min left, 25-40c | 333 | 103 | +$5.56 | 218 | -$3.83 |  | -$6.93 | +$22.24 |
| 5m volatility gap 3 sigma, 4 min left | 97 | 91 | +$5.23 | 75 | +$3.53 |  | +$27.14 | +$28.41 |
| 15m momentum, 11 min left | 1061 | 650 | +$4.71 | 895 | -$17.59 |  | -$13.64 | -$29.36 |
| 15m fade, 1 min left | 99 | 39 | +$5.62 | 73 | +$8.69 |  | -$29.17 | -$60.06 |
| 15m BTC-only model, 2 min left, 12c edge | 235 | 64 | +$16.02 | 173 | -$22.93 |  | +$35.75 | +$29.34 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 487 | 433 | +$18.52 | 389 | +$12.37 |  | +$73.47 | +$90.97 |
| 5m buy the 15c dip, sell +10% | 3874 | 2811 | -$436.91 | 3312 | -$647.77 |  | -$1253.76 | -$1889.72 |
| JUMP, sell when bid beats model [Up] | 1498 | 1028 | -$27.88 | 1061 | -$31.16 | -$75.67 | -$102.01 | -$126.90 |
| JUMP, sell when bid beats model [No] | 1490 | 941 | +$0.97 | 1105 | -$16.23 | +$20.20 | +$7.01 | +$24.47 |
| JUMP, sell when bid beats model [Both] | 2587 | 1730 | -$26.26 | 1947 | -$38.25 | -$51.79 | -$85.39 | -$112.36 |
| JUMP, sell +50% / -50% [Up] | 1498 | 1073 | -$24.44 | 1061 | -$41.00 | -$72.77 | -$56.69 | -$95.95 |
| JUMP, sell +50% / -50% [No] | 1490 | 1092 | -$1.45 | 1105 | -$7.50 | +$13.30 | +$16.07 | +$13.11 |
| JUMP, sell +50% / -50% [Both] | 2587 | 1901 | -$19.42 | 1947 | -$37.58 | -$49.81 | -$7.17 | -$83.79 |
| JUMP, hold to end [Up] | 1504 | 1172 | -$55.35 | 1066 | -$54.12 | -$158.90 | -$231.39 | -$249.24 |
| JUMP, hold to end [No] | 1498 | 1199 | +$0.22 | 1108 | +$0.88 | +$38.21 | +$48.23 | -$1.71 |
| JUMP, hold to end [Both] | 2598 | 2083 | -$45.60 | 1954 | -$51.48 | -$107.46 | -$128.51 | -$211.90 |
| JUMP any second, sell when bid beats model [Up] | 2794 | 1533 | -$41.78 | 2781 | -$100.43 | -$46.30 | -$101.30 | -$154.47 |
| JUMP any second, sell when bid beats model [No] | 2752 | 1273 | -$37.37 | 2735 | -$103.66 | -$34.84 | -$94.34 | -$85.54 |
| JUMP any second, sell when bid beats model [Both] | 3999 | 2185 | -$56.67 | 3984 | -$128.03 | -$50.85 | -$190.20 | -$206.29 |
| stream copy: lock at 92%+ | 3574 | 3309 | -$10.26 | 3550 | -$14.49 |  | -$34.59 | -$45.99 |
| stream copy: 92%+ or call at 1:00 | 4211 | 3760 | -$32.71 | 4167 | -$31.46 |  | -$90.29 | -$140.43 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 779 | 731 | +$3.87 | 621 | +$2.48 |  | +$0.46 | +$15.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 774 | 550 | +$2.13 | 617 | -$0.63 |  | -$0.30 | +$7.28 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 774 | 635 | +$3.80 | 617 | -$0.33 |  | +$10.94 | +$16.21 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 774 | 722 | +$2.62 | 617 | +$0.88 |  | -$8.85 | +$9.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 774 | 656 | +$8.27 | 617 | +$3.17 |  | +$28.14 | +$37.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 774 | 701 | +$7.70 | 617 | +$2.69 |  | +$21.50 | +$35.14 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 774 | 725 | +$3.34 | 617 | +$1.71 |  | -$3.57 | +$13.22 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 774 | 550 | +$2.09 | 617 | -$0.63 |  | -$0.47 | +$7.12 |
| SL 5m, 3 min left, fav 90-97c, no stop | 632 | 599 | +$12.37 | 560 | +$12.86 |  | +$51.49 | +$58.70 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 628 | 443 | +$4.76 | 558 | +$3.89 |  | +$14.60 | +$19.64 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 628 | 525 | +$10.69 | 558 | +$8.06 |  | +$33.19 | +$48.68 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 628 | 590 | +$10.71 | 558 | +$12.55 |  | +$44.76 | +$50.71 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 628 | 513 | +$10.17 | 558 | +$9.40 |  | +$35.17 | +$47.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 628 | 563 | +$10.68 | 558 | +$10.27 |  | +$33.41 | +$49.53 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 628 | 593 | +$11.69 | 558 | +$12.05 |  | +$46.63 | +$55.18 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 628 | 443 | +$4.76 | 558 | +$3.89 |  | +$14.60 | +$19.64 |
| SL 15m, 3 min left, fav 90-97c, no stop | 239 | 222 | -$0.86 | 207 | -$0.38 |  | -$12.20 | -$5.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 238 | 158 | -$0.90 | 207 | -$0.00 |  | -$4.39 | -$5.08 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 238 | 188 | -$0.81 | 207 | -$1.05 |  | -$4.78 | -$6.54 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 238 | 219 | +$0.42 | 207 | +$1.29 |  | -$3.41 | +$0.74 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 238 | 183 | -$2.95 | 207 | -$3.22 |  | -$17.95 | -$18.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 238 | 205 | -$1.45 | 207 | -$0.72 |  | -$8.47 | -$8.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 238 | 220 | +$0.07 | 207 | +$0.27 |  | -$7.88 | -$0.86 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 238 | 158 | -$0.90 | 207 | -$0.00 |  | -$4.39 | -$5.08 |
| SL 15m, 5 min left, fav 90-97c, no stop | 262 | 253 | +$8.83 | 239 | +$7.81 |  | +$36.41 | +$42.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 260 | 186 | +$3.63 | 237 | +$2.26 |  | +$9.56 | +$14.72 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 260 | 221 | +$5.42 | 237 | +$4.70 |  | +$18.31 | +$26.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 260 | 247 | +$7.54 | 237 | +$6.43 |  | +$27.63 | +$35.93 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 260 | 208 | +$3.56 | 237 | +$3.32 |  | +$7.86 | +$15.21 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 260 | 236 | +$6.66 | 237 | +$5.59 |  | +$23.47 | +$31.15 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 260 | 247 | +$7.64 | 237 | +$6.08 |  | +$28.03 | +$36.42 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 260 | 186 | +$3.63 | 237 | +$2.26 |  | +$9.56 | +$14.72 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8253 | 4024 | -$708.58 |
| rest: favorite 70-90c | 4465 | 3174 | -$228.67 |
| rest: 3c under model | 8078 | 3848 | -$731.76 |
| rest: 15m at best bid | 2824 | 1411 | -$143.75 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 34782 | $168639.50 | -$13189.50 | 145020 | 101c |
| pair bot: bid and 2c under | 57902 | $286855.10 | -$21945.10 | 250970 | 103c |
| pair bot: tight balance | 28610 | $144472.00 | -$10412.00 | 127140 | 104c |
| pair bot: all window, no balancing | 181807 | $784258.80 | -$73028.80 | 690090 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 19 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.86 | 287 | +$8.07 | 273 | +$4.79 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.55 | 285 | +$7.82 | 273 | +$4.73 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.37 | 210 | +$6.30 | 179 | +$6.07 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.05 | 285 | +$7.56 | 273 | +$4.49 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.27 | 285 | +$4.79 | 273 | +$5.49 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.40 | 285 | +$2.72 | 273 | +$6.69 | holding up |
| 15m fade, 1 min left | +$8.69 | 39 | -$25.44 | 34 | +$34.13 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.06 | 285 | +$2.14 | 273 | +$5.93 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$7.81 | 120 | +$1.92 | 119 | +$5.89 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$6.43 | 119 | +$1.45 | 118 | +$4.97 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.08 | 119 | +$1.33 | 118 | +$4.75 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.59 | 119 | +$1.94 | 118 | +$3.65 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.70 | 119 | +$1.24 | 118 | +$3.45 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.89 | 285 | +$0.88 | 273 | +$3.01 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.89 | 285 | +$0.88 | 273 | +$3.01 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.53 | 38 | +$3.47 | 37 | +$0.06 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.32 | 119 | +$1.41 | 118 | +$1.90 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.17 | 317 | +$4.10 | 300 | -$0.93 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.69 | 317 | +$4.01 | 300 | -$1.32 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.48 | 318 | +$2.97 | 303 | -$0.48 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.38 | 60 | +$0.53 | 60 | +$1.85 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.26 | 119 | -$0.12 | 118 | +$2.38 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.26 | 119 | -$0.12 | 118 | +$2.38 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.71 | 317 | +$3.30 | 300 | -$1.59 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.42 | 33 | +$1.06 | 28 | +$0.35 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.29 | 98 | +$0.05 | 109 | +$1.24 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.88 | 317 | +$2.53 | 300 | -$1.65 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.88 | 547 | -$0.25 | 561 | +$1.13 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.27 | 98 | -$1.17 | 109 | +$1.44 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.00 | 98 | -$0.47 | 109 | +$0.46 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.00 | 98 | -$0.47 | 109 | +$0.46 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.33 | 317 | +$1.76 | 300 | -$2.08 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.38 | 98 | -$1.61 | 109 | +$1.22 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.63 | 317 | +$2.21 | 300 | -$2.83 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.63 | 317 | +$2.21 | 300 | -$2.83 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.72 | 98 | -$1.60 | 109 | +$0.87 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.05 | 98 | -$0.91 | 109 | -$0.14 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.20 | 44 | -$0.88 | 35 | -$0.31 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$3.22 | 98 | -$1.29 | 109 | -$1.93 | losing |
| 5m underdog, 2 min left, 25-40c | -$3.83 | 103 | -$4.47 | 115 | +$0.64 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.31 | 92 | -$2.97 | 88 | -$1.34 | losing |
| JUMP, sell +50% / -50% [No] | -$7.50 | 545 | -$1.86 | 560 | -$5.64 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$14.49 | 1778 | -$18.34 | 1772 | +$3.85 | losing |
| JUMP, sell when bid beats model [No] | -$16.23 | 545 | -$4.44 | 560 | -$11.79 | losing |
| 15m momentum, 11 min left | -$17.59 | 452 | -$10.95 | 443 | -$6.63 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$22.93 | 90 | -$27.19 | 83 | +$4.26 | losing |
| JUMP, sell when bid beats model [Up] | -$31.16 | 513 | -$26.13 | 548 | -$5.04 | losing |
| stream copy: 92%+ or call at 1:00 | -$31.46 | 2082 | -$31.86 | 2085 | +$0.41 | losing |
| JUMP, sell +50% / -50% [Both] | -$37.58 | 944 | -$18.81 | 1003 | -$18.77 | losing |
| JUMP, sell when bid beats model [Both] | -$38.25 | 944 | -$19.83 | 1003 | -$18.42 | losing |
| JUMP, sell +50% / -50% [Up] | -$41.00 | 513 | -$27.26 | 548 | -$13.75 | losing |
| JUMP, hold to end [Both] | -$51.48 | 949 | -$20.46 | 1005 | -$31.03 | losing |
| JUMP, hold to end [Up] | -$54.12 | 517 | -$32.79 | 549 | -$21.33 | losing |
| JUMP any second, sell when bid beats model [Up] | -$100.43 | 1386 | -$81.89 | 1395 | -$18.55 | losing |
| JUMP any second, sell when bid beats model [No] | -$103.66 | 1386 | -$40.65 | 1349 | -$63.01 | losing |
| JUMP any second, sell when bid beats model [Both] | -$128.03 | 1987 | -$81.93 | 1997 | -$46.10 | losing |
| 5m buy the 15c dip, sell +10% | -$647.77 | 1645 | -$299.51 | 1667 | -$348.26 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 793 | 519 | +$28.45 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 591 | 392 | +$11.24 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 782 | 515 | +$26.85 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 583 | 392 | +$17.23 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 727 | 506 | +$48.25 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 546 | 385 | +$32.71 | -$14.90 | -$1.62 |
