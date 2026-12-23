# Paper results

Updated 2026-12-23 03:58 UTC. 3459 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 10 | 0 | -$10.20 | 7 | -$7.46 |  | -$10.20 | -$10.20 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 86 | 80 | +$0.72 | 70 | +$0.33 |  | +$3.77 | +$3.11 |
| 15m, 3 min left, 90-95c, BTC $50+ | 68 | 62 | -$0.84 | 53 | -$1.15 |  | +$0.81 | -$4.55 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 49 | 46 | +$2.79 | 35 | +$1.31 |  | +$11.78 | +$12.39 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 160 | 106 | -$3.09 | 106 | -$3.65 |  | -$20.17 | -$17.57 |
| 5m underdog, 2 min left, 25-40c | 210 | 65 | +$11.55 | 133 | -$0.15 |  | +$12.54 | +$42.91 |
| 5m volatility gap 3 sigma, 4 min left | 56 | 53 | +$3.26 | 43 | +$3.09 |  | +$16.37 | +$18.79 |
| 15m momentum, 11 min left | 655 | 406 | +$16.28 | 551 | -$0.56 |  | +$29.48 | +$49.65 |
| 15m fade, 1 min left | 68 | 29 | -$27.22 | 49 | -$29.17 |  | -$51.90 | -$77.49 |
| 15m BTC-only model, 2 min left, 12c edge | 145 | 39 | -$21.55 | 106 | -$27.20 |  | -$41.01 | -$57.38 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 324 | 290 | +$13.93 | 255 | +$9.11 |  | +$49.76 | +$68.27 |
| 5m buy the 15c dip, sell +10% | 2359 | 1714 | -$269.65 | 2011 | -$368.22 |  | -$764.21 | -$1157.95 |
| JUMP, sell when bid beats model [Up] | 884 | 589 | -$27.71 | 625 | -$28.33 | -$81.61 | -$87.13 | -$119.33 |
| JUMP, sell when bid beats model [No] | 933 | 594 | +$5.66 | 673 | -$8.02 | +$21.95 | +$23.75 | +$33.94 |
| JUMP, sell when bid beats model [Both] | 1567 | 1033 | -$21.94 | 1164 | -$25.58 | -$56.63 | -$80.86 | -$89.68 |
| JUMP, sell +50% / -50% [Up] | 884 | 621 | -$18.07 | 625 | -$28.81 | -$72.50 | -$28.04 | -$64.97 |
| JUMP, sell +50% / -50% [No] | 933 | 693 | +$7.86 | 673 | -$1.92 | +$22.76 | +$45.25 | +$43.49 |
| JUMP, sell +50% / -50% [Both] | 1567 | 1149 | -$5.42 | 1164 | -$20.27 | -$42.44 | +$30.60 | -$12.25 |
| JUMP, hold to end [Up] | 889 | 681 | -$43.98 | 629 | -$42.71 | -$139.14 | -$166.91 | -$203.23 |
| JUMP, hold to end [No] | 939 | 760 | +$5.65 | 676 | +$3.22 | +$43.50 | +$55.98 | +$24.21 |
| JUMP, hold to end [Both] | 1575 | 1264 | -$22.69 | 1170 | -$26.08 | -$67.81 | -$44.53 | -$98.53 |
| JUMP any second, sell when bid beats model [Up] | 1708 | 919 | -$45.18 | 1699 | -$81.92 | -$73.16 | -$102.08 | -$147.18 |
| JUMP any second, sell when bid beats model [No] | 1706 | 794 | -$9.75 | 1696 | -$53.16 | +$5.77 | -$41.43 | -$33.71 |
| JUMP any second, sell when bid beats model [Both] | 2450 | 1329 | -$46.41 | 2439 | -$90.90 | -$46.14 | -$135.48 | -$167.96 |
| stream copy: lock at 92%+ | 2198 | 2027 | -$15.24 | 2186 | -$18.93 |  | -$47.40 | -$70.97 |
| stream copy: 92%+ or call at 1:00 | 2573 | 2295 | -$24.87 | 2552 | -$26.84 |  | -$54.26 | -$103.63 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 503 | 471 | +$1.08 | 406 | +$1.29 |  | -$7.84 | +$3.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 501 | 360 | +$2.01 | 404 | +$2.12 |  | -$3.32 | +$6.11 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 501 | 415 | +$2.68 | 404 | +$1.07 |  | +$5.86 | +$10.80 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 501 | 466 | +$0.31 | 404 | +$0.25 |  | -$12.80 | -$1.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 501 | 432 | +$5.81 | 404 | +$3.14 |  | +$16.74 | +$25.93 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 501 | 452 | +$3.15 | 404 | +$1.84 |  | +$4.64 | +$13.84 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 501 | 469 | +$1.46 | 404 | +$1.55 |  | -$6.30 | +$5.01 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 501 | 360 | +$1.98 | 404 | +$2.12 |  | -$3.48 | +$5.95 |
| SL 5m, 3 min left, fav 90-97c, no stop | 386 | 369 | +$10.89 | 335 | +$10.71 |  | +$48.44 | +$52.69 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 382 | 268 | +$2.04 | 333 | +$1.77 |  | +$4.95 | +$8.28 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 382 | 316 | +$4.97 | 333 | +$4.25 |  | +$9.93 | +$21.67 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 382 | 362 | +$9.53 | 333 | +$10.52 |  | +$43.62 | +$46.43 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 382 | 307 | +$5.18 | 333 | +$4.92 |  | +$15.39 | +$22.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 382 | 341 | +$6.05 | 333 | +$7.07 |  | +$15.02 | +$26.90 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 382 | 364 | +$10.45 | 333 | +$10.20 |  | +$45.42 | +$50.40 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 382 | 268 | +$2.04 | 333 | +$1.77 |  | +$4.95 | +$8.28 |
| SL 15m, 3 min left, fav 90-97c, no stop | 143 | 131 | -$2.63 | 121 | -$3.13 |  | -$16.77 | -$13.81 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 143 | 99 | +$0.70 | 121 | -$0.18 |  | +$0.13 | +$0.88 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 143 | 115 | -$0.09 | 121 | -$1.23 |  | -$0.11 | -$1.70 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 143 | 131 | -$0.25 | 121 | -$0.87 |  | -$5.18 | -$2.00 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 143 | 112 | -$0.87 | 121 | -$1.74 |  | -$7.32 | -$6.73 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 143 | 123 | -$1.39 | 121 | -$2.00 |  | -$5.97 | -$7.64 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 143 | 131 | -$1.54 | 121 | -$2.15 |  | -$11.34 | -$8.38 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 143 | 99 | +$0.70 | 121 | -$0.18 |  | +$0.13 | +$0.88 |
| SL 15m, 5 min left, fav 90-97c, no stop | 160 | 152 | +$2.66 | 147 | +$2.53 |  | +$6.37 | +$11.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 159 | 111 | +$1.64 | 146 | +$0.69 |  | +$4.60 | +$6.57 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 159 | 132 | +$2.12 | 146 | +$1.89 |  | +$5.22 | +$10.93 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 159 | 149 | +$2.74 | 146 | +$2.56 |  | +$6.12 | +$12.19 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 159 | 127 | +$2.21 | 146 | +$2.05 |  | +$4.37 | +$9.65 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 159 | 144 | +$3.57 | 146 | +$3.00 |  | +$10.32 | +$15.99 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 159 | 149 | +$2.62 | 146 | +$2.06 |  | +$5.44 | +$11.60 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 159 | 111 | +$1.64 | 146 | +$0.69 |  | +$4.60 | +$6.57 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5039 | 2451 | -$457.38 |
| rest: favorite 70-90c | 2779 | 1952 | -$172.83 |
| rest: 3c under model | 4933 | 2344 | -$452.39 |
| rest: 15m at best bid | 1730 | 864 | -$79.77 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 21378 | $103652.00 | -$8152.00 | 89290 | 101c |
| pair bot: bid and 2c under | 35602 | $176272.00 | -$13782.00 | 154210 | 103c |
| pair bot: tight balance | 17544 | $88596.50 | -$6506.50 | 77940 | 104c |
| pair bot: all window, no balancing | 111978 | $483945.40 | -$43065.40 | 427460 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 17 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.71 | 190 | +$2.38 | 145 | +$8.33 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.52 | 189 | +$2.01 | 144 | +$8.50 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.20 | 189 | +$1.82 | 144 | +$8.38 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.11 | 143 | +$5.14 | 112 | +$3.98 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$7.07 | 189 | +$0.55 | 144 | +$6.52 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$4.92 | 189 | +$1.07 | 144 | +$3.84 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$4.25 | 189 | +$0.72 | 144 | +$3.54 | holding up |
| JUMP, hold to end [No] | +$3.22 | 325 | -$4.44 | 351 | +$7.66 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.14 | 185 | +$2.94 | 219 | +$0.21 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.09 | 22 | +$1.60 | 21 | +$1.49 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.00 | 70 | +$0.34 | 76 | +$2.66 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.56 | 70 | -$0.80 | 76 | +$3.35 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.53 | 71 | -$0.33 | 76 | +$2.86 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$2.12 | 185 | +$1.40 | 219 | +$0.72 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$2.12 | 185 | +$1.40 | 219 | +$0.72 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.06 | 70 | -$0.92 | 76 | +$2.98 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.05 | 70 | +$0.15 | 76 | +$1.90 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.89 | 70 | -$0.26 | 76 | +$2.16 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.84 | 185 | +$1.84 | 219 | +$0.00 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.77 | 189 | +$0.74 | 144 | +$1.03 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.77 | 189 | +$0.74 | 144 | +$1.03 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.55 | 185 | -$0.88 | 219 | +$2.43 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.31 | 23 | -$0.29 | 12 | +$1.60 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.29 | 185 | -$1.23 | 221 | +$2.52 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.07 | 185 | +$0.63 | 219 | +$0.44 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.69 | 70 | -$0.08 | 76 | +$0.77 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.69 | 70 | -$0.08 | 76 | +$0.77 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.33 | 35 | +$2.92 | 35 | -$2.59 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.25 | 185 | -$0.60 | 219 | +$0.85 | watch: only one half is positive |
| 5m underdog, 2 min left, 25-40c | -$0.15 | 71 | +$5.15 | 62 | -$5.30 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.18 | 51 | +$0.75 | 70 | -$0.93 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.18 | 51 | +$0.75 | 70 | -$0.93 | losing |
| 15m momentum, 11 min left | -$0.56 | 276 | -$1.79 | 275 | +$1.23 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.87 | 51 | +$1.89 | 70 | -$2.76 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.15 | 29 | +$2.34 | 24 | -$3.50 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.23 | 51 | +$0.01 | 70 | -$1.24 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.74 | 51 | +$0.12 | 70 | -$1.87 | losing |
| JUMP, sell +50% / -50% [No] | -$1.92 | 324 | -$9.64 | 349 | +$7.72 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.00 | 51 | +$0.30 | 70 | -$2.30 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.15 | 51 | +$1.76 | 70 | -$3.91 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.13 | 51 | +$1.71 | 70 | -$4.84 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.65 | 57 | -$3.74 | 49 | +$0.08 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$8.02 | 324 | -$5.82 | 349 | -$2.20 | losing |
| stream copy: lock at 92%+ | -$18.93 | 1108 | -$16.45 | 1078 | -$2.48 | losing |
| JUMP, sell +50% / -50% [Both] | -$20.27 | 567 | -$27.09 | 597 | +$6.82 | losing |
| JUMP, sell when bid beats model [Both] | -$25.58 | 567 | -$22.37 | 597 | -$3.21 | losing |
| JUMP, hold to end [Both] | -$26.08 | 568 | -$22.78 | 602 | -$3.30 | losing |
| stream copy: 92%+ or call at 1:00 | -$26.84 | 1279 | -$18.58 | 1273 | -$8.27 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$27.20 | 49 | -$20.17 | 57 | -$7.03 | losing |
| JUMP, sell when bid beats model [Up] | -$28.33 | 316 | -$24.51 | 309 | -$3.82 | losing |
| JUMP, sell +50% / -50% [Up] | -$28.81 | 316 | -$24.01 | 309 | -$4.80 | losing |
| 15m fade, 1 min left | -$29.17 | 21 | -$14.10 | 28 | -$15.07 | losing |
| JUMP, hold to end [Up] | -$42.71 | 316 | -$25.47 | 313 | -$17.25 | losing |
| JUMP any second, sell when bid beats model [No] | -$53.16 | 859 | -$23.04 | 837 | -$30.12 | losing |
| JUMP any second, sell when bid beats model [Up] | -$81.92 | 851 | -$47.88 | 848 | -$34.04 | losing |
| JUMP any second, sell when bid beats model [Both] | -$90.90 | 1218 | -$47.12 | 1221 | -$43.78 | losing |
| 5m buy the 15c dip, sell +10% | -$368.22 | 1000 | -$200.34 | 1011 | -$167.88 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 516 | 344 | +$28.64 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 380 | 256 | +$10.26 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 507 | 341 | +$27.29 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 373 | 256 | +$15.20 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 471 | 336 | +$43.54 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 349 | 251 | +$25.27 | -$12.52 | -$1.62 |
