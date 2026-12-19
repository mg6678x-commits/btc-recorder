# Paper results

Updated 2026-12-19 13:30 UTC. 2105 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 6 | 0 | -$6.12 | 4 | -$4.27 |  | -$6.12 | -$6.12 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 51 | 50 | +$3.30 | 40 | +$2.25 |  | +$15.52 | +$15.52 |
| 15m, 3 min left, 90-95c, BTC $50+ | 45 | 44 | +$2.73 | 34 | +$1.67 |  | +$12.77 | +$12.77 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 43 | 40 | +$1.93 | 30 | +$0.54 |  | +$7.48 | +$8.08 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 99 | 66 | -$0.17 | 65 | -$2.24 |  | -$4.55 | -$1.84 |
| 5m underdog, 2 min left, 25-40c | 133 | 44 | +$18.20 | 79 | +$8.43 |  | +$24.54 | +$49.91 |
| 5m volatility gap 3 sigma, 4 min left | 37 | 36 | +$2.95 | 28 | +$2.07 |  | +$17.59 | +$17.59 |
| 15m momentum, 11 min left | 411 | 245 | +$1.10 | 337 | -$11.41 |  | +$19.61 | -$1.21 |
| 15m fade, 1 min left | 37 | 14 | -$14.32 | 29 | -$21.35 |  | -$25.27 | -$37.71 |
| 15m BTC-only model, 2 min left, 12c edge | 86 | 24 | -$9.14 | 62 | -$18.37 |  | -$19.44 | -$30.75 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 224 | 202 | +$10.36 | 175 | +$6.15 |  | +$42.01 | +$52.15 |
| 5m buy the 15c dip, sell +10% | 1423 | 1026 | -$182.79 | 1213 | -$223.02 |  | -$511.67 | -$761.79 |
| JUMP, sell when bid beats model [Up] | 539 | 341 | -$32.91 | 383 | -$27.63 | -$95.37 | -$87.22 | -$133.16 |
| JUMP, sell when bid beats model [No] | 558 | 361 | +$11.46 | 392 | -$0.68 | +$31.12 | +$31.97 | +$52.97 |
| JUMP, sell when bid beats model [Both] | 931 | 605 | -$19.10 | 689 | -$21.57 | -$60.18 | -$76.88 | -$76.59 |
| JUMP, sell +50% / -50% [Up] | 539 | 362 | -$24.50 | 383 | -$27.37 | -$81.78 | -$55.71 | -$94.67 |
| JUMP, sell +50% / -50% [No] | 558 | 411 | -$0.32 | 392 | -$6.02 | +$9.46 | +$15.57 | +$4.03 |
| JUMP, sell +50% / -50% [Both] | 931 | 667 | -$19.45 | 689 | -$24.63 | -$67.14 | -$44.95 | -$86.85 |
| JUMP, hold to end [Up] | 540 | 400 | -$44.40 | 383 | -$35.13 | -$127.00 | -$139.00 | -$193.96 |
| JUMP, hold to end [No] | 559 | 453 | +$2.30 | 393 | -$0.79 | +$32.75 | +$41.87 | +$9.29 |
| JUMP, hold to end [Both] | 933 | 740 | -$27.32 | 690 | -$26.41 | -$74.16 | -$73.01 | -$130.87 |
| JUMP any second, sell when bid beats model [Up] | 1047 | 560 | -$36.32 | 1040 | -$54.22 | -$64.82 | -$100.65 | -$145.86 |
| JUMP any second, sell when bid beats model [No] | 1030 | 491 | +$7.79 | 1027 | -$20.20 | +$21.00 | +$4.56 | +$19.09 |
| JUMP any second, sell when bid beats model [Both] | 1483 | 817 | -$25.26 | 1477 | -$49.49 | -$30.82 | -$106.76 | -$103.05 |
| stream copy: lock at 92%+ | 1354 | 1247 | -$9.65 | 1348 | -$12.21 |  | -$30.96 | -$46.43 |
| stream copy: 92%+ or call at 1:00 | 1562 | 1397 | -$10.48 | 1549 | -$10.93 |  | -$13.21 | -$42.32 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 290 | 274 | +$3.04 | 232 | +$1.01 |  | +$12.23 | +$14.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 289 | 206 | +$1.83 | 231 | +$1.25 |  | +$1.63 | +$5.96 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 289 | 243 | +$3.62 | 231 | +$1.29 |  | +$15.60 | +$16.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 289 | 273 | +$3.65 | 231 | +$1.60 |  | +$14.97 | +$17.15 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 289 | 255 | +$6.55 | 231 | +$3.91 |  | +$26.76 | +$31.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 289 | 269 | +$6.80 | 231 | +$3.81 |  | +$26.88 | +$32.26 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 289 | 273 | +$3.46 | 231 | +$1.32 |  | +$13.93 | +$16.19 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 289 | 206 | +$1.83 | 231 | +$1.25 |  | +$1.63 | +$5.96 |
| SL 5m, 3 min left, fav 90-97c, no stop | 267 | 253 | +$4.94 | 233 | +$5.93 |  | +$21.30 | +$23.20 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 264 | 175 | -$0.51 | 232 | +$0.32 |  | -$2.96 | -$2.79 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 264 | 211 | +$1.23 | 232 | +$1.56 |  | -$4.42 | +$3.76 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 264 | 247 | +$3.30 | 232 | +$5.56 |  | +$15.03 | +$15.48 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 264 | 204 | +$0.86 | 232 | +$1.48 |  | -$0.06 | +$2.44 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 264 | 229 | +$0.19 | 232 | +$2.08 |  | -$9.81 | -$1.92 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 264 | 249 | +$4.43 | 232 | +$5.37 |  | +$17.95 | +$20.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 264 | 175 | -$0.51 | 232 | +$0.32 |  | -$2.96 | -$2.79 |
| SL 15m, 3 min left, fav 90-97c, no stop | 79 | 74 | +$0.49 | 67 | -$0.58 |  | -$0.69 | +$1.37 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 79 | 58 | +$1.31 | 67 | +$0.61 |  | +$2.86 | +$4.81 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 79 | 65 | +$0.96 | 67 | -$0.17 |  | +$3.86 | +$4.11 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 79 | 74 | +$1.00 | 67 | -$0.01 |  | +$1.86 | +$3.92 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 79 | 62 | +$0.64 | 67 | -$0.56 |  | +$1.73 | +$1.84 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 79 | 68 | +$0.25 | 67 | -$0.44 |  | +$3.40 | +$0.78 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 79 | 74 | +$0.86 | 67 | -$0.32 |  | +$1.14 | +$3.20 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 79 | 58 | +$1.31 | 67 | +$0.61 |  | +$2.86 | +$4.81 |
| SL 15m, 5 min left, fav 90-97c, no stop | 97 | 91 | +$0.68 | 90 | -$0.02 |  | -$2.29 | +$2.12 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 96 | 62 | +$0.28 | 89 | -$0.01 |  | +$1.51 | +$0.35 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 96 | 75 | +$0.49 | 89 | +$0.14 |  | +$0.45 | +$3.12 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 96 | 88 | +$0.29 | 89 | -$0.48 |  | -$4.93 | +$0.00 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 96 | 71 | +$1.23 | 89 | +$0.45 |  | +$3.43 | +$5.13 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 96 | 84 | +$1.49 | 89 | +$0.84 |  | +$1.75 | +$5.72 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 96 | 88 | +$0.23 | 89 | -$0.61 |  | -$5.28 | -$0.26 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 96 | 62 | +$0.28 | 89 | -$0.01 |  | +$1.51 | +$0.35 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3053 | 1478 | -$333.95 |
| rest: favorite 70-90c | 1679 | 1196 | -$83.05 |
| rest: 3c under model | 2992 | 1417 | -$338.19 |
| rest: 15m at best bid | 1052 | 525 | -$48.86 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 12896 | $62414.30 | -$4874.30 | 53820 | 101c |
| pair bot: bid and 2c under | 21441 | $105905.70 | -$8145.70 | 92750 | 102c |
| pair bot: tight balance | 10541 | $53133.80 | -$3763.80 | 46730 | 104c |
| pair bot: all window, no balancing | 67589 | $292179.10 | -$25089.10 | 258430 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 17 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$8.43 | 45 | +$4.29 | 34 | +$4.14 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.15 | 83 | +$3.48 | 92 | +$2.67 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$5.93 | 116 | +$1.27 | 117 | +$4.66 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$5.56 | 116 | +$0.55 | 116 | +$5.02 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.37 | 116 | +$0.75 | 116 | +$4.62 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.91 | 108 | +$0.34 | 123 | +$3.57 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.81 | 108 | +$0.28 | 123 | +$3.53 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.25 | 25 | +$2.15 | 15 | +$0.10 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$2.08 | 116 | +$0.52 | 116 | +$1.56 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.07 | 11 | +$0.22 | 17 | +$1.86 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.67 | 20 | +$1.67 | 14 | -$0.00 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.60 | 108 | -$2.36 | 123 | +$3.96 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.56 | 116 | +$1.01 | 116 | +$0.55 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.48 | 116 | +$0.93 | 116 | +$0.55 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.32 | 108 | -$2.64 | 123 | +$3.96 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.29 | 108 | +$0.51 | 123 | +$0.78 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.25 | 108 | +$0.73 | 123 | +$0.52 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.25 | 108 | +$0.73 | 123 | +$0.52 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.01 | 108 | -$2.99 | 124 | +$4.00 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.84 | 48 | +$0.11 | 41 | +$0.73 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.61 | 34 | +$0.52 | 33 | +$0.09 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.61 | 34 | +$0.52 | 33 | +$0.09 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.54 | 11 | +$0.60 | 19 | -$0.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$0.45 | 48 | -$0.31 | 41 | +$0.76 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.32 | 116 | +$1.42 | 116 | -$1.10 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.32 | 116 | +$1.42 | 116 | -$1.10 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$0.14 | 48 | -$0.72 | 41 | +$0.86 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.01 | 48 | -$0.32 | 41 | +$0.31 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.01 | 48 | -$0.32 | 41 | +$0.31 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.01 | 34 | +$1.72 | 33 | -$1.73 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.02 | 49 | -$0.70 | 41 | +$0.69 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.17 | 34 | +$0.17 | 33 | -$0.34 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.32 | 34 | +$1.65 | 33 | -$1.98 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.44 | 34 | +$0.79 | 33 | -$1.22 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.48 | 48 | -$0.53 | 41 | +$0.05 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.56 | 34 | +$0.41 | 33 | -$0.98 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.58 | 34 | +$1.61 | 33 | -$2.19 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.61 | 48 | -$0.54 | 41 | -$0.07 | losing |
| JUMP, sell when bid beats model [No] | -$0.68 | 194 | -$2.09 | 198 | +$1.41 | losing |
| JUMP, hold to end [No] | -$0.79 | 195 | -$1.42 | 198 | +$0.63 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.24 | 36 | -$2.51 | 29 | +$0.26 | losing |
| near close underdog 5m | -$4.27 | 4 | -$4.27 | 0 | +$0.00 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$6.02 | 194 | -$1.92 | 198 | -$4.10 | losing |
| stream copy: 92%+ or call at 1:00 | -$10.93 | 767 | -$16.82 | 782 | +$5.89 | losing |
| 15m momentum, 11 min left | -$11.41 | 163 | +$6.73 | 174 | -$18.14 | losing |
| stream copy: lock at 92%+ | -$12.21 | 676 | -$12.65 | 672 | +$0.43 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$18.37 | 27 | -$10.70 | 35 | -$7.67 | losing |
| JUMP any second, sell when bid beats model [No] | -$20.20 | 527 | -$8.99 | 500 | -$11.21 | losing |
| 15m fade, 1 min left | -$21.35 | 11 | -$5.79 | 18 | -$15.56 | unproven: under 30 trades |
| JUMP, sell when bid beats model [Both] | -$21.57 | 337 | -$6.59 | 352 | -$14.98 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.63 | 337 | -$8.97 | 352 | -$15.66 | losing |
| JUMP, hold to end [Both] | -$26.41 | 338 | -$5.44 | 352 | -$20.97 | losing |
| JUMP, sell +50% / -50% [Up] | -$27.37 | 183 | -$13.15 | 200 | -$14.22 | losing |
| JUMP, sell when bid beats model [Up] | -$27.63 | 183 | -$9.48 | 200 | -$18.15 | losing |
| JUMP, hold to end [Up] | -$35.13 | 183 | -$10.22 | 200 | -$24.91 | losing |
| JUMP any second, sell when bid beats model [Both] | -$49.49 | 735 | -$22.65 | 742 | -$26.85 | losing |
| JUMP any second, sell when bid beats model [Up] | -$54.22 | 502 | -$32.05 | 538 | -$22.17 | losing |
| 5m buy the 15c dip, sell +10% | -$223.02 | 606 | -$123.47 | 607 | -$99.55 | losing |
