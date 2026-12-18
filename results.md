# Paper results

Updated 2026-12-18 15:22 UTC. 1752 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 44 | 44 | +$3.85 | 35 | +$2.92 |  | +$18.25 | +$18.25 |
| 15m, 3 min left, 90-95c, BTC $50+ | 38 | 38 | +$3.27 | 29 | +$2.34 |  | +$15.50 | +$15.50 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 35 | 32 | +$1.03 | 23 | -$0.29 |  | +$3.30 | +$3.57 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 88 | 57 | -$2.95 | 57 | -$3.74 |  | -$13.03 | -$15.38 |
| 5m underdog, 2 min left, 25-40c | 120 | 40 | +$17.74 | 71 | +$5.15 |  | +$25.59 | +$51.97 |
| 5m volatility gap 3 sigma, 4 min left | 31 | 30 | +$2.49 | 22 | +$1.60 |  | +$15.24 | +$15.24 |
| 15m momentum, 11 min left | 338 | 202 | +$3.57 | 276 | -$1.79 |  | +$19.24 | -$12.56 |
| 15m fade, 1 min left | 28 | 13 | -$6.37 | 21 | -$14.10 |  | -$16.31 | -$28.74 |
| 15m BTC-only model, 2 min left, 12c edge | 70 | 20 | -$8.30 | 49 | -$20.17 |  | -$13.93 | -$20.15 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 183 | 166 | +$9.42 | 144 | +$5.22 |  | +$38.83 | +$47.20 |
| 5m buy the 15c dip, sell +10% | 1183 | 845 | -$164.23 | 1006 | -$198.75 |  | -$435.67 | -$671.08 |
| JUMP, sell when bid beats model [Up] | 443 | 278 | -$29.15 | 319 | -$24.89 | -$91.53 | -$69.13 | -$112.56 |
| JUMP, sell when bid beats model [No] | 463 | 290 | +$4.82 | 324 | -$5.82 | +$10.27 | +$12.72 | +$24.08 |
| JUMP, sell when bid beats model [Both] | 770 | 490 | -$20.25 | 570 | -$22.75 | -$69.85 | -$68.54 | -$77.37 |
| JUMP, sell +50% / -50% [Up] | 443 | 296 | -$20.28 | 319 | -$24.41 | -$77.17 | -$38.90 | -$73.96 |
| JUMP, sell +50% / -50% [No] | 463 | 334 | -$5.07 | 324 | -$9.64 | -$10.11 | -$8.59 | -$20.29 |
| JUMP, sell +50% / -50% [Both] | 770 | 544 | -$20.98 | 570 | -$27.49 | -$82.34 | -$56.75 | -$95.72 |
| JUMP, hold to end [Up] | 443 | 328 | -$33.96 | 319 | -$26.22 | -$112.67 | -$104.98 | -$144.39 |
| JUMP, hold to end [No] | 464 | 372 | -$2.35 | 325 | -$4.44 | +$4.57 | +$8.17 | -$19.68 |
| JUMP, hold to end [Both] | 771 | 608 | -$24.49 | 571 | -$23.53 | -$88.12 | -$65.12 | -$112.35 |
| JUMP any second, sell when bid beats model [Up] | 863 | 450 | -$31.24 | 857 | -$46.98 | -$53.67 | -$75.50 | -$116.19 |
| JUMP any second, sell when bid beats model [No] | 867 | 409 | -$0.61 | 864 | -$24.90 | +$5.78 | -$6.18 | +$2.85 |
| JUMP any second, sell when bid beats model [Both] | 1230 | 665 | -$27.71 | 1225 | -$47.52 | -$33.36 | -$95.58 | -$103.00 |
| stream copy: lock at 92%+ | 1117 | 1023 | -$14.11 | 1116 | -$15.81 |  | -$54.27 | -$69.51 |
| stream copy: 92%+ or call at 1:00 | 1298 | 1151 | -$18.33 | 1288 | -$17.61 |  | -$54.89 | -$83.73 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 229 | 214 | +$0.14 | 186 | -$1.14 |  | -$1.44 | -$0.30 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 229 | 164 | +$2.15 | 186 | +$1.24 |  | +$3.13 | +$7.92 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 229 | 192 | +$2.73 | 186 | +$0.29 |  | +$10.37 | +$12.11 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 229 | 214 | +$0.77 | 186 | -$0.51 |  | +$1.45 | +$2.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 229 | 200 | +$4.25 | 186 | +$2.72 |  | +$18.19 | +$20.22 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 229 | 211 | +$4.11 | 186 | +$1.93 |  | +$13.20 | +$18.98 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 229 | 214 | +$0.59 | 186 | -$0.78 |  | +$0.46 | +$1.97 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 229 | 164 | +$2.15 | 186 | +$1.24 |  | +$3.13 | +$7.92 |
| SL 5m, 3 min left, fav 90-97c, no stop | 221 | 207 | +$1.20 | 193 | +$2.63 |  | +$2.61 | +$4.50 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 219 | 148 | +$0.26 | 192 | +$0.98 |  | +$0.01 | +$1.70 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 219 | 176 | +$1.17 | 192 | +$0.96 |  | -$1.92 | +$3.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 219 | 203 | +$0.39 | 192 | +$2.26 |  | +$1.12 | +$1.01 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 219 | 170 | +$0.72 | 192 | +$1.32 |  | +$0.80 | +$2.45 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 219 | 190 | -$0.40 | 192 | +$0.79 |  | -$8.87 | -$4.41 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 219 | 204 | +$0.78 | 192 | +$2.06 |  | -$0.31 | +$2.31 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 219 | 148 | +$0.26 | 192 | +$0.98 |  | +$0.01 | +$1.70 |
| SL 15m, 3 min left, fav 90-97c, no stop | 61 | 59 | +$2.62 | 51 | +$1.71 |  | +$10.86 | +$12.22 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 61 | 45 | +$1.16 | 51 | +$0.75 |  | +$3.27 | +$4.28 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 61 | 50 | +$0.76 | 51 | +$0.01 |  | +$4.44 | +$3.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 61 | 59 | +$2.78 | 51 | +$1.89 |  | +$11.68 | +$13.04 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 61 | 47 | +$0.51 | 51 | +$0.12 |  | +$2.53 | +$1.44 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 61 | 53 | +$0.74 | 51 | +$0.30 |  | +$6.76 | +$3.44 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 61 | 59 | +$2.71 | 51 | +$1.76 |  | +$11.32 | +$12.68 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 61 | 45 | +$1.16 | 51 | +$0.75 |  | +$3.27 | +$4.28 |
| SL 15m, 5 min left, fav 90-97c, no stop | 76 | 71 | +$0.09 | 72 | -$0.25 |  | -$4.41 | -$0.70 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 75 | 48 | +$0.04 | 71 | -$0.00 |  | +$1.00 | -$0.45 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 75 | 58 | +$0.11 | 71 | -$0.18 |  | +$0.20 | +$1.54 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 75 | 68 | -$0.30 | 71 | -$0.71 |  | -$7.05 | -$2.82 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 75 | 55 | +$0.86 | 71 | +$0.23 |  | +$2.67 | +$3.60 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 75 | 64 | +$0.60 | 71 | +$0.42 |  | -$1.14 | +$1.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 75 | 68 | -$0.35 | 71 | -$0.84 |  | -$7.39 | -$3.08 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 75 | 48 | +$0.04 | 71 | -$0.00 |  | +$1.00 | -$0.45 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 2539 | 1229 | -$267.86 |
| rest: favorite 70-90c | 1421 | 1010 | -$70.32 |
| rest: 3c under model | 2488 | 1178 | -$270.69 |
| rest: 15m at best bid | 876 | 437 | -$40.34 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 10758 | $52090.70 | -$3940.70 | 44930 | 101c |
| pair bot: bid and 2c under | 17965 | $88601.50 | -$6481.50 | 77910 | 102c |
| pair bot: tight balance | 8807 | $44342.60 | -$2982.60 | 39070 | 104c |
| pair bot: all window, no balancing | 56448 | $244799.40 | -$20099.40 | 217350 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 18 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$5.22 | 75 | +$2.13 | 69 | +$3.09 | holding up |
| 5m underdog, 2 min left, 25-40c | +$5.15 | 33 | +$14.04 | 38 | -$8.89 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.92 | 21 | +$1.83 | 14 | +$1.09 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.72 | 90 | +$0.11 | 96 | +$2.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$2.63 | 101 | +$1.17 | 92 | +$1.46 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$2.34 | 16 | +$1.35 | 13 | +$0.99 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.26 | 101 | +$0.38 | 91 | +$1.88 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.06 | 101 | +$0.61 | 91 | +$1.45 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.93 | 90 | +$0.10 | 96 | +$1.83 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.89 | 27 | +$1.16 | 24 | +$0.73 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.76 | 27 | +$1.09 | 24 | +$0.67 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.71 | 27 | +$1.05 | 24 | +$0.66 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$1.60 | 11 | +$0.22 | 11 | +$1.38 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$1.32 | 101 | +$0.88 | 91 | +$0.43 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.24 | 90 | +$0.64 | 96 | +$0.60 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.24 | 90 | +$0.64 | 96 | +$0.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.98 | 101 | +$1.13 | 91 | -$0.15 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.98 | 101 | +$1.13 | 91 | -$0.15 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.96 | 101 | +$1.22 | 91 | -$0.26 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.79 | 101 | +$0.42 | 91 | +$0.37 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.75 | 27 | +$0.26 | 24 | +$0.49 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.75 | 27 | +$0.26 | 24 | +$0.49 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.42 | 43 | -$0.21 | 28 | +$0.62 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.30 | 27 | +$0.23 | 24 | +$0.07 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.29 | 90 | +$0.28 | 96 | +$0.01 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$0.23 | 43 | -$0.64 | 28 | +$0.87 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.12 | 27 | +$0.17 | 24 | -$0.05 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.01 | 27 | -$0.06 | 24 | +$0.07 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.00 | 43 | -$0.53 | 28 | +$0.52 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.00 | 43 | -$0.53 | 28 | +$0.52 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.18 | 43 | -$1.04 | 28 | +$0.86 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.25 | 44 | -$1.02 | 28 | +$0.77 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.29 | 8 | +$0.05 | 15 | -$0.35 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$0.51 | 90 | -$1.48 | 96 | +$0.97 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.71 | 43 | -$0.85 | 28 | +$0.14 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.78 | 90 | -$1.73 | 96 | +$0.95 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.84 | 43 | -$0.86 | 28 | +$0.02 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$1.14 | 90 | -$2.09 | 96 | +$0.95 | losing |
| 15m momentum, 11 min left | -$1.79 | 136 | -$2.17 | 140 | +$0.38 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$3.74 | 34 | -$1.80 | 23 | -$1.94 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| JUMP, hold to end [No] | -$4.44 | 158 | +$4.34 | 167 | -$8.79 | losing |
| JUMP, sell when bid beats model [No] | -$5.82 | 158 | +$3.78 | 166 | -$9.60 | losing |
| JUMP, sell +50% / -50% [No] | -$9.64 | 158 | +$3.95 | 166 | -$13.58 | losing |
| 15m fade, 1 min left | -$14.10 | 10 | -$4.72 | 11 | -$9.37 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$15.81 | 575 | -$8.19 | 541 | -$7.62 | losing |
| stream copy: 92%+ or call at 1:00 | -$17.61 | 649 | -$14.22 | 639 | -$3.39 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$20.17 | 25 | -$11.81 | 24 | -$8.37 | losing |
| JUMP, sell when bid beats model [Both] | -$22.75 | 281 | +$1.05 | 289 | -$23.80 | losing |
| JUMP, hold to end [Both] | -$23.53 | 281 | -$0.52 | 290 | -$23.00 | losing |
| JUMP, sell +50% / -50% [Up] | -$24.41 | 152 | -$9.06 | 167 | -$15.35 | losing |
| JUMP, sell when bid beats model [Up] | -$24.89 | 152 | -$4.63 | 167 | -$20.26 | losing |
| JUMP any second, sell when bid beats model [No] | -$24.90 | 434 | -$3.97 | 430 | -$20.93 | losing |
| JUMP, hold to end [Up] | -$26.22 | 152 | -$8.23 | 167 | -$17.99 | losing |
| JUMP, sell +50% / -50% [Both] | -$27.49 | 281 | -$2.65 | 289 | -$24.84 | losing |
| JUMP any second, sell when bid beats model [Up] | -$46.98 | 419 | -$24.37 | 438 | -$22.61 | losing |
| JUMP any second, sell when bid beats model [Both] | -$47.52 | 617 | -$12.18 | 608 | -$35.34 | losing |
| 5m buy the 15c dip, sell +10% | -$198.75 | 511 | -$111.67 | 495 | -$87.09 | losing |
