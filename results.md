# Paper results

Updated 2026-12-17 05:13 UTC. 1236 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 36 | 36 | +$3.21 | 28 | +$2.37 |  | +$15.06 | +$15.06 |
| 15m, 3 min left, 90-95c, BTC $50+ | 31 | 31 | +$2.72 | 23 | +$1.90 |  | +$12.73 | +$12.73 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 18 | 17 | +$1.34 | 11 | +$0.60 |  | +$4.50 | +$5.35 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 61 | 40 | -$1.16 | 40 | -$1.91 |  | -$1.05 | -$1.25 |
| 5m underdog, 2 min left, 25-40c | 95 | 32 | +$16.30 | 55 | +$11.20 |  | +$28.03 | +$55.43 |
| 5m volatility gap 3 sigma, 4 min left | 18 | 17 | +$1.03 | 13 | +$0.47 |  | +$7.95 | +$7.95 |
| 15m momentum, 11 min left | 235 | 146 | -$2.28 | 190 | +$2.01 |  | +$14.22 | -$1.25 |
| 15m fade, 1 min left | 17 | 10 | +$1.56 | 11 | -$5.79 |  | -$4.40 | -$6.65 |
| 15m BTC-only model, 2 min left, 12c edge | 50 | 11 | -$13.27 | 36 | -$18.06 |  | -$16.90 | -$19.95 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 120 | 110 | +$7.73 | 93 | +$4.96 |  | +$36.20 | +$39.61 |
| 5m buy the 15c dip, sell +10% | 828 | 589 | -$117.96 | 710 | -$146.51 |  | -$310.87 | -$464.04 |
| JUMP, sell when bid beats model [Up] | 313 | 195 | -$20.36 | 218 | -$14.11 | -$67.05 | -$50.76 | -$77.84 |
| JUMP, sell when bid beats model [No] | 324 | 204 | +$6.48 | 223 | -$3.06 | +$26.29 | +$16.91 | +$33.83 |
| JUMP, sell when bid beats model [Both] | 539 | 344 | -$10.14 | 390 | -$11.07 | -$33.69 | -$45.67 | -$33.45 |
| JUMP, sell +50% / -50% [Up] | 313 | 207 | -$15.53 | 218 | -$16.80 | -$61.41 | -$34.00 | -$59.27 |
| JUMP, sell +50% / -50% [No] | 324 | 237 | +$1.48 | 223 | -$4.05 | +$20.12 | +$11.82 | +$13.94 |
| JUMP, sell +50% / -50% [Both] | 539 | 383 | -$10.13 | 390 | -$15.65 | -$40.39 | -$32.94 | -$46.30 |
| JUMP, hold to end [Up] | 313 | 229 | -$25.21 | 218 | -$17.69 | -$94.18 | -$80.01 | -$99.46 |
| JUMP, hold to end [No] | 325 | 262 | +$3.10 | 224 | -$0.91 | +$19.94 | +$31.23 | +$11.90 |
| JUMP, hold to end [Both] | 540 | 426 | -$12.57 | 391 | -$12.87 | -$55.32 | -$46.86 | -$61.61 |
| JUMP any second, sell when bid beats model [Up] | 604 | 311 | -$25.99 | 599 | -$34.86 | -$50.26 | -$74.67 | -$110.56 |
| JUMP any second, sell when bid beats model [No] | 611 | 290 | +$5.15 | 609 | -$11.58 | +$14.73 | +$4.54 | +$20.04 |
| JUMP any second, sell when bid beats model [Both] | 863 | 462 | -$19.49 | 859 | -$31.12 | -$20.18 | -$62.88 | -$60.15 |
| stream copy: lock at 92%+ | 790 | 722 | -$12.52 | 790 | -$13.37 |  | -$60.25 | -$64.85 |
| stream copy: 92%+ or call at 1:00 | 911 | 806 | -$18.32 | 904 | -$15.43 |  | -$62.74 | -$84.15 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 162 | 150 | -$1.16 | 128 | -$2.42 |  | -$6.10 | -$6.66 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 162 | 118 | +$2.36 | 128 | +$0.43 |  | +$6.04 | +$9.43 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 162 | 138 | +$3.29 | 128 | +$0.47 |  | +$13.65 | +$15.14 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 162 | 150 | -$0.53 | 128 | -$1.80 |  | -$3.21 | -$3.48 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 162 | 142 | +$2.65 | 128 | +$0.70 |  | +$12.27 | +$12.49 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 162 | 149 | +$3.07 | 128 | +$0.93 |  | +$10.91 | +$13.99 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 162 | 150 | -$0.71 | 128 | -$2.07 |  | -$4.20 | -$4.39 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 162 | 118 | +$2.36 | 128 | +$0.43 |  | +$6.04 | +$9.43 |
| SL 5m, 3 min left, fav 90-97c, no stop | 157 | 145 | -$1.45 | 135 | -$0.65 |  | -$9.40 | -$8.63 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 156 | 106 | +$0.53 | 135 | +$0.89 |  | +$1.60 | +$2.67 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 156 | 125 | +$0.73 | 135 | +$0.67 |  | -$2.77 | +$1.80 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 156 | 142 | -$2.29 | 135 | -$1.38 |  | -$10.95 | -$12.19 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 156 | 123 | +$0.94 | 135 | +$0.75 |  | -$0.65 | +$2.66 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 156 | 134 | -$1.41 | 135 | -$0.70 |  | -$11.26 | -$8.91 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 156 | 143 | -$1.85 | 135 | -$1.18 |  | -$12.17 | -$10.67 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 156 | 106 | +$0.53 | 135 | +$0.89 |  | +$1.60 | +$2.67 |
| SL 15m, 3 min left, fav 90-97c, no stop | 46 | 45 | +$2.66 | 37 | +$1.83 |  | +$11.74 | +$12.54 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 46 | 34 | +$0.93 | 37 | +$0.74 |  | +$2.19 | +$3.26 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 46 | 38 | +$0.93 | 37 | +$0.40 |  | +$4.27 | +$4.02 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 46 | 45 | +$2.78 | 37 | +$1.94 |  | +$12.30 | +$13.10 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 46 | 36 | +$0.89 | 37 | +$0.64 |  | +$3.22 | +$3.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 46 | 41 | +$1.33 | 37 | +$1.01 |  | +$7.23 | +$5.77 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 46 | 45 | +$2.73 | 37 | +$1.87 |  | +$12.09 | +$12.90 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 46 | 34 | +$0.93 | 37 | +$0.74 |  | +$2.19 | +$3.26 |
| SL 15m, 5 min left, fav 90-97c, no stop | 59 | 55 | +$0.06 | 57 | -$0.13 |  | -$3.96 | -$0.80 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 58 | 35 | -$0.34 | 56 | -$0.54 |  | -$0.45 | -$2.18 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 58 | 44 | -$0.09 | 56 | -$0.48 |  | +$0.19 | +$0.63 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 58 | 52 | -$0.33 | 56 | -$0.59 |  | -$6.60 | -$2.92 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 58 | 41 | +$0.40 | 56 | -$0.30 |  | +$1.47 | +$1.41 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 58 | 50 | +$0.48 | 56 | +$0.11 |  | -$0.80 | +$0.97 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 58 | 52 | -$0.38 | 56 | -$0.72 |  | -$6.94 | -$3.18 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 58 | 35 | -$0.34 | 56 | -$0.54 |  | -$0.45 | -$2.18 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1788 | 865 | -$179.05 |
| rest: favorite 70-90c | 1002 | 707 | -$54.26 |
| rest: 3c under model | 1756 | 833 | -$183.63 |
| rest: 15m at best bid | 618 | 308 | -$28.06 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 7606 | $36737.30 | -$2717.30 | 31830 | 101c |
| pair bot: bid and 2c under | 12733 | $62702.10 | -$4572.10 | 55270 | 102c |
| pair bot: tight balance | 6250 | $31494.70 | -$2144.70 | 27770 | 104c |
| pair bot: all window, no balancing | 39851 | $173016.70 | -$14936.70 | 153530 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 6 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$11.20 | 21 | +$3.08 | 34 | +$8.11 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$4.96 | 52 | +$2.47 | 41 | +$2.50 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.37 | 13 | +$1.07 | 15 | +$1.30 | unproven: under 30 trades |
| 15m momentum, 11 min left | +$2.01 | 96 | +$1.15 | 94 | +$0.87 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.94 | 19 | +$0.40 | 18 | +$1.54 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.90 | 10 | +$0.82 | 13 | +$1.08 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.87 | 19 | +$0.34 | 18 | +$1.54 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.83 | 19 | +$0.30 | 18 | +$1.54 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.01 | 19 | -$0.53 | 18 | +$1.54 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.93 | 57 | -$0.83 | 71 | +$1.76 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.89 | 73 | +$1.36 | 62 | -$0.46 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.89 | 73 | +$1.36 | 62 | -$0.46 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.75 | 73 | +$0.97 | 62 | -$0.22 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.74 | 19 | -$0.32 | 18 | +$1.06 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.74 | 19 | -$0.32 | 18 | +$1.06 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$0.70 | 57 | -$1.49 | 71 | +$2.19 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.67 | 73 | +$1.61 | 62 | -$0.94 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.64 | 19 | -$0.34 | 18 | +$0.98 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.60 | 8 | +$0.05 | 3 | +$0.54 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.47 | 57 | -$0.89 | 71 | +$1.36 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.47 | 9 | -$0.08 | 4 | +$0.55 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.43 | 57 | -$0.17 | 71 | +$0.60 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.43 | 57 | -$0.17 | 71 | +$0.60 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.40 | 19 | -$0.56 | 18 | +$0.95 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.11 | 28 | -$0.24 | 28 | +$0.35 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.13 | 29 | -$1.10 | 28 | +$0.97 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.30 | 28 | -$0.83 | 28 | +$0.53 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.48 | 28 | -$1.28 | 28 | +$0.80 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.54 | 28 | -$0.47 | 28 | -$0.07 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.54 | 28 | -$0.47 | 28 | -$0.07 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.59 | 28 | -$0.93 | 28 | +$0.34 | losing |
| SL 5m, 3 min left, fav 90-97c, no stop | -$0.65 | 73 | +$3.10 | 62 | -$3.75 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.70 | 73 | +$1.62 | 62 | -$2.33 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.72 | 28 | -$0.94 | 28 | +$0.22 | losing |
| JUMP, hold to end [No] | -$0.91 | 110 | +$2.18 | 114 | -$3.09 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.18 | 73 | +$2.32 | 62 | -$3.50 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.38 | 73 | +$1.92 | 62 | -$3.30 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.80 | 57 | -$2.92 | 71 | +$1.13 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$1.91 | 22 | +$0.93 | 18 | -$2.84 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.07 | 57 | -$3.18 | 71 | +$1.11 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.42 | 57 | -$3.53 | 71 | +$1.11 | losing |
| JUMP, sell when bid beats model [No] | -$3.06 | 110 | +$5.03 | 113 | -$8.09 | losing |
| JUMP, sell +50% / -50% [No] | -$4.05 | 110 | +$5.40 | 113 | -$9.45 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| 15m fade, 1 min left | -$5.79 | 7 | -$2.63 | 4 | -$3.15 | unproven: under 30 trades |
| JUMP, sell when bid beats model [Both] | -$11.07 | 198 | +$1.90 | 192 | -$12.98 | losing |
| JUMP any second, sell when bid beats model [No] | -$11.58 | 301 | -$0.30 | 308 | -$11.28 | losing |
| JUMP, hold to end [Both] | -$12.87 | 198 | +$2.20 | 193 | -$15.07 | losing |
| stream copy: lock at 92%+ | -$13.37 | 405 | -$3.78 | 385 | -$9.59 | losing |
| JUMP, sell when bid beats model [Up] | -$14.11 | 109 | -$4.98 | 109 | -$9.12 | losing |
| stream copy: 92%+ or call at 1:00 | -$15.43 | 459 | -$9.74 | 445 | -$5.70 | losing |
| JUMP, sell +50% / -50% [Both] | -$15.65 | 198 | +$1.20 | 192 | -$16.85 | losing |
| JUMP, sell +50% / -50% [Up] | -$16.80 | 109 | -$7.16 | 109 | -$9.64 | losing |
| JUMP, hold to end [Up] | -$17.69 | 109 | -$5.62 | 109 | -$12.07 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$18.06 | 17 | -$9.18 | 19 | -$8.88 | losing |
| JUMP any second, sell when bid beats model [Both] | -$31.12 | 433 | -$7.31 | 426 | -$23.81 | losing |
| JUMP any second, sell when bid beats model [Up] | -$34.86 | 301 | -$19.23 | 298 | -$15.63 | losing |
| 5m buy the 15c dip, sell +10% | -$146.51 | 361 | -$68.05 | 349 | -$78.46 | losing |
