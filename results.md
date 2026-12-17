# Paper results

Updated 2026-12-17 09:13 UTC. 1301 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 38 | 38 | +$3.38 | 29 | +$2.44 |  | +$15.91 | +$15.91 |
| 15m, 3 min left, 90-95c, BTC $50+ | 33 | 33 | +$2.89 | 24 | +$1.97 |  | +$13.58 | +$13.58 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 23 | 22 | +$1.85 | 14 | +$0.93 |  | +$7.06 | +$7.91 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 73 | 48 | -$1.38 | 48 | -$0.78 |  | -$5.60 | -$4.12 |
| 5m underdog, 2 min left, 25-40c | 97 | 32 | +$14.28 | 56 | +$10.15 |  | +$26.00 | +$53.40 |
| 5m volatility gap 3 sigma, 4 min left | 20 | 19 | +$1.25 | 14 | +$0.69 |  | +$9.07 | +$9.07 |
| 15m momentum, 11 min left | 247 | 151 | -$6.72 | 202 | -$2.63 |  | +$7.94 | -$9.11 |
| 15m fade, 1 min left | 21 | 10 | -$2.52 | 15 | -$10.04 |  | -$9.49 | -$20.91 |
| 15m BTC-only model, 2 min left, 12c edge | 56 | 12 | -$10.27 | 40 | -$22.24 |  | -$14.91 | -$17.97 |
| 5m full model 2c edge, sell +50% / -50% | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 132 | 120 | +$7.39 | 102 | +$4.30 |  | +$32.68 | +$37.62 |
| 5m buy the 15c dip, sell +10% | 875 | 619 | -$128.26 | 754 | -$152.91 |  | -$336.05 | -$511.52 |
| JUMP, sell when bid beats model [Up] | 328 | 205 | -$21.85 | 228 | -$16.50 | -$69.10 | -$55.00 | -$85.54 |
| JUMP, sell when bid beats model [No] | 343 | 217 | +$5.99 | 239 | -$3.65 | +$21.16 | +$13.76 | +$30.89 |
| JUMP, sell when bid beats model [Both] | 568 | 364 | -$11.34 | 412 | -$13.15 | -$36.96 | -$50.71 | -$39.82 |
| JUMP, sell +50% / -50% [Up] | 328 | 217 | -$17.15 | 228 | -$19.53 | -$63.54 | -$38.60 | -$67.63 |
| JUMP, sell +50% / -50% [No] | 343 | 251 | +$0.95 | 239 | -$3.94 | +$14.97 | +$8.24 | +$11.12 |
| JUMP, sell +50% / -50% [Both] | 568 | 404 | -$11.51 | 412 | -$17.57 | -$43.82 | -$37.52 | -$53.03 |
| JUMP, hold to end [Up] | 328 | 239 | -$29.03 | 228 | -$22.16 | -$101.25 | -$90.42 | -$118.39 |
| JUMP, hold to end [No] | 344 | 278 | +$3.47 | 240 | +$0.42 | +$20.31 | +$27.70 | +$12.69 |
| JUMP, hold to end [Both] | 569 | 448 | -$15.95 | 413 | -$15.95 | -$61.74 | -$57.51 | -$77.24 |
| JUMP any second, sell when bid beats model [Up] | 637 | 329 | -$28.05 | 632 | -$38.81 | -$52.69 | -$78.47 | -$112.43 |
| JUMP any second, sell when bid beats model [No] | 641 | 306 | +$6.19 | 638 | -$11.22 | +$15.79 | +$7.31 | +$24.29 |
| JUMP any second, sell when bid beats model [Both] | 909 | 488 | -$21.70 | 904 | -$34.66 | -$23.52 | -$66.28 | -$64.94 |
| stream copy: lock at 92%+ | 834 | 762 | -$13.53 | 834 | -$14.24 |  | -$63.95 | -$70.25 |
| stream copy: 92%+ or call at 1:00 | 960 | 849 | -$20.28 | 953 | -$17.30 |  | -$64.08 | -$91.84 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 176 | 163 | -$1.31 | 141 | -$2.61 |  | -$7.37 | -$7.45 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 176 | 127 | +$2.34 | 141 | +$0.29 |  | +$5.30 | +$9.23 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 176 | 148 | +$2.65 | 141 | -$0.50 |  | +$11.84 | +$12.13 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 176 | 163 | -$0.68 | 141 | -$1.98 |  | -$4.48 | -$4.27 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 176 | 152 | +$2.55 | 141 | +$0.74 |  | +$11.89 | +$11.96 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 176 | 161 | +$2.46 | 141 | +$0.28 |  | +$6.90 | +$10.86 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 176 | 163 | -$0.86 | 141 | -$2.25 |  | -$5.47 | -$5.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 176 | 127 | +$2.34 | 141 | +$0.29 |  | +$5.30 | +$9.23 |
| SL 5m, 3 min left, fav 90-97c, no stop | 164 | 152 | -$0.92 | 142 | -$0.15 |  | -$6.74 | -$5.97 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 163 | 110 | +$0.40 | 142 | +$0.82 |  | +$0.89 | +$1.86 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 163 | 130 | +$0.41 | 142 | -$0.07 |  | -$5.01 | +$0.04 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 163 | 149 | -$1.76 | 142 | -$0.87 |  | -$8.29 | -$9.53 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 163 | 128 | +$0.79 | 142 | +$0.75 |  | -$1.88 | +$1.72 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 163 | 139 | -$2.04 | 142 | -$1.33 |  | -$14.87 | -$12.19 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 163 | 150 | -$1.32 | 142 | -$0.67 |  | -$9.51 | -$8.01 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 163 | 110 | +$0.40 | 142 | +$0.82 |  | +$0.89 | +$1.86 |
| SL 15m, 3 min left, fav 90-97c, no stop | 48 | 47 | +$2.83 | 38 | +$1.90 |  | +$12.59 | +$13.40 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 48 | 36 | +$1.10 | 38 | +$0.81 |  | +$3.04 | +$4.11 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 48 | 40 | +$1.10 | 38 | +$0.47 |  | +$5.12 | +$4.87 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 48 | 47 | +$2.95 | 38 | +$2.01 |  | +$13.15 | +$13.96 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 48 | 38 | +$1.06 | 38 | +$0.71 |  | +$4.07 | +$4.24 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 48 | 43 | +$1.50 | 38 | +$1.08 |  | +$8.08 | +$6.63 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 48 | 47 | +$2.91 | 38 | +$1.94 |  | +$12.95 | +$13.75 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 48 | 36 | +$1.10 | 38 | +$0.81 |  | +$3.04 | +$4.11 |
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
| rest: at best bid | 1882 | 910 | -$190.90 |
| rest: favorite 70-90c | 1058 | 745 | -$60.82 |
| rest: 3c under model | 1847 | 875 | -$195.29 |
| rest: 15m at best bid | 650 | 324 | -$26.26 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 7965 | $38507.00 | -$2867.00 | 33300 | 101c |
| pair bot: bid and 2c under | 13332 | $65681.10 | -$4801.10 | 57790 | 102c |
| pair bot: tight balance | 6545 | $32998.60 | -$2238.60 | 29080 | 104c |
| pair bot: all window, no balancing | 41847 | $181492.20 | -$15442.20 | 161040 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 8 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m underdog, 2 min left, 25-40c | +$10.15 | 23 | +$6.24 | 33 | +$3.91 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$4.30 | 57 | +$2.49 | 45 | +$1.81 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.44 | 13 | +$1.07 | 16 | +$1.37 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$2.01 | 19 | +$0.40 | 19 | +$1.61 | holding up |
| 15m, 3 min left, 90-95c, BTC $50+ | +$1.97 | 10 | +$0.82 | 14 | +$1.15 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.94 | 19 | +$0.34 | 19 | +$1.61 | holding up |
| SL 15m, 3 min left, fav 90-97c, no stop | +$1.90 | 19 | +$0.30 | 19 | +$1.61 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | +$1.08 | 19 | -$0.53 | 19 | +$1.61 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.93 | 8 | +$0.05 | 6 | +$0.88 | unproven: under 30 trades |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.82 | 79 | +$1.32 | 63 | -$0.50 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.82 | 79 | +$1.32 | 63 | -$0.50 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.81 | 19 | -$0.32 | 19 | +$1.13 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.81 | 19 | -$0.32 | 19 | +$1.13 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.75 | 79 | +$0.64 | 63 | +$0.10 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$0.74 | 61 | -$0.95 | 80 | +$1.69 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | +$0.71 | 19 | -$0.34 | 19 | +$1.05 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$0.69 | 9 | -$0.08 | 5 | +$0.77 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.47 | 19 | -$0.56 | 19 | +$1.02 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.42 | 115 | -$0.61 | 125 | +$1.04 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.29 | 61 | +$0.01 | 80 | +$0.28 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.29 | 61 | +$0.01 | 80 | +$0.28 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$0.28 | 61 | -$0.29 | 80 | +$0.57 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$0.11 | 30 | -$0.04 | 26 | +$0.15 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | -$0.07 | 79 | +$1.28 | 63 | -$1.36 | losing |
| SL 15m, 5 min left, fav 90-97c, no stop | -$0.13 | 31 | -$0.91 | 26 | +$0.77 | losing |
| SL 5m, 3 min left, fav 90-97c, no stop | -$0.15 | 79 | +$2.35 | 63 | -$2.49 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | -$0.30 | 30 | -$0.81 | 26 | +$0.51 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -20c | -$0.48 | 30 | -$1.09 | 26 | +$0.61 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.50 | 61 | -$0.70 | 80 | +$0.20 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | -$0.54 | 30 | -$0.49 | 26 | -$0.05 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c | -$0.54 | 30 | -$0.49 | 26 | -$0.05 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | -$0.59 | 30 | -$0.74 | 26 | +$0.14 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.67 | 79 | +$1.65 | 63 | -$2.32 | losing |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.72 | 30 | -$0.74 | 26 | +$0.02 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$0.78 | 22 | +$0.93 | 26 | -$1.71 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.87 | 79 | +$1.35 | 63 | -$2.22 | losing |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.33 | 79 | +$1.01 | 63 | -$2.34 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | -$1.98 | 61 | -$2.38 | 80 | +$0.40 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.25 | 61 | -$2.63 | 80 | +$0.38 | losing |
| SL 5m, 2 min left, fav 90-97c, no stop | -$2.61 | 61 | -$2.99 | 80 | +$0.38 | losing |
| 15m momentum, 11 min left | -$2.63 | 101 | +$0.68 | 101 | -$3.31 | losing |
| JUMP, sell when bid beats model [No] | -$3.65 | 115 | +$4.29 | 124 | -$7.95 | losing |
| JUMP, sell +50% / -50% [No] | -$3.94 | 115 | +$4.18 | 124 | -$8.12 | losing |
| near close underdog 5m | -$4.27 | 2 | -$2.13 | 2 | -$2.14 | unproven: under 30 trades |
| 15m fade, 1 min left | -$10.04 | 8 | -$3.68 | 7 | -$6.36 | unproven: under 30 trades |
| JUMP any second, sell when bid beats model [No] | -$11.22 | 316 | -$1.53 | 322 | -$9.68 | losing |
| JUMP, sell when bid beats model [Both] | -$13.15 | 209 | +$0.06 | 203 | -$13.21 | losing |
| stream copy: lock at 92%+ | -$14.24 | 425 | -$5.50 | 409 | -$8.74 | losing |
| JUMP, hold to end [Both] | -$15.95 | 209 | -$0.13 | 204 | -$15.81 | losing |
| JUMP, sell when bid beats model [Up] | -$16.50 | 117 | -$6.29 | 111 | -$10.20 | losing |
| stream copy: 92%+ or call at 1:00 | -$17.30 | 481 | -$10.19 | 472 | -$7.11 | losing |
| JUMP, sell +50% / -50% [Both] | -$17.57 | 209 | -$1.54 | 203 | -$16.03 | losing |
| JUMP, sell +50% / -50% [Up] | -$19.53 | 117 | -$8.99 | 111 | -$10.54 | losing |
| JUMP, hold to end [Up] | -$22.16 | 117 | -$6.11 | 111 | -$16.05 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$22.24 | 17 | -$9.18 | 23 | -$13.06 | losing |
| JUMP any second, sell when bid beats model [Both] | -$34.66 | 456 | -$8.47 | 448 | -$26.19 | losing |
| JUMP any second, sell when bid beats model [Up] | -$38.81 | 318 | -$19.56 | 314 | -$19.25 | losing |
| 5m buy the 15c dip, sell +10% | -$152.91 | 378 | -$71.38 | 376 | -$81.53 | losing |
