# Paper results

Updated 2026-12-28 10:39 UTC. 5486 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 136 | 127 | +$1.80 | 115 | +$2.00 |  | +$6.67 | +$8.26 |
| 15m, 3 min left, 90-95c, BTC $50+ | 94 | 86 | -$0.85 | 76 | -$1.42 |  | -$0.79 | -$4.69 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 79 | 73 | +$3.43 | 58 | +$0.99 |  | +$11.82 | +$15.11 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 269 | 184 | +$3.16 | 180 | -$4.31 |  | +$13.48 | +$8.76 |
| 5m underdog, 2 min left, 25-40c | 324 | 100 | +$5.65 | 212 | -$4.20 |  | -$6.12 | +$22.06 |
| 5m volatility gap 3 sigma, 4 min left | 94 | 88 | +$4.91 | 72 | +$3.21 |  | +$25.63 | +$26.79 |
| 15m momentum, 11 min left | 1032 | 625 | -$5.94 | 870 | -$28.71 |  | -$46.00 | -$72.86 |
| 15m fade, 1 min left | 96 | 38 | +$7.52 | 72 | +$9.76 |  | -$25.23 | -$56.12 |
| 15m BTC-only model, 2 min left, 12c edge | 228 | 61 | -$13.60 | 167 | -$51.61 |  | -$22.12 | -$28.11 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 471 | 418 | +$17.24 | 374 | +$11.43 |  | +$68.72 | +$84.75 |
| 5m buy the 15c dip, sell +10% | 3759 | 2727 | -$422.96 | 3211 | -$625.48 |  | -$1218.40 | -$1834.95 |
| JUMP, sell when bid beats model [Up] | 1449 | 997 | -$24.04 | 1027 | -$27.80 | -$67.11 | -$92.02 | -$110.55 |
| JUMP, sell when bid beats model [No] | 1441 | 909 | +$1.27 | 1070 | -$15.55 | +$22.14 | +$9.45 | +$28.98 |
| JUMP, sell when bid beats model [Both] | 2501 | 1675 | -$21.40 | 1885 | -$33.56 | -$37.60 | -$74.84 | -$86.82 |
| JUMP, sell +50% / -50% [Up] | 1449 | 1041 | -$20.64 | 1027 | -$36.87 | -$64.83 | -$44.77 | -$79.04 |
| JUMP, sell +50% / -50% [No] | 1441 | 1056 | -$1.09 | 1070 | -$8.14 | +$14.13 | +$21.56 | +$17.88 |
| JUMP, sell +50% / -50% [Both] | 2501 | 1841 | -$15.25 | 1885 | -$33.84 | -$39.24 | +$7.44 | -$61.07 |
| JUMP, hold to end [Up] | 1455 | 1136 | -$50.08 | 1032 | -$49.26 | -$146.69 | -$210.99 | -$224.07 |
| JUMP, hold to end [No] | 1449 | 1161 | +$2.32 | 1073 | +$1.58 | +$41.34 | +$54.07 | +$11.03 |
| JUMP, hold to end [Both] | 2512 | 2018 | -$38.17 | 1892 | -$45.36 | -$88.43 | -$107.32 | -$174.78 |
| JUMP any second, sell when bid beats model [Up] | 2716 | 1495 | -$37.22 | 2703 | -$93.33 | -$43.32 | -$97.39 | -$147.62 |
| JUMP any second, sell when bid beats model [No] | 2669 | 1233 | -$34.52 | 2652 | -$98.88 | -$34.07 | -$89.82 | -$78.77 |
| JUMP any second, sell when bid beats model [Both] | 3886 | 2129 | -$47.92 | 3871 | -$117.75 | -$39.71 | -$174.21 | -$183.29 |
| stream copy: lock at 92%+ | 3476 | 3221 | -$6.77 | 3452 | -$10.73 |  | -$19.36 | -$29.76 |
| stream copy: 92%+ or call at 1:00 | 4091 | 3658 | -$26.80 | 4049 | -$24.06 |  | -$68.51 | -$114.43 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 758 | 712 | +$4.30 | 601 | +$3.06 |  | +$5.11 | +$18.30 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 753 | 534 | +$1.62 | 597 | -$0.46 |  | -$0.32 | +$5.39 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 753 | 619 | +$3.71 | 597 | -$0.19 |  | +$12.44 | +$16.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 753 | 703 | +$3.04 | 597 | +$1.47 |  | -$4.25 | +$11.49 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 753 | 639 | +$8.27 | 597 | +$3.48 |  | +$29.71 | +$38.34 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 753 | 683 | +$7.67 | 597 | +$3.08 |  | +$22.24 | +$35.34 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 753 | 706 | +$3.76 | 597 | +$2.29 |  | +$1.09 | +$15.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 753 | 534 | +$1.59 | 597 | -$0.46 |  | -$0.48 | +$5.22 |
| SL 5m, 3 min left, fav 90-97c, no stop | 614 | 582 | +$12.09 | 543 | +$11.63 |  | +$50.67 | +$57.36 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 610 | 430 | +$4.42 | 541 | +$3.52 |  | +$12.41 | +$17.77 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 610 | 509 | +$9.97 | 541 | +$7.14 |  | +$30.82 | +$45.19 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 610 | 573 | +$10.43 | 541 | +$11.32 |  | +$43.94 | +$49.36 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 610 | 497 | +$9.63 | 541 | +$8.47 |  | +$33.59 | +$44.48 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 610 | 547 | +$10.45 | 541 | +$9.66 |  | +$33.38 | +$48.49 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 610 | 576 | +$11.40 | 541 | +$10.82 |  | +$45.81 | +$53.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 610 | 430 | +$4.42 | 541 | +$3.52 |  | +$12.41 | +$17.77 |
| SL 15m, 3 min left, fav 90-97c, no stop | 233 | 216 | -$1.41 | 201 | -$0.87 |  | -$14.95 | -$8.13 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 232 | 156 | -$0.53 | 201 | +$0.52 |  | -$3.74 | -$3.91 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 232 | 183 | -$1.05 | 201 | -$0.82 |  | -$4.68 | -$7.60 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 232 | 213 | -$0.13 | 201 | +$0.80 |  | -$6.16 | -$2.01 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 232 | 180 | -$2.76 | 201 | -$2.93 |  | -$17.49 | -$17.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 232 | 200 | -$1.60 | 201 | -$0.80 |  | -$7.89 | -$9.55 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 232 | 214 | -$0.48 | 201 | -$0.22 |  | -$10.63 | -$3.61 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 232 | 156 | -$0.53 | 201 | +$0.52 |  | -$3.74 | -$3.91 |
| SL 15m, 5 min left, fav 90-97c, no stop | 257 | 248 | +$8.45 | 234 | +$7.45 |  | +$34.50 | +$40.82 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 255 | 182 | +$3.44 | 232 | +$2.08 |  | +$9.55 | +$13.96 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 255 | 216 | +$5.04 | 232 | +$4.33 |  | +$17.22 | +$25.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 255 | 242 | +$7.16 | 232 | +$6.06 |  | +$25.72 | +$34.02 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 255 | 204 | +$3.44 | 232 | +$3.19 |  | +$8.11 | +$14.77 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 255 | 231 | +$6.28 | 232 | +$5.23 |  | +$22.37 | +$29.33 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 255 | 242 | +$7.26 | 232 | +$5.72 |  | +$26.13 | +$34.51 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 255 | 182 | +$3.44 | 232 | +$2.08 |  | +$9.55 | +$13.96 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8017 | 3909 | -$684.98 |
| rest: favorite 70-90c | 4340 | 3091 | -$213.58 |
| rest: 3c under model | 7844 | 3735 | -$709.13 |
| rest: 15m at best bid | 2744 | 1371 | -$142.29 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 33798 | $163913.20 | -$12873.20 | 140880 | 101c |
| pair bot: bid and 2c under | 56226 | $278553.00 | -$21433.00 | 243580 | 103c |
| pair bot: tight balance | 27789 | $140349.90 | -$10169.90 | 123480 | 104c |
| pair bot: all window, no balancing | 176621 | $761844.40 | -$71164.40 | 669980 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 23 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.63 | 283 | +$7.72 | 260 | +$3.91 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$11.43 | 208 | +$5.95 | 166 | +$5.48 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.32 | 281 | +$7.47 | 260 | +$3.85 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.82 | 281 | +$7.21 | 260 | +$3.61 | holding up |
| 15m fade, 1 min left | +$9.76 | 39 | -$25.44 | 33 | +$35.20 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.66 | 281 | +$4.44 | 260 | +$5.22 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$8.47 | 281 | +$2.37 | 260 | +$6.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$7.45 | 115 | +$1.63 | 119 | +$5.82 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.14 | 281 | +$2.18 | 260 | +$4.96 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$6.06 | 114 | +$1.16 | 118 | +$4.90 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.72 | 114 | +$1.04 | 118 | +$4.68 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.23 | 114 | +$2.48 | 118 | +$2.74 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.33 | 114 | +$1.79 | 118 | +$2.55 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.52 | 281 | +$0.90 | 260 | +$2.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.52 | 281 | +$0.90 | 260 | +$2.62 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.48 | 308 | +$3.47 | 289 | +$0.01 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.21 | 37 | +$3.27 | 35 | -$0.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.19 | 114 | +$1.77 | 118 | +$1.42 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.08 | 308 | +$3.37 | 289 | -$0.30 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$3.06 | 309 | +$2.33 | 292 | +$0.73 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.29 | 308 | +$2.67 | 289 | -$0.38 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.08 | 114 | +$0.85 | 118 | +$1.23 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.08 | 114 | +$0.85 | 118 | +$1.23 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.00 | 57 | +$0.36 | 58 | +$1.64 | holding up |
| JUMP, hold to end [No] | +$1.58 | 535 | -$2.08 | 538 | +$3.66 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.47 | 308 | +$1.90 | 289 | -$0.43 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.99 | 31 | +$0.72 | 27 | +$0.28 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.80 | 94 | -$0.18 | 107 | +$0.98 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.52 | 94 | +$0.19 | 107 | +$0.34 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.52 | 94 | +$0.19 | 107 | +$0.34 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.19 | 308 | +$1.12 | 289 | -$1.32 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.22 | 94 | -$1.40 | 107 | +$1.18 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.46 | 308 | +$1.71 | 289 | -$2.17 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.46 | 308 | +$1.71 | 289 | -$2.17 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.80 | 94 | -$1.00 | 107 | +$0.20 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.82 | 94 | -$0.31 | 107 | -$0.51 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.87 | 94 | -$1.83 | 107 | +$0.96 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.42 | 42 | -$0.98 | 34 | -$0.44 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$2.93 | 94 | -$0.88 | 107 | -$2.04 | losing |
| 5m underdog, 2 min left, 25-40c | -$4.20 | 99 | -$0.27 | 113 | -$3.93 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.31 | 82 | -$0.20 | 98 | -$4.11 | losing |
| JUMP, sell +50% / -50% [No] | -$8.14 | 533 | -$2.66 | 537 | -$5.47 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$10.73 | 1727 | -$14.54 | 1725 | +$3.81 | losing |
| JUMP, sell when bid beats model [No] | -$15.55 | 533 | -$5.00 | 537 | -$10.56 | losing |
| stream copy: 92%+ or call at 1:00 | -$24.06 | 2024 | -$25.90 | 2025 | +$1.84 | losing |
| JUMP, sell when bid beats model [Up] | -$27.80 | 498 | -$27.70 | 529 | -$0.10 | losing |
| 15m momentum, 11 min left | -$28.71 | 440 | -$14.00 | 430 | -$14.71 | losing |
| JUMP, sell when bid beats model [Both] | -$33.56 | 919 | -$21.78 | 966 | -$11.79 | losing |
| JUMP, sell +50% / -50% [Both] | -$33.84 | 919 | -$18.92 | 966 | -$14.92 | losing |
| JUMP, sell +50% / -50% [Up] | -$36.87 | 498 | -$26.74 | 529 | -$10.12 | losing |
| JUMP, hold to end [Both] | -$45.36 | 923 | -$22.39 | 969 | -$22.96 | losing |
| JUMP, hold to end [Up] | -$49.26 | 501 | -$33.08 | 531 | -$16.18 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$51.61 | 87 | -$31.76 | 80 | -$19.85 | losing |
| JUMP any second, sell when bid beats model [Up] | -$93.33 | 1351 | -$78.99 | 1352 | -$14.34 | losing |
| JUMP any second, sell when bid beats model [No] | -$98.88 | 1351 | -$40.83 | 1301 | -$58.05 | losing |
| JUMP any second, sell when bid beats model [Both] | -$117.75 | 1932 | -$80.75 | 1939 | -$37.00 | losing |
| 5m buy the 15c dip, sell +10% | -$625.48 | 1604 | -$288.14 | 1607 | -$337.34 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 769 | 502 | +$27.40 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 571 | 377 | +$10.07 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 758 | 498 | +$25.81 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 563 | 377 | +$16.05 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 706 | 489 | +$44.17 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 529 | 370 | +$28.39 | -$14.90 | -$1.62 |
