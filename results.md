# Paper results

Updated 2026-12-23 14:01 UTC. 3621 windows traded. No real money.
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
| 5m underdog, 2 min left, 25-40c | 219 | 66 | +$4.75 | 139 | -$6.44 |  | +$3.71 | +$32.35 |
| 5m volatility gap 3 sigma, 4 min left | 59 | 56 | +$3.97 | 45 | +$3.32 |  | +$19.89 | +$22.36 |
| 15m momentum, 11 min left | 689 | 427 | +$15.00 | 576 | -$2.16 |  | +$25.83 | +$40.75 |
| 15m fade, 1 min left | 70 | 30 | -$27.83 | 51 | -$29.92 |  | -$53.54 | -$80.36 |
| 15m BTC-only model, 2 min left, 12c edge | 152 | 41 | -$25.59 | 113 | -$31.25 |  | -$47.09 | -$63.46 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 333 | 299 | +$15.26 | 261 | +$10.02 |  | +$56.40 | +$74.92 |
| 5m buy the 15c dip, sell +10% | 2470 | 1803 | -$266.65 | 2106 | -$369.21 |  | -$754.93 | -$1140.87 |
| JUMP, sell when bid beats model [Up] | 931 | 624 | -$26.68 | 649 | -$29.03 | -$73.81 | -$82.68 | -$114.57 |
| JUMP, sell when bid beats model [No] | 968 | 614 | +$3.61 | 698 | -$11.16 | +$19.75 | +$19.45 | +$25.36 |
| JUMP, sell when bid beats model [Both] | 1637 | 1081 | -$23.68 | 1208 | -$29.59 | -$55.08 | -$87.28 | -$101.28 |
| JUMP, sell +50% / -50% [Up] | 931 | 658 | -$16.13 | 649 | -$29.52 | -$63.34 | -$21.32 | -$55.52 |
| JUMP, sell +50% / -50% [No] | 968 | 717 | +$6.51 | 698 | -$4.90 | +$20.05 | +$40.98 | +$37.27 |
| JUMP, sell +50% / -50% [Both] | 1637 | 1201 | -$6.56 | 1208 | -$24.85 | -$42.10 | +$26.91 | -$18.63 |
| JUMP, hold to end [Up] | 937 | 721 | -$43.07 | 654 | -$42.05 | -$129.21 | -$168.10 | -$199.82 |
| JUMP, hold to end [No] | 974 | 787 | +$5.92 | 701 | +$0.40 | +$42.60 | +$59.31 | +$25.83 |
| JUMP, hold to end [Both] | 1646 | 1322 | -$23.50 | 1215 | -$31.87 | -$68.13 | -$48.21 | -$103.86 |
| JUMP any second, sell when bid beats model [Up] | 1791 | 971 | -$37.64 | 1782 | -$76.51 | -$65.88 | -$86.03 | -$123.07 |
| JUMP any second, sell when bid beats model [No] | 1781 | 819 | -$17.64 | 1771 | -$62.26 | -$3.22 | -$54.02 | -$51.46 |
| JUMP any second, sell when bid beats model [Both] | 2562 | 1387 | -$45.07 | 2551 | -$91.01 | -$44.71 | -$142.48 | -$169.78 |
| stream copy: lock at 92%+ | 2299 | 2122 | -$13.53 | 2287 | -$17.47 |  | -$43.40 | -$62.85 |
| stream copy: 92%+ or call at 1:00 | 2693 | 2401 | -$26.14 | 2670 | -$29.03 |  | -$65.42 | -$111.63 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 527 | 493 | +$0.35 | 422 | +$0.17 |  | -$10.39 | -$0.62 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 525 | 376 | +$1.66 | 420 | +$1.94 |  | -$4.60 | +$4.11 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 525 | 434 | +$2.35 | 420 | +$0.42 |  | +$5.21 | +$9.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 525 | 488 | -$0.30 | 420 | -$0.78 |  | -$15.00 | -$4.33 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 525 | 452 | +$5.93 | 420 | +$2.64 |  | +$18.79 | +$26.66 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 525 | 473 | +$2.85 | 420 | +$1.02 |  | +$2.88 | +$12.21 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 525 | 491 | +$0.74 | 420 | +$0.43 |  | -$8.85 | +$1.29 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 525 | 376 | +$1.62 | 420 | +$1.94 |  | -$4.76 | +$3.94 |
| SL 5m, 3 min left, fav 90-97c, no stop | 411 | 393 | +$11.70 | 358 | +$11.35 |  | +$51.52 | +$56.61 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 407 | 285 | +$2.18 | 356 | +$1.98 |  | +$4.19 | +$8.45 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 407 | 336 | +$5.15 | 356 | +$4.32 |  | +$11.45 | +$22.39 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 407 | 386 | +$10.46 | 356 | +$11.24 |  | +$47.26 | +$50.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 407 | 328 | +$5.70 | 356 | +$5.29 |  | +$18.13 | +$25.41 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 407 | 365 | +$7.50 | 356 | +$8.35 |  | +$21.31 | +$34.02 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 407 | 388 | +$11.26 | 356 | +$10.83 |  | +$48.50 | +$54.31 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 407 | 285 | +$2.18 | 356 | +$1.98 |  | +$4.19 | +$8.45 |
| SL 15m, 3 min left, fav 90-97c, no stop | 151 | 139 | -$2.03 | 128 | -$2.60 |  | -$13.78 | -$10.83 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 151 | 104 | +$0.77 | 128 | -$0.10 |  | -$0.18 | +$1.03 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 151 | 121 | -$0.04 | 128 | -$1.33 |  | -$0.22 | -$1.57 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 151 | 139 | +$0.34 | 128 | -$0.34 |  | -$2.19 | +$0.98 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 151 | 118 | -$0.81 | 128 | -$1.79 |  | -$7.23 | -$6.56 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 151 | 129 | -$1.99 | 128 | -$2.62 |  | -$8.44 | -$10.75 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 151 | 139 | -$0.95 | 128 | -$1.61 |  | -$8.35 | -$5.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 151 | 104 | +$0.77 | 128 | -$0.10 |  | -$0.18 | +$1.03 |
| SL 15m, 5 min left, fav 90-97c, no stop | 170 | 162 | +$3.39 | 155 | +$3.06 |  | +$10.03 | +$15.58 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 169 | 118 | +$1.76 | 154 | +$0.56 |  | +$5.05 | +$7.15 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 169 | 140 | +$2.06 | 154 | +$1.59 |  | +$5.61 | +$10.90 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 169 | 158 | +$2.86 | 154 | +$2.41 |  | +$6.69 | +$12.76 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 169 | 134 | +$1.83 | 154 | +$1.54 |  | +$3.86 | +$7.95 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 169 | 152 | +$3.24 | 154 | +$2.49 |  | +$10.54 | +$14.78 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 169 | 158 | +$2.72 | 154 | +$1.94 |  | +$5.90 | +$12.06 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 169 | 118 | +$1.76 | 154 | +$0.56 |  | +$5.05 | +$7.15 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5279 | 2570 | -$466.02 |
| rest: favorite 70-90c | 2911 | 2048 | -$176.38 |
| rest: 3c under model | 5168 | 2458 | -$466.83 |
| rest: 15m at best bid | 1812 | 905 | -$81.38 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 22399 | $108620.80 | -$8440.80 | 93560 | 101c |
| pair bot: bid and 2c under | 37282 | $184715.60 | -$14375.60 | 161600 | 103c |
| pair bot: tight balance | 18364 | $92765.30 | -$6795.30 | 81580 | 104c |
| pair bot: all window, no balancing | 117435 | $507817.90 | -$45247.90 | 448490 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 16 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.35 | 199 | +$3.02 | 159 | +$8.33 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.24 | 198 | +$2.65 | 158 | +$8.59 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.83 | 198 | +$2.45 | 158 | +$8.38 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.02 | 148 | +$5.25 | 113 | +$4.77 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.35 | 198 | +$1.19 | 158 | +$7.16 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$5.29 | 198 | +$1.48 | 158 | +$3.81 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$4.32 | 198 | +$1.22 | 158 | +$3.11 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.32 | 22 | +$1.60 | 23 | +$1.72 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$3.06 | 75 | -$0.03 | 80 | +$3.09 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.64 | 195 | +$3.31 | 225 | -$0.67 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.49 | 74 | +$0.64 | 80 | +$1.85 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.41 | 74 | -$0.49 | 80 | +$2.91 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.98 | 198 | +$0.66 | 158 | +$1.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.98 | 198 | +$0.66 | 158 | +$1.32 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.94 | 74 | -$0.62 | 80 | +$2.56 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.94 | 195 | +$1.52 | 225 | +$0.41 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.94 | 195 | +$1.52 | 225 | +$0.41 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.81 | 23 | -$0.29 | 15 | +$2.11 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.59 | 74 | -$0.28 | 80 | +$1.87 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.54 | 74 | +$0.07 | 80 | +$1.47 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.02 | 195 | +$2.53 | 225 | -$1.50 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.76 | 36 | +$2.99 | 39 | -$2.23 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.56 | 74 | +$0.06 | 80 | +$0.50 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.56 | 74 | +$0.06 | 80 | +$0.50 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.43 | 195 | -$0.19 | 225 | +$0.62 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.42 | 195 | +$0.88 | 225 | -$0.46 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.40 | 336 | -$0.54 | 365 | +$0.94 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$0.17 | 195 | -$0.54 | 227 | +$0.71 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.10 | 55 | +$0.56 | 73 | -$0.66 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.10 | 55 | +$0.56 | 73 | -$0.66 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.34 | 55 | +$0.24 | 73 | -$0.57 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.78 | 195 | +$0.09 | 225 | -$0.87 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 30 | +$2.41 | 24 | -$3.50 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.33 | 55 | -$0.60 | 73 | -$0.73 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.61 | 55 | -$0.00 | 73 | -$1.61 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.79 | 55 | -$1.06 | 73 | -$0.73 | losing |
| 15m momentum, 11 min left | -$2.16 | 290 | -$3.65 | 286 | +$1.48 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.60 | 55 | -$0.19 | 73 | -$2.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.62 | 55 | -$0.75 | 73 | -$1.87 | losing |
| JUMP, sell +50% / -50% [No] | -$4.90 | 335 | -$8.80 | 363 | +$3.91 | losing |
| 5m underdog, 2 min left, 25-40c | -$6.44 | 73 | +$6.89 | 66 | -$13.33 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.11 | 57 | -$3.74 | 65 | -$4.37 | losing |
| JUMP, sell when bid beats model [No] | -$11.16 | 335 | -$3.93 | 363 | -$7.24 | losing |
| stream copy: lock at 92%+ | -$17.47 | 1166 | -$14.28 | 1121 | -$3.18 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.85 | 587 | -$26.46 | 621 | +$1.61 | losing |
| JUMP, sell when bid beats model [Up] | -$29.03 | 326 | -$24.35 | 323 | -$4.68 | losing |
| stream copy: 92%+ or call at 1:00 | -$29.03 | 1341 | -$17.01 | 1329 | -$12.02 | losing |
| JUMP, sell +50% / -50% [Up] | -$29.52 | 326 | -$24.06 | 323 | -$5.46 | losing |
| JUMP, sell when bid beats model [Both] | -$29.59 | 587 | -$20.47 | 621 | -$9.12 | losing |
| 15m fade, 1 min left | -$29.92 | 21 | -$14.10 | 30 | -$15.82 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$31.25 | 51 | -$22.28 | 62 | -$8.97 | losing |
| JUMP, hold to end [Both] | -$31.87 | 588 | -$19.79 | 627 | -$12.08 | losing |
| JUMP, hold to end [Up] | -$42.05 | 326 | -$26.23 | 328 | -$15.82 | losing |
| JUMP any second, sell when bid beats model [No] | -$62.26 | 895 | -$22.17 | 876 | -$40.09 | losing |
| JUMP any second, sell when bid beats model [Up] | -$76.51 | 896 | -$48.89 | 886 | -$27.61 | losing |
| JUMP any second, sell when bid beats model [Both] | -$91.01 | 1278 | -$46.85 | 1273 | -$44.15 | losing |
| 5m buy the 15c dip, sell +10% | -$369.21 | 1052 | -$205.96 | 1054 | -$163.25 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 533 | 353 | +$22.98 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 391 | 261 | +$4.69 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 523 | 350 | +$22.65 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 384 | 261 | +$9.62 | -$18.53 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 485 | 345 | +$40.92 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 357 | 256 | +$22.84 | -$12.52 | -$1.62 |
