# Paper results

Updated 2026-12-31 05:08 UTC. 6550 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 162 | 148 | -$1.48 | 135 | -$1.85 |  | -$5.96 | -$7.75 |
| 15m, 3 min left, 90-95c, BTC $50+ | 109 | 100 | -$0.80 | 88 | -$1.63 |  | -$1.16 | -$4.50 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 92 | 83 | +$1.71 | 69 | -$0.99 |  | +$3.56 | +$6.22 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 299 | 203 | +$1.03 | 201 | -$4.53 |  | +$15.62 | +$11.02 |
| 5m underdog, 2 min left, 25-40c | 374 | 114 | -$0.42 | 244 | -$17.51 |  | -$16.83 | +$6.25 |
| 5m volatility gap 3 sigma, 4 min left | 108 | 101 | +$5.35 | 86 | +$3.74 |  | +$26.02 | +$28.75 |
| 15m momentum, 11 min left | 1225 | 753 | +$6.09 | 1039 | -$15.86 |  | +$4.27 | -$29.42 |
| 15m fade, 1 min left | 111 | 45 | +$3.43 | 83 | +$7.27 |  | -$36.40 | -$70.11 |
| 15m BTC-only model, 2 min left, 12c edge | 265 | 71 | +$2.24 | 192 | -$31.63 |  | +$16.78 | +$7.33 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 568 | 503 | +$19.13 | 455 | +$12.50 |  | +$77.97 | +$94.25 |
| 5m buy the 15c dip, sell +10% | 4484 | 3251 | -$495.97 | 3843 | -$779.99 |  | -$1403.55 | -$2137.36 |
| JUMP, sell when bid beats model [Up] | 1741 | 1202 | -$28.17 | 1244 | -$30.98 | -$91.44 | -$98.47 | -$115.85 |
| JUMP, sell when bid beats model [No] | 1721 | 1083 | +$0.90 | 1277 | -$19.89 | +$36.44 | +$2.98 | +$26.84 |
| JUMP, sell when bid beats model [Both] | 3004 | 2017 | -$22.16 | 2270 | -$37.19 | -$28.48 | -$66.02 | -$82.24 |
| JUMP, sell +50% / -50% [Up] | 1741 | 1252 | -$27.42 | 1244 | -$46.31 | -$99.01 | -$50.60 | -$101.34 |
| JUMP, sell +50% / -50% [No] | 1721 | 1253 | -$10.91 | 1277 | -$15.53 | +$8.73 | -$12.05 | -$23.44 |
| JUMP, sell +50% / -50% [Both] | 3004 | 2210 | -$24.64 | 2270 | -$46.53 | -$52.53 | -$11.58 | -$95.44 |
| JUMP, hold to end [Up] | 1749 | 1374 | -$53.23 | 1251 | -$56.63 | -$163.13 | -$205.08 | -$231.05 |
| JUMP, hold to end [No] | 1733 | 1385 | -$2.56 | 1283 | +$0.49 | +$49.10 | +$33.92 | -$12.76 |
| JUMP, hold to end [Both] | 3020 | 2429 | -$47.58 | 2281 | -$53.48 | -$105.09 | -$141.74 | -$224.20 |
| JUMP any second, sell when bid beats model [Up] | 3238 | 1779 | -$59.87 | 3222 | -$130.15 | -$56.71 | -$137.57 | -$210.47 |
| JUMP any second, sell when bid beats model [No] | 3175 | 1470 | -$39.79 | 3154 | -$114.78 | -$34.22 | -$88.91 | -$91.33 |
| JUMP any second, sell when bid beats model [Both] | 4640 | 2546 | -$64.89 | 4621 | -$150.05 | -$45.69 | -$205.10 | -$221.83 |
| stream copy: lock at 92%+ | 4144 | 3839 | -$11.02 | 4119 | -$17.11 |  | -$56.68 | -$52.40 |
| stream copy: 92%+ or call at 1:00 | 4886 | 4362 | -$29.64 | 4840 | -$25.54 |  | -$79.87 | -$127.38 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 894 | 840 | +$5.78 | 717 | +$5.36 |  | +$13.84 | +$25.95 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 889 | 622 | -$0.31 | 713 | -$2.10 |  | -$4.24 | -$0.40 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 889 | 727 | +$3.34 | 713 | -$0.71 |  | +$9.09 | +$13.14 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 889 | 830 | +$3.93 | 713 | +$3.68 |  | +$0.64 | +$16.09 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 889 | 749 | +$7.93 | 713 | +$3.38 |  | +$24.63 | +$35.68 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 889 | 804 | +$8.72 | 713 | +$3.81 |  | +$23.24 | +$39.85 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 889 | 834 | +$5.24 | 713 | +$4.59 |  | +$9.82 | +$23.23 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 889 | 622 | -$0.35 | 713 | -$2.10 |  | -$4.40 | -$0.57 |
| SL 5m, 3 min left, fav 90-97c, no stop | 734 | 696 | +$14.17 | 643 | +$13.49 |  | +$56.87 | +$67.31 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 729 | 515 | +$5.80 | 640 | +$5.99 |  | +$16.43 | +$23.73 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 729 | 610 | +$11.87 | 640 | +$9.04 |  | +$37.86 | +$54.63 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 729 | 685 | +$11.95 | 640 | +$12.61 |  | +$46.57 | +$56.43 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 729 | 599 | +$11.64 | 640 | +$10.12 |  | +$41.26 | +$54.20 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 729 | 652 | +$10.89 | 640 | +$9.72 |  | +$35.47 | +$51.04 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 729 | 689 | +$13.49 | 640 | +$12.62 |  | +$52.04 | +$63.82 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 729 | 515 | +$5.80 | 640 | +$5.99 |  | +$16.43 | +$23.73 |
| SL 15m, 3 min left, fav 90-97c, no stop | 276 | 254 | -$3.76 | 238 | -$3.81 |  | -$24.93 | -$20.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 275 | 181 | -$1.68 | 238 | -$0.86 |  | -$7.24 | -$7.88 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 275 | 215 | -$1.94 | 238 | -$2.76 |  | -$9.00 | -$12.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 275 | 251 | -$1.64 | 238 | -$1.49 |  | -$13.96 | -$10.03 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 275 | 210 | -$5.04 | 238 | -$5.35 |  | -$24.41 | -$27.44 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 275 | 234 | -$3.30 | 238 | -$2.89 |  | -$15.93 | -$18.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 275 | 252 | -$2.54 | 238 | -$2.87 |  | -$19.71 | -$14.37 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 275 | 181 | -$1.68 | 238 | -$0.86 |  | -$7.24 | -$7.88 |
| SL 15m, 5 min left, fav 90-97c, no stop | 301 | 291 | +$10.35 | 276 | +$10.17 |  | +$43.40 | +$50.27 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 299 | 211 | +$3.33 | 274 | +$2.45 |  | +$7.61 | +$12.96 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 299 | 252 | +$5.38 | 274 | +$4.93 |  | +$17.34 | +$26.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 299 | 284 | +$8.46 | 274 | +$7.97 |  | +$30.92 | +$40.41 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 299 | 236 | +$2.64 | 274 | +$2.51 |  | +$3.26 | +$10.36 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 299 | 271 | +$7.25 | 274 | +$6.68 |  | +$24.02 | +$33.81 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 299 | 284 | +$8.72 | 274 | +$7.84 |  | +$32.12 | +$41.70 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 299 | 211 | +$3.33 | 274 | +$2.45 |  | +$7.61 | +$12.96 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9569 | 4663 | -$852.52 |
| rest: favorite 70-90c | 5157 | 3658 | -$276.40 |
| rest: 3c under model | 9357 | 4450 | -$884.33 |
| rest: 15m at best bid | 3276 | 1637 | -$174.03 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 40195 | $194778.60 | -$15108.60 | 167220 | 101c |
| pair bot: bid and 2c under | 66969 | $331717.10 | -$25357.10 | 289940 | 103c |
| pair bot: tight balance | 33105 | $167063.80 | -$12063.80 | 146950 | 104c |
| pair bot: all window, no balancing | 210556 | $908573.80 | -$85093.80 | 798140 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 22 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.49 | 318 | +$9.28 | 325 | +$4.22 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.62 | 316 | +$8.76 | 324 | +$3.85 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.61 | 316 | +$9.08 | 324 | +$3.53 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.50 | 240 | +$8.76 | 215 | +$3.74 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$10.17 | 137 | +$2.96 | 139 | +$7.21 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$10.12 | 316 | +$3.67 | 324 | +$6.45 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.72 | 316 | +$5.64 | 324 | +$4.08 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$9.04 | 316 | +$2.82 | 324 | +$6.22 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.97 | 136 | +$2.50 | 138 | +$5.47 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.84 | 136 | +$2.37 | 138 | +$5.47 | holding up |
| 15m fade, 1 min left | +$7.27 | 45 | -$28.10 | 38 | +$35.37 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.68 | 136 | +$2.98 | 138 | +$3.70 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.99 | 316 | +$1.01 | 324 | +$4.98 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.99 | 316 | +$1.01 | 324 | +$4.98 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.36 | 381 | +$1.27 | 336 | +$4.09 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.93 | 136 | +$1.98 | 138 | +$2.96 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.59 | 379 | +$1.53 | 334 | +$3.06 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.81 | 379 | +$1.60 | 334 | +$2.20 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.74 | 42 | +$2.85 | 44 | +$0.89 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.68 | 379 | +$0.23 | 334 | +$3.45 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.38 | 379 | +$3.49 | 334 | -$0.11 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.51 | 136 | +$2.13 | 138 | +$0.38 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.45 | 136 | +$0.42 | 138 | +$2.03 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.45 | 136 | +$0.42 | 138 | +$2.03 | holding up |
| JUMP, hold to end [No] | +$0.49 | 641 | +$1.96 | 642 | -$1.47 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.71 | 379 | +$1.19 | 334 | -$1.90 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.86 | 116 | -$0.16 | 122 | -$0.70 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.86 | 116 | -$0.16 | 122 | -$0.70 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.99 | 35 | +$1.31 | 34 | -$2.30 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.49 | 116 | -$0.23 | 122 | -$1.26 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.63 | 51 | -$1.35 | 37 | -$0.28 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.85 | 68 | +$0.13 | 67 | -$1.98 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$2.10 | 379 | +$1.59 | 334 | -$3.69 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$2.10 | 379 | +$1.59 | 334 | -$3.69 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.76 | 116 | -$1.16 | 122 | -$1.60 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.87 | 116 | -$1.44 | 122 | -$1.43 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.89 | 116 | -$1.86 | 122 | -$1.03 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.81 | 116 | -$2.42 | 122 | -$1.38 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.53 | 106 | -$3.65 | 95 | -$0.87 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.35 | 116 | -$1.58 | 122 | -$3.77 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$15.53 | 638 | -$2.65 | 639 | -$12.89 | losing |
| 15m momentum, 11 min left | -$15.86 | 520 | -$9.88 | 519 | -$5.97 | losing |
| stream copy: lock at 92%+ | -$17.11 | 2051 | -$19.19 | 2068 | +$2.08 | losing |
| 5m underdog, 2 min left, 25-40c | -$17.51 | 127 | -$0.86 | 117 | -$16.65 | losing |
| JUMP, sell when bid beats model [No] | -$19.89 | 638 | -$7.28 | 639 | -$12.61 | losing |
| stream copy: 92%+ or call at 1:00 | -$25.54 | 2400 | -$30.03 | 2440 | +$4.49 | losing |
| JUMP, sell when bid beats model [Up] | -$30.98 | 594 | -$30.13 | 650 | -$0.85 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$31.63 | 102 | -$23.03 | 90 | -$8.61 | losing |
| JUMP, sell when bid beats model [Both] | -$37.19 | 1101 | -$26.08 | 1169 | -$11.11 | losing |
| JUMP, sell +50% / -50% [Up] | -$46.31 | 594 | -$30.97 | 650 | -$15.34 | losing |
| JUMP, sell +50% / -50% [Both] | -$46.53 | 1101 | -$22.59 | 1169 | -$23.94 | losing |
| JUMP, hold to end [Both] | -$53.48 | 1107 | -$27.80 | 1174 | -$25.67 | losing |
| JUMP, hold to end [Up] | -$56.63 | 598 | -$43.75 | 653 | -$12.88 | losing |
| JUMP any second, sell when bid beats model [No] | -$114.78 | 1599 | -$48.37 | 1555 | -$66.42 | losing |
| JUMP any second, sell when bid beats model [Up] | -$130.15 | 1602 | -$85.23 | 1620 | -$44.92 | losing |
| JUMP any second, sell when bid beats model [Both] | -$150.05 | 2296 | -$87.66 | 2325 | -$62.40 | losing |
| 5m buy the 15c dip, sell +10% | -$779.99 | 1900 | -$348.63 | 1943 | -$431.36 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 912 | 597 | +$22.74 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 681 | 450 | -$2.52 | -$26.50 | -$4.88 |
| COMBO + pause underdog 1h after 6 losses | simple | 900 | 593 | +$22.16 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 673 | 450 | +$3.47 | -$27.06 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 842 | 584 | +$44.70 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 633 | 443 | +$22.10 | -$14.90 | -$1.62 |
