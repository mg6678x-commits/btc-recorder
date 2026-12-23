# Paper results

Updated 2026-12-23 18:02 UTC. 3685 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 91 | 85 | +$1.17 | 75 | +$0.76 |  | +$5.98 | +$5.32 |
| 15m, 3 min left, 90-95c, BTC $50+ | 69 | 63 | -$0.78 | 54 | -$1.08 |  | +$1.12 | -$4.24 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 54 | 51 | +$3.57 | 38 | +$1.81 |  | +$15.65 | +$16.26 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 182 | 120 | -$4.31 | 122 | -$8.11 |  | -$22.83 | -$24.25 |
| 5m underdog, 2 min left, 25-40c | 226 | 68 | +$3.99 | 143 | -$7.06 |  | +$1.93 | +$30.57 |
| 5m volatility gap 3 sigma, 4 min left | 59 | 56 | +$3.97 | 45 | +$3.32 |  | +$19.89 | +$22.36 |
| 15m momentum, 11 min left | 703 | 434 | +$14.86 | 587 | -$1.37 |  | +$19.64 | +$36.98 |
| 15m fade, 1 min left | 70 | 30 | -$27.83 | 51 | -$29.92 |  | -$53.54 | -$80.36 |
| 15m BTC-only model, 2 min left, 12c edge | 154 | 41 | -$27.62 | 114 | -$32.31 |  | -$49.12 | -$65.49 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 337 | 302 | +$15.00 | 264 | +$9.58 |  | +$54.37 | +$73.41 |
| 5m buy the 15c dip, sell +10% | 2514 | 1835 | -$273.23 | 2145 | -$374.17 |  | -$767.99 | -$1170.11 |
| JUMP, sell when bid beats model [Up] | 952 | 639 | -$26.82 | 661 | -$27.34 | -$73.86 | -$83.27 | -$116.22 |
| JUMP, sell when bid beats model [No] | 985 | 625 | +$3.30 | 711 | -$11.59 | +$21.19 | +$19.34 | +$23.97 |
| JUMP, sell when bid beats model [Both] | 1670 | 1104 | -$23.56 | 1232 | -$28.74 | -$50.61 | -$84.06 | -$99.46 |
| JUMP, sell +50% / -50% [Up] | 952 | 673 | -$16.61 | 661 | -$27.80 | -$64.38 | -$24.22 | -$57.76 |
| JUMP, sell +50% / -50% [No] | 985 | 728 | +$4.47 | 711 | -$7.16 | +$17.97 | +$35.59 | +$27.71 |
| JUMP, sell +50% / -50% [Both] | 1670 | 1224 | -$8.36 | 1232 | -$25.80 | -$41.44 | +$23.13 | -$25.50 |
| JUMP, hold to end [Up] | 958 | 739 | -$41.98 | 666 | -$39.81 | -$128.71 | -$165.57 | -$194.74 |
| JUMP, hold to end [No] | 991 | 800 | +$4.21 | 714 | -$0.74 | +$41.35 | +$52.04 | +$18.03 |
| JUMP, hold to end [Both] | 1679 | 1350 | -$22.83 | 1239 | -$31.18 | -$62.17 | -$39.91 | -$97.88 |
| JUMP any second, sell when bid beats model [Up] | 1820 | 994 | -$31.61 | 1811 | -$70.81 | -$57.37 | -$65.98 | -$95.08 |
| JUMP any second, sell when bid beats model [No] | 1810 | 834 | -$18.29 | 1799 | -$62.94 | -$3.51 | -$56.26 | -$55.27 |
| JUMP any second, sell when bid beats model [Both] | 2608 | 1418 | -$42.34 | 2597 | -$88.78 | -$41.27 | -$136.13 | -$156.50 |
| stream copy: lock at 92%+ | 2343 | 2164 | -$12.53 | 2330 | -$16.58 |  | -$36.45 | -$58.04 |
| stream copy: 92%+ or call at 1:00 | 2741 | 2447 | -$23.39 | 2717 | -$26.37 |  | -$49.70 | -$98.06 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 536 | 502 | +$0.93 | 430 | +$0.65 |  | -$7.49 | +$2.27 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 534 | 384 | +$2.03 | 428 | +$2.17 |  | -$3.87 | +$5.81 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 534 | 442 | +$2.62 | 428 | +$0.90 |  | +$5.54 | +$10.33 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 534 | 497 | +$0.28 | 428 | -$0.30 |  | -$12.10 | -$1.43 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 534 | 460 | +$6.31 | 428 | +$3.12 |  | +$19.56 | +$28.41 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 534 | 482 | +$3.43 | 428 | +$1.50 |  | +$5.31 | +$15.05 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 534 | 500 | +$1.31 | 428 | +$0.91 |  | -$5.95 | +$4.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 534 | 384 | +$1.99 | 428 | +$2.17 |  | -$4.04 | +$5.64 |
| SL 5m, 3 min left, fav 90-97c, no stop | 417 | 399 | +$12.16 | 363 | +$11.75 |  | +$53.82 | +$58.90 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 413 | 288 | +$1.95 | 361 | +$1.81 |  | +$3.60 | +$7.24 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 413 | 342 | +$5.61 | 361 | +$4.72 |  | +$12.89 | +$24.62 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 413 | 392 | +$10.92 | 361 | +$11.64 |  | +$49.55 | +$53.20 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 413 | 334 | +$6.16 | 361 | +$5.69 |  | +$19.58 | +$27.64 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 413 | 371 | +$7.96 | 361 | +$8.75 |  | +$23.60 | +$36.31 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 413 | 394 | +$11.72 | 361 | +$11.23 |  | +$50.79 | +$56.61 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 413 | 288 | +$1.95 | 361 | +$1.81 |  | +$3.60 | +$7.24 |
| SL 15m, 3 min left, fav 90-97c, no stop | 151 | 139 | -$2.03 | 128 | -$2.60 |  | -$13.78 | -$10.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 151 | 104 | +$0.77 | 128 | -$0.10 |  | -$0.18 | +$1.03 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 151 | 121 | -$0.04 | 128 | -$1.33 |  | -$0.22 | -$1.57 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 151 | 139 | +$0.34 | 128 | -$0.34 |  | -$2.19 | +$0.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 151 | 118 | -$0.81 | 128 | -$1.79 |  | -$7.23 | -$6.56 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 151 | 129 | -$1.99 | 128 | -$2.62 |  | -$8.44 | -$10.75 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 151 | 139 | -$0.95 | 128 | -$1.61 |  | -$8.35 | -$5.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 151 | 104 | +$0.77 | 128 | -$0.10 |  | -$0.18 | +$1.03 |
| SL 15m, 5 min left, fav 90-97c, no stop | 172 | 164 | +$3.54 | 156 | +$3.10 |  | +$10.78 | +$16.33 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 171 | 120 | +$1.91 | 155 | +$0.60 |  | +$5.24 | +$7.65 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 171 | 142 | +$2.21 | 155 | +$1.63 |  | +$5.80 | +$11.39 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 171 | 160 | +$3.01 | 155 | +$2.45 |  | +$6.88 | +$13.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 171 | 136 | +$1.98 | 155 | +$1.58 |  | +$4.05 | +$8.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 171 | 154 | +$3.39 | 155 | +$2.53 |  | +$10.73 | +$15.27 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 171 | 160 | +$2.87 | 155 | +$1.98 |  | +$6.09 | +$12.70 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 171 | 120 | +$1.91 | 155 | +$0.60 |  | +$5.24 | +$7.65 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5373 | 2616 | -$475.34 |
| rest: favorite 70-90c | 2952 | 2080 | -$175.16 |
| rest: 3c under model | 5261 | 2503 | -$472.53 |
| rest: 15m at best bid | 1844 | 921 | -$83.94 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 22802 | $110596.40 | -$8586.40 | 95230 | 101c |
| pair bot: bid and 2c under | 37967 | $188108.10 | -$14648.10 | 164600 | 103c |
| pair bot: tight balance | 18687 | $94403.70 | -$6903.70 | 83050 | 104c |
| pair bot: all window, no balancing | 119454 | $516399.60 | -$46069.60 | 456100 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 18 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.75 | 205 | +$3.44 | 158 | +$8.30 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.64 | 204 | +$3.08 | 157 | +$8.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$11.23 | 204 | +$2.88 | 157 | +$8.35 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.58 | 148 | +$5.25 | 116 | +$4.33 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.75 | 204 | +$1.61 | 157 | +$7.13 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$5.69 | 204 | +$1.90 | 157 | +$3.79 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$4.72 | 204 | +$1.64 | 157 | +$3.08 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.32 | 23 | +$1.64 | 22 | +$1.68 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.12 | 199 | +$3.35 | 229 | -$0.24 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$3.10 | 76 | +$0.04 | 80 | +$3.06 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.53 | 75 | +$0.71 | 80 | +$1.82 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.45 | 75 | -$0.42 | 80 | +$2.87 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$2.17 | 199 | +$1.56 | 229 | +$0.61 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$2.17 | 199 | +$1.56 | 229 | +$0.61 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.98 | 75 | -$0.55 | 80 | +$2.53 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.81 | 23 | -$0.29 | 15 | +$2.11 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.81 | 204 | +$0.70 | 157 | +$1.11 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.81 | 204 | +$0.70 | 157 | +$1.11 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.63 | 75 | -$0.21 | 80 | +$1.84 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.58 | 75 | +$0.14 | 80 | +$1.44 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.50 | 199 | +$2.80 | 229 | -$1.30 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.91 | 199 | +$0.08 | 229 | +$0.82 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.90 | 199 | +$1.15 | 229 | -$0.26 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.76 | 38 | +$3.18 | 37 | -$2.42 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.65 | 200 | -$0.23 | 230 | +$0.87 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.60 | 75 | +$0.13 | 80 | +$0.47 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.60 | 75 | +$0.13 | 80 | +$0.47 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.10 | 57 | +$0.75 | 71 | -$0.85 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.10 | 57 | +$0.75 | 71 | -$0.85 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.30 | 199 | +$0.36 | 229 | -$0.66 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.34 | 57 | +$0.42 | 71 | -$0.76 | losing |
| JUMP, hold to end [No] | -$0.74 | 341 | -$0.91 | 373 | +$0.16 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 32 | +$2.60 | 22 | -$3.68 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.33 | 57 | -$0.42 | 71 | -$0.92 | losing |
| 15m momentum, 11 min left | -$1.37 | 295 | -$4.45 | 292 | +$3.08 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.61 | 57 | +$0.18 | 71 | -$1.80 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.79 | 57 | -$0.88 | 71 | -$0.91 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.60 | 57 | -$0.00 | 71 | -$2.59 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.62 | 57 | -$0.57 | 71 | -$2.05 | losing |
| 5m underdog, 2 min left, 25-40c | -$7.06 | 73 | +$6.89 | 70 | -$13.95 | losing |
| JUMP, sell +50% / -50% [No] | -$7.16 | 340 | -$7.67 | 371 | +$0.52 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.11 | 57 | -$3.74 | 65 | -$4.37 | losing |
| JUMP, sell when bid beats model [No] | -$11.59 | 340 | -$3.57 | 371 | -$8.02 | losing |
| stream copy: lock at 92%+ | -$16.58 | 1190 | -$12.41 | 1140 | -$4.17 | losing |
| JUMP, sell +50% / -50% [Both] | -$25.80 | 594 | -$24.75 | 638 | -$1.05 | losing |
| stream copy: 92%+ or call at 1:00 | -$26.37 | 1366 | -$14.28 | 1351 | -$12.08 | losing |
| JUMP, sell when bid beats model [Up] | -$27.34 | 328 | -$23.76 | 333 | -$3.57 | losing |
| JUMP, sell +50% / -50% [Up] | -$27.80 | 328 | -$23.48 | 333 | -$4.32 | losing |
| JUMP, sell when bid beats model [Both] | -$28.74 | 594 | -$19.53 | 638 | -$9.21 | losing |
| 15m fade, 1 min left | -$29.92 | 22 | -$15.16 | 29 | -$14.76 | losing |
| JUMP, hold to end [Both] | -$31.18 | 595 | -$19.57 | 644 | -$11.61 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$32.31 | 51 | -$22.28 | 63 | -$10.04 | losing |
| JUMP, hold to end [Up] | -$39.81 | 328 | -$25.64 | 338 | -$14.17 | losing |
| JUMP any second, sell when bid beats model [No] | -$62.94 | 908 | -$22.08 | 891 | -$40.87 | losing |
| JUMP any second, sell when bid beats model [Up] | -$70.81 | 909 | -$47.78 | 902 | -$23.02 | losing |
| JUMP any second, sell when bid beats model [Both] | -$88.78 | 1298 | -$45.06 | 1299 | -$43.71 | losing |
| 5m buy the 15c dip, sell +10% | -$374.17 | 1065 | -$209.45 | 1080 | -$164.72 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 544 | 358 | +$21.95 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 398 | 264 | +$3.62 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 534 | 355 | +$21.62 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 391 | 264 | +$8.55 | -$19.81 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 496 | 350 | +$39.89 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 364 | 259 | +$21.77 | -$12.52 | -$1.62 |
