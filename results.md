# Paper results

Updated 2026-12-18 11:21 UTC. 1688 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 42 | 42 | +$3.72 | 33 | +$2.80 |  | +$17.63 | +$17.63 |
| 15m, 3 min left, 90-95c, BTC $50+ | 36 | 36 | +$3.15 | 27 | +$2.22 |  | +$14.87 | +$14.87 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 34 | 31 | +$0.94 | 23 | -$0.29 |  | +$3.13 | +$3.14 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 88 | 57 | -$2.95 | 57 | -$3.74 |  | -$13.03 | -$15.38 |
| 5m underdog, 2 min left, 25-40c | 118 | 39 | +$16.07 | 69 | +$3.69 |  | +$23.26 | +$49.64 |
| 5m volatility gap 3 sigma, 4 min left | 28 | 27 | +$2.12 | 19 | +$1.23 |  | +$13.41 | +$13.41 |
| 15m momentum, 11 min left | 328 | 199 | -$6.63 | 272 | +$2.36 |  | +$12.08 | -$18.71 |
| 15m fade, 1 min left | 28 | 13 | -$6.37 | 21 | -$14.10 |  | -$16.31 | -$28.74 |
| 15m BTC-only model, 2 min left, 12c edge | 68 | 18 | -$9.59 | 48 | -$20.93 |  | -$15.95 | -$23.46 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 175 | 159 | +$9.29 | 137 | +$5.12 |  | +$39.18 | +$46.67 |
| 5m buy the 15c dip, sell +10% | 1141 | 813 | -$160.23 | 972 | -$194.93 |  | -$422.13 | -$651.10 |
| JUMP, sell when bid beats model [Up] | 428 | 269 | -$27.55 | 307 | -$22.61 | -$82.58 | -$66.34 | -$106.56 |
| JUMP, sell when bid beats model [No] | 448 | 282 | +$5.80 | 314 | -$4.94 | +$15.92 | +$13.76 | +$26.64 |
| JUMP, sell when bid beats model [Both] | 747 | 476 | -$18.95 | 552 | -$20.92 | -$63.06 | -$65.44 | -$71.01 |
| JUMP, sell +50% / -50% [Up] | 428 | 286 | -$19.40 | 307 | -$22.68 | -$71.49 | -$37.43 | -$69.87 |
| JUMP, sell +50% / -50% [No] | 448 | 326 | -$2.27 | 314 | -$6.98 | +$1.10 | -$1.49 | -$8.06 |
| JUMP, sell +50% / -50% [Both] | 747 | 530 | -$17.84 | 552 | -$23.90 | -$70.17 | -$47.73 | -$81.51 |
| JUMP, hold to end [Up] | 428 | 317 | -$32.87 | 307 | -$24.31 | -$102.85 | -$99.25 | -$137.99 |
| JUMP, hold to end [No] | 449 | 361 | +$0.00 | 315 | -$1.10 | +$13.83 | +$16.86 | -$7.82 |
| JUMP, hold to end [Both] | 748 | 591 | -$21.14 | 553 | -$19.22 | -$71.49 | -$52.53 | -$94.70 |
| JUMP any second, sell when bid beats model [Up] | 834 | 434 | -$29.89 | 828 | -$45.99 | -$52.01 | -$73.73 | -$108.93 |
| JUMP any second, sell when bid beats model [No] | 834 | 392 | +$0.69 | 831 | -$22.38 | +$8.19 | -$5.18 | +$3.16 |
| JUMP any second, sell when bid beats model [Both] | 1185 | 638 | -$27.34 | 1180 | -$46.99 | -$32.35 | -$90.51 | -$98.04 |
| stream copy: lock at 92%+ | 1074 | 981 | -$16.68 | 1073 | -$18.35 |  | -$66.29 | -$82.28 |
| stream copy: 92%+ or call at 1:00 | 1250 | 1105 | -$21.18 | 1240 | -$20.38 |  | -$67.36 | -$97.85 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 221 | 206 | -$0.40 | 180 | -$1.55 |  | -$4.13 | -$3.00 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 221 | 158 | +$2.05 | 180 | +$1.25 |  | +$3.38 | +$7.84 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 221 | 185 | +$2.57 | 180 | +$0.31 |  | +$10.23 | +$11.35 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 221 | 206 | +$0.24 | 180 | -$0.92 |  | -$1.24 | +$0.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 221 | 193 | +$4.10 | 180 | +$2.62 |  | +$17.60 | +$19.47 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 221 | 203 | +$3.57 | 180 | +$1.52 |  | +$11.16 | +$16.33 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 221 | 206 | +$0.05 | 180 | -$1.20 |  | -$2.23 | -$0.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 221 | 158 | +$2.05 | 180 | +$1.25 |  | +$3.38 | +$7.84 |
| SL 5m, 3 min left, fav 90-97c, no stop | 211 | 198 | +$1.51 | 184 | +$3.06 |  | +$4.88 | +$6.15 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 209 | 142 | +$0.43 | 183 | +$1.14 |  | +$0.35 | +$2.48 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 209 | 168 | +$1.21 | 183 | +$1.00 |  | -$2.53 | +$4.00 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 209 | 194 | +$0.60 | 183 | +$2.27 |  | +$2.91 | +$2.17 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 209 | 163 | +$0.90 | 183 | +$1.61 |  | -$0.20 | +$2.75 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 209 | 181 | -$0.77 | 183 | +$0.44 |  | -$10.01 | -$6.18 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 209 | 195 | +$1.03 | 183 | +$2.47 |  | +$1.69 | +$3.69 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 209 | 142 | +$0.43 | 183 | +$1.14 |  | +$0.35 | +$2.48 |
| SL 15m, 3 min left, fav 90-97c, no stop | 58 | 56 | +$2.44 | 48 | +$1.53 |  | +$10.15 | +$11.33 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 58 | 43 | +$1.17 | 48 | +$0.88 |  | +$3.35 | +$4.37 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 58 | 48 | +$0.85 | 48 | +$0.16 |  | +$4.70 | +$3.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 58 | 56 | +$2.60 | 48 | +$1.71 |  | +$10.97 | +$12.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 58 | 45 | +$0.57 | 48 | +$0.19 |  | +$2.72 | +$1.74 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 58 | 51 | +$1.06 | 48 | +$0.52 |  | +$7.48 | +$4.81 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 58 | 56 | +$2.53 | 48 | +$1.58 |  | +$10.61 | +$11.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 58 | 43 | +$1.17 | 48 | +$0.88 |  | +$3.35 | +$4.37 |
| SL 15m, 5 min left, fav 90-97c, no stop | 74 | 69 | -$0.06 | 71 | -$0.33 |  | -$5.15 | -$1.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 73 | 47 | +$0.08 | 70 | -$0.08 |  | +$1.19 | -$0.27 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 73 | 57 | +$0.25 | 70 | -$0.26 |  | +$0.87 | +$2.20 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 73 | 66 | -$0.45 | 70 | -$0.80 |  | -$7.79 | -$3.56 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 73 | 54 | +$0.93 | 70 | +$0.15 |  | +$3.01 | +$3.94 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 73 | 63 | +$0.72 | 70 | +$0.34 |  | -$0.53 | +$2.06 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 73 | 66 | -$0.50 | 70 | -$0.92 |  | -$8.13 | -$3.82 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 73 | 47 | +$0.08 | 70 | -$0.08 |  | +$1.19 | -$0.27 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2443 | 1181 | -$251.78 |
| rest: favorite 70-90c | 1372 | 970 | -$74.32 |
| rest: 3c under model | 2393 | 1131 | -$257.35 |
| rest: 15m at best bid | 844 | 421 | -$41.34 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 10330 | $50013.90 | -$3783.90 | 43100 | 101c |
| pair bot: bid and 2c under | 17292 | $85290.70 | -$6220.70 | 74970 | 102c |
| pair bot: tight balance | 8455 | $42585.30 | -$2855.30 | 37500 | 103c |
| pair bot: all window, no balancing | 54310 | $235440.10 | -$19660.10 | 208880 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 19 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.12 | 73 | +$1.84 | 64 | +$3.27 | holding up |
| 5m underdog, 2 min left, 25-40c | +$3.69 | 31 | +$16.15 | 38 | -$12.47 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$3.06 | 98 | +$0.90 | 86 | +$2.17 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.80 | 20 | +$1.77 | 13 | +$1.03 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.62 | 83 | -$0.22 | 97 | +$2.83 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.47 | 98 | +$0.34 | 85 | +$2.13 | holding up |
| 15m momentum, 11 min left | +$2.36 | 130 | -$4.05 | 142 | +$6.42 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.27 | 98 | +$0.11 | 85 | +$2.16 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.22 | 15 | +$1.30 | 12 | +$0.93 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.71 | 26 | +$1.10 | 22 | +$0.61 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.61 | 98 | +$0.61 | 85 | +$0.99 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.58 | 26 | +$1.03 | 22 | +$0.55 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.53 | 26 | +$1.00 | 22 | +$0.54 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.52 | 83 | -$0.39 | 97 | +$1.90 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.25 | 83 | +$0.36 | 97 | +$0.89 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.25 | 83 | +$0.36 | 97 | +$0.89 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$1.23 | 11 | +$0.22 | 8 | +$1.01 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.14 | 98 | +$1.03 | 85 | +$0.10 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.14 | 98 | +$1.03 | 85 | +$0.10 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.00 | 98 | +$0.96 | 85 | +$0.04 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.88 | 26 | +$0.38 | 22 | +$0.50 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.88 | 26 | +$0.38 | 22 | +$0.50 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.52 | 26 | +$0.17 | 22 | +$0.34 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.44 | 98 | +$0.15 | 85 | +$0.28 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.34 | 42 | -$0.25 | 28 | +$0.58 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.31 | 83 | -$0.01 | 97 | +$0.31 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.19 | 26 | +$0.36 | 22 | -$0.17 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.16 | 26 | +$0.14 | 22 | +$0.02 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$0.15 | 42 | -$0.49 | 28 | +$0.64 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.08 | 42 | -$0.42 | 28 | +$0.34 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.08 | 42 | -$0.42 | 28 | +$0.34 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.26 | 42 | -$0.81 | 28 | +$0.55 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.29 | 8 | +$0.05 | 15 | -$0.35 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.33 | 43 | -$1.06 | 28 | +$0.73 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.80 | 42 | -$0.89 | 28 | +$0.10 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.92 | 83 | -$1.97 | 97 | +$1.05 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.92 | 42 | -$0.90 | 28 | -$0.03 | losing |
| JUMP, hold to end [No] | -$1.10 | 154 | +$5.16 | 161 | -$6.26 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.20 | 83 | -$2.22 | 97 | +$1.03 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$1.55 | 83 | -$2.58 | 97 | +$1.03 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.74 | 25 | -$2.14 | 32 | -$1.60 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$4.94 | 154 | +$4.36 | 160 | -$9.30 | losing |
| JUMP, sell +50% / -50% [No] | -$6.98 | 154 | +$4.62 | 160 | -$11.60 | losing |
| 15m fade, 1 min left | -$14.10 | 10 | -$4.72 | 11 | -$9.37 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$18.35 | 548 | -$8.07 | 525 | -$10.29 | losing |
| JUMP, hold to end [Both] | -$19.22 | 273 | -$0.02 | 280 | -$19.20 | losing |
| stream copy: 92%+ or call at 1:00 | -$20.38 | 621 | -$14.12 | 619 | -$6.27 | losing |
| JUMP, sell when bid beats model [Both] | -$20.92 | 273 | +$1.87 | 279 | -$22.78 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$20.93 | 23 | -$9.68 | 25 | -$11.24 | losing |
| JUMP any second, sell when bid beats model [No] | -$22.38 | 414 | -$6.28 | 417 | -$16.10 | losing |
| JUMP, sell when bid beats model [Up] | -$22.61 | 147 | -$4.47 | 160 | -$18.15 | losing |
| JUMP, sell +50% / -50% [Up] | -$22.68 | 147 | -$9.76 | 160 | -$12.93 | losing |
| JUMP, sell +50% / -50% [Both] | -$23.90 | 273 | -$2.60 | 279 | -$21.31 | losing |
| JUMP, hold to end [Up] | -$24.31 | 147 | -$8.62 | 160 | -$15.68 | losing |
| JUMP any second, sell when bid beats model [Up] | -$45.99 | 408 | -$24.78 | 420 | -$21.21 | losing |
| JUMP any second, sell when bid beats model [Both] | -$46.99 | 591 | -$14.60 | 589 | -$32.39 | losing |
| 5m buy the 15c dip, sell +10% | -$194.93 | 491 | -$101.47 | 481 | -$93.46 | losing |
