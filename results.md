# Paper results

Updated 2026-12-24 20:11 UTC. 4103 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 101 | 95 | +$2.10 | 84 | +$1.62 |  | +$10.67 | +$10.00 |
| 15m, 3 min left, 90-95c, BTC $50+ | 75 | 69 | -$0.21 | 59 | -$0.57 |  | +$3.98 | -$1.38 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 65 | 60 | +$2.77 | 47 | +$0.70 |  | +$9.87 | +$11.90 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 197 | 132 | -$1.87 | 130 | -$4.48 |  | -$12.40 | -$13.35 |
| 5m underdog, 2 min left, 25-40c | 243 | 73 | +$2.07 | 154 | -$9.89 |  | -$5.06 | +$23.58 |
| 5m volatility gap 3 sigma, 4 min left | 71 | 68 | +$5.16 | 53 | +$4.17 |  | +$25.86 | +$28.32 |
| 15m momentum, 11 min left | 779 | 480 | +$9.67 | 656 | -$9.64 |  | -$2.84 | +$2.43 |
| 15m fade, 1 min left | 76 | 32 | -$30.52 | 56 | -$31.31 |  | -$58.19 | -$88.07 |
| 15m BTC-only model, 2 min left, 12c edge | 173 | 43 | -$41.34 | 131 | -$43.88 |  | -$61.89 | -$79.28 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 382 | 339 | +$14.00 | 300 | +$8.65 |  | +$48.13 | +$68.17 |
| 5m buy the 15c dip, sell +10% | 2803 | 2031 | -$323.30 | 2399 | -$441.95 |  | -$912.43 | -$1398.34 |
| JUMP, sell when bid beats model [Up] | 1075 | 734 | -$22.71 | 748 | -$23.30 | -$64.59 | -$76.92 | -$101.51 |
| JUMP, sell when bid beats model [No] | 1080 | 680 | +$1.95 | 782 | -$15.17 | +$18.40 | +$13.30 | +$18.03 |
| JUMP, sell when bid beats model [Both] | 1863 | 1243 | -$19.26 | 1377 | -$27.41 | -$38.60 | -$71.46 | -$82.35 |
| JUMP, sell +50% / -50% [Up] | 1075 | 769 | -$13.32 | 748 | -$27.86 | -$60.04 | -$20.04 | -$46.74 |
| JUMP, sell +50% / -50% [No] | 1080 | 795 | +$3.20 | 782 | -$8.15 | +$19.18 | +$29.28 | +$20.53 |
| JUMP, sell +50% / -50% [Both] | 1863 | 1373 | -$5.01 | 1377 | -$25.49 | -$34.91 | +$28.77 | -$12.39 |
| JUMP, hold to end [Up] | 1081 | 841 | -$41.87 | 753 | -$38.45 | -$131.37 | -$179.46 | -$197.32 |
| JUMP, hold to end [No] | 1086 | 874 | +$5.13 | 785 | +$0.48 | +$44.11 | +$43.65 | +$18.70 |
| JUMP, hold to end [Both] | 1872 | 1511 | -$20.10 | 1384 | -$29.30 | -$61.49 | -$33.97 | -$82.07 |
| JUMP any second, sell when bid beats model [Up] | 2029 | 1118 | -$28.95 | 2020 | -$69.61 | -$43.06 | -$84.09 | -$99.93 |
| JUMP any second, sell when bid beats model [No] | 1995 | 915 | -$28.28 | 1983 | -$79.41 | -$20.49 | -$78.84 | -$87.61 |
| JUMP any second, sell when bid beats model [Both] | 2901 | 1587 | -$40.34 | 2890 | -$90.45 | -$36.00 | -$149.51 | -$154.51 |
| stream copy: lock at 92%+ | 2616 | 2417 | -$12.79 | 2601 | -$17.89 |  | -$41.01 | -$59.89 |
| stream copy: 92%+ or call at 1:00 | 3055 | 2729 | -$25.66 | 3027 | -$26.02 |  | -$66.93 | -$110.40 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 585 | 548 | +$1.31 | 465 | +$2.18 |  | -$8.37 | +$3.92 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 583 | 415 | +$1.64 | 463 | +$1.45 |  | -$4.09 | +$3.64 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 583 | 484 | +$3.76 | 463 | +$1.60 |  | +$8.38 | +$15.61 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 583 | 543 | +$0.67 | 463 | +$1.23 |  | -$12.93 | +$0.28 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 583 | 500 | +$6.63 | 463 | +$3.96 |  | +$19.11 | +$29.46 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 583 | 527 | +$4.19 | 463 | +$2.49 |  | +$7.10 | +$18.63 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 583 | 546 | +$1.70 | 463 | +$2.45 |  | -$6.83 | +$5.84 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 583 | 415 | +$1.60 | 463 | +$1.45 |  | -$4.26 | +$3.48 |
| SL 5m, 3 min left, fav 90-97c, no stop | 473 | 451 | +$12.08 | 413 | +$12.13 |  | +$53.77 | +$58.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 469 | 332 | +$3.27 | 411 | +$3.12 |  | +$8.04 | +$13.08 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 469 | 392 | +$7.58 | 411 | +$6.42 |  | +$20.42 | +$33.94 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 469 | 444 | +$11.07 | 411 | +$12.20 |  | +$50.71 | +$53.60 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 469 | 383 | +$7.53 | 411 | +$7.01 |  | +$23.80 | +$33.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 469 | 421 | +$9.13 | 411 | +$10.03 |  | +$27.98 | +$41.64 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 469 | 446 | +$11.83 | 411 | +$11.81 |  | +$51.73 | +$56.79 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 469 | 332 | +$3.27 | 411 | +$3.12 |  | +$8.04 | +$13.08 |
| SL 15m, 3 min left, fav 90-97c, no stop | 171 | 159 | -$0.63 | 146 | -$1.33 |  | -$6.78 | -$3.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 171 | 121 | +$1.50 | 146 | +$0.74 |  | +$1.85 | +$4.43 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 171 | 140 | +$0.89 | 146 | -$0.58 |  | +$3.38 | +$2.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 171 | 159 | +$1.74 | 146 | +$0.93 |  | +$4.80 | +$7.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 171 | 137 | +$0.14 | 146 | -$0.93 |  | -$3.52 | -$1.89 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 171 | 149 | -$0.59 | 146 | -$1.35 |  | -$1.91 | -$3.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 171 | 159 | +$0.45 | 146 | -$0.35 |  | -$1.35 | +$1.60 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 171 | 121 | +$1.50 | 146 | +$0.74 |  | +$1.85 | +$4.43 |
| SL 15m, 5 min left, fav 90-97c, no stop | 191 | 183 | +$4.95 | 174 | +$4.41 |  | +$17.85 | +$23.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 190 | 134 | +$2.32 | 173 | +$1.11 |  | +$6.65 | +$9.43 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 190 | 159 | +$3.03 | 173 | +$2.38 |  | +$8.83 | +$15.36 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 190 | 179 | +$4.42 | 173 | +$3.77 |  | +$13.66 | +$20.48 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 190 | 152 | +$2.55 | 173 | +$2.40 |  | +$5.33 | +$11.02 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 190 | 171 | +$4.16 | 173 | +$3.64 |  | +$12.98 | +$18.95 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 190 | 179 | +$4.28 | 173 | +$3.30 |  | +$12.87 | +$19.77 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 190 | 134 | +$2.32 | 173 | +$1.11 |  | +$6.65 | +$9.43 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5980 | 2909 | -$531.90 |
| rest: favorite 70-90c | 3257 | 2309 | -$176.51 |
| rest: 3c under model | 5848 | 2776 | -$544.65 |
| rest: 15m at best bid | 2052 | 1025 | -$98.62 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 25332 | $122745.00 | -$9585.00 | 105680 | 101c |
| pair bot: bid and 2c under | 42127 | $208369.20 | -$16109.20 | 182390 | 102c |
| pair bot: tight balance | 20765 | $104801.30 | -$7661.30 | 92220 | 104c |
| pair bot: all window, no balancing | 132401 | $571456.70 | -$52736.70 | 503400 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 23 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.20 | 228 | +$5.27 | 183 | +$6.93 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.13 | 229 | +$5.64 | 184 | +$6.49 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.81 | 228 | +$5.07 | 183 | +$6.74 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.03 | 228 | +$1.79 | 183 | +$8.24 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$8.65 | 170 | +$6.49 | 130 | +$2.16 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.01 | 228 | +$1.19 | 183 | +$5.82 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.42 | 228 | +$1.26 | 183 | +$5.16 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$4.41 | 86 | -$0.35 | 88 | +$4.77 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$4.17 | 27 | +$1.93 | 26 | +$2.24 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.96 | 226 | +$3.51 | 237 | +$0.45 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$3.77 | 85 | -$0.82 | 88 | +$4.59 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.64 | 85 | +$0.50 | 88 | +$3.14 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.30 | 85 | -$0.94 | 88 | +$4.24 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.12 | 228 | +$0.25 | 183 | +$2.87 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.12 | 228 | +$0.25 | 183 | +$2.87 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.49 | 226 | +$3.42 | 237 | -$0.93 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.45 | 226 | +$0.92 | 237 | +$1.52 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.40 | 85 | +$0.11 | 88 | +$2.30 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.38 | 85 | -$0.20 | 88 | +$2.58 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.18 | 227 | +$0.61 | 238 | +$1.57 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.62 | 40 | +$2.25 | 44 | -$0.64 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.60 | 226 | +$1.25 | 237 | +$0.35 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.45 | 226 | +$1.39 | 237 | +$0.06 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.45 | 226 | +$1.39 | 237 | +$0.06 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.23 | 226 | +$1.20 | 237 | +$0.03 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.11 | 85 | -$0.16 | 88 | +$1.27 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.11 | 85 | -$0.16 | 88 | +$1.27 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.93 | 64 | -$0.17 | 82 | +$1.10 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.74 | 64 | +$0.67 | 82 | +$0.07 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.74 | 64 | +$0.67 | 82 | +$0.07 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.70 | 28 | +$0.32 | 19 | +$0.38 | holding up |
| JUMP, hold to end [No] | +$0.48 | 385 | +$0.22 | 400 | +$0.26 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.35 | 64 | -$0.48 | 82 | +$0.13 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.57 | 34 | +$1.67 | 25 | -$2.24 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.58 | 64 | -$0.33 | 82 | -$0.25 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.93 | 64 | -$0.72 | 82 | -$0.21 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.33 | 64 | -$0.74 | 82 | -$0.60 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.35 | 64 | -$0.60 | 82 | -$0.76 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.48 | 65 | -$2.24 | 65 | -$2.24 | losing |
| JUMP, sell +50% / -50% [No] | -$8.15 | 384 | -$5.03 | 398 | -$3.12 | losing |
| near close underdog 5m | -$8.53 | 4 | -$4.27 | 4 | -$4.26 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$9.64 | 330 | -$11.49 | 326 | +$1.85 | losing |
| 5m underdog, 2 min left, 25-40c | -$9.89 | 77 | +$2.69 | 77 | -$12.58 | losing |
| JUMP, sell when bid beats model [No] | -$15.17 | 384 | -$0.48 | 398 | -$14.69 | losing |
| stream copy: lock at 92%+ | -$17.89 | 1323 | -$12.04 | 1278 | -$5.85 | losing |
| JUMP, sell when bid beats model [Up] | -$23.30 | 369 | -$26.24 | 379 | +$2.93 | losing |
| JUMP, sell +50% / -50% [Both] | -$25.49 | 670 | -$24.68 | 707 | -$0.81 | losing |
| stream copy: 92%+ or call at 1:00 | -$26.02 | 1519 | -$8.34 | 1508 | -$17.68 | losing |
| JUMP, sell when bid beats model [Both] | -$27.41 | 670 | -$20.44 | 707 | -$6.97 | losing |
| JUMP, sell +50% / -50% [Up] | -$27.86 | 369 | -$27.37 | 379 | -$0.50 | losing |
| JUMP, hold to end [Both] | -$29.30 | 671 | -$25.00 | 713 | -$4.30 | losing |
| 15m fade, 1 min left | -$31.31 | 28 | -$21.54 | 28 | -$9.77 | losing |
| JUMP, hold to end [Up] | -$38.45 | 369 | -$34.29 | 384 | -$4.16 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$43.88 | 60 | -$18.74 | 71 | -$25.15 | losing |
| JUMP any second, sell when bid beats model [Up] | -$69.61 | 1017 | -$50.83 | 1003 | -$18.78 | losing |
| JUMP any second, sell when bid beats model [No] | -$79.41 | 1006 | -$17.43 | 977 | -$61.98 | losing |
| JUMP any second, sell when bid beats model [Both] | -$90.45 | 1447 | -$45.67 | 1443 | -$44.77 | losing |
| 5m buy the 15c dip, sell +10% | -$441.95 | 1187 | -$222.23 | 1212 | -$219.72 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 604 | 399 | +$19.63 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 444 | 295 | +$0.62 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 594 | 396 | +$19.30 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 436 | 295 | +$6.61 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 556 | 391 | +$37.85 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 410 | 290 | +$19.06 | -$14.90 | -$1.62 |
