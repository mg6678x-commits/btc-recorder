# Paper results

Updated 2026-12-15 07:01 UTC. 499 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 1 | 0 | -$1.02 | 1 | -$1.06 |  | -$1.02 | -$1.02 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 12 | 12 | +$0.98 | 10 | +$0.82 |  | +$3.93 | +$3.93 |
| 15m, 3 min left, 90-95c, BTC $50+ | 9 | 9 | +$0.74 | 7 | +$0.56 |  | +$2.82 | +$2.82 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 7 | 7 | +$0.96 | 4 | +$0.57 |  | +$3.52 | +$3.52 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 32 | 22 | +$1.10 | 22 | +$0.93 |  | +$12.29 | +$10.12 |
| 5m underdog, 2 min left, 25-40c | 29 | 12 | +$11.72 | 15 | +$6.74 |  | +$17.42 | +$26.85 |
| 5m volatility gap 3 sigma, 4 min left | 8 | 7 | -$0.24 | 7 | -$0.31 |  | +$1.60 | +$1.60 |
| 15m momentum, 11 min left | 98 | 61 | -$5.22 | 76 | -$4.04 |  | -$10.31 | -$28.81 |
| 15m fade, 1 min left | 10 | 6 | +$3.48 | 7 | -$2.63 |  | +$2.30 | +$3.66 |
| 15m BTC-only model, 2 min left, 12c edge | 17 | 4 | -$4.33 | 12 | -$3.86 |  | -$1.84 | -$3.87 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 49 | 45 | +$3.24 | 38 | +$2.30 |  | +$12.89 | +$16.24 |
| 5m buy the 15c dip, sell +10% | 327 | 236 | -$45.28 | 282 | -$44.72 |  | -$124.55 | -$188.62 |
| JUMP, sell when bid beats model [Up] | 121 | 75 | -$8.77 | 79 | -$6.26 | -$21.92 | -$18.69 | -$29.48 |
| JUMP, sell when bid beats model [No] | 133 | 92 | +$7.52 | 87 | +$2.05 | +$21.30 | +$15.11 | +$26.87 |
| JUMP, sell when bid beats model [Both] | 212 | 143 | -$0.60 | 148 | -$2.20 | +$4.00 | -$15.28 | -$5.77 |
| JUMP, sell +50% / -50% [Up] | 121 | 78 | -$8.98 | 79 | -$8.41 | -$24.10 | -$18.75 | -$33.17 |
| JUMP, sell +50% / -50% [No] | 133 | 106 | +$7.27 | 87 | +$2.27 | +$26.22 | +$16.63 | +$29.39 |
| JUMP, sell +50% / -50% [Both] | 212 | 158 | +$0.48 | 148 | -$3.36 | +$6.62 | -$6.95 | +$0.28 |
| JUMP, hold to end [Up] | 121 | 88 | -$13.16 | 79 | -$8.11 | -$39.17 | -$30.58 | -$47.18 |
| JUMP, hold to end [No] | 133 | 109 | +$1.14 | 87 | -$3.17 | +$11.86 | +$6.29 | +$1.06 |
| JUMP, hold to end [Both] | 212 | 170 | -$6.54 | 148 | -$5.60 | -$13.74 | -$25.19 | -$33.54 |
| JUMP any second, sell when bid beats model [Up] | 233 | 122 | -$12.04 | 230 | -$14.87 | -$16.68 | -$32.37 | -$61.82 |
| JUMP any second, sell when bid beats model [No] | 243 | 125 | +$8.14 | 242 | -$0.31 | +$14.04 | +$6.31 | +$13.55 |
| JUMP any second, sell when bid beats model [Both] | 342 | 192 | -$2.67 | 340 | -$8.52 | +$2.08 | -$11.46 | -$16.37 |
| stream copy: lock at 92%+ | 321 | 297 | -$0.49 | 325 | -$1.03 |  | -$1.25 | -$2.29 |
| stream copy: 92%+ or call at 1:00 | 364 | 328 | -$0.74 | 363 | -$2.83 |  | +$1.45 | +$0.45 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 60 | 55 | -$1.24 | 46 | -$2.20 |  | -$7.45 | -$7.17 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 60 | 46 | +$1.18 | 46 | -$0.25 |  | +$3.59 | +$4.74 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 60 | 52 | +$1.39 | 46 | -$0.63 |  | +$6.24 | +$6.29 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 60 | 55 | -$0.66 | 46 | -$1.64 |  | -$4.82 | -$4.25 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 60 | 52 | -$0.61 | 46 | -$1.01 |  | -$1.39 | -$3.43 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 60 | 55 | +$1.14 | 46 | -$0.45 |  | +$3.47 | +$4.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 60 | 55 | -$0.79 | 46 | -$1.85 |  | -$5.55 | -$4.90 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 60 | 46 | +$1.18 | 46 | -$0.25 |  | +$3.59 | +$4.74 |
| SL 5m, 3 min left, fav 90-97c, no stop | 70 | 68 | +$3.02 | 60 | +$3.36 |  | +$13.32 | +$14.51 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 69 | 53 | +$1.60 | 60 | +$1.15 |  | +$4.54 | +$6.54 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 69 | 59 | +$1.80 | 60 | +$1.21 |  | +$3.95 | +$7.82 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 69 | 65 | +$1.62 | 60 | +$2.14 |  | +$8.99 | +$8.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 69 | 59 | +$1.50 | 60 | +$1.24 |  | +$2.63 | +$6.32 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 69 | 62 | +$1.68 | 60 | +$1.68 |  | +$5.21 | +$7.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 69 | 66 | +$2.23 | 60 | +$2.59 |  | +$8.65 | +$10.48 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 69 | 53 | +$1.60 | 60 | +$1.15 |  | +$4.54 | +$6.54 |
| SL 15m, 3 min left, fav 90-97c, no stop | 18 | 17 | +$0.20 | 16 | +$0.04 |  | -$0.60 | +$0.21 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 18 | 12 | -$0.08 | 16 | +$0.02 |  | -$0.57 | -$1.24 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 18 | 14 | -$0.11 | 16 | -$0.12 |  | +$0.95 | -$0.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 18 | 17 | +$0.31 | 16 | +$0.15 |  | -$0.04 | +$0.77 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 18 | 12 | -$0.50 | 16 | -$0.03 |  | -$1.41 | -$3.13 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 18 | 15 | -$0.24 | 16 | +$0.17 |  | +$0.22 | -$1.89 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 18 | 17 | +$0.27 | 16 | +$0.08 |  | -$0.24 | +$0.56 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 18 | 12 | -$0.08 | 16 | +$0.02 |  | -$0.57 | -$1.24 |
| SL 15m, 5 min left, fav 90-97c, no stop | 24 | 22 | -$0.47 | 24 | -$0.50 |  | -$4.65 | -$3.22 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 23 | 14 | -$0.30 | 23 | -$0.49 |  | -$0.69 | -$1.59 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 23 | 14 | -$1.31 | 23 | -$1.46 |  | -$2.49 | -$5.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 23 | 20 | -$0.42 | 23 | -$0.48 |  | -$4.53 | -$3.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 23 | 14 | -$0.57 | 23 | -$1.03 |  | -$1.28 | -$2.95 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 23 | 19 | -$0.30 | 23 | -$0.35 |  | -$2.34 | -$2.61 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 23 | 20 | -$0.31 | 23 | -$0.53 |  | -$4.09 | -$2.57 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 23 | 14 | -$0.30 | 23 | -$0.49 |  | -$0.69 | -$1.59 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 720 | 350 | -$66.31 |
| rest: favorite 70-90c | 396 | 286 | -$10.40 |
| rest: 3c under model | 703 | 333 | -$74.64 |
| rest: 15m at best bid | 251 | 125 | -$15.42 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 2971 | $14237.60 | -$1017.60 | 12360 | 101c |
| pair bot: bid and 2c under | 5023 | $24618.10 | -$1858.10 | 21780 | 102c |
| pair bot: tight balance | 2443 | $12275.30 | -$845.30 | 10770 | 104c |
| pair bot: all window, no balancing | 15626 | $67631.80 | -$6361.80 | 59650 | 95c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 10 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$6.74 | 4 | +$6.21 | 11 | +$0.53 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, no stop | +$3.36 | 32 | +$1.34 | 28 | +$2.02 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.59 | 32 | +$0.57 | 28 | +$2.02 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$2.30 | 21 | +$0.71 | 17 | +$1.59 | holding up |
| JUMP, sell +50% / -50% [No] | +$2.27 | 40 | +$1.43 | 47 | +$0.83 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.14 | 32 | +$0.13 | 28 | +$2.02 | holding up |
| JUMP, sell when bid beats model [No] | +$2.05 | 40 | +$1.41 | 47 | +$0.64 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.68 | 32 | -$0.34 | 28 | +$2.02 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.24 | 32 | +$0.02 | 28 | +$1.23 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.21 | 32 | +$0.13 | 28 | +$1.08 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.15 | 32 | +$0.36 | 28 | +$0.79 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.15 | 32 | +$0.36 | 28 | +$0.79 | holding up |
| 5m, 4 min left, 60-75c, 04-08 UTC | +$0.93 | 12 | +$5.22 | 10 | -$4.28 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.82 | 5 | +$0.44 | 5 | +$0.38 | unproven: under 30 trades |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.57 | 4 | +$0.57 | 0 | +$0.00 | unproven: under 30 trades |
| 15m, 3 min left, 90-95c, BTC $50+ | +$0.56 | 3 | +$0.24 | 4 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.17 | 8 | +$0.59 | 8 | -$0.42 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.15 | 8 | +$0.59 | 8 | -$0.44 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.08 | 8 | +$0.59 | 8 | -$0.51 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, no stop | +$0.04 | 8 | +$0.59 | 8 | -$0.55 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.02 | 8 | +$0.39 | 8 | -$0.37 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.02 | 8 | +$0.39 | 8 | -$0.37 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$0.03 | 8 | +$0.40 | 8 | -$0.43 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.12 | 8 | +$0.59 | 8 | -$0.71 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.25 | 22 | -$0.51 | 24 | +$0.26 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.25 | 22 | -$0.51 | 24 | +$0.26 | losing |
| JUMP any second, sell when bid beats model [No] | -$0.31 | 113 | -$0.62 | 129 | +$0.31 | losing |
| 5m volatility gap 3 sigma, 4 min left | -$0.31 | 5 | -$0.57 | 2 | +$0.26 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.35 | 12 | -$0.20 | 11 | -$0.15 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | -$0.45 | 22 | -$0.01 | 24 | -$0.44 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.48 | 12 | +$0.02 | 11 | -$0.50 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.49 | 12 | +$0.22 | 11 | -$0.71 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.49 | 12 | +$0.22 | 11 | -$0.71 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.50 | 12 | -$0.30 | 12 | -$0.20 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.53 | 12 | +$0.04 | 11 | -$0.57 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.63 | 22 | -$0.64 | 24 | +$0.00 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | -$1.01 | 22 | -$0.53 | 24 | -$0.48 | losing |
| stream copy: lock at 92%+ | -$1.03 | 160 | +$0.30 | 165 | -$1.33 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$1.03 | 12 | -$0.34 | 11 | -$0.69 | unproven: under 30 trades |
| near close underdog 5m | -$1.06 | 1 | -$1.06 | 0 | +$0.00 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$1.46 | 12 | -$0.30 | 11 | -$1.17 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.64 | 22 | -$0.18 | 24 | -$1.46 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.85 | 22 | -$0.29 | 24 | -$1.56 | losing |
| JUMP, sell when bid beats model [Both] | -$2.20 | 68 | +$1.32 | 80 | -$3.52 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.20 | 22 | -$0.63 | 24 | -$1.57 | losing |
| 15m fade, 1 min left | -$2.63 | 3 | -$3.17 | 4 | +$0.54 | unproven: under 30 trades |
| stream copy: 92%+ or call at 1:00 | -$2.83 | 181 | +$0.15 | 182 | -$2.98 | losing |
| JUMP, hold to end [No] | -$3.17 | 40 | -$1.62 | 47 | -$1.55 | losing |
| JUMP, sell +50% / -50% [Both] | -$3.36 | 68 | +$2.07 | 80 | -$5.43 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$3.86 | 4 | +$2.91 | 8 | -$6.77 | unproven: under 30 trades |
| 15m momentum, 11 min left | -$4.04 | 38 | -$6.57 | 38 | +$2.53 | losing |
| JUMP, hold to end [Both] | -$5.60 | 68 | -$1.62 | 80 | -$3.98 | losing |
| JUMP, sell when bid beats model [Up] | -$6.26 | 37 | -$2.76 | 42 | -$3.50 | losing |
| JUMP, hold to end [Up] | -$8.11 | 37 | -$4.66 | 42 | -$3.45 | losing |
| JUMP, sell +50% / -50% [Up] | -$8.41 | 37 | -$2.23 | 42 | -$6.19 | losing |
| JUMP any second, sell when bid beats model [Both] | -$8.52 | 166 | +$0.71 | 174 | -$9.23 | losing |
| JUMP any second, sell when bid beats model [Up] | -$14.87 | 114 | -$8.45 | 116 | -$6.42 | losing |
| 5m buy the 15c dip, sell +10% | -$44.72 | 136 | -$15.36 | 146 | -$29.36 | losing |
