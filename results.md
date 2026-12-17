# Paper results

Updated 2026-12-17 03:12 UTC. 1204 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 35 | 35 | +$3.12 | 27 | +$2.29 |  | +$14.63 | +$14.63 |
| 15m, 3 min left, 90-95c, BTC $50+ | 30 | 30 | +$2.63 | 22 | +$1.81 |  | +$12.30 | +$12.30 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 18 | 17 | +$1.34 | 11 | +$0.60 |  | +$4.50 | +$5.35 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 54 | 35 | -$1.67 | 36 | -$2.51 |  | +$1.50 | -$3.43 |
| 5m underdog, 2 min left, 25-40c | 92 | 31 | +$13.10 | 53 | +$7.05 |  | +$21.62 | +$50.03 |
| 5m volatility gap 3 sigma, 4 min left | 17 | 16 | +$0.92 | 13 | +$0.47 |  | +$7.41 | +$7.41 |
| 15m momentum, 11 min left | 230 | 143 | -$1.72 | 186 | +$2.74 |  | +$15.19 | +$0.52 |
| 15m fade, 1 min left | 17 | 10 | +$1.56 | 11 | -$5.79 |  | -$4.40 | -$6.65 |
| 15m BTC-only model, 2 min left, 12c edge | 49 | 11 | -$12.26 | 35 | -$17.00 |  | -$15.88 | -$18.93 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 116 | 106 | +$7.18 | 91 | +$4.65 |  | +$33.44 | +$36.85 |
| 5m buy the 15c dip, sell +10% | 807 | 574 | -$116.29 | 693 | -$144.69 |  | -$302.80 | -$456.37 |
| JUMP, sell when bid beats model [Up] | 303 | 187 | -$20.28 | 211 | -$14.20 | -$68.40 | -$49.06 | -$77.17 |
| JUMP, sell when bid beats model [No] | 321 | 204 | +$7.61 | 220 | -$2.09 | +$30.17 | +$18.44 | +$38.30 |
| JUMP, sell when bid beats model [Both] | 527 | 336 | -$9.33 | 381 | -$10.51 | -$33.16 | -$41.93 | -$28.95 |
| JUMP, sell +50% / -50% [Up] | 303 | 199 | -$15.11 | 211 | -$16.48 | -$62.43 | -$30.95 | -$56.92 |
| JUMP, sell +50% / -50% [No] | 321 | 236 | +$2.32 | 220 | -$2.83 | +$21.69 | +$13.55 | +$17.48 |
| JUMP, sell +50% / -50% [Both] | 527 | 375 | -$8.35 | 381 | -$13.68 | -$37.21 | -$26.56 | -$37.36 |
| JUMP, hold to end [Up] | 303 | 220 | -$25.54 | 211 | -$17.11 | -$95.95 | -$78.57 | -$99.11 |
| JUMP, hold to end [No] | 322 | 261 | +$4.45 | 221 | +$0.49 | +$22.69 | +$33.97 | +$17.66 |
| JUMP, hold to end [Both] | 528 | 417 | -$10.89 | 382 | -$10.25 | -$51.05 | -$40.39 | -$52.72 |
| JUMP any second, sell when bid beats model [Up] | 586 | 299 | -$28.09 | 581 | -$36.48 | -$52.80 | -$77.24 | -$115.53 |
| JUMP any second, sell when bid beats model [No] | 598 | 286 | +$7.33 | 596 | -$9.20 | +$18.66 | +$8.22 | +$25.88 |
| JUMP any second, sell when bid beats model [Both] | 841 | 450 | -$18.58 | 837 | -$29.77 | -$18.83 | -$59.19 | -$57.45 |
| stream copy: lock at 92%+ | 771 | 703 | -$13.92 | 771 | -$14.92 |  | -$67.22 | -$71.82 |
| stream copy: 92%+ or call at 1:00 | 887 | 785 | -$18.26 | 880 | -$18.55 |  | -$64.91 | -$83.68 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 160 | 148 | -$1.29 | 126 | -$2.59 |  | -$6.52 | -$7.29 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 160 | 117 | +$2.43 | 126 | +$0.58 |  | +$6.34 | +$9.83 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 160 | 137 | +$3.47 | 126 | +$0.65 |  | +$14.28 | +$16.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 160 | 148 | -$0.65 | 126 | -$1.96 |  | -$3.63 | -$4.11 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 160 | 141 | +$2.86 | 126 | +$0.97 |  | +$12.97 | +$13.55 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 160 | 147 | +$2.94 | 126 | +$0.76 |  | +$10.49 | +$13.36 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 160 | 148 | -$0.83 | 126 | -$2.24 |  | -$4.62 | -$5.02 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 160 | 117 | +$2.43 | 126 | +$0.58 |  | +$6.34 | +$9.83 |
| SL 5m, 3 min left, fav 90-97c, no stop | 153 | 141 | -$1.71 | 131 | -$0.92 |  | -$10.66 | -$9.89 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 152 | 102 | +$0.28 | 131 | +$0.63 |  | +$0.60 | +$1.50 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 152 | 121 | +$0.47 | 131 | +$0.40 |  | -$3.77 | +$0.54 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 152 | 138 | -$2.54 | 131 | -$1.64 |  | -$12.21 | -$13.45 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 152 | 119 | +$0.69 | 131 | +$0.48 |  | -$1.92 | +$1.40 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 152 | 130 | -$1.67 | 131 | -$0.97 |  | -$12.53 | -$10.17 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 152 | 139 | -$2.10 | 131 | -$1.44 |  | -$13.43 | -$11.93 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 152 | 102 | +$0.28 | 131 | +$0.63 |  | +$0.60 | +$1.50 |
| SL 15m, 3 min left, fav 90-97c, no stop | 45 | 44 | +$2.58 | 36 | +$1.75 |  | +$11.31 | +$12.12 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 45 | 33 | +$0.85 | 36 | +$0.66 |  | +$1.76 | +$2.83 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 45 | 37 | +$0.85 | 36 | +$0.32 |  | +$3.84 | +$3.59 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 45 | 44 | +$2.69 | 36 | +$1.86 |  | +$11.87 | +$12.68 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 45 | 35 | +$0.80 | 36 | +$0.55 |  | +$2.79 | +$2.96 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 45 | 40 | +$1.24 | 36 | +$0.93 |  | +$6.80 | +$5.35 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 45 | 44 | +$2.65 | 36 | +$1.79 |  | +$11.67 | +$12.47 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 45 | 33 | +$0.85 | 36 | +$0.66 |  | +$1.76 | +$2.83 |
| SL 15m, 5 min left, fav 90-97c, no stop | 56 | 52 | -$0.14 | 54 | -$0.32 |  | -$4.97 | -$1.81 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 55 | 32 | -$0.54 | 53 | -$0.73 |  | -$0.85 | -$2.58 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 55 | 41 | -$0.30 | 53 | -$0.67 |  | -$0.77 | -$0.37 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 55 | 49 | -$0.53 | 53 | -$0.79 |  | -$7.56 | -$3.93 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 55 | 38 | +$0.19 | 53 | -$0.49 |  | +$0.68 | +$0.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 55 | 47 | +$0.28 | 53 | -$0.08 |  | -$1.76 | -$0.03 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 55 | 49 | -$0.58 | 53 | -$0.91 |  | -$7.90 | -$4.19 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 55 | 32 | -$0.54 | 53 | -$0.73 |  | -$0.85 | -$2.58 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 1742 | 843 | -$170.54 |
| rest: favorite 70-90c | 972 | 686 | -$51.95 |
| rest: 3c under model | 1714 | 815 | -$175.62 |
| rest: 15m at best bid | 602 | 300 | -$25.88 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 7425 | $35850.30 | -$2630.30 | 31070 | 101c |
| pair bot: bid and 2c under | 12440 | $61221.60 | -$4401.60 | 53980 | 102c |
| pair bot: tight balance | 6104 | $30734.30 | -$2074.30 | 27100 | 103c |
| pair bot: all window, no balancing | 38875 | $168685.20 | -$14765.20 | 149590 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 5 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$7.05 | 20 | +$4.14 | 33 | +$2.92 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$4.65 | 48 | +$2.01 | 43 | +$2.65 | holding up |
| 15m momentum, 11 min left | +$2.74 | 91 | -$2.63 | 95 | +$5.37 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.29 | 13 | +$1.07 | 14 | +$1.22 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.86 | 19 | +$0.40 | 17 | +$1.46 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.81 | 10 | +$0.82 | 12 | +$1.00 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.79 | 19 | +$0.34 | 17 | +$1.46 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.75 | 19 | +$0.30 | 17 | +$1.46 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$0.97 | 57 | -$1.49 | 69 | +$2.46 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$0.93 | 19 | -$0.53 | 17 | +$1.46 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.76 | 57 | -$0.83 | 69 | +$1.59 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.66 | 19 | -$0.32 | 17 | +$0.98 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.66 | 19 | -$0.32 | 17 | +$0.98 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.65 | 57 | -$0.89 | 69 | +$1.54 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.63 | 72 | +$1.30 | 59 | -$0.67 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.63 | 72 | +$1.30 | 59 | -$0.67 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.60 | 8 | +$0.05 | 3 | +$0.54 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.58 | 57 | -$0.17 | 69 | +$0.75 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.58 | 57 | -$0.17 | 69 | +$0.75 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.55 | 19 | -$0.34 | 17 | +$0.89 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.49 | 107 | +$2.98 | 114 | -$2.49 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.48 | 72 | +$0.91 | 59 | -$0.43 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.47 | 7 | -$0.31 | 6 | +$0.78 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$0.40 | 72 | +$1.55 | 59 | -$1.15 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.32 | 19 | -$0.56 | 17 | +$0.87 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | -$0.08 | 27 | +$0.05 | 26 | -$0.14 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.32 | 28 | -$0.10 | 26 | -$0.22 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.49 | 27 | -$0.63 | 26 | +$0.14 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.67 | 27 | -$1.06 | 26 | +$0.39 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.73 | 27 | -$0.32 | 26 | -$0.41 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.73 | 27 | -$0.32 | 26 | -$0.41 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.79 | 27 | -$0.08 | 26 | -$0.71 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.91 | 27 | -$0.13 | 26 | -$0.78 | losing |
| SL 5m, 3 min left, fav 90-97c, no stop | -$0.92 | 72 | +$3.04 | 59 | -$3.95 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.97 | 72 | +$1.56 | 59 | -$2.53 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.44 | 72 | +$2.27 | 59 | -$3.71 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.64 | 72 | +$1.86 | 59 | -$3.50 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.96 | 57 | -$2.92 | 69 | +$0.96 | losing |
| JUMP, sell when bid beats model [No] | -$2.09 | 107 | +$5.80 | 113 | -$7.89 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.24 | 57 | -$3.18 | 69 | +$0.94 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.51 | 22 | +$0.93 | 14 | -$3.44 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.59 | 57 | -$3.53 | 69 | +$0.94 | losing |
| JUMP, sell +50% / -50% [No] | -$2.83 | 107 | +$5.85 | 113 | -$8.68 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| 15m fade, 1 min left | -$5.79 | 7 | -$2.63 | 4 | -$3.15 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$9.20 | 293 | +$0.89 | 303 | -$10.09 | losing |
| JUMP, hold to end [Both] | -$10.25 | 194 | +$2.84 | 188 | -$13.09 | losing |
| JUMP, sell when bid beats model [Both] | -$10.51 | 194 | +$2.51 | 187 | -$13.02 | losing |
| JUMP, sell +50% / -50% [Both] | -$13.68 | 194 | +$1.47 | 187 | -$15.15 | losing |
| JUMP, sell when bid beats model [Up] | -$14.20 | 108 | -$5.15 | 103 | -$9.05 | losing |
| stream copy: lock at 92%+ | -$14.92 | 395 | -$2.27 | 376 | -$12.65 | losing |
| JUMP, sell +50% / -50% [Up] | -$16.48 | 108 | -$7.33 | 103 | -$9.16 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$17.00 | 17 | -$9.18 | 18 | -$7.82 | losing |
| JUMP, hold to end [Up] | -$17.11 | 108 | -$5.78 | 103 | -$11.33 | losing |
| stream copy: 92%+ or call at 1:00 | -$18.55 | 447 | -$8.12 | 433 | -$10.43 | losing |
| JUMP any second, sell when bid beats model [Both] | -$29.77 | 422 | -$5.43 | 415 | -$24.34 | losing |
| JUMP any second, sell when bid beats model [Up] | -$36.48 | 291 | -$17.22 | 290 | -$19.26 | losing |
| 5m buy the 15c dip, sell +10% | -$144.69 | 350 | -$65.51 | 343 | -$79.18 | losing |
