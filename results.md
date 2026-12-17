# Paper results

Updated 2026-12-17 23:17 UTC. 1495 windows traded. No real money.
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
| 5m, 4 min left, 60-75c, 04-08 UTC | 73 | 48 | -$1.38 | 48 | -$0.78 |  | -$5.60 | -$4.12 |
| 5m underdog, 2 min left, 25-40c | 108 | 36 | +$16.97 | 63 | +$9.97 |  | +$24.64 | +$52.04 |
| 5m volatility gap 3 sigma, 4 min left | 24 | 23 | +$1.58 | 16 | +$0.84 |  | +$10.72 | +$10.72 |
| 15m momentum, 11 min left | 287 | 174 | -$10.86 | 234 | -$3.56 |  | -$8.85 | -$34.52 |
| 15m fade, 1 min left | 23 | 12 | -$2.35 | 17 | -$9.83 |  | -$9.22 | -$20.64 |
| 15m BTC-only model, 2 min left, 12c edge | 63 | 16 | -$10.99 | 44 | -$23.92 |  | -$18.14 | -$24.64 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 151 | 138 | +$8.64 | 116 | +$4.85 |  | +$37.11 | +$43.74 |
| 5m buy the 15c dip, sell +10% | 1008 | 717 | -$143.46 | 862 | -$174.41 |  | -$386.03 | -$582.67 |
| JUMP, sell when bid beats model [Up] | 378 | 235 | -$25.84 | 268 | -$20.93 | -$75.75 | -$65.06 | -$101.85 |
| JUMP, sell when bid beats model [No] | 395 | 254 | +$6.97 | 274 | -$3.77 | +$19.60 | +$16.31 | +$34.41 |
| JUMP, sell when bid beats model [Both] | 658 | 425 | -$13.27 | 479 | -$16.95 | -$46.47 | -$53.52 | -$47.25 |
| JUMP, sell +50% / -50% [Up] | 378 | 251 | -$18.28 | 268 | -$21.05 | -$66.69 | -$37.17 | -$68.37 |
| JUMP, sell +50% / -50% [No] | 395 | 290 | -$0.07 | 274 | -$4.86 | +$6.59 | +$6.99 | +$5.32 |
| JUMP, sell +50% / -50% [Both] | 658 | 470 | -$12.64 | 479 | -$19.89 | -$55.10 | -$36.56 | -$57.82 |
| JUMP, hold to end [Up] | 378 | 279 | -$28.95 | 268 | -$22.84 | -$97.98 | -$88.80 | -$118.74 |
| JUMP, hold to end [No] | 396 | 322 | +$4.34 | 275 | +$1.10 | +$21.86 | +$31.06 | +$16.68 |
| JUMP, hold to end [Both] | 659 | 526 | -$10.61 | 480 | -$14.21 | -$51.28 | -$26.40 | -$49.05 |
| JUMP any second, sell when bid beats model [Up] | 736 | 375 | -$37.10 | 731 | -$51.17 | -$65.39 | -$96.30 | -$138.67 |
| JUMP any second, sell when bid beats model [No] | 741 | 356 | +$4.80 | 738 | -$13.88 | +$15.19 | +$2.26 | +$14.17 |
| JUMP any second, sell when bid beats model [Both] | 1049 | 565 | -$27.49 | 1044 | -$44.50 | -$29.77 | -$86.31 | -$89.38 |
| stream copy: lock at 92%+ | 953 | 866 | -$20.16 | 952 | -$21.23 |  | -$77.81 | -$99.09 |
| stream copy: 92%+ or call at 1:00 | 1105 | 973 | -$24.79 | 1097 | -$21.88 |  | -$75.16 | -$113.31 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 197 | 182 | -$2.07 | 160 | -$3.34 |  | -$12.26 | -$11.32 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 197 | 143 | +$2.79 | 160 | +$0.91 |  | +$5.66 | +$11.17 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 197 | 167 | +$3.32 | 160 | +$0.12 |  | +$13.66 | +$15.36 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 197 | 182 | -$1.43 | 160 | -$2.71 |  | -$9.38 | -$8.15 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 197 | 171 | +$3.18 | 160 | +$1.34 |  | +$13.49 | +$14.98 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 197 | 180 | +$2.46 | 160 | +$0.08 |  | +$5.76 | +$10.73 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 197 | 182 | -$1.61 | 160 | -$2.99 |  | -$10.36 | -$9.05 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 197 | 143 | +$2.79 | 160 | +$0.91 |  | +$5.66 | +$11.17 |
| SL 5m, 3 min left, fav 90-97c, no stop | 186 | 173 | -$0.28 | 161 | +$1.37 |  | -$3.73 | -$2.81 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 185 | 126 | +$0.47 | 161 | +$1.10 |  | +$0.22 | +$2.27 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 185 | 148 | +$0.76 | 161 | +$0.76 |  | -$3.21 | +$1.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 185 | 170 | -$1.11 | 161 | +$0.65 |  | -$5.28 | -$6.36 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 185 | 146 | +$0.82 | 161 | +$1.17 |  | -$0.25 | +$2.51 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 185 | 158 | -$2.02 | 161 | -$0.74 |  | -$14.85 | -$12.33 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 185 | 171 | -$0.67 | 161 | +$0.85 |  | -$6.50 | -$4.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 185 | 126 | +$0.47 | 161 | +$1.10 |  | +$0.22 | +$2.27 |
| SL 15m, 3 min left, fav 90-97c, no stop | 55 | 54 | +$3.31 | 45 | +$2.39 |  | +$14.99 | +$15.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 55 | 42 | +$1.37 | 45 | +$1.07 |  | +$3.78 | +$5.34 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 55 | 47 | +$1.58 | 45 | +$0.96 |  | +$7.51 | +$7.27 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 55 | 54 | +$3.43 | 45 | +$2.50 |  | +$15.55 | +$16.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 55 | 44 | +$1.33 | 45 | +$0.96 |  | +$4.81 | +$5.47 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 55 | 50 | +$1.97 | 45 | +$1.57 |  | +$10.48 | +$9.02 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 55 | 54 | +$3.38 | 45 | +$2.43 |  | +$15.34 | +$16.15 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 55 | 42 | +$1.37 | 45 | +$1.07 |  | +$3.78 | +$5.34 |
| SL 15m, 5 min left, fav 90-97c, no stop | 65 | 61 | +$0.44 | 62 | +$0.18 |  | -$2.07 | +$1.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 64 | 40 | -$0.12 | 61 | -$0.43 |  | +$0.04 | -$1.25 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 64 | 49 | -$0.02 | 61 | -$0.51 |  | +$0.04 | +$0.93 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 64 | 58 | +$0.05 | 61 | -$0.28 |  | -$4.71 | -$1.03 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 64 | 46 | +$0.56 | 61 | -$0.23 |  | +$1.75 | +$2.13 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 64 | 55 | +$0.54 | 61 | +$0.09 |  | -$1.06 | +$1.16 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 64 | 58 | -$0.00 | 61 | -$0.41 |  | -$5.05 | -$1.29 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 64 | 40 | -$0.12 | 61 | -$0.43 |  | +$0.04 | -$1.25 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2161 | 1044 | -$221.06 |
| rest: favorite 70-90c | 1212 | 854 | -$68.59 |
| rest: 3c under model | 2118 | 1001 | -$223.88 |
| rest: 15m at best bid | 748 | 373 | -$33.19 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 9124 | $44153.10 | -$3293.10 | 38070 | 101c |
| pair bot: bid and 2c under | 15315 | $75469.60 | -$5429.60 | 66400 | 102c |
| pair bot: tight balance | 7509 | $37818.50 | -$2488.50 | 33340 | 103c |
| pair bot: all window, no balancing | 48066 | $208477.50 | -$17087.50 | 185180 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 9 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$9.97 | 26 | +$8.58 | 37 | +$1.39 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$4.85 | 64 | +$0.76 | 52 | +$4.09 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.70 | 15 | +$1.26 | 17 | +$1.44 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.50 | 21 | +$0.59 | 24 | +$1.91 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.43 | 21 | +$0.52 | 24 | +$1.91 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$2.39 | 21 | +$0.48 | 24 | +$1.91 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.22 | 11 | +$0.91 | 16 | +$1.31 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.57 | 21 | -$0.34 | 24 | +$1.91 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, no stop | +$1.37 | 86 | +$0.95 | 75 | +$0.42 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.36 | 8 | +$0.05 | 10 | +$1.31 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$1.34 | 71 | -$0.69 | 89 | +$2.03 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.17 | 86 | +$0.60 | 75 | +$0.56 | holding up |
| JUMP, hold to end [No] | +$1.10 | 136 | +$1.53 | 139 | -$0.43 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.10 | 86 | +$1.16 | 75 | -$0.06 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.10 | 86 | +$1.16 | 75 | -$0.06 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.07 | 21 | -$0.13 | 24 | +$1.20 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.07 | 21 | -$0.13 | 24 | +$1.20 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.96 | 21 | -$0.15 | 24 | +$1.12 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.96 | 21 | -$0.37 | 24 | +$1.33 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.91 | 71 | -$0.18 | 89 | +$1.10 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.91 | 71 | -$0.18 | 89 | +$1.10 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.85 | 86 | +$0.25 | 75 | +$0.60 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$0.84 | 10 | +$0.10 | 6 | +$0.74 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.76 | 86 | +$1.02 | 75 | -$0.26 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.65 | 86 | -$0.05 | 75 | +$0.70 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$0.18 | 35 | -$0.68 | 27 | +$0.86 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.12 | 71 | -$0.48 | 89 | +$0.60 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.09 | 34 | -$0.21 | 27 | +$0.30 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.08 | 71 | -$0.57 | 89 | +$0.65 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.23 | 34 | -$0.77 | 27 | +$0.54 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.28 | 34 | -$0.51 | 27 | +$0.22 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.41 | 34 | -$0.51 | 27 | +$0.10 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.43 | 34 | -$0.44 | 27 | +$0.01 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.43 | 34 | -$0.44 | 27 | +$0.01 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.51 | 34 | -$1.08 | 27 | +$0.57 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.74 | 86 | +$0.23 | 75 | -$0.97 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.78 | 22 | +$0.93 | 26 | -$1.71 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.71 | 71 | -$2.84 | 89 | +$0.12 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.99 | 71 | -$3.09 | 89 | +$0.10 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$3.34 | 71 | -$3.45 | 89 | +$0.10 | losing |
| 15m momentum, 11 min left | -$3.56 | 116 | -$2.24 | 118 | -$1.33 | losing |
| JUMP, sell when bid beats model [No] | -$3.77 | 136 | +$3.87 | 138 | -$7.64 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$4.86 | 136 | +$3.50 | 138 | -$8.36 | losing |
| 15m fade, 1 min left | -$9.83 | 8 | -$3.68 | 9 | -$6.15 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$13.88 | 367 | -$3.54 | 371 | -$10.33 | losing |
| JUMP, hold to end [Both] | -$14.21 | 237 | +$2.15 | 243 | -$16.36 | losing |
| JUMP, sell when bid beats model [Both] | -$16.95 | 237 | +$0.44 | 242 | -$17.39 | losing |
| JUMP, sell +50% / -50% [Both] | -$19.89 | 237 | -$1.84 | 242 | -$18.05 | losing |
| JUMP, sell when bid beats model [Up] | -$20.93 | 124 | -$5.49 | 144 | -$15.44 | losing |
| JUMP, sell +50% / -50% [Up] | -$21.05 | 124 | -$8.61 | 144 | -$12.44 | losing |
| stream copy: lock at 92%+ | -$21.23 | 482 | -$7.30 | 470 | -$13.93 | losing |
| stream copy: 92%+ or call at 1:00 | -$21.88 | 547 | -$15.55 | 550 | -$6.33 | losing |
| JUMP, hold to end [Up] | -$22.84 | 124 | -$5.98 | 144 | -$16.86 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$23.92 | 19 | -$11.31 | 25 | -$12.61 | losing |
| JUMP any second, sell when bid beats model [Both] | -$44.50 | 521 | -$13.32 | 523 | -$31.18 | losing |
| JUMP any second, sell when bid beats model [Up] | -$51.17 | 359 | -$23.68 | 372 | -$27.49 | losing |
| 5m buy the 15c dip, sell +10% | -$174.41 | 427 | -$82.00 | 435 | -$92.41 | losing |
