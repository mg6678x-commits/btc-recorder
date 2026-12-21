# Paper results

Updated 2026-12-21 03:42 UTC. 2713 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 69 | 66 | +$2.59 | 54 | +$1.23 |  | +$10.56 | +$11.67 |
| 15m, 3 min left, 90-95c, BTC $50+ | 54 | 51 | +$1.25 | 40 | -$0.03 |  | +$8.80 | +$5.18 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 44 | 41 | +$2.11 | 31 | +$0.72 |  | +$8.35 | +$8.95 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 112 | 76 | +$1.36 | 76 | -$0.28 |  | -$4.59 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 162 | 49 | +$6.55 | 98 | +$0.78 |  | +$10.51 | +$36.58 |
| 5m volatility gap 3 sigma, 4 min left | 48 | 46 | +$3.23 | 37 | +$3.27 |  | +$17.43 | +$18.74 |
| 15m momentum, 11 min left | 521 | 317 | +$3.14 | 435 | -$13.03 |  | +$10.39 | +$1.85 |
| 15m fade, 1 min left | 53 | 22 | -$20.58 | 39 | -$25.44 |  | -$35.44 | -$49.92 |
| 15m BTC-only model, 2 min left, 12c edge | 116 | 30 | -$24.23 | 85 | -$33.35 |  | -$37.93 | -$50.26 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 268 | 239 | +$10.65 | 207 | +$5.81 |  | +$39.70 | +$52.42 |
| 5m buy the 15c dip, sell +10% | 1850 | 1334 | -$228.41 | 1585 | -$283.98 |  | -$622.37 | -$948.27 |
| JUMP, sell when bid beats model [Up] | 696 | 451 | -$31.84 | 495 | -$26.90 | -$87.46 | -$86.67 | -$126.60 |
| JUMP, sell when bid beats model [No] | 736 | 467 | +$6.49 | 524 | -$3.90 | +$23.12 | +$18.12 | +$36.54 |
| JUMP, sell when bid beats model [Both] | 1226 | 799 | -$20.71 | 908 | -$20.45 | -$54.36 | -$81.22 | -$84.67 |
| JUMP, sell +50% / -50% [Up] | 696 | 478 | -$20.82 | 495 | -$25.85 | -$71.27 | -$31.43 | -$73.22 |
| JUMP, sell +50% / -50% [No] | 736 | 544 | +$3.53 | 524 | -$1.98 | +$9.75 | +$28.17 | +$16.47 |
| JUMP, sell +50% / -50% [Both] | 1226 | 889 | -$11.69 | 908 | -$17.93 | -$53.00 | +$2.58 | -$42.55 |
| JUMP, hold to end [Up] | 700 | 531 | -$38.83 | 498 | -$32.76 | -$118.65 | -$127.96 | -$169.75 |
| JUMP, hold to end [No] | 739 | 594 | -$1.15 | 526 | -$0.90 | +$28.86 | +$25.33 | -$12.25 |
| JUMP, hold to end [Both] | 1231 | 985 | -$19.85 | 912 | -$21.93 | -$53.04 | -$44.64 | -$87.15 |
| JUMP any second, sell when bid beats model [Up] | 1345 | 711 | -$50.71 | 1338 | -$77.90 | -$82.87 | -$120.86 | -$191.72 |
| JUMP any second, sell when bid beats model [No] | 1341 | 624 | -$3.82 | 1334 | -$40.23 | +$9.44 | -$25.86 | -$15.77 |
| JUMP any second, sell when bid beats model [Both] | 1918 | 1033 | -$44.69 | 1910 | -$80.55 | -$53.50 | -$143.72 | -$174.54 |
| stream copy: lock at 92%+ | 1718 | 1585 | -$11.08 | 1708 | -$13.70 |  | -$37.09 | -$52.62 |
| stream copy: 92%+ or call at 1:00 | 2017 | 1794 | -$20.85 | 2000 | -$24.82 |  | -$39.94 | -$87.84 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 383 | 363 | +$5.30 | 304 | +$3.11 |  | +$20.60 | +$25.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 382 | 275 | +$1.54 | 303 | +$1.59 |  | -$4.28 | +$3.41 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 382 | 321 | +$3.64 | 303 | +$1.33 |  | +$10.98 | +$16.03 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 382 | 360 | +$4.71 | 303 | +$2.65 |  | +$15.52 | +$21.92 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 382 | 334 | +$6.73 | 303 | +$4.01 |  | +$24.94 | +$31.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 382 | 353 | +$7.22 | 303 | +$3.76 |  | +$24.17 | +$33.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 382 | 362 | +$5.74 | 303 | +$3.44 |  | +$22.40 | +$27.35 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 382 | 275 | +$1.51 | 303 | +$1.59 |  | -$4.44 | +$3.25 |
| SL 5m, 3 min left, fav 90-97c, no stop | 321 | 306 | +$8.09 | 281 | +$8.64 |  | +$36.21 | +$38.83 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 317 | 217 | +$0.58 | 279 | +$1.24 |  | +$0.16 | +$1.93 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 317 | 258 | +$2.87 | 279 | +$2.67 |  | +$1.30 | +$11.47 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 317 | 299 | +$6.57 | 279 | +$8.36 |  | +$30.59 | +$31.77 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 317 | 250 | +$2.40 | 279 | +$2.66 |  | +$4.51 | +$9.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 317 | 281 | +$3.59 | 279 | +$4.93 |  | +$5.87 | +$14.97 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 317 | 301 | +$7.64 | 279 | +$8.13 |  | +$33.18 | +$36.53 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 317 | 217 | +$0.58 | 279 | +$1.24 |  | +$0.16 | +$1.93 |
| SL 15m, 3 min left, fav 90-97c, no stop | 107 | 100 | +$0.30 | 90 | -$1.13 |  | -$3.33 | +$0.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 107 | 77 | +$1.37 | 90 | +$0.66 |  | +$2.47 | +$4.64 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 107 | 89 | +$1.49 | 90 | -$0.10 |  | +$5.08 | +$6.50 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 107 | 100 | +$1.47 | 90 | -$0.03 |  | +$2.53 | +$6.13 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 107 | 85 | +$0.71 | 90 | -$0.47 |  | -$0.54 | +$1.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 107 | 93 | +$0.16 | 90 | -$0.76 |  | +$1.07 | +$0.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 107 | 100 | +$0.66 | 90 | -$0.88 |  | -$1.50 | +$2.10 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 107 | 77 | +$1.37 | 90 | +$0.66 |  | +$2.47 | +$4.64 |
| SL 15m, 5 min left, fav 90-97c, no stop | 124 | 118 | +$2.46 | 114 | +$1.59 |  | +$6.60 | +$11.01 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 123 | 84 | +$1.11 | 113 | +$0.81 |  | +$4.04 | +$4.31 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 123 | 101 | +$1.99 | 113 | +$1.75 |  | +$7.36 | +$10.57 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 123 | 115 | +$2.06 | 113 | +$1.13 |  | +$3.96 | +$8.90 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 123 | 96 | +$2.60 | 113 | +$1.73 |  | +$9.10 | +$11.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 123 | 111 | +$3.27 | 113 | +$2.45 |  | +$10.64 | +$14.61 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 123 | 115 | +$2.01 | 113 | +$1.00 |  | +$3.62 | +$8.64 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 123 | 84 | +$1.11 | 113 | +$0.81 |  | +$4.04 | +$4.31 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3944 | 1913 | -$390.50 |
| rest: favorite 70-90c | 2178 | 1537 | -$126.45 |
| rest: 3c under model | 3858 | 1827 | -$388.94 |
| rest: 15m at best bid | 1356 | 677 | -$61.61 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 16619 | $80538.80 | -$6578.80 | 69250 | 101c |
| pair bot: bid and 2c under | 27561 | $136525.60 | -$11015.60 | 119100 | 103c |
| pair bot: tight balance | 13618 | $68793.20 | -$5133.20 | 60430 | 104c |
| pair bot: all window, no balancing | 87282 | $377551.20 | -$33751.20 | 332720 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 11 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$8.64 | 148 | +$0.27 | 133 | +$8.37 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$8.36 | 148 | -$0.45 | 131 | +$8.81 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$8.13 | 148 | -$0.25 | 131 | +$8.38 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.81 | 107 | +$3.94 | 100 | +$1.87 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$4.93 | 148 | -$0.91 | 131 | +$5.84 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.01 | 147 | +$0.75 | 156 | +$3.26 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.76 | 147 | -$0.14 | 156 | +$3.90 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.44 | 147 | -$3.01 | 156 | +$6.45 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.27 | 14 | +$0.69 | 23 | +$2.58 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$3.11 | 147 | -$3.36 | 157 | +$6.47 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$2.67 | 148 | +$0.34 | 131 | +$2.33 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.66 | 148 | +$1.16 | 131 | +$1.50 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$2.65 | 147 | -$2.74 | 156 | +$5.38 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.45 | 57 | +$0.15 | 56 | +$2.30 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.75 | 57 | -$0.44 | 56 | +$2.19 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.73 | 57 | -$0.26 | 56 | +$1.99 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.59 | 147 | +$0.38 | 156 | +$1.21 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.59 | 147 | +$0.38 | 156 | +$1.21 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$1.59 | 58 | -$0.09 | 56 | +$1.68 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.33 | 147 | -$0.53 | 156 | +$1.86 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.24 | 148 | +$1.11 | 131 | +$0.13 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.24 | 148 | +$1.11 | 131 | +$0.13 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.23 | 29 | +$2.44 | 25 | -$1.21 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$1.13 | 57 | -$0.56 | 56 | +$1.68 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.00 | 57 | -$0.68 | 56 | +$1.68 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.81 | 57 | -$0.50 | 56 | +$1.30 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.81 | 57 | -$0.50 | 56 | +$1.30 | watch: only one half is positive |
| 5m underdog, 2 min left, 25-40c | +$0.78 | 58 | +$11.38 | 40 | -$10.60 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.72 | 18 | +$1.36 | 13 | -$0.65 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.66 | 39 | +$0.84 | 51 | -$0.18 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.66 | 39 | +$0.84 | 51 | -$0.18 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.03 | 39 | +$2.04 | 51 | -$2.07 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.03 | 24 | +$1.97 | 16 | -$2.00 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.10 | 39 | +$0.50 | 51 | -$0.60 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.28 | 48 | -$0.78 | 28 | +$0.49 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.47 | 39 | +$0.73 | 51 | -$1.20 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.76 | 39 | +$1.11 | 51 | -$1.86 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.88 | 39 | +$1.97 | 51 | -$2.86 | losing |
| JUMP, hold to end [No] | -$0.90 | 248 | +$2.10 | 278 | -$3.00 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.13 | 39 | +$1.93 | 51 | -$3.07 | losing |
| JUMP, sell +50% / -50% [No] | -$1.98 | 247 | -$2.46 | 277 | +$0.48 | losing |
| JUMP, sell when bid beats model [No] | -$3.90 | 247 | -$2.73 | 277 | -$1.17 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$13.03 | 209 | -$2.82 | 226 | -$10.22 | losing |
| stream copy: lock at 92%+ | -$13.70 | 871 | -$14.45 | 837 | +$0.76 | losing |
| JUMP, sell +50% / -50% [Both] | -$17.93 | 431 | -$17.46 | 477 | -$0.47 | losing |
| JUMP, sell when bid beats model [Both] | -$20.45 | 431 | -$14.60 | 477 | -$5.85 | losing |
| JUMP, hold to end [Both] | -$21.93 | 432 | -$14.15 | 480 | -$7.77 | losing |
| stream copy: 92%+ or call at 1:00 | -$24.82 | 996 | -$17.96 | 1004 | -$6.86 | losing |
| 15m fade, 1 min left | -$25.44 | 16 | -$9.91 | 23 | -$15.53 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.85 | 239 | -$20.91 | 256 | -$4.95 | losing |
| JUMP, sell when bid beats model [Up] | -$26.90 | 239 | -$18.86 | 256 | -$8.04 | losing |
| JUMP, hold to end [Up] | -$32.76 | 239 | -$22.05 | 259 | -$10.71 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$33.35 | 41 | -$21.96 | 44 | -$11.39 | losing |
| JUMP any second, sell when bid beats model [No] | -$40.23 | 666 | -$12.91 | 668 | -$27.32 | losing |
| JUMP any second, sell when bid beats model [Up] | -$77.90 | 662 | -$42.86 | 676 | -$35.03 | losing |
| JUMP any second, sell when bid beats model [Both] | -$80.55 | 946 | -$36.96 | 964 | -$43.60 | losing |
| 5m buy the 15c dip, sell +10% | -$283.98 | 783 | -$159.82 | 802 | -$124.16 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 413 | 278 | +$20.51 | -$16.54 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 298 | 203 | +$8.04 | -$13.72 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 407 | 277 | +$21.48 | -$14.48 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 292 | 204 | +$15.63 | -$12.68 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 385 | 274 | +$30.04 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 280 | 201 | +$18.51 | -$12.23 | -$1.62 |
