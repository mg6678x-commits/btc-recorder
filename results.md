# Paper results

Updated 2026-12-20 21:40 UTC. 2617 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 66 | 63 | +$2.38 | 52 | +$1.06 |  | +$9.56 | +$10.61 |
| 15m, 3 min left, 90-95c, BTC $50+ | 51 | 48 | +$1.04 | 38 | -$0.20 |  | +$8.18 | +$4.12 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 44 | 41 | +$2.11 | 31 | +$0.72 |  | +$8.35 | +$8.95 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 112 | 76 | +$1.36 | 76 | -$0.28 |  | -$4.59 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 152 | 48 | +$13.47 | 92 | +$7.08 |  | +$18.44 | +$44.51 |
| 5m volatility gap 3 sigma, 4 min left | 44 | 42 | +$2.68 | 33 | +$2.71 |  | +$14.83 | +$15.99 |
| 15m momentum, 11 min left | 503 | 303 | +$0.43 | 420 | -$15.04 |  | +$10.75 | -$8.47 |
| 15m fade, 1 min left | 51 | 20 | -$21.15 | 39 | -$25.44 |  | -$37.12 | -$51.59 |
| 15m BTC-only model, 2 min left, 12c edge | 109 | 27 | -$22.57 | 77 | -$30.58 |  | -$34.90 | -$46.20 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 262 | 235 | +$11.52 | 202 | +$6.81 |  | +$43.02 | +$57.07 |
| 5m buy the 15c dip, sell +10% | 1783 | 1288 | -$219.91 | 1530 | -$274.74 |  | -$625.08 | -$932.48 |
| JUMP, sell when bid beats model [Up] | 671 | 432 | -$32.07 | 477 | -$27.75 | -$94.62 | -$81.27 | -$126.98 |
| JUMP, sell when bid beats model [No] | 711 | 455 | +$8.00 | 508 | -$3.83 | +$26.83 | +$22.96 | +$44.59 |
| JUMP, sell when bid beats model [Both] | 1180 | 770 | -$20.23 | 876 | -$21.71 | -$56.56 | -$78.53 | -$80.40 |
| JUMP, sell +50% / -50% [Up] | 671 | 459 | -$21.48 | 477 | -$25.89 | -$75.99 | -$33.56 | -$76.41 |
| JUMP, sell +50% / -50% [No] | 711 | 525 | +$3.02 | 508 | -$2.93 | +$10.57 | +$24.50 | +$14.65 |
| JUMP, sell +50% / -50% [Both] | 1180 | 854 | -$12.23 | 876 | -$19.40 | -$54.19 | -$5.35 | -$45.52 |
| JUMP, hold to end [Up] | 675 | 510 | -$39.06 | 480 | -$32.23 | -$125.05 | -$123.10 | -$170.38 |
| JUMP, hold to end [No] | 714 | 574 | -$0.93 | 510 | -$2.66 | +$32.11 | +$22.06 | -$11.11 |
| JUMP, hold to end [Both] | 1185 | 946 | -$21.19 | 880 | -$23.88 | -$55.73 | -$53.40 | -$94.81 |
| JUMP any second, sell when bid beats model [Up] | 1301 | 691 | -$45.76 | 1294 | -$71.66 | -$78.56 | -$116.71 | -$179.94 |
| JUMP any second, sell when bid beats model [No] | 1288 | 604 | +$0.58 | 1281 | -$34.57 | +$15.11 | -$16.71 | -$3.67 |
| JUMP any second, sell when bid beats model [Both] | 1848 | 1004 | -$38.29 | 1840 | -$72.56 | -$44.12 | -$132.53 | -$158.16 |
| stream copy: lock at 92%+ | 1662 | 1535 | -$8.75 | 1653 | -$12.16 |  | -$24.96 | -$40.58 |
| stream copy: 92%+ or call at 1:00 | 1945 | 1734 | -$15.45 | 1928 | -$18.73 |  | -$24.80 | -$62.59 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 366 | 346 | +$4.02 | 292 | +$1.97 |  | +$14.16 | +$18.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 365 | 262 | +$1.24 | 291 | +$1.23 |  | -$4.42 | +$2.11 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 365 | 306 | +$3.18 | 291 | +$0.96 |  | +$9.53 | +$13.80 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 365 | 343 | +$3.43 | 291 | +$1.51 |  | +$9.08 | +$15.47 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 365 | 319 | +$6.13 | 291 | +$3.55 |  | +$22.79 | +$28.65 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 365 | 337 | +$6.54 | 291 | +$3.24 |  | +$21.62 | +$30.57 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 365 | 345 | +$4.45 | 291 | +$2.31 |  | +$15.96 | +$20.91 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 365 | 262 | +$1.20 | 291 | +$1.23 |  | -$4.58 | +$1.94 |
| SL 5m, 3 min left, fav 90-97c, no stop | 315 | 300 | +$7.56 | 275 | +$8.16 |  | +$33.58 | +$36.20 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 311 | 212 | +$0.28 | 273 | +$0.99 |  | -$0.73 | +$0.48 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 311 | 252 | +$2.34 | 273 | +$2.19 |  | -$1.23 | +$8.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 311 | 293 | +$6.05 | 273 | +$7.88 |  | +$27.96 | +$29.14 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 311 | 245 | +$2.13 | 273 | +$2.44 |  | +$3.76 | +$8.30 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 311 | 275 | +$3.06 | 273 | +$4.45 |  | +$3.24 | +$12.34 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 311 | 295 | +$7.12 | 273 | +$7.65 |  | +$30.55 | +$33.90 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 311 | 212 | +$0.28 | 273 | +$0.99 |  | -$0.73 | +$0.48 |
| SL 15m, 3 min left, fav 90-97c, no stop | 104 | 97 | +$0.09 | 88 | -$1.30 |  | -$4.38 | -$0.78 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 104 | 75 | +$1.42 | 88 | +$0.71 |  | +$2.91 | +$4.92 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 104 | 87 | +$1.62 | 88 | +$0.17 |  | +$5.91 | +$7.17 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 104 | 97 | +$1.26 | 88 | -$0.19 |  | +$1.47 | +$5.08 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 104 | 83 | +$1.00 | 88 | -$0.23 |  | +$1.11 | +$3.29 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 104 | 91 | +$0.44 | 88 | -$0.40 |  | +$2.67 | +$1.59 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 104 | 97 | +$0.45 | 88 | -$1.05 |  | -$2.56 | +$1.04 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 104 | 75 | +$1.42 | 88 | +$0.71 |  | +$2.91 | +$4.92 |
| SL 15m, 5 min left, fav 90-97c, no stop | 119 | 113 | +$2.18 | 109 | +$1.30 |  | +$5.20 | +$9.61 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 118 | 80 | +$1.00 | 108 | +$0.65 |  | +$4.01 | +$3.81 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 118 | 96 | +$1.71 | 108 | +$1.46 |  | +$5.95 | +$9.17 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 118 | 110 | +$1.78 | 108 | +$0.84 |  | +$2.56 | +$7.49 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 118 | 91 | +$2.32 | 108 | +$1.44 |  | +$7.69 | +$10.48 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 118 | 106 | +$2.99 | 108 | +$2.16 |  | +$9.24 | +$13.21 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 118 | 110 | +$1.73 | 108 | +$0.71 |  | +$2.21 | +$7.23 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 118 | 80 | +$1.00 | 108 | +$0.65 |  | +$4.01 | +$3.81 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3802 | 1843 | -$386.33 |
| rest: favorite 70-90c | 2104 | 1484 | -$123.73 |
| rest: 3c under model | 3719 | 1760 | -$381.00 |
| rest: 15m at best bid | 1308 | 653 | -$59.28 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 16029 | $77646.10 | -$6296.10 | 66780 | 101c |
| pair bot: bid and 2c under | 26603 | $131725.40 | -$10555.40 | 114950 | 103c |
| pair bot: tight balance | 13127 | $66311.70 | -$4941.70 | 58210 | 104c |
| pair bot: all window, no balancing | 84276 | $364392.70 | -$32432.70 | 321190 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 11 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$8.16 | 143 | -$0.03 | 132 | +$8.19 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.88 | 143 | -$0.75 | 130 | +$8.63 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.65 | 143 | -$0.55 | 130 | +$8.21 | watch: only one half is positive |
| 5m underdog, 2 min left, 25-40c | +$7.08 | 56 | +$10.15 | 36 | -$3.07 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.81 | 106 | +$4.73 | 96 | +$2.08 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$4.45 | 143 | -$1.21 | 130 | +$5.66 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.55 | 141 | +$0.74 | 150 | +$2.81 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.24 | 141 | +$0.28 | 150 | +$2.96 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.71 | 14 | +$0.69 | 19 | +$2.02 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.44 | 143 | +$0.86 | 130 | +$1.58 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.31 | 141 | -$2.25 | 150 | +$4.56 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.19 | 143 | +$0.04 | 130 | +$2.15 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.16 | 56 | +$0.11 | 52 | +$2.05 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.97 | 141 | -$2.61 | 151 | +$4.58 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.51 | 141 | -$1.98 | 150 | +$3.49 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.46 | 56 | -$0.48 | 52 | +$1.94 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.44 | 56 | -$0.30 | 52 | +$1.74 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$1.30 | 57 | -$0.13 | 52 | +$1.43 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.23 | 141 | +$0.29 | 150 | +$0.93 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.23 | 141 | +$0.29 | 150 | +$0.93 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.06 | 29 | +$2.44 | 23 | -$1.38 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.99 | 143 | +$0.94 | 130 | +$0.06 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.99 | 143 | +$0.94 | 130 | +$0.06 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.96 | 141 | -$0.50 | 150 | +$1.46 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$0.84 | 56 | -$0.59 | 52 | +$1.43 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.72 | 18 | +$1.36 | 13 | -$0.65 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.71 | 56 | -$0.72 | 52 | +$1.43 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.71 | 38 | +$0.81 | 50 | -$0.11 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.71 | 38 | +$0.81 | 50 | -$0.11 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.65 | 56 | -$0.54 | 52 | +$1.19 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.65 | 56 | -$0.54 | 52 | +$1.19 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.17 | 38 | +$0.47 | 50 | -$0.30 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.19 | 38 | +$2.01 | 50 | -$2.20 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.20 | 24 | +$1.97 | 14 | -$2.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.23 | 38 | +$0.71 | 50 | -$0.93 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.28 | 48 | -$0.78 | 28 | +$0.49 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.40 | 38 | +$1.08 | 50 | -$1.49 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.05 | 38 | +$1.94 | 50 | -$2.99 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.30 | 38 | +$1.90 | 50 | -$3.20 | losing |
| JUMP, hold to end [No] | -$2.66 | 243 | +$0.90 | 267 | -$3.56 | losing |
| JUMP, sell +50% / -50% [No] | -$2.93 | 242 | -$3.45 | 266 | +$0.52 | losing |
| JUMP, sell when bid beats model [No] | -$3.83 | 242 | -$3.17 | 266 | -$0.66 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$12.16 | 842 | -$13.73 | 811 | +$1.57 | losing |
| 15m momentum, 11 min left | -$15.04 | 203 | -$2.46 | 217 | -$12.58 | losing |
| stream copy: 92%+ or call at 1:00 | -$18.73 | 962 | -$16.65 | 966 | -$2.08 | losing |
| JUMP, sell +50% / -50% [Both] | -$19.40 | 418 | -$16.87 | 458 | -$2.54 | losing |
| JUMP, sell when bid beats model [Both] | -$21.71 | 418 | -$12.45 | 458 | -$9.26 | losing |
| JUMP, hold to end [Both] | -$23.88 | 419 | -$15.24 | 461 | -$8.64 | losing |
| 15m fade, 1 min left | -$25.44 | 15 | -$10.04 | 24 | -$15.40 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.89 | 231 | -$19.31 | 246 | -$6.57 | losing |
| JUMP, sell when bid beats model [Up] | -$27.75 | 231 | -$16.28 | 246 | -$11.47 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$30.58 | 40 | -$22.24 | 37 | -$8.34 | losing |
| JUMP, hold to end [Up] | -$32.23 | 231 | -$21.94 | 249 | -$10.29 | losing |
| JUMP any second, sell when bid beats model [No] | -$34.57 | 644 | -$11.38 | 637 | -$23.19 | losing |
| JUMP any second, sell when bid beats model [Up] | -$71.66 | 637 | -$39.01 | 657 | -$32.65 | losing |
| JUMP any second, sell when bid beats model [Both] | -$72.56 | 913 | -$34.55 | 927 | -$38.00 | losing |
| 5m buy the 15c dip, sell +10% | -$274.74 | 761 | -$157.13 | 769 | -$117.61 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 397 | 273 | +$28.30 | -$16.54 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 287 | 200 | +$15.34 | -$12.33 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 392 | 272 | +$28.26 | -$13.18 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 282 | 201 | +$21.88 | -$9.20 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 369 | 269 | +$37.83 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 269 | 198 | +$25.80 | -$12.23 | -$1.62 |
