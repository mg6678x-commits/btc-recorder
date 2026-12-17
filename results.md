# Paper results

Updated 2026-12-17 01:11 UTC. 1173 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 33 | 33 | +$2.94 | 26 | +$2.22 |  | +$13.72 | +$13.72 |
| 15m, 3 min left, 90-95c, BTC $50+ | 28 | 28 | +$2.45 | 21 | +$1.74 |  | +$11.39 | +$11.39 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 18 | 17 | +$1.34 | 11 | +$0.60 |  | +$4.50 | +$5.35 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 54 | 35 | -$1.67 | 36 | -$2.51 |  | +$1.50 | -$3.43 |
| 5m underdog, 2 min left, 25-40c | 91 | 30 | +$10.55 | 52 | +$4.53 |  | +$19.06 | +$47.48 |
| 5m volatility gap 3 sigma, 4 min left | 17 | 16 | +$0.92 | 13 | +$0.47 |  | +$7.41 | +$7.41 |
| 15m momentum, 11 min left | 223 | 139 | -$1.49 | 181 | +$3.30 |  | +$17.33 | +$4.14 |
| 15m fade, 1 min left | 17 | 10 | +$1.56 | 11 | -$5.79 |  | -$4.40 | -$6.65 |
| 15m BTC-only model, 2 min left, 12c edge | 47 | 11 | -$10.22 | 33 | -$14.89 |  | -$13.85 | -$16.90 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 114 | 104 | +$6.87 | 90 | +$4.49 |  | +$31.90 | +$35.32 |
| 5m buy the 15c dip, sell +10% | 785 | 558 | -$116.34 | 672 | -$145.02 |  | -$305.31 | -$457.22 |
| JUMP, sell when bid beats model [Up] | 291 | 182 | -$16.99 | 202 | -$9.99 | -$56.27 | -$40.44 | -$65.19 |
| JUMP, sell when bid beats model [No] | 314 | 199 | +$6.17 | 213 | -$2.82 | +$26.84 | +$15.83 | +$31.59 |
| JUMP, sell when bid beats model [Both] | 513 | 329 | -$7.11 | 370 | -$7.35 | -$22.10 | -$33.64 | -$19.27 |
| JUMP, sell +50% / -50% [Up] | 291 | 194 | -$11.69 | 202 | -$12.38 | -$50.85 | -$22.93 | -$45.03 |
| JUMP, sell +50% / -50% [No] | 314 | 231 | +$2.09 | 213 | -$2.58 | +$19.88 | +$15.48 | +$16.80 |
| JUMP, sell +50% / -50% [Both] | 513 | 368 | -$5.72 | 370 | -$10.33 | -$26.43 | -$18.36 | -$26.26 |
| JUMP, hold to end [Up] | 291 | 214 | -$20.88 | 202 | -$11.94 | -$76.97 | -$67.41 | -$84.17 |
| JUMP, hold to end [No] | 315 | 255 | +$2.10 | 214 | -$1.42 | +$19.14 | +$27.47 | +$6.14 |
| JUMP, hold to end [Both] | 514 | 409 | -$7.30 | 371 | -$6.13 | -$33.15 | -$30.22 | -$38.43 |
| JUMP any second, sell when bid beats model [Up] | 568 | 292 | -$24.24 | 563 | -$31.71 | -$44.27 | -$71.24 | -$105.01 |
| JUMP any second, sell when bid beats model [No] | 584 | 278 | +$6.50 | 582 | -$9.53 | +$15.16 | +$6.88 | +$23.10 |
| JUMP any second, sell when bid beats model [Both] | 819 | 440 | -$15.20 | 815 | -$25.39 | -$12.93 | -$51.36 | -$46.09 |
| stream copy: lock at 92%+ | 752 | 686 | -$13.00 | 752 | -$13.93 |  | -$64.55 | -$67.04 |
| stream copy: 92%+ or call at 1:00 | 864 | 766 | -$15.69 | 857 | -$15.89 |  | -$57.29 | -$72.08 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 153 | 142 | -$0.77 | 122 | -$1.90 |  | -$3.46 | -$4.64 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 153 | 112 | +$2.37 | 122 | +$0.78 |  | +$6.51 | +$9.67 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 153 | 132 | +$3.64 | 122 | +$0.89 |  | +$15.07 | +$17.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 153 | 142 | -$0.13 | 122 | -$1.27 |  | -$0.57 | -$1.46 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 153 | 135 | +$2.61 | 122 | +$0.91 |  | +$12.21 | +$12.38 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 153 | 141 | +$3.38 | 122 | +$1.37 |  | +$13.12 | +$15.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 153 | 142 | -$0.31 | 122 | -$1.55 |  | -$1.56 | -$2.37 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 153 | 112 | +$2.37 | 122 | +$0.78 |  | +$6.51 | +$9.67 |
| SL 5m, 3 min left, fav 90-97c, no stop | 146 | 135 | -$1.08 | 125 | -$0.22 |  | -$6.94 | -$6.72 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 145 | 97 | +$0.23 | 125 | +$0.67 |  | +$0.81 | +$1.65 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 145 | 116 | +$0.62 | 125 | +$0.64 |  | -$2.84 | +$1.40 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 145 | 132 | -$1.91 | 125 | -$0.95 |  | -$8.49 | -$10.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 145 | 113 | +$0.54 | 125 | +$0.42 |  | -$2.03 | +$0.88 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 145 | 124 | -$1.13 | 125 | -$0.35 |  | -$9.24 | -$7.43 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 145 | 133 | -$1.48 | 125 | -$0.75 |  | -$9.70 | -$8.76 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 145 | 97 | +$0.23 | 125 | +$0.67 |  | +$0.81 | +$1.65 |
| SL 15m, 3 min left, fav 90-97c, no stop | 43 | 42 | +$2.40 | 35 | +$1.68 |  | +$10.40 | +$11.20 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 43 | 31 | +$0.67 | 35 | +$0.59 |  | +$0.93 | +$1.92 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 43 | 35 | +$0.66 | 35 | +$0.24 |  | +$2.93 | +$2.68 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 43 | 42 | +$2.51 | 35 | +$1.79 |  | +$10.96 | +$11.77 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 43 | 33 | +$0.62 | 35 | +$0.48 |  | +$1.88 | +$2.05 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 43 | 38 | +$1.06 | 35 | +$0.86 |  | +$5.89 | +$4.43 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 43 | 42 | +$2.47 | 35 | +$1.72 |  | +$10.76 | +$11.56 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 43 | 31 | +$0.67 | 35 | +$0.59 |  | +$0.93 | +$1.92 |
| SL 15m, 5 min left, fav 90-97c, no stop | 54 | 50 | -$0.28 | 52 | -$0.45 |  | -$5.65 | -$2.49 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 53 | 32 | -$0.32 | 51 | -$0.49 |  | -$0.62 | -$2.02 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 53 | 39 | -$0.43 | 51 | -$0.80 |  | -$1.12 | -$1.06 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 53 | 47 | -$0.67 | 51 | -$0.92 |  | -$7.90 | -$4.61 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 53 | 36 | +$0.06 | 51 | -$0.62 |  | +$0.47 | -$0.08 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 53 | 45 | +$0.14 | 51 | -$0.21 |  | -$2.10 | -$0.72 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 53 | 47 | -$0.72 | 51 | -$1.04 |  | -$8.24 | -$4.87 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 53 | 32 | -$0.32 | 51 | -$0.49 |  | -$0.62 | -$2.02 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1698 | 822 | -$161.60 |
| rest: favorite 70-90c | 945 | 667 | -$50.25 |
| rest: 3c under model | 1670 | 794 | -$166.49 |
| rest: 15m at best bid | 586 | 292 | -$23.25 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 7219 | $34800.70 | -$2510.70 | 30190 | 101c |
| pair bot: bid and 2c under | 12134 | $59691.80 | -$4291.80 | 52680 | 102c |
| pair bot: tight balance | 5942 | $29898.20 | -$1998.20 | 26370 | 103c |
| pair bot: all window, no balancing | 37933 | $164684.00 | -$14294.00 | 146170 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 4 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$4.53 | 19 | +$5.19 | 33 | -$0.66 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$4.49 | 46 | +$2.57 | 44 | +$1.92 | holding up |
| 15m momentum, 11 min left | +$3.30 | 88 | -$1.52 | 93 | +$4.82 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.22 | 13 | +$1.07 | 13 | +$1.15 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.79 | 19 | +$0.40 | 16 | +$1.39 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.74 | 10 | +$0.82 | 11 | +$0.93 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.72 | 19 | +$0.34 | 16 | +$1.39 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.68 | 19 | +$0.30 | 16 | +$1.39 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$1.37 | 56 | -$0.56 | 66 | +$1.94 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$0.91 | 56 | -$1.35 | 66 | +$2.25 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.89 | 56 | -$0.42 | 66 | +$1.31 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.86 | 19 | -$0.53 | 16 | +$1.39 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.78 | 56 | -$0.05 | 66 | +$0.83 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.78 | 56 | -$0.05 | 66 | +$0.83 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.67 | 71 | +$1.22 | 54 | -$0.55 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.67 | 71 | +$1.22 | 54 | -$0.55 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.64 | 71 | +$1.47 | 54 | -$0.82 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.60 | 8 | +$0.05 | 3 | +$0.54 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.59 | 19 | -$0.32 | 16 | +$0.91 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.59 | 19 | -$0.32 | 16 | +$0.91 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.48 | 19 | -$0.34 | 16 | +$0.82 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.47 | 7 | -$0.31 | 6 | +$0.78 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.42 | 71 | +$0.83 | 54 | -$0.41 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.24 | 19 | -$0.56 | 16 | +$0.80 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.21 | 27 | +$0.05 | 24 | -$0.27 | losing |
| SL 5m, 3 min left, fav 90-97c, no stop | -$0.22 | 71 | +$2.95 | 54 | -$3.18 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.35 | 71 | +$1.48 | 54 | -$1.84 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.45 | 28 | -$0.10 | 24 | -$0.35 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.49 | 27 | -$0.32 | 24 | -$0.17 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.49 | 27 | -$0.32 | 24 | -$0.17 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.62 | 27 | -$0.63 | 24 | +$0.01 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.75 | 71 | +$2.18 | 54 | -$2.93 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.80 | 27 | -$1.06 | 24 | +$0.26 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.92 | 27 | -$0.08 | 24 | -$0.84 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.95 | 71 | +$1.78 | 54 | -$2.73 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.04 | 27 | -$0.13 | 24 | -$0.91 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.27 | 56 | -$1.91 | 66 | +$0.64 | losing |
| JUMP, hold to end [No] | -$1.42 | 102 | +$1.53 | 112 | -$2.95 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.55 | 56 | -$2.17 | 66 | +$0.62 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$1.90 | 56 | -$2.52 | 66 | +$0.62 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.51 | 22 | +$0.93 | 14 | -$3.44 | losing |
| JUMP, sell +50% / -50% [No] | -$2.58 | 102 | +$4.72 | 111 | -$7.30 | losing |
| JUMP, sell when bid beats model [No] | -$2.82 | 102 | +$4.68 | 111 | -$7.50 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| 15m fade, 1 min left | -$5.79 | 7 | -$2.63 | 4 | -$3.15 | unproven: under 30 trades |
| JUMP, hold to end [Both] | -$6.13 | 186 | +$3.02 | 185 | -$9.15 | losing |
| JUMP, sell when bid beats model [Both] | -$7.35 | 186 | +$3.19 | 184 | -$10.54 | losing |
| JUMP any second, sell when bid beats model [No] | -$9.53 | 285 | -$0.01 | 297 | -$9.52 | losing |
| JUMP, sell when bid beats model [Up] | -$9.99 | 104 | -$4.18 | 98 | -$5.81 | losing |
| JUMP, sell +50% / -50% [Both] | -$10.33 | 186 | +$1.03 | 184 | -$11.36 | losing |
| JUMP, hold to end [Up] | -$11.94 | 104 | -$4.97 | 98 | -$6.97 | losing |
| JUMP, sell +50% / -50% [Up] | -$12.38 | 104 | -$7.14 | 98 | -$5.24 | losing |
| stream copy: lock at 92%+ | -$13.93 | 384 | -$0.03 | 368 | -$13.89 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$14.89 | 16 | -$8.12 | 17 | -$6.77 | losing |
| stream copy: 92%+ or call at 1:00 | -$15.89 | 434 | -$5.44 | 423 | -$10.45 | losing |
| JUMP any second, sell when bid beats model [Both] | -$25.39 | 409 | -$6.43 | 406 | -$18.96 | losing |
| JUMP any second, sell when bid beats model [Up] | -$31.71 | 282 | -$17.64 | 281 | -$14.07 | losing |
| 5m buy the 15c dip, sell +10% | -$145.02 | 339 | -$60.59 | 333 | -$84.43 | losing |
