# Paper results

Updated 2026-12-25 18:19 UTC. 4457 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 112 | 105 | +$1.99 | 93 | +$1.29 |  | +$9.20 | +$9.34 |
| 15m, 3 min left, 90-95c, BTC $50+ | 84 | 77 | -$0.51 | 66 | -$1.08 |  | +$1.61 | -$2.95 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 68 | 63 | +$3.19 | 49 | +$0.94 |  | +$12.01 | +$14.03 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 216 | 143 | -$5.14 | 142 | -$7.70 |  | -$23.53 | -$30.56 |
| 5m underdog, 2 min left, 25-40c | 267 | 84 | +$13.46 | 170 | +$0.60 |  | +$13.61 | +$42.32 |
| 5m volatility gap 3 sigma, 4 min left | 75 | 71 | +$4.38 | 57 | +$3.41 |  | +$21.96 | +$24.42 |
| 15m momentum, 11 min left | 845 | 521 | +$7.23 | 715 | -$9.94 |  | -$8.43 | -$10.79 |
| 15m fade, 1 min left | 78 | 32 | -$32.56 | 58 | -$33.44 |  | -$60.23 | -$91.13 |
| 15m BTC-only model, 2 min left, 12c edge | 186 | 46 | -$44.90 | 140 | -$51.84 |  | -$68.51 | -$85.90 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 414 | 367 | +$14.58 | 326 | +$9.28 |  | +$54.30 | +$70.96 |
| 5m buy the 15c dip, sell +10% | 3048 | 2205 | -$365.95 | 2602 | -$498.41 |  | -$1035.28 | -$1577.77 |
| JUMP, sell when bid beats model [Up] | 1165 | 799 | -$19.38 | 818 | -$19.83 | -$56.85 | -$69.75 | -$87.21 |
| JUMP, sell when bid beats model [No] | 1175 | 739 | +$0.98 | 858 | -$14.25 | +$14.55 | +$9.28 | +$22.48 |
| JUMP, sell when bid beats model [Both] | 2024 | 1349 | -$18.99 | 1510 | -$24.51 | -$43.06 | -$68.83 | -$83.91 |
| JUMP, sell +50% / -50% [Up] | 1165 | 837 | -$11.08 | 818 | -$25.32 | -$50.65 | -$11.17 | -$33.84 |
| JUMP, sell +50% / -50% [No] | 1175 | 864 | +$2.38 | 858 | -$6.13 | +$13.04 | +$32.12 | +$21.06 |
| JUMP, sell +50% / -50% [Both] | 2024 | 1492 | -$4.73 | 1510 | -$20.99 | -$36.98 | +$24.69 | -$15.88 |
| JUMP, hold to end [Up] | 1171 | 914 | -$38.98 | 823 | -$37.66 | -$122.49 | -$162.89 | -$177.85 |
| JUMP, hold to end [No] | 1182 | 949 | +$2.64 | 861 | +$1.25 | +$39.25 | +$46.81 | +$10.04 |
| JUMP, hold to end [Both] | 2034 | 1639 | -$22.49 | 1517 | -$31.78 | -$71.89 | -$45.68 | -$97.05 |
| JUMP any second, sell when bid beats model [Up] | 2200 | 1219 | -$28.13 | 2189 | -$71.29 | -$38.61 | -$84.07 | -$102.27 |
| JUMP any second, sell when bid beats model [No] | 2167 | 1001 | -$25.02 | 2153 | -$80.11 | -$16.69 | -$85.76 | -$75.63 |
| JUMP any second, sell when bid beats model [Both] | 3156 | 1737 | -$38.05 | 3143 | -$94.23 | -$30.02 | -$160.62 | -$163.06 |
| stream copy: lock at 92%+ | 2842 | 2626 | -$13.44 | 2824 | -$19.34 |  | -$49.75 | -$64.62 |
| stream copy: 92%+ or call at 1:00 | 3320 | 2968 | -$22.39 | 3290 | -$22.30 |  | -$61.48 | -$96.41 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 623 | 586 | +$4.15 | 496 | +$4.66 |  | +$5.80 | +$18.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 621 | 440 | +$1.77 | 494 | +$1.25 |  | -$4.41 | +$4.13 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 621 | 516 | +$4.54 | 494 | +$1.84 |  | +$10.84 | +$19.51 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 621 | 581 | +$3.51 | 494 | +$3.71 |  | +$1.24 | +$14.45 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 621 | 532 | +$7.66 | 494 | +$4.46 |  | +$22.52 | +$34.42 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 621 | 564 | +$6.48 | 494 | +$4.49 |  | +$16.90 | +$29.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 621 | 584 | +$4.53 | 494 | +$4.93 |  | +$7.34 | +$20.01 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 621 | 440 | +$1.74 | 494 | +$1.25 |  | -$4.57 | +$3.97 |
| SL 5m, 3 min left, fav 90-97c, no stop | 510 | 484 | +$10.33 | 446 | +$10.17 |  | +$44.84 | +$49.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 506 | 360 | +$4.06 | 444 | +$3.57 |  | +$10.68 | +$16.66 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 506 | 423 | +$8.23 | 444 | +$6.41 |  | +$22.66 | +$36.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 506 | 477 | +$9.33 | 444 | +$10.24 |  | +$41.78 | +$44.62 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 506 | 413 | +$7.77 | 444 | +$6.59 |  | +$23.52 | +$34.76 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 506 | 453 | +$8.75 | 444 | +$9.03 |  | +$23.99 | +$39.39 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 506 | 479 | +$10.08 | 444 | +$9.85 |  | +$42.80 | +$47.81 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 506 | 360 | +$4.06 | 444 | +$3.57 |  | +$10.68 | +$16.66 |
| SL 15m, 3 min left, fav 90-97c, no stop | 186 | 173 | -$0.57 | 159 | -$0.83 |  | -$7.32 | -$3.56 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 186 | 129 | +$0.75 | 159 | +$0.88 |  | -$0.19 | +$0.89 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 186 | 150 | +$0.24 | 159 | -$0.40 |  | +$0.61 | -$0.27 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 186 | 172 | +$1.45 | 159 | +$1.33 |  | +$2.45 | +$6.33 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 186 | 146 | -$1.06 | 159 | -$1.57 |  | -$8.45 | -$8.00 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 186 | 161 | -$0.86 | 159 | -$1.00 |  | -$4.80 | -$5.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 186 | 172 | +$0.38 | 159 | -$0.17 |  | -$2.90 | +$1.06 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 186 | 129 | +$0.75 | 159 | +$0.88 |  | -$0.19 | +$0.89 |
| SL 15m, 5 min left, fav 90-97c, no stop | 212 | 204 | +$6.30 | 192 | +$5.52 |  | +$24.57 | +$30.12 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 210 | 148 | +$2.43 | 190 | +$0.87 |  | +$6.35 | +$9.63 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 210 | 174 | +$2.80 | 190 | +$2.03 |  | +$7.72 | +$14.04 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 210 | 198 | +$4.97 | 190 | +$4.11 |  | +$15.58 | +$23.11 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 210 | 166 | +$2.31 | 190 | +$1.75 |  | +$4.02 | +$9.50 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 210 | 188 | +$3.97 | 190 | +$3.23 |  | +$11.64 | +$17.84 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 210 | 198 | +$5.11 | 190 | +$3.79 |  | +$16.19 | +$23.81 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 210 | 148 | +$2.43 | 190 | +$0.87 |  | +$6.35 | +$9.63 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 6500 | 3164 | -$570.99 |
| rest: favorite 70-90c | 3530 | 2510 | -$177.62 |
| rest: 3c under model | 6356 | 3019 | -$585.42 |
| rest: 15m at best bid | 2230 | 1114 | -$112.36 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 27490 | $133190.10 | -$10170.10 | 114790 | 101c |
| pair bot: bid and 2c under | 45831 | $226639.30 | -$17179.30 | 198640 | 102c |
| pair bot: tight balance | 22558 | $113823.80 | -$8173.80 | 100230 | 104c |
| pair bot: all window, no balancing | 143842 | $620755.70 | -$56015.70 | 547390 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 26 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.24 | 244 | +$6.59 | 200 | +$3.65 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.17 | 245 | +$6.96 | 201 | +$3.21 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.85 | 244 | +$6.39 | 200 | +$3.46 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.28 | 181 | +$6.19 | 145 | +$3.09 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.03 | 244 | +$3.11 | 200 | +$5.92 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$6.59 | 244 | +$2.29 | 200 | +$4.30 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.41 | 244 | +$2.28 | 200 | +$4.13 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.52 | 98 | +$0.57 | 94 | +$4.94 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.93 | 245 | +$2.39 | 249 | +$2.53 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$4.66 | 246 | +$2.08 | 250 | +$2.58 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.49 | 245 | +$4.20 | 249 | +$0.29 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.46 | 245 | +$4.64 | 249 | -$0.18 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$4.11 | 97 | +$0.11 | 93 | +$4.00 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.79 | 97 | -$0.02 | 93 | +$3.80 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.71 | 245 | +$2.36 | 249 | +$1.35 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.57 | 244 | +$0.93 | 200 | +$2.64 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.57 | 244 | +$0.93 | 200 | +$2.64 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.41 | 28 | +$2.07 | 29 | +$1.34 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.23 | 97 | +$1.43 | 93 | +$1.79 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.03 | 97 | +$0.73 | 93 | +$1.30 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.84 | 245 | +$1.69 | 249 | +$0.15 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.75 | 97 | +$0.82 | 93 | +$0.93 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.33 | 71 | +$0.20 | 88 | +$1.13 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.29 | 42 | +$2.39 | 51 | -$1.11 | watch: only one half is positive |
| JUMP, hold to end [No] | +$1.25 | 419 | -$2.08 | 442 | +$3.33 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.25 | 245 | +$1.87 | 249 | -$0.62 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.25 | 245 | +$1.87 | 249 | -$0.62 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.94 | 30 | +$0.54 | 19 | +$0.40 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.88 | 71 | +$0.82 | 88 | +$0.07 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.88 | 71 | +$0.82 | 88 | +$0.07 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.87 | 97 | +$0.36 | 93 | +$0.51 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.87 | 97 | +$0.36 | 93 | +$0.51 | holding up |
| 5m underdog, 2 min left, 25-40c | +$0.60 | 81 | +$11.08 | 89 | -$10.49 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.17 | 71 | -$0.12 | 88 | -$0.06 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.40 | 71 | +$0.04 | 88 | -$0.44 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.83 | 71 | -$0.37 | 88 | -$0.46 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.00 | 71 | -$0.23 | 88 | -$0.77 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 34 | +$1.67 | 32 | -$2.75 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.57 | 71 | -$0.35 | 88 | -$1.22 | losing |
| JUMP, sell +50% / -50% [No] | -$6.13 | 418 | -$5.03 | 440 | -$1.09 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$7.70 | 65 | -$2.24 | 77 | -$5.46 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$9.94 | 359 | -$10.99 | 356 | +$1.05 | losing |
| JUMP, sell when bid beats model [No] | -$14.25 | 418 | -$4.47 | 440 | -$9.78 | losing |
| stream copy: lock at 92%+ | -$19.34 | 1424 | -$14.30 | 1400 | -$5.04 | losing |
| JUMP, sell when bid beats model [Up] | -$19.83 | 412 | -$27.40 | 406 | +$7.57 | losing |
| JUMP, sell +50% / -50% [Both] | -$20.99 | 738 | -$22.73 | 772 | +$1.74 | losing |
| stream copy: 92%+ or call at 1:00 | -$22.30 | 1644 | -$16.03 | 1646 | -$6.28 | losing |
| JUMP, sell when bid beats model [Both] | -$24.51 | 738 | -$24.32 | 772 | -$0.19 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.32 | 412 | -$25.01 | 406 | -$0.31 | losing |
| JUMP, hold to end [Both] | -$31.78 | 740 | -$24.59 | 777 | -$7.19 | losing |
| 15m fade, 1 min left | -$33.44 | 31 | -$22.24 | 27 | -$11.20 | losing |
| JUMP, hold to end [Up] | -$37.66 | 413 | -$33.75 | 410 | -$3.90 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$51.84 | 64 | -$20.45 | 76 | -$31.39 | losing |
| JUMP any second, sell when bid beats model [Up] | -$71.29 | 1109 | -$61.40 | 1080 | -$9.89 | losing |
| JUMP any second, sell when bid beats model [No] | -$80.11 | 1085 | -$25.34 | 1068 | -$54.77 | losing |
| JUMP any second, sell when bid beats model [Both] | -$94.23 | 1568 | -$56.00 | 1575 | -$38.23 | losing |
| 5m buy the 15c dip, sell +10% | -$498.41 | 1293 | -$238.00 | 1309 | -$260.41 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 660 | 438 | +$31.61 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 486 | 325 | +$11.75 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 650 | 435 | +$31.27 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 478 | 325 | +$17.73 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 608 | 428 | +$48.05 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 450 | 320 | +$32.28 | -$14.90 | -$1.62 |
