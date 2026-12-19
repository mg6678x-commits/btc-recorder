# Paper results

Updated 2026-12-19 17:31 UTC. 2171 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 53 | 52 | +$3.45 | 42 | +$2.39 |  | +$15.74 | +$16.19 |
| 15m, 3 min left, 90-95c, BTC $50+ | 45 | 44 | +$2.73 | 34 | +$1.67 |  | +$12.77 | +$12.77 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 43 | 40 | +$1.93 | 30 | +$0.54 |  | +$7.48 | +$8.08 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 99 | 66 | -$0.17 | 65 | -$2.24 |  | -$4.55 | -$1.84 |
| 5m underdog, 2 min left, 25-40c | 137 | 45 | +$18.90 | 81 | +$11.08 |  | +$24.22 | +$51.31 |
| 5m volatility gap 3 sigma, 4 min left | 37 | 36 | +$2.95 | 28 | +$2.07 |  | +$17.59 | +$17.59 |
| 15m momentum, 11 min left | 424 | 253 | +$1.58 | 349 | -$12.05 |  | +$18.83 | -$0.09 |
| 15m fade, 1 min left | 38 | 15 | -$14.12 | 30 | -$21.17 |  | -$25.07 | -$37.51 |
| 15m BTC-only model, 2 min left, 12c edge | 89 | 25 | -$5.52 | 63 | -$19.40 |  | -$16.83 | -$28.13 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 231 | 208 | +$10.53 | 179 | +$6.01 |  | +$40.90 | +$52.70 |
| 5m buy the 15c dip, sell +10% | 1467 | 1060 | -$185.62 | 1252 | -$226.68 |  | -$528.64 | -$775.53 |
| JUMP, sell when bid beats model [Up] | 555 | 352 | -$33.53 | 394 | -$26.68 | -$99.34 | -$89.12 | -$136.01 |
| JUMP, sell when bid beats model [No] | 577 | 370 | +$9.17 | 404 | -$3.09 | +$21.19 | +$27.78 | +$45.32 |
| JUMP, sell when bid beats model [Both] | 964 | 625 | -$20.91 | 711 | -$22.32 | -$69.01 | -$79.76 | -$83.81 |
| JUMP, sell +50% / -50% [Up] | 555 | 375 | -$23.12 | 394 | -$25.44 | -$79.29 | -$51.39 | -$88.06 |
| JUMP, sell +50% / -50% [No] | 577 | 423 | -$2.22 | 404 | -$7.12 | -$1.87 | +$12.40 | -$5.13 |
| JUMP, sell +50% / -50% [Both] | 964 | 691 | -$19.97 | 711 | -$24.33 | -$76.47 | -$45.51 | -$89.56 |
| JUMP, hold to end [Up] | 557 | 414 | -$44.11 | 395 | -$34.94 | -$129.96 | -$142.61 | -$193.40 |
| JUMP, hold to end [No] | 579 | 470 | +$2.92 | 405 | +$0.25 | +$31.68 | +$40.98 | +$11.73 |
| JUMP, hold to end [Both] | 967 | 771 | -$23.38 | 713 | -$24.15 | -$68.12 | -$58.19 | -$111.81 |
| JUMP any second, sell when bid beats model [Up] | 1083 | 575 | -$40.65 | 1076 | -$60.59 | -$72.64 | -$105.88 | -$154.70 |
| JUMP any second, sell when bid beats model [No] | 1062 | 504 | +$7.20 | 1057 | -$21.03 | +$20.26 | +$1.44 | +$16.60 |
| JUMP any second, sell when bid beats model [Both] | 1529 | 839 | -$27.24 | 1523 | -$53.84 | -$35.61 | -$113.48 | -$112.56 |
| stream copy: lock at 92%+ | 1393 | 1282 | -$11.26 | 1386 | -$13.79 |  | -$41.44 | -$54.73 |
| stream copy: 92%+ or call at 1:00 | 1611 | 1439 | -$12.94 | 1596 | -$13.97 |  | -$31.11 | -$55.21 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 299 | 283 | +$3.90 | 239 | +$1.59 |  | +$16.51 | +$18.40 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 298 | 214 | +$2.42 | 238 | +$1.60 |  | +$3.38 | +$8.66 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 298 | 251 | +$4.11 | 238 | +$1.48 |  | +$16.86 | +$18.93 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 298 | 281 | +$3.64 | 238 | +$1.86 |  | +$13.96 | +$16.88 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 298 | 263 | +$7.15 | 238 | +$4.14 |  | +$28.77 | +$34.07 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 298 | 277 | +$7.16 | 238 | +$3.70 |  | +$27.68 | +$33.79 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 298 | 282 | +$4.31 | 238 | +$1.90 |  | +$18.21 | +$20.47 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 298 | 214 | +$2.42 | 238 | +$1.60 |  | +$3.38 | +$8.66 |
| SL 5m, 3 min left, fav 90-97c, no stop | 273 | 259 | +$5.37 | 238 | +$6.31 |  | +$23.46 | +$25.36 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 270 | 181 | -$0.08 | 237 | +$0.70 |  | -$1.28 | -$0.63 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 270 | 217 | +$1.66 | 237 | +$1.93 |  | -$2.75 | +$5.92 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 270 | 253 | +$3.73 | 237 | +$5.94 |  | +$17.19 | +$17.65 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 270 | 210 | +$1.30 | 237 | +$1.86 |  | +$1.61 | +$4.60 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 270 | 235 | +$0.62 | 237 | +$2.46 |  | -$8.13 | +$0.24 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 270 | 255 | +$4.87 | 237 | +$5.74 |  | +$20.11 | +$22.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 270 | 181 | -$0.08 | 237 | +$0.70 |  | -$1.28 | -$0.63 |
| SL 15m, 3 min left, fav 90-97c, no stop | 81 | 76 | +$0.64 | 69 | -$0.44 |  | -$0.02 | +$2.11 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 81 | 60 | +$1.46 | 69 | +$0.75 |  | +$3.37 | +$5.55 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 81 | 67 | +$1.11 | 69 | -$0.03 |  | +$4.52 | +$4.85 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 81 | 76 | +$1.15 | 69 | +$0.13 |  | +$2.53 | +$4.66 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 81 | 64 | +$0.79 | 69 | -$0.42 |  | +$2.39 | +$2.57 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 81 | 70 | +$0.40 | 69 | -$0.29 |  | +$4.06 | +$1.52 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 81 | 76 | +$1.00 | 69 | -$0.18 |  | +$1.80 | +$3.93 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 81 | 60 | +$1.46 | 69 | +$0.75 |  | +$3.37 | +$5.55 |
| SL 15m, 5 min left, fav 90-97c, no stop | 102 | 96 | +$1.13 | 94 | +$0.35 |  | -$0.03 | +$4.38 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 101 | 66 | +$0.56 | 93 | +$0.15 |  | +$2.57 | +$1.74 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 101 | 79 | +$0.66 | 93 | +$0.51 |  | +$1.31 | +$3.98 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 101 | 93 | +$0.74 | 93 | -$0.11 |  | -$2.67 | +$2.26 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 101 | 75 | +$1.50 | 93 | +$0.60 |  | +$4.77 | +$6.47 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 101 | 89 | +$1.94 | 93 | +$1.21 |  | +$4.01 | +$7.98 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 101 | 93 | +$0.69 | 93 | -$0.23 |  | -$3.02 | +$2.00 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 101 | 66 | +$0.56 | 93 | +$0.15 |  | +$2.57 | +$1.74 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 3146 | 1522 | -$337.61 |
| rest: favorite 70-90c | 1733 | 1232 | -$89.28 |
| rest: 3c under model | 3083 | 1459 | -$340.60 |
| rest: 15m at best bid | 1086 | 542 | -$49.36 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 13333 | $64545.70 | -$5015.70 | 55700 | 101c |
| pair bot: bid and 2c under | 22153 | $109452.70 | -$8402.70 | 95880 | 102c |
| pair bot: tight balance | 10891 | $54903.10 | -$3873.10 | 48290 | 104c |
| pair bot: all window, no balancing | 69747 | $301565.80 | -$25605.80 | 266860 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 14 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$11.08 | 46 | +$3.23 | 35 | +$7.86 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$6.31 | 118 | +$0.34 | 120 | +$5.97 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$6.01 | 85 | +$3.95 | 94 | +$2.06 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$5.94 | 118 | -$0.39 | 119 | +$6.32 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.74 | 118 | -$0.19 | 119 | +$5.93 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.14 | 112 | +$0.11 | 126 | +$4.03 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.70 | 112 | +$0.57 | 126 | +$3.13 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$2.46 | 118 | -$0.22 | 119 | +$2.67 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.39 | 25 | +$2.15 | 17 | +$0.24 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.07 | 11 | +$0.22 | 17 | +$1.86 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.93 | 118 | +$0.76 | 119 | +$1.17 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.90 | 112 | -$2.34 | 126 | +$4.24 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.86 | 112 | -$2.07 | 126 | +$3.93 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.86 | 118 | +$0.70 | 119 | +$1.16 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.67 | 20 | +$1.67 | 14 | -$0.00 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.60 | 112 | +$0.51 | 126 | +$1.09 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.60 | 112 | +$0.51 | 126 | +$1.09 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.59 | 112 | -$2.70 | 127 | +$4.28 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.48 | 112 | +$0.38 | 126 | +$1.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$1.21 | 48 | +$0.11 | 45 | +$1.10 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.75 | 34 | +$0.52 | 35 | +$0.23 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.75 | 34 | +$0.52 | 35 | +$0.23 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.70 | 118 | +$1.38 | 119 | -$0.69 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.70 | 118 | +$1.38 | 119 | -$0.69 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$0.60 | 48 | -$0.31 | 45 | +$0.92 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.54 | 11 | +$0.60 | 19 | -$0.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$0.51 | 48 | -$0.72 | 45 | +$1.23 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$0.35 | 49 | -$0.70 | 45 | +$1.06 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.25 | 202 | -$3.83 | 203 | +$4.08 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.15 | 48 | -$0.32 | 45 | +$0.46 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.15 | 48 | -$0.32 | 45 | +$0.46 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.13 | 34 | +$1.72 | 35 | -$1.59 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.03 | 34 | +$0.17 | 35 | -$0.20 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.11 | 48 | -$0.53 | 45 | +$0.42 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.18 | 34 | +$1.65 | 35 | -$1.83 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.23 | 48 | -$0.54 | 45 | +$0.30 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.29 | 34 | +$0.79 | 35 | -$1.08 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.42 | 34 | +$0.41 | 35 | -$0.84 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.44 | 34 | +$1.61 | 35 | -$2.05 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.24 | 36 | -$2.51 | 29 | +$0.26 | losing |
| JUMP, sell when bid beats model [No] | -$3.09 | 201 | -$2.91 | 203 | -$0.18 | losing |
| near close underdog 5m | -$4.27 | 4 | -$4.27 | 0 | +$0.00 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$7.12 | 201 | -$3.73 | 203 | -$3.39 | losing |
| 15m momentum, 11 min left | -$12.05 | 169 | +$3.22 | 180 | -$15.27 | losing |
| stream copy: lock at 92%+ | -$13.79 | 698 | -$12.22 | 688 | -$1.58 | losing |
| stream copy: 92%+ or call at 1:00 | -$13.97 | 792 | -$15.11 | 804 | +$1.14 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$19.40 | 29 | -$12.80 | 34 | -$6.59 | losing |
| JUMP any second, sell when bid beats model [No] | -$21.03 | 543 | -$10.81 | 514 | -$10.22 | losing |
| 15m fade, 1 min left | -$21.17 | 11 | -$5.79 | 19 | -$15.38 | losing |
| JUMP, sell when bid beats model [Both] | -$22.32 | 347 | -$7.59 | 364 | -$14.73 | losing |
| JUMP, hold to end [Both] | -$24.15 | 348 | -$5.31 | 365 | -$18.84 | losing |
| JUMP, sell +50% / -50% [Both] | -$24.33 | 347 | -$10.27 | 364 | -$14.06 | losing |
| JUMP, sell +50% / -50% [Up] | -$25.44 | 190 | -$11.69 | 204 | -$13.75 | losing |
| JUMP, sell when bid beats model [Up] | -$26.68 | 190 | -$9.87 | 204 | -$16.81 | losing |
| JUMP, hold to end [Up] | -$34.94 | 190 | -$9.53 | 205 | -$25.41 | losing |
| JUMP any second, sell when bid beats model [Both] | -$53.84 | 756 | -$24.35 | 767 | -$29.49 | losing |
| JUMP any second, sell when bid beats model [Up] | -$60.59 | 518 | -$32.07 | 558 | -$28.53 | losing |
| 5m buy the 15c dip, sell +10% | -$226.68 | 625 | -$129.55 | 627 | -$97.13 | losing |
