# Paper results

Updated 2026-12-17 07:13 UTC. 1269 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 37 | 37 | +$3.29 | 28 | +$2.37 |  | +$15.48 | +$15.48 |
| 15m, 3 min left, 90-95c, BTC $50+ | 32 | 32 | +$2.80 | 23 | +$1.90 |  | +$13.15 | +$13.15 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 18 | 17 | +$1.34 | 11 | +$0.60 |  | +$4.50 | +$5.35 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 68 | 46 | +$0.63 | 46 | -$0.39 |  | +$1.45 | +$6.61 |
| 5m underdog, 2 min left, 25-40c | 95 | 32 | +$16.30 | 55 | +$11.20 |  | +$28.03 | +$55.43 |
| 5m volatility gap 3 sigma, 4 min left | 19 | 18 | +$1.19 | 14 | +$0.69 |  | +$8.75 | +$8.75 |
| 15m momentum, 11 min left | 241 | 146 | -$8.34 | 196 | -$4.19 |  | +$8.16 | -$10.34 |
| 15m fade, 1 min left | 20 | 10 | -$1.50 | 14 | -$8.98 |  | -$8.47 | -$18.87 |
| 15m BTC-only model, 2 min left, 12c edge | 55 | 12 | -$9.25 | 39 | -$21.19 |  | -$13.90 | -$16.95 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 126 | 115 | +$7.58 | 98 | +$4.77 |  | +$34.12 | +$38.68 |
| 5m buy the 15c dip, sell +10% | 852 | 604 | -$123.95 | 732 | -$155.29 |  | -$323.99 | -$492.51 |
| JUMP, sell when bid beats model [Up] | 320 | 200 | -$20.82 | 221 | -$15.08 | -$68.80 | -$53.00 | -$80.22 |
| JUMP, sell when bid beats model [No] | 333 | 210 | +$6.30 | 232 | -$3.43 | +$24.65 | +$16.09 | +$32.26 |
| JUMP, sell when bid beats model [Both] | 552 | 353 | -$10.50 | 400 | -$11.93 | -$35.64 | -$47.81 | -$35.77 |
| JUMP, sell +50% / -50% [Up] | 320 | 212 | -$16.12 | 221 | -$18.12 | -$63.23 | -$36.60 | -$62.30 |
| JUMP, sell +50% / -50% [No] | 333 | 244 | +$1.62 | 232 | -$3.93 | +$18.82 | +$12.57 | +$14.28 |
| JUMP, sell +50% / -50% [Both] | 552 | 393 | -$10.31 | 400 | -$16.31 | -$42.14 | -$33.89 | -$47.18 |
| JUMP, hold to end [Up] | 320 | 234 | -$26.71 | 221 | -$19.67 | -$98.77 | -$86.28 | -$107.04 |
| JUMP, hold to end [No] | 334 | 270 | +$3.54 | 233 | -$0.53 | +$19.41 | +$32.94 | +$13.90 |
| JUMP, hold to end [Both] | 553 | 437 | -$12.89 | 401 | -$13.54 | -$56.76 | -$50.17 | -$63.38 |
| JUMP any second, sell when bid beats model [Up] | 620 | 321 | -$25.49 | 615 | -$36.04 | -$48.38 | -$74.01 | -$107.85 |
| JUMP any second, sell when bid beats model [No] | 625 | 299 | +$6.31 | 622 | -$11.09 | +$16.40 | +$6.36 | +$24.56 |
| JUMP any second, sell when bid beats model [Both] | 885 | 475 | -$21.25 | 880 | -$33.57 | -$22.28 | -$66.06 | -$67.22 |
| stream copy: lock at 92%+ | 813 | 745 | -$10.76 | 813 | -$11.63 |  | -$51.42 | -$56.02 |
| stream copy: 92%+ or call at 1:00 | 936 | 831 | -$15.67 | 929 | -$12.76 |  | -$50.18 | -$70.96 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 170 | 158 | -$0.70 | 135 | -$1.98 |  | -$3.80 | -$4.36 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 170 | 123 | +$2.25 | 135 | +$0.25 |  | +$5.47 | +$8.80 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 170 | 144 | +$2.85 | 135 | -$0.33 |  | +$13.08 | +$13.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 170 | 158 | -$0.07 | 135 | -$1.35 |  | -$0.91 | -$1.19 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 170 | 148 | +$2.68 | 135 | +$0.92 |  | +$12.68 | +$12.64 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 170 | 156 | +$2.79 | 135 | +$0.67 |  | +$9.09 | +$12.56 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 170 | 158 | -$0.25 | 135 | -$1.63 |  | -$1.90 | -$2.09 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 170 | 123 | +$2.25 | 135 | +$0.25 |  | +$5.47 | +$8.80 |
| SL 5m, 3 min left, fav 90-97c, no stop | 161 | 149 | -$1.19 | 139 | -$0.38 |  | -$8.08 | -$7.31 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 160 | 108 | +$0.34 | 139 | +$0.74 |  | +$0.85 | +$1.71 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 160 | 128 | +$0.47 | 139 | +$0.04 |  | -$4.57 | +$0.45 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 160 | 146 | -$2.02 | 139 | -$1.10 |  | -$9.63 | -$10.87 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 160 | 126 | +$0.95 | 139 | +$0.96 |  | -$1.13 | +$2.63 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 160 | 137 | -$1.89 | 139 | -$1.12 |  | -$14.19 | -$11.39 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 160 | 147 | -$1.58 | 139 | -$0.90 |  | -$10.85 | -$9.35 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 160 | 108 | +$0.34 | 139 | +$0.74 |  | +$0.85 | +$1.71 |
| SL 15m, 3 min left, fav 90-97c, no stop | 47 | 46 | +$2.75 | 37 | +$1.83 |  | +$12.16 | +$12.97 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 47 | 35 | +$1.02 | 37 | +$0.74 |  | +$2.61 | +$3.68 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 47 | 39 | +$1.02 | 37 | +$0.40 |  | +$4.69 | +$4.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 47 | 46 | +$2.86 | 37 | +$1.94 |  | +$12.73 | +$13.53 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 47 | 37 | +$0.97 | 37 | +$0.64 |  | +$3.65 | +$3.81 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 47 | 42 | +$1.41 | 37 | +$1.01 |  | +$7.66 | +$6.20 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 47 | 46 | +$2.82 | 37 | +$1.87 |  | +$12.52 | +$13.33 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 47 | 35 | +$1.02 | 37 | +$0.74 |  | +$2.61 | +$3.68 |
| SL 15m, 5 min left, fav 90-97c, no stop | 60 | 56 | +$0.11 | 57 | -$0.13 |  | -$3.70 | -$0.55 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 59 | 36 | -$0.29 | 56 | -$0.54 |  | -$0.25 | -$1.98 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 59 | 45 | -$0.04 | 56 | -$0.48 |  | +$0.44 | +$0.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 59 | 53 | -$0.28 | 56 | -$0.59 |  | -$6.34 | -$2.66 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 59 | 42 | +$0.45 | 56 | -$0.30 |  | +$1.73 | +$1.66 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 59 | 51 | +$0.53 | 56 | +$0.11 |  | -$0.54 | +$1.23 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 59 | 53 | -$0.33 | 56 | -$0.72 |  | -$6.68 | -$2.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 59 | 36 | -$0.29 | 56 | -$0.54 |  | -$0.25 | -$1.98 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1835 | 887 | -$190.93 |
| rest: favorite 70-90c | 1029 | 728 | -$54.22 |
| rest: 3c under model | 1802 | 854 | -$194.35 |
| rest: 15m at best bid | 634 | 316 | -$26.31 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 7772 | $37553.00 | -$2813.00 | 32480 | 101c |
| pair bot: bid and 2c under | 13007 | $64052.50 | -$4712.50 | 56400 | 102c |
| pair bot: tight balance | 6379 | $32147.20 | -$2207.20 | 28330 | 104c |
| pair bot: all window, no balancing | 40745 | $176754.80 | -$15364.80 | 156770 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 8 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$11.20 | 22 | +$7.29 | 33 | +$3.91 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$4.77 | 55 | +$2.88 | 43 | +$1.89 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.37 | 13 | +$1.07 | 15 | +$1.30 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.94 | 19 | +$0.40 | 18 | +$1.54 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.90 | 10 | +$0.82 | 13 | +$1.08 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.87 | 19 | +$0.34 | 18 | +$1.54 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.83 | 19 | +$0.30 | 18 | +$1.54 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.01 | 19 | -$0.53 | 18 | +$1.54 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.96 | 76 | +$0.78 | 63 | +$0.18 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$0.92 | 59 | -$1.17 | 76 | +$2.09 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.74 | 19 | -$0.32 | 18 | +$1.06 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.74 | 19 | -$0.32 | 18 | +$1.06 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.74 | 76 | +$1.29 | 63 | -$0.55 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.74 | 76 | +$1.29 | 63 | -$0.55 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.69 | 9 | -$0.08 | 5 | +$0.77 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.67 | 59 | -$0.51 | 76 | +$1.18 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.64 | 19 | -$0.34 | 18 | +$0.98 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.60 | 8 | +$0.05 | 3 | +$0.54 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.40 | 19 | -$0.56 | 18 | +$0.95 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.25 | 59 | +$0.15 | 76 | +$0.10 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.25 | 59 | +$0.15 | 76 | +$0.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.11 | 29 | -$0.12 | 27 | +$0.23 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.04 | 76 | +$1.41 | 63 | -$1.37 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.13 | 30 | -$0.99 | 27 | +$0.86 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.30 | 29 | -$0.72 | 27 | +$0.42 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.33 | 59 | -$0.57 | 76 | +$0.23 | losing |
| SL 5m, 3 min left, fav 90-97c, no stop | -$0.38 | 76 | +$2.15 | 63 | -$2.53 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.39 | 22 | +$0.93 | 24 | -$1.33 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.48 | 29 | -$1.17 | 27 | +$0.69 | losing |
| JUMP, hold to end [No] | -$0.53 | 111 | +$1.17 | 122 | -$1.70 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.54 | 29 | -$0.35 | 27 | -$0.18 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.54 | 29 | -$0.35 | 27 | -$0.18 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.59 | 29 | -$0.82 | 27 | +$0.22 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.72 | 29 | -$0.82 | 27 | +$0.10 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.90 | 76 | +$1.45 | 63 | -$2.35 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.10 | 76 | +$1.15 | 63 | -$2.25 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.12 | 76 | +$1.36 | 63 | -$2.48 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.35 | 59 | -$2.60 | 76 | +$1.25 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.63 | 59 | -$2.85 | 76 | +$1.23 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$1.98 | 59 | -$3.21 | 76 | +$1.23 | losing |
| JUMP, sell when bid beats model [No] | -$3.43 | 111 | +$4.70 | 121 | -$8.13 | losing |
| JUMP, sell +50% / -50% [No] | -$3.93 | 111 | +$4.92 | 121 | -$8.85 | losing |
| 15m momentum, 11 min left | -$4.19 | 98 | +$2.18 | 98 | -$6.37 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| 15m fade, 1 min left | -$8.98 | 7 | -$2.63 | 7 | -$6.34 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$11.09 | 308 | -$0.16 | 314 | -$10.93 | losing |
| stream copy: lock at 92%+ | -$11.63 | 413 | -$4.21 | 400 | -$7.42 | losing |
| JUMP, sell when bid beats model [Both] | -$11.93 | 201 | +$1.95 | 199 | -$13.88 | losing |
| stream copy: 92%+ or call at 1:00 | -$12.76 | 468 | -$10.00 | 461 | -$2.77 | losing |
| JUMP, hold to end [Both] | -$13.54 | 201 | +$1.56 | 200 | -$15.10 | losing |
| JUMP, sell when bid beats model [Up] | -$15.08 | 111 | -$4.62 | 110 | -$10.46 | losing |
| JUMP, sell +50% / -50% [Both] | -$16.31 | 201 | +$1.08 | 199 | -$17.39 | losing |
| JUMP, sell +50% / -50% [Up] | -$18.12 | 111 | -$6.79 | 110 | -$11.32 | losing |
| JUMP, hold to end [Up] | -$19.67 | 111 | -$5.25 | 110 | -$14.42 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$21.19 | 17 | -$9.18 | 22 | -$12.01 | losing |
| JUMP any second, sell when bid beats model [Both] | -$33.57 | 444 | -$7.40 | 436 | -$26.17 | losing |
| JUMP any second, sell when bid beats model [Up] | -$36.04 | 309 | -$20.59 | 306 | -$15.45 | losing |
| 5m buy the 15c dip, sell +10% | -$155.29 | 368 | -$67.24 | 364 | -$88.04 | losing |
