# Paper results

Updated 2026-12-16 21:10 UTC. 1109 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 4 | 0 | -$4.08 | 4 | -$4.27 |  | -$4.08 | -$4.08 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 32 | 32 | +$2.84 | 26 | +$2.22 |  | +$13.23 | +$13.23 |
| 15m, 3 min left, 90-95c, BTC $50+ | 27 | 27 | +$2.35 | 21 | +$1.74 |  | +$10.90 | +$10.90 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 18 | 17 | +$1.34 | 11 | +$0.60 |  | +$4.50 | +$5.35 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 54 | 35 | -$1.67 | 36 | -$2.51 |  | +$1.50 | -$3.43 |
| 5m underdog, 2 min left, 25-40c | 85 | 29 | +$12.93 | 48 | +$5.29 |  | +$19.12 | +$50.58 |
| 5m volatility gap 3 sigma, 4 min left | 15 | 14 | +$0.66 | 11 | +$0.22 |  | +$6.11 | +$6.11 |
| 15m momentum, 11 min left | 211 | 130 | -$3.04 | 171 | +$2.59 |  | +$15.37 | +$1.09 |
| 15m fade, 1 min left | 16 | 9 | +$0.95 | 11 | -$5.79 |  | -$5.00 | -$9.07 |
| 15m BTC-only model, 2 min left, 12c edge | 44 | 10 | -$9.18 | 30 | -$13.86 |  | -$10.77 | -$13.82 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 108 | 98 | +$6.26 | 85 | +$3.95 |  | +$28.84 | +$32.25 |
| 5m buy the 15c dip, sell +10% | 742 | 536 | -$99.60 | 636 | -$127.50 |  | -$264.99 | -$395.30 |
| JUMP, sell when bid beats model [Up] | 278 | 170 | -$19.61 | 194 | -$11.03 | -$62.84 | -$49.50 | -$76.02 |
| JUMP, sell when bid beats model [No] | 300 | 187 | +$4.40 | 203 | -$3.67 | +$21.15 | +$12.04 | +$24.35 |
| JUMP, sell when bid beats model [Both] | 487 | 306 | -$11.36 | 352 | -$9.24 | -$33.63 | -$48.58 | -$37.69 |
| JUMP, sell +50% / -50% [Up] | 278 | 182 | -$14.07 | 194 | -$13.26 | -$57.18 | -$31.04 | -$54.90 |
| JUMP, sell +50% / -50% [No] | 300 | 218 | -$0.10 | 203 | -$3.92 | +$13.90 | +$7.28 | +$6.10 |
| JUMP, sell +50% / -50% [Both] | 487 | 344 | -$10.14 | 352 | -$12.54 | -$37.99 | -$33.65 | -$45.98 |
| JUMP, hold to end [Up] | 278 | 202 | -$22.85 | 194 | -$12.38 | -$82.88 | -$73.59 | -$93.28 |
| JUMP, hold to end [No] | 301 | 241 | -$1.36 | 204 | -$4.03 | +$10.63 | +$10.19 | -$11.15 |
| JUMP, hold to end [Both] | 488 | 384 | -$12.58 | 353 | -$9.18 | -$46.83 | -$53.35 | -$64.63 |
| JUMP any second, sell when bid beats model [Up] | 539 | 271 | -$28.48 | 534 | -$35.09 | -$50.83 | -$79.19 | -$117.58 |
| JUMP any second, sell when bid beats model [No] | 558 | 262 | +$2.41 | 556 | -$11.81 | +$9.00 | -$0.24 | +$10.97 |
| JUMP any second, sell when bid beats model [Both] | 776 | 410 | -$19.68 | 772 | -$28.86 | -$21.84 | -$56.99 | -$61.36 |
| stream copy: lock at 92%+ | 710 | 646 | -$13.84 | 710 | -$14.61 |  | -$66.75 | -$71.06 |
| stream copy: 92%+ or call at 1:00 | 817 | 721 | -$18.10 | 810 | -$18.07 |  | -$66.97 | -$83.65 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 143 | 132 | -$1.59 | 112 | -$2.70 |  | -$7.58 | -$8.77 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 143 | 104 | +$2.07 | 112 | +$0.51 |  | +$5.98 | +$8.58 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 143 | 123 | +$3.09 | 112 | +$0.38 |  | +$13.48 | +$14.79 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 143 | 132 | -$0.96 | 112 | -$2.07 |  | -$4.69 | -$5.59 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 143 | 125 | +$1.79 | 112 | +$0.11 |  | +$8.80 | +$8.26 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 143 | 131 | +$2.55 | 112 | +$0.57 |  | +$9.00 | +$11.46 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 143 | 132 | -$1.14 | 112 | -$2.34 |  | -$5.68 | -$6.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 143 | 104 | +$2.07 | 112 | +$0.51 |  | +$5.98 | +$8.58 |
| SL 5m, 3 min left, fav 90-97c, no stop | 139 | 129 | -$0.54 | 119 | -$0.67 |  | -$3.88 | -$3.85 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 138 | 95 | +$1.02 | 119 | +$1.25 |  | +$1.78 | +$3.76 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 138 | 111 | +$0.85 | 119 | +$0.52 |  | -$1.79 | +$2.66 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 138 | 126 | -$1.41 | 119 | -$1.39 |  | -$5.60 | -$7.62 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 138 | 109 | +$0.88 | 119 | +$0.51 |  | -$1.10 | +$2.41 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 138 | 118 | -$0.85 | 119 | -$0.80 |  | -$7.24 | -$5.88 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 138 | 127 | -$1.02 | 119 | -$1.19 |  | -$6.98 | -$6.31 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 138 | 95 | +$1.02 | 119 | +$1.25 |  | +$1.78 | +$3.76 |
| SL 15m, 3 min left, fav 90-97c, no stop | 42 | 41 | +$2.30 | 35 | +$1.68 |  | +$9.91 | +$10.72 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 42 | 30 | +$0.57 | 35 | +$0.59 |  | +$0.64 | +$1.44 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 42 | 34 | +$0.57 | 35 | +$0.24 |  | +$2.44 | +$2.20 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 42 | 41 | +$2.41 | 35 | +$1.79 |  | +$10.48 | +$11.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 42 | 32 | +$0.52 | 35 | +$0.48 |  | +$1.40 | +$1.57 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 42 | 37 | +$0.96 | 35 | +$0.86 |  | +$5.41 | +$3.95 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 42 | 41 | +$2.37 | 35 | +$1.72 |  | +$10.27 | +$11.08 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 42 | 30 | +$0.57 | 35 | +$0.59 |  | +$0.64 | +$1.44 |
| SL 15m, 5 min left, fav 90-97c, no stop | 52 | 48 | -$0.44 | 50 | -$0.62 |  | -$6.46 | -$3.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 51 | 32 | -$0.09 | 49 | -$0.24 |  | +$0.08 | -$1.00 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 51 | 38 | -$0.24 | 49 | -$0.63 |  | +$0.00 | -$0.06 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 51 | 46 | -$0.19 | 49 | -$0.45 |  | -$5.37 | -$2.21 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 51 | 36 | +$0.43 | 49 | -$0.23 |  | +$1.86 | +$1.66 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 51 | 44 | +$0.50 | 49 | +$0.20 |  | -$0.14 | +$1.13 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 51 | 46 | -$0.08 | 49 | -$0.45 |  | -$4.88 | -$1.63 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 51 | 32 | -$0.09 | 49 | -$0.24 |  | +$0.08 | -$1.00 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1606 | 778 | -$153.07 |
| rest: favorite 70-90c | 899 | 635 | -$46.66 |
| rest: 3c under model | 1581 | 753 | -$152.72 |
| rest: 15m at best bid | 554 | 276 | -$23.37 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 6816 | $32800.80 | -$2280.80 | 28510 | 101c |
| pair bot: bid and 2c under | 11478 | $56376.20 | -$3916.20 | 49880 | 102c |
| pair bot: tight balance | 5605 | $28153.80 | -$1843.80 | 24860 | 103c |
| pair bot: all window, no balancing | 35889 | $156023.60 | -$12913.60 | 138990 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 11 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$5.29 | 18 | +$6.24 | 30 | -$0.95 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$3.95 | 43 | +$2.15 | 42 | +$1.81 | holding up |
| 15m momentum, 11 min left | +$2.59 | 84 | -$4.21 | 87 | +$6.80 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.22 | 10 | +$0.82 | 16 | +$1.40 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.79 | 16 | +$0.15 | 19 | +$1.64 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.74 | 7 | +$0.56 | 14 | +$1.18 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.72 | 16 | +$0.08 | 19 | +$1.64 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.68 | 16 | +$0.04 | 19 | +$1.64 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.25 | 66 | +$1.29 | 53 | -$0.03 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$1.25 | 66 | +$1.29 | 53 | -$0.03 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.86 | 16 | +$0.17 | 19 | +$0.69 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.60 | 6 | -$0.27 | 5 | +$0.86 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.59 | 16 | +$0.02 | 19 | +$0.57 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.59 | 16 | +$0.02 | 19 | +$0.57 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.57 | 53 | +$0.06 | 59 | +$0.52 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.52 | 66 | +$1.56 | 53 | -$1.04 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.51 | 66 | +$1.59 | 53 | -$1.08 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.51 | 53 | +$0.26 | 59 | +$0.25 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.51 | 53 | +$0.26 | 59 | +$0.25 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.48 | 16 | -$0.03 | 19 | +$0.51 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.38 | 53 | -$0.12 | 59 | +$0.50 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.24 | 16 | -$0.12 | 19 | +$0.36 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.22 | 7 | -$0.31 | 4 | +$0.53 | unproven: under 30 trades |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.20 | 27 | +$0.05 | 22 | +$0.14 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$0.11 | 53 | -$0.50 | 59 | +$0.61 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.23 | 27 | -$0.63 | 22 | +$0.40 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.24 | 27 | -$0.32 | 22 | +$0.08 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.24 | 27 | -$0.32 | 22 | +$0.08 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.45 | 27 | -$0.08 | 22 | -$0.37 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.45 | 27 | -$0.13 | 22 | -$0.32 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.62 | 28 | -$0.10 | 22 | -$0.52 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.63 | 27 | -$1.06 | 22 | +$0.43 | losing |
| SL 5m, 3 min left, fav 90-97c, no stop | -$0.67 | 66 | +$3.71 | 53 | -$4.38 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.80 | 66 | +$2.03 | 53 | -$2.83 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.19 | 66 | +$2.94 | 53 | -$4.13 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.39 | 66 | +$2.49 | 53 | -$3.89 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$2.07 | 53 | -$1.12 | 59 | -$0.94 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.34 | 53 | -$1.34 | 59 | -$1.00 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.51 | 22 | +$0.93 | 14 | -$3.44 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.70 | 53 | -$1.69 | 59 | -$1.00 | losing |
| JUMP, sell when bid beats model [No] | -$3.67 | 97 | +$3.06 | 106 | -$6.73 | losing |
| JUMP, sell +50% / -50% [No] | -$3.92 | 97 | +$3.70 | 106 | -$7.62 | losing |
| JUMP, hold to end [No] | -$4.03 | 97 | -$0.60 | 107 | -$3.43 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| 15m fade, 1 min left | -$5.79 | 7 | -$2.63 | 4 | -$3.15 | unproven: under 30 trades |
| JUMP, hold to end [Both] | -$9.18 | 173 | -$1.57 | 180 | -$7.60 | losing |
| JUMP, sell when bid beats model [Both] | -$9.24 | 173 | -$0.81 | 179 | -$8.43 | losing |
| JUMP, sell when bid beats model [Up] | -$11.03 | 96 | -$6.56 | 98 | -$4.47 | losing |
| JUMP any second, sell when bid beats model [No] | -$11.81 | 270 | +$0.33 | 286 | -$12.14 | losing |
| JUMP, hold to end [Up] | -$12.38 | 96 | -$7.43 | 98 | -$4.94 | losing |
| JUMP, sell +50% / -50% [Both] | -$12.54 | 173 | -$2.22 | 179 | -$10.32 | losing |
| JUMP, sell +50% / -50% [Up] | -$13.26 | 96 | -$9.38 | 98 | -$3.88 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$13.86 | 15 | -$7.05 | 15 | -$6.80 | losing |
| stream copy: lock at 92%+ | -$14.61 | 365 | -$0.27 | 345 | -$14.34 | losing |
| stream copy: 92%+ or call at 1:00 | -$18.07 | 412 | -$4.74 | 398 | -$13.33 | losing |
| JUMP any second, sell when bid beats model [Both] | -$28.86 | 389 | -$7.90 | 383 | -$20.96 | losing |
| JUMP any second, sell when bid beats model [Up] | -$35.09 | 268 | -$17.34 | 266 | -$17.75 | losing |
| 5m buy the 15c dip, sell +10% | -$127.50 | 321 | -$55.60 | 315 | -$71.90 | losing |
