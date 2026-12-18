# Paper results

Updated 2026-12-18 05:19 UTC. 1589 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 5 | 0 | -$5.10 | 4 | -$4.27 |  | -$5.10 | -$5.10 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 41 | 41 | +$3.64 | 32 | +$2.70 |  | +$17.20 | +$17.20 |
| 15m, 3 min left, 90-95c, BTC $50+ | 36 | 36 | +$3.15 | 27 | +$2.22 |  | +$14.87 | +$14.87 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 29 | 28 | +$2.56 | 18 | +$1.36 |  | +$10.59 | +$11.44 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 77 | 51 | -$0.89 | 50 | -$1.13 |  | -$6.48 | -$2.64 |
| 5m underdog, 2 min left, 25-40c | 109 | 37 | +$19.19 | 63 | +$9.97 |  | +$26.85 | +$54.25 |
| 5m volatility gap 3 sigma, 4 min left | 26 | 25 | +$1.87 | 17 | +$0.99 |  | +$12.19 | +$12.19 |
| 15m momentum, 11 min left | 307 | 188 | -$3.47 | 253 | +$5.34 |  | +$17.35 | -$1.12 |
| 15m fade, 1 min left | 23 | 12 | -$2.35 | 17 | -$9.83 |  | -$9.22 | -$20.64 |
| 15m BTC-only model, 2 min left, 12c edge | 65 | 16 | -$13.02 | 45 | -$24.99 |  | -$20.17 | -$27.68 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 163 | 149 | +$9.42 | 125 | +$5.33 |  | +$41.01 | +$47.64 |
| 5m buy the 15c dip, sell +10% | 1074 | 761 | -$157.77 | 922 | -$184.88 |  | -$428.14 | -$647.05 |
| JUMP, sell when bid beats model [Up] | 401 | 254 | -$23.53 | 287 | -$20.77 | -$70.41 | -$56.85 | -$91.46 |
| JUMP, sell when bid beats model [No] | 421 | 268 | +$6.49 | 294 | -$5.09 | +$17.87 | +$13.72 | +$31.37 |
| JUMP, sell when bid beats model [Both] | 701 | 452 | -$14.26 | 515 | -$19.71 | -$50.07 | -$55.43 | -$51.80 |
| JUMP, sell +50% / -50% [Up] | 401 | 271 | -$15.30 | 287 | -$20.33 | -$60.12 | -$27.76 | -$54.89 |
| JUMP, sell +50% / -50% [No] | 421 | 308 | -$1.45 | 294 | -$7.40 | +$3.46 | +$1.98 | -$1.66 |
| JUMP, sell +50% / -50% [Both] | 701 | 502 | -$13.14 | 515 | -$22.56 | -$57.41 | -$36.36 | -$61.61 |
| JUMP, hold to end [Up] | 401 | 298 | -$28.66 | 287 | -$24.19 | -$98.32 | -$85.23 | -$116.68 |
| JUMP, hold to end [No] | 422 | 341 | +$1.66 | 295 | -$1.55 | +$16.79 | +$18.81 | +$1.88 |
| JUMP, hold to end [Both] | 702 | 558 | -$15.82 | 516 | -$19.81 | -$63.90 | -$36.88 | -$70.78 |
| JUMP any second, sell when bid beats model [Up] | 783 | 406 | -$31.27 | 777 | -$47.08 | -$54.13 | -$73.75 | -$112.60 |
| JUMP any second, sell when bid beats model [No] | 788 | 375 | +$1.89 | 785 | -$18.96 | +$11.32 | -$3.88 | +$7.12 |
| JUMP any second, sell when bid beats model [Both] | 1117 | 603 | -$27.14 | 1112 | -$46.03 | -$29.66 | -$88.45 | -$92.33 |
| stream copy: lock at 92%+ | 1015 | 924 | -$19.73 | 1014 | -$21.11 |  | -$79.58 | -$97.41 |
| stream copy: 92%+ or call at 1:00 | 1176 | 1037 | -$24.13 | 1167 | -$22.08 |  | -$82.14 | -$112.79 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 209 | 194 | -$1.29 | 170 | -$2.71 |  | -$8.56 | -$7.43 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 209 | 151 | +$2.55 | 170 | +$0.56 |  | +$5.66 | +$10.02 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 209 | 177 | +$3.34 | 170 | +$0.21 |  | +$13.58 | +$15.34 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 209 | 194 | -$0.65 | 170 | -$2.08 |  | -$5.68 | -$4.25 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 209 | 183 | +$3.96 | 170 | +$1.97 |  | +$17.19 | +$18.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 209 | 192 | +$3.23 | 170 | +$0.72 |  | +$9.46 | +$14.63 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 209 | 194 | -$0.83 | 170 | -$2.36 |  | -$6.66 | -$5.16 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 209 | 151 | +$2.55 | 170 | +$0.56 |  | +$5.66 | +$10.02 |
| SL 5m, 3 min left, fav 90-97c, no stop | 199 | 186 | +$0.57 | 173 | +$2.13 |  | +$0.19 | +$1.46 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 198 | 134 | +$0.25 | 173 | +$1.01 |  | -$0.46 | +$1.38 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 198 | 158 | +$0.72 | 173 | +$0.56 |  | -$3.85 | +$1.72 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 198 | 183 | -$0.26 | 173 | +$1.40 |  | -$1.36 | -$2.10 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 198 | 154 | +$0.53 | 173 | +$0.97 |  | -$0.96 | +$1.38 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 198 | 170 | -$1.63 | 173 | -$0.43 |  | -$13.60 | -$10.45 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 198 | 184 | +$0.18 | 173 | +$1.60 |  | -$2.58 | -$0.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 198 | 134 | +$0.25 | 173 | +$1.01 |  | -$0.46 | +$1.38 |
| SL 15m, 3 min left, fav 90-97c, no stop | 55 | 54 | +$3.31 | 45 | +$2.39 |  | +$14.99 | +$15.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 55 | 42 | +$1.37 | 45 | +$1.07 |  | +$3.78 | +$5.34 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 55 | 47 | +$1.58 | 45 | +$0.96 |  | +$7.51 | +$7.27 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 55 | 54 | +$3.43 | 45 | +$2.50 |  | +$15.55 | +$16.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 55 | 44 | +$1.33 | 45 | +$0.96 |  | +$4.81 | +$5.47 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 55 | 50 | +$1.97 | 45 | +$1.57 |  | +$10.48 | +$9.02 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 55 | 54 | +$3.38 | 45 | +$2.43 |  | +$15.34 | +$16.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 55 | 42 | +$1.37 | 45 | +$1.07 |  | +$3.78 | +$5.34 |
| SL 15m, 5 min left, fav 90-97c, no stop | 71 | 66 | -$0.21 | 68 | -$0.47 |  | -$5.93 | -$2.21 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 70 | 44 | -$0.08 | 67 | -$0.22 |  | +$0.41 | -$1.04 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 70 | 54 | +$0.09 | 67 | -$0.40 |  | +$0.09 | +$1.43 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 70 | 63 | -$0.60 | 67 | -$0.93 |  | -$8.57 | -$4.33 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 70 | 51 | +$0.78 | 67 | +$0.01 |  | +$2.24 | +$3.17 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 70 | 60 | +$0.57 | 67 | +$0.20 |  | -$1.30 | +$1.28 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 70 | 63 | -$0.65 | 67 | -$1.06 |  | -$8.91 | -$4.59 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 70 | 44 | -$0.08 | 67 | -$0.22 |  | +$0.41 | -$1.04 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2298 | 1110 | -$242.51 |
| rest: favorite 70-90c | 1286 | 908 | -$71.47 |
| rest: 3c under model | 2250 | 1062 | -$246.08 |
| rest: 15m at best bid | 794 | 396 | -$39.15 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 9676 | $46777.50 | -$3487.50 | 40310 | 101c |
| pair bot: bid and 2c under | 16221 | $79876.00 | -$5776.00 | 70250 | 102c |
| pair bot: tight balance | 7939 | $39957.70 | -$2657.70 | 35210 | 103c |
| pair bot: all window, no balancing | 50920 | $220734.00 | -$18104.00 | 196120 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 14 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$9.97 | 29 | +$9.00 | 34 | +$0.98 | holding up |
| 15m momentum, 11 min left | +$5.34 | 123 | -$1.92 | 130 | +$7.27 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.33 | 69 | +$1.43 | 56 | +$3.89 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.70 | 17 | +$1.48 | 15 | +$1.22 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.50 | 23 | +$0.81 | 22 | +$1.69 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.43 | 23 | +$0.74 | 22 | +$1.69 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$2.39 | 23 | +$0.70 | 22 | +$1.69 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.22 | 13 | +$1.13 | 14 | +$1.09 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, no stop | +$2.13 | 93 | +$0.46 | 80 | +$1.67 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$1.97 | 77 | -$0.69 | 93 | +$2.66 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.60 | 93 | -$0.10 | 80 | +$1.70 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.57 | 23 | -$0.12 | 22 | +$1.69 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.40 | 93 | -$0.33 | 80 | +$1.73 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.36 | 8 | +$0.05 | 10 | +$1.31 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.07 | 23 | +$0.09 | 22 | +$0.98 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.07 | 23 | +$0.09 | 22 | +$0.98 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.01 | 93 | +$0.83 | 80 | +$0.17 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.01 | 93 | +$0.83 | 80 | +$0.17 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$0.99 | 11 | +$0.22 | 6 | +$0.78 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.97 | 93 | +$0.17 | 80 | +$0.79 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.96 | 23 | +$0.07 | 22 | +$0.90 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.96 | 23 | -$0.15 | 22 | +$1.11 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.72 | 77 | -$0.86 | 93 | +$1.58 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.56 | 77 | -$0.12 | 93 | +$0.68 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.56 | 77 | -$0.12 | 93 | +$0.68 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.56 | 93 | +$0.51 | 80 | +$0.04 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.21 | 77 | -$0.48 | 93 | +$0.69 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.20 | 39 | -$0.57 | 28 | +$0.77 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$0.01 | 39 | -$0.61 | 28 | +$0.63 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.22 | 39 | -$0.57 | 28 | +$0.35 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.22 | 39 | -$0.57 | 28 | +$0.35 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.40 | 39 | -$1.14 | 28 | +$0.74 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.43 | 93 | -$0.29 | 80 | -$0.14 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.47 | 40 | -$1.39 | 28 | +$0.92 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.93 | 39 | -$1.22 | 28 | +$0.28 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.06 | 39 | -$1.22 | 28 | +$0.16 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$1.13 | 22 | +$0.93 | 28 | -$2.07 | losing |
| JUMP, hold to end [No] | -$1.55 | 146 | +$3.11 | 149 | -$4.66 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.08 | 77 | -$2.45 | 93 | +$0.36 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.36 | 77 | -$2.70 | 93 | +$0.34 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.71 | 77 | -$3.05 | 93 | +$0.34 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$5.09 | 146 | +$3.36 | 148 | -$8.45 | losing |
| JUMP, sell +50% / -50% [No] | -$7.40 | 146 | +$2.84 | 148 | -$10.24 | losing |
| 15m fade, 1 min left | -$9.83 | 9 | -$3.66 | 8 | -$6.18 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$18.96 | 391 | -$4.63 | 394 | -$14.33 | losing |
| JUMP, sell when bid beats model [Both] | -$19.71 | 256 | +$2.02 | 259 | -$21.72 | losing |
| JUMP, hold to end [Both] | -$19.81 | 256 | +$2.36 | 260 | -$22.18 | losing |
| JUMP, sell +50% / -50% [Up] | -$20.33 | 135 | -$8.84 | 152 | -$11.49 | losing |
| JUMP, sell when bid beats model [Up] | -$20.77 | 135 | -$3.40 | 152 | -$17.37 | losing |
| stream copy: lock at 92%+ | -$21.11 | 512 | -$8.46 | 502 | -$12.65 | losing |
| stream copy: 92%+ or call at 1:00 | -$22.08 | 582 | -$14.65 | 585 | -$7.44 | losing |
| JUMP, sell +50% / -50% [Both] | -$22.56 | 256 | -$2.60 | 259 | -$19.96 | losing |
| JUMP, hold to end [Up] | -$24.19 | 135 | -$5.32 | 152 | -$18.87 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$24.99 | 21 | -$13.44 | 24 | -$11.55 | losing |
| JUMP any second, sell when bid beats model [Both] | -$46.03 | 554 | -$14.20 | 558 | -$31.84 | losing |
| JUMP any second, sell when bid beats model [Up] | -$47.08 | 379 | -$23.51 | 398 | -$23.57 | losing |
| 5m buy the 15c dip, sell +10% | -$184.88 | 459 | -$88.72 | 463 | -$96.16 | losing |
