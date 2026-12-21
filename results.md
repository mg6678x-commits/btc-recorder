# Paper results

Updated 2026-12-21 13:45 UTC. 2879 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 7 | 0 | -$7.14 | 5 | -$5.33 |  | -$7.14 | -$7.14 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 77 | 72 | +$1.00 | 61 | +$0.60 |  | +$5.98 | +$4.54 |
| 15m, 3 min left, 90-95c, BTC $50+ | 60 | 55 | -$0.50 | 45 | -$0.81 |  | +$3.50 | -$2.75 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 48 | 45 | +$2.67 | 34 | +$1.19 |  | +$11.17 | +$11.78 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 138 | 91 | -$2.49 | 92 | -$2.97 |  | -$17.12 | -$13.80 |
| 5m underdog, 2 min left, 25-40c | 169 | 49 | -$0.55 | 103 | -$4.47 |  | +$3.40 | +$29.47 |
| 5m volatility gap 3 sigma, 4 min left | 50 | 48 | +$3.62 | 39 | +$3.63 |  | +$19.37 | +$20.68 |
| 15m momentum, 11 min left | 547 | 336 | +$6.71 | 457 | -$9.96 |  | +$17.65 | +$17.62 |
| 15m fade, 1 min left | 55 | 22 | -$22.60 | 40 | -$26.46 |  | -$40.52 | -$57.01 |
| 15m BTC-only model, 2 min left, 12c edge | 124 | 32 | -$22.78 | 91 | -$28.24 |  | -$36.01 | -$50.36 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 275 | 246 | +$11.68 | 213 | +$6.71 |  | +$44.01 | +$57.59 |
| 5m buy the 15c dip, sell +10% | 1964 | 1421 | -$238.28 | 1682 | -$304.26 |  | -$644.97 | -$993.27 |
| JUMP, sell when bid beats model [Up] | 732 | 476 | -$29.67 | 523 | -$25.98 | -$87.49 | -$83.95 | -$123.94 |
| JUMP, sell when bid beats model [No] | 784 | 496 | +$6.16 | 557 | -$5.42 | +$26.27 | +$13.74 | +$31.78 |
| JUMP, sell when bid beats model [Both] | 1304 | 849 | -$21.74 | 965 | -$20.16 | -$53.44 | -$81.47 | -$89.39 |
| JUMP, sell +50% / -50% [Up] | 732 | 505 | -$20.13 | 523 | -$27.17 | -$73.25 | -$26.70 | -$71.76 |
| JUMP, sell +50% / -50% [No] | 784 | 583 | +$6.04 | 557 | -$1.58 | +$18.43 | +$27.30 | +$26.80 |
| JUMP, sell +50% / -50% [Both] | 1304 | 951 | -$8.68 | 965 | -$17.93 | -$44.76 | +$14.63 | -$27.91 |
| JUMP, hold to end [Up] | 737 | 559 | -$38.84 | 527 | -$33.02 | -$126.97 | -$128.67 | -$172.43 |
| JUMP, hold to end [No] | 788 | 637 | +$2.90 | 559 | +$1.34 | +$39.19 | +$33.54 | +$5.89 |
| JUMP, hold to end [Both] | 1310 | 1051 | -$17.59 | 970 | -$18.07 | -$49.59 | -$31.26 | -$74.88 |
| JUMP any second, sell when bid beats model [Up] | 1421 | 749 | -$55.45 | 1413 | -$84.31 | -$91.18 | -$127.32 | -$196.51 |
| JUMP any second, sell when bid beats model [No] | 1421 | 661 | -$6.00 | 1414 | -$43.18 | +$7.50 | -$30.49 | -$25.05 |
| JUMP any second, sell when bid beats model [Both] | 2037 | 1097 | -$44.16 | 2028 | -$82.09 | -$51.28 | -$141.22 | -$170.58 |
| stream copy: lock at 92%+ | 1824 | 1680 | -$15.14 | 1814 | -$17.90 |  | -$54.94 | -$72.93 |
| stream copy: 92%+ or call at 1:00 | 2140 | 1901 | -$26.31 | 2123 | -$30.25 |  | -$57.04 | -$112.97 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 412 | 388 | +$2.86 | 328 | +$2.54 |  | +$6.72 | +$12.55 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 411 | 296 | +$1.59 | 327 | +$1.95 |  | -$5.82 | +$3.19 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 411 | 344 | +$3.05 | 327 | +$1.60 |  | +$6.34 | +$12.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 411 | 385 | +$2.52 | 327 | +$2.11 |  | +$2.87 | +$10.52 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 411 | 357 | +$5.95 | 327 | +$3.97 |  | +$19.16 | +$27.14 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 411 | 376 | +$5.43 | 327 | +$3.53 |  | +$14.06 | +$24.47 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 411 | 387 | +$3.30 | 327 | +$2.88 |  | +$8.52 | +$14.72 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 411 | 296 | +$1.55 | 327 | +$1.95 |  | -$5.98 | +$3.03 |
| SL 5m, 3 min left, fav 90-97c, no stop | 329 | 313 | +$7.71 | 288 | +$8.13 |  | +$33.27 | +$36.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 325 | 222 | +$0.55 | 286 | +$0.94 |  | -$0.17 | +$1.63 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 325 | 264 | +$2.60 | 286 | +$2.20 |  | -$0.91 | +$9.95 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 325 | 306 | +$6.23 | 286 | +$7.88 |  | +$27.81 | +$29.94 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 325 | 256 | +$2.63 | 286 | +$2.78 |  | +$5.11 | +$10.52 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 325 | 288 | +$3.75 | 286 | +$4.85 |  | +$5.63 | +$15.67 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 325 | 308 | +$7.26 | 286 | +$7.62 |  | +$30.25 | +$34.54 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 325 | 222 | +$0.55 | 286 | +$0.94 |  | -$0.17 | +$1.63 |
| SL 15m, 3 min left, fav 90-97c, no stop | 119 | 109 | -$2.00 | 101 | -$2.45 |  | -$11.76 | -$10.48 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 119 | 83 | +$0.86 | 101 | -$0.54 |  | +$1.10 | +$2.13 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 119 | 96 | +$0.25 | 101 | -$1.01 |  | +$1.31 | +$0.09 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 119 | 109 | +$0.26 | 101 | -$0.25 |  | -$0.74 | +$0.77 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 119 | 92 | -$0.74 | 101 | -$1.47 |  | -$5.36 | -$5.76 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 119 | 101 | -$1.42 | 101 | -$2.03 |  | -$4.25 | -$7.60 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 119 | 109 | -$0.92 | 101 | -$1.46 |  | -$6.33 | -$5.05 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 119 | 83 | +$0.86 | 101 | -$0.54 |  | +$1.10 | +$2.13 |
| SL 15m, 5 min left, fav 90-97c, no stop | 133 | 127 | +$2.98 | 123 | +$2.05 |  | +$9.20 | +$13.62 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 132 | 90 | +$0.97 | 122 | +$0.02 |  | +$3.76 | +$3.59 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 132 | 109 | +$1.68 | 122 | +$1.38 |  | +$5.29 | +$8.95 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 132 | 124 | +$2.59 | 122 | +$1.59 |  | +$6.56 | +$11.50 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 132 | 104 | +$2.26 | 122 | +$1.55 |  | +$6.87 | +$10.11 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 132 | 119 | +$2.96 | 122 | +$2.08 |  | +$8.58 | +$12.99 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 132 | 124 | +$2.53 | 122 | +$1.46 |  | +$6.22 | +$11.24 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 132 | 90 | +$0.97 | 122 | +$0.02 |  | +$3.76 | +$3.59 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4189 | 2034 | -$406.00 |
| rest: favorite 70-90c | 2297 | 1624 | -$127.83 |
| rest: 3c under model | 4100 | 1945 | -$398.93 |
| rest: 15m at best bid | 1440 | 719 | -$66.70 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 17690 | $85744.30 | -$6834.30 | 73810 | 101c |
| pair bot: bid and 2c under | 29411 | $145624.60 | -$11464.60 | 127220 | 103c |
| pair bot: tight balance | 14521 | $73307.80 | -$5377.80 | 64520 | 104c |
| pair bot: all window, no balancing | 92975 | $402416.40 | -$35886.40 | 354760 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 14 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$8.13 | 155 | +$0.84 | 133 | +$7.29 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.88 | 155 | +$0.11 | 131 | +$7.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.62 | 155 | +$0.31 | 131 | +$7.31 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.71 | 111 | +$4.40 | 102 | +$2.31 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$4.85 | 155 | -$0.80 | 131 | +$5.65 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.97 | 157 | +$1.65 | 170 | +$2.32 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.63 | 15 | +$0.76 | 24 | +$2.87 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.53 | 157 | +$0.75 | 170 | +$2.78 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.88 | 157 | -$2.12 | 170 | +$4.99 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.78 | 155 | +$1.51 | 131 | +$1.27 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$2.54 | 157 | -$2.47 | 171 | +$5.01 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.20 | 155 | +$0.70 | 131 | +$1.50 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.11 | 157 | -$1.84 | 170 | +$3.95 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.08 | 59 | -$0.04 | 63 | +$2.12 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.05 | 60 | +$0.05 | 63 | +$2.00 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.95 | 157 | +$0.92 | 170 | +$1.04 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.95 | 157 | +$0.92 | 170 | +$1.04 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.60 | 157 | +$0.37 | 170 | +$1.23 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$1.59 | 59 | -$0.41 | 63 | +$2.00 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.55 | 59 | -$0.36 | 63 | +$1.91 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.46 | 59 | -$0.54 | 63 | +$2.00 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.38 | 59 | -$0.64 | 63 | +$2.02 | watch: only one half is positive |
| JUMP, hold to end [No] | +$1.34 | 262 | +$0.96 | 297 | +$0.37 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.19 | 18 | +$1.36 | 16 | -$0.17 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.94 | 155 | +$1.25 | 131 | -$0.31 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.94 | 155 | +$1.25 | 131 | -$0.31 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.60 | 30 | +$2.49 | 31 | -$1.89 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.02 | 59 | -$0.56 | 63 | +$0.58 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.02 | 59 | -$0.56 | 63 | +$0.58 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.25 | 42 | +$2.24 | 59 | -$2.50 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.54 | 42 | +$1.04 | 59 | -$1.58 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.54 | 42 | +$1.04 | 59 | -$1.58 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.81 | 25 | +$2.01 | 20 | -$2.83 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.01 | 42 | +$0.70 | 59 | -$1.71 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.46 | 42 | +$2.17 | 59 | -$3.64 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.47 | 42 | +$0.94 | 59 | -$2.41 | losing |
| JUMP, sell +50% / -50% [No] | -$1.58 | 261 | -$3.65 | 296 | +$2.08 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.03 | 42 | +$1.31 | 59 | -$3.34 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.45 | 42 | +$2.13 | 59 | -$4.58 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.97 | 48 | -$0.78 | 44 | -$2.19 | losing |
| 5m underdog, 2 min left, 25-40c | -$4.47 | 62 | +$11.03 | 41 | -$15.50 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$5.42 | 261 | -$3.78 | 296 | -$1.65 | losing |
| 15m momentum, 11 min left | -$9.96 | 226 | -$4.77 | 231 | -$5.19 | losing |
| stream copy: lock at 92%+ | -$17.90 | 924 | -$15.79 | 890 | -$2.11 | losing |
| JUMP, sell +50% / -50% [Both] | -$17.93 | 458 | -$18.16 | 507 | +$0.23 | losing |
| JUMP, hold to end [Both] | -$18.07 | 459 | -$16.38 | 511 | -$1.70 | losing |
| JUMP, sell when bid beats model [Both] | -$20.16 | 458 | -$16.38 | 507 | -$3.78 | losing |
| JUMP, sell when bid beats model [Up] | -$25.98 | 256 | -$19.76 | 267 | -$6.23 | losing |
| 15m fade, 1 min left | -$26.46 | 16 | -$9.91 | 24 | -$16.55 | losing |
| JUMP, sell +50% / -50% [Up] | -$27.17 | 256 | -$20.56 | 267 | -$6.61 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$28.24 | 43 | -$22.85 | 48 | -$5.39 | losing |
| stream copy: 92%+ or call at 1:00 | -$30.25 | 1061 | -$21.09 | 1062 | -$9.16 | losing |
| JUMP, hold to end [Up] | -$33.02 | 256 | -$23.40 | 271 | -$9.61 | losing |
| JUMP any second, sell when bid beats model [No] | -$43.18 | 710 | -$12.20 | 704 | -$30.98 | losing |
| JUMP any second, sell when bid beats model [Both] | -$82.09 | 1009 | -$41.51 | 1019 | -$40.58 | losing |
| JUMP any second, sell when bid beats model [Up] | -$84.31 | 707 | -$46.55 | 706 | -$37.76 | losing |
| 5m buy the 15c dip, sell +10% | -$304.26 | 832 | -$166.75 | 850 | -$137.51 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 427 | 285 | +$14.44 | -$21.89 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 309 | 209 | +$3.69 | -$18.34 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 420 | 284 | +$16.43 | -$19.86 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 303 | 210 | +$11.28 | -$17.29 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 393 | 281 | +$30.06 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 287 | 207 | +$18.35 | -$12.52 | -$1.62 |
