# Paper results

Updated 2026-12-31 07:09 UTC. 6582 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 12 | 0 | -$12.23 | 9 | -$9.59 |  | -$12.23 | -$12.23 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 164 | 150 | -$1.27 | 137 | -$1.61 |  | -$4.87 | -$6.66 |
| 15m, 3 min left, 90-95c, BTC $50+ | 110 | 101 | -$0.68 | 89 | -$1.51 |  | -$0.67 | -$3.89 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 92 | 83 | +$1.71 | 69 | -$0.99 |  | +$3.56 | +$6.22 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 307 | 210 | +$3.31 | 203 | -$4.94 |  | +$21.91 | +$22.05 |
| 5m underdog, 2 min left, 25-40c | 375 | 114 | -$1.44 | 245 | -$18.56 |  | -$17.84 | +$5.24 |
| 5m volatility gap 3 sigma, 4 min left | 110 | 103 | +$5.55 | 88 | +$3.95 |  | +$27.00 | +$29.72 |
| 15m momentum, 11 min left | 1231 | 758 | +$8.27 | 1045 | -$13.66 |  | +$11.77 | -$19.26 |
| 15m fade, 1 min left | 111 | 45 | +$3.43 | 83 | +$7.27 |  | -$36.40 | -$70.11 |
| 15m BTC-only model, 2 min left, 12c edge | 267 | 71 | +$0.21 | 194 | -$33.74 |  | +$14.75 | +$5.30 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 571 | 505 | +$18.54 | 458 | +$12.00 |  | +$74.58 | +$91.18 |
| 5m buy the 15c dip, sell +10% | 4507 | 3267 | -$498.61 | 3863 | -$784.81 |  | -$1410.12 | -$2149.68 |
| JUMP, sell when bid beats model [Up] | 1747 | 1204 | -$29.88 | 1249 | -$32.79 | -$95.73 | -$102.09 | -$123.81 |
| JUMP, sell when bid beats model [No] | 1728 | 1090 | +$2.70 | 1283 | -$18.71 | +$42.07 | +$10.11 | +$35.65 |
| JUMP, sell when bid beats model [Both] | 3014 | 2023 | -$22.86 | 2278 | -$38.67 | -$31.10 | -$67.50 | -$85.78 |
| JUMP, sell +50% / -50% [Up] | 1747 | 1255 | -$28.78 | 1249 | -$48.24 | -$103.55 | -$54.47 | -$107.94 |
| JUMP, sell +50% / -50% [No] | 1728 | 1260 | -$9.28 | 1283 | -$14.35 | +$14.03 | -$3.86 | -$15.25 |
| JUMP, sell +50% / -50% [Both] | 3014 | 2217 | -$25.15 | 2278 | -$48.14 | -$55.73 | -$15.64 | -$98.30 |
| JUMP, hold to end [Up] | 1755 | 1377 | -$55.91 | 1256 | -$59.52 | -$171.61 | -$212.40 | -$243.73 |
| JUMP, hold to end [No] | 1740 | 1392 | -$0.75 | 1289 | +$1.67 | +$54.74 | +$42.96 | -$3.72 |
| JUMP, hold to end [Both] | 3030 | 2436 | -$49.25 | 2289 | -$56.06 | -$111.89 | -$150.25 | -$232.47 |
| JUMP any second, sell when bid beats model [Up] | 3252 | 1785 | -$61.54 | 3236 | -$132.86 | -$58.93 | -$138.35 | -$215.68 |
| JUMP any second, sell when bid beats model [No] | 3190 | 1481 | -$37.72 | 3169 | -$113.48 | -$33.11 | -$87.73 | -$82.23 |
| JUMP any second, sell when bid beats model [Both] | 4662 | 2559 | -$66.17 | 4643 | -$152.45 | -$49.08 | -$208.85 | -$228.08 |
| stream copy: lock at 92%+ | 4166 | 3859 | -$11.50 | 4141 | -$17.61 |  | -$60.46 | -$54.88 |
| stream copy: 92%+ or call at 1:00 | 4910 | 4383 | -$30.95 | 4864 | -$26.88 |  | -$88.91 | -$134.10 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 895 | 841 | +$5.83 | 718 | +$5.41 |  | +$14.10 | +$26.21 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 890 | 623 | -$0.26 | 714 | -$2.05 |  | -$4.08 | -$0.15 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 890 | 728 | +$3.39 | 714 | -$0.66 |  | +$9.24 | +$13.39 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 890 | 831 | +$3.98 | 714 | +$3.73 |  | +$0.90 | +$16.34 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 890 | 750 | +$7.98 | 714 | +$3.43 |  | +$24.79 | +$35.93 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 890 | 805 | +$8.77 | 714 | +$3.85 |  | +$23.50 | +$40.11 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 890 | 835 | +$5.29 | 714 | +$4.64 |  | +$10.08 | +$23.48 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 890 | 623 | -$0.29 | 714 | -$2.05 |  | -$4.25 | -$0.31 |
| SL 5m, 3 min left, fav 90-97c, no stop | 738 | 700 | +$14.34 | 647 | +$13.67 |  | +$57.74 | +$68.18 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 733 | 518 | +$5.80 | 644 | +$5.98 |  | +$16.56 | +$23.76 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 733 | 613 | +$11.75 | 644 | +$9.01 |  | +$36.96 | +$54.01 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 733 | 689 | +$12.13 | 644 | +$12.79 |  | +$47.44 | +$57.30 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 733 | 602 | +$11.54 | 644 | +$10.02 |  | +$40.47 | +$53.69 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 733 | 656 | +$11.06 | 644 | +$9.90 |  | +$36.34 | +$51.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 733 | 693 | +$13.67 | 644 | +$12.79 |  | +$52.91 | +$64.69 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 733 | 518 | +$5.80 | 644 | +$5.98 |  | +$16.56 | +$23.76 |
| SL 15m, 3 min left, fav 90-97c, no stop | 278 | 256 | -$3.55 | 240 | -$3.56 |  | -$23.84 | -$19.27 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 277 | 181 | -$2.07 | 240 | -$1.13 |  | -$7.79 | -$9.60 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 277 | 215 | -$2.48 | 240 | -$2.73 |  | -$9.84 | -$14.85 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 277 | 253 | -$1.43 | 240 | -$1.24 |  | -$12.87 | -$8.94 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 277 | 210 | -$5.35 | 240 | -$5.40 |  | -$24.85 | -$28.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 277 | 236 | -$3.08 | 240 | -$2.65 |  | -$15.39 | -$17.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 277 | 254 | -$2.32 | 240 | -$2.63 |  | -$18.62 | -$13.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 277 | 181 | -$2.07 | 240 | -$1.13 |  | -$7.79 | -$9.60 |
| SL 15m, 5 min left, fav 90-97c, no stop | 302 | 292 | +$10.42 | 277 | +$10.24 |  | +$43.70 | +$50.64 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 300 | 212 | +$3.40 | 275 | +$2.52 |  | +$7.68 | +$13.25 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 300 | 253 | +$5.46 | 275 | +$5.00 |  | +$17.41 | +$26.73 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 300 | 285 | +$8.54 | 275 | +$8.04 |  | +$31.21 | +$40.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 300 | 237 | +$2.71 | 275 | +$2.58 |  | +$3.34 | +$10.65 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 300 | 272 | +$7.33 | 275 | +$6.75 |  | +$24.32 | +$34.17 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 300 | 285 | +$8.79 | 275 | +$7.91 |  | +$32.42 | +$42.07 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 300 | 212 | +$3.40 | 275 | +$2.52 |  | +$7.68 | +$13.25 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9617 | 4687 | -$858.29 |
| rest: favorite 70-90c | 5182 | 3678 | -$274.41 |
| rest: 3c under model | 9403 | 4472 | -$889.72 |
| rest: 15m at best bid | 3292 | 1645 | -$173.23 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 40399 | $195760.90 | -$15190.90 | 168040 | 101c |
| pair bot: bid and 2c under | 67302 | $333349.90 | -$25479.90 | 291370 | 103c |
| pair bot: tight balance | 33272 | $167895.30 | -$12145.30 | 147690 | 104c |
| pair bot: all window, no balancing | 211588 | $913074.10 | -$85654.10 | 801990 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.67 | 319 | +$9.35 | 328 | +$4.33 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.79 | 317 | +$8.83 | 327 | +$3.96 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.79 | 317 | +$9.15 | 327 | +$3.64 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.00 | 240 | +$8.76 | 218 | +$3.24 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$10.24 | 137 | +$2.96 | 140 | +$7.28 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$10.02 | 317 | +$3.74 | 327 | +$6.27 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.90 | 317 | +$5.71 | 327 | +$4.19 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$9.01 | 317 | +$2.89 | 327 | +$6.13 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$8.04 | 136 | +$2.50 | 139 | +$5.54 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.91 | 136 | +$2.37 | 139 | +$5.54 | holding up |
| 15m fade, 1 min left | +$7.27 | 46 | -$27.05 | 37 | +$34.32 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.75 | 136 | +$2.98 | 139 | +$3.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.98 | 317 | +$1.08 | 327 | +$4.90 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.98 | 317 | +$1.08 | 327 | +$4.90 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.41 | 383 | +$1.53 | 335 | +$3.88 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$5.00 | 136 | +$1.98 | 139 | +$3.03 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.64 | 381 | +$1.80 | 333 | +$2.84 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.95 | 42 | +$2.85 | 46 | +$1.10 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.85 | 381 | +$1.87 | 333 | +$1.98 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.73 | 381 | +$0.49 | 333 | +$3.23 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.43 | 381 | +$3.76 | 333 | -$0.33 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.58 | 136 | +$2.13 | 139 | +$0.45 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.52 | 136 | +$0.42 | 139 | +$2.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.52 | 136 | +$0.42 | 139 | +$2.10 | holding up |
| JUMP, hold to end [No] | +$1.67 | 644 | +$3.37 | 645 | -$1.70 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.66 | 381 | +$1.45 | 333 | -$2.11 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.99 | 35 | +$1.31 | 34 | -$2.30 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$1.13 | 116 | -$0.16 | 124 | -$0.96 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$1.13 | 116 | -$0.16 | 124 | -$0.96 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.24 | 116 | -$0.23 | 124 | -$1.01 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.51 | 51 | -$1.35 | 38 | -$0.16 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.61 | 68 | +$0.13 | 69 | -$1.74 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.05 | 381 | +$1.86 | 333 | -$3.91 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.05 | 381 | +$1.86 | 333 | -$3.91 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.63 | 116 | -$1.44 | 124 | -$1.18 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.65 | 116 | -$1.86 | 124 | -$0.79 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.73 | 116 | -$1.16 | 124 | -$1.57 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.56 | 116 | -$2.42 | 124 | -$1.14 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.94 | 106 | -$3.65 | 97 | -$1.29 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.40 | 116 | -$1.58 | 124 | -$3.82 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$13.66 | 522 | -$10.44 | 523 | -$3.22 | losing |
| JUMP, sell +50% / -50% [No] | -$14.35 | 641 | -$2.03 | 642 | -$12.32 | losing |
| stream copy: lock at 92%+ | -$17.61 | 2058 | -$18.76 | 2083 | +$1.15 | losing |
| 5m underdog, 2 min left, 25-40c | -$18.56 | 127 | -$0.86 | 118 | -$17.70 | losing |
| JUMP, sell when bid beats model [No] | -$18.71 | 641 | -$7.71 | 642 | -$11.00 | losing |
| stream copy: 92%+ or call at 1:00 | -$26.88 | 2409 | -$29.22 | 2455 | +$2.34 | losing |
| JUMP, sell when bid beats model [Up] | -$32.79 | 596 | -$30.56 | 653 | -$2.23 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$33.74 | 102 | -$23.03 | 92 | -$10.72 | losing |
| JUMP, sell when bid beats model [Both] | -$38.67 | 1105 | -$27.14 | 1173 | -$11.53 | losing |
| JUMP, sell +50% / -50% [Both] | -$48.14 | 1105 | -$22.60 | 1173 | -$25.54 | losing |
| JUMP, sell +50% / -50% [Up] | -$48.24 | 596 | -$31.39 | 653 | -$16.84 | losing |
| JUMP, hold to end [Both] | -$56.06 | 1111 | -$27.49 | 1178 | -$28.57 | losing |
| JUMP, hold to end [Up] | -$59.52 | 600 | -$44.64 | 656 | -$14.89 | losing |
| JUMP any second, sell when bid beats model [No] | -$113.48 | 1604 | -$49.15 | 1565 | -$64.33 | losing |
| JUMP any second, sell when bid beats model [Up] | -$132.86 | 1610 | -$85.24 | 1626 | -$47.62 | losing |
| JUMP any second, sell when bid beats model [Both] | -$152.45 | 2305 | -$87.31 | 2338 | -$65.13 | losing |
| 5m buy the 15c dip, sell +10% | -$784.81 | 1909 | -$349.45 | 1954 | -$435.36 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 916 | 599 | +$21.13 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 685 | 452 | -$4.07 | -$26.50 | -$4.88 |
| COMBO + pause underdog 1h after 6 losses | simple | 904 | 595 | +$20.55 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 677 | 452 | +$1.91 | -$27.06 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 846 | 586 | +$43.10 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 637 | 445 | +$20.54 | -$14.90 | -$1.62 |
