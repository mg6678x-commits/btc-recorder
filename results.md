# Paper results

Updated 2026-12-21 15:46 UTC. 2911 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 7 | 0 | -$7.14 | 5 | -$5.33 |  | -$7.14 | -$7.14 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 77 | 72 | +$1.00 | 61 | +$0.60 |  | +$5.98 | +$4.54 |
| 15m, 3 min left, 90-95c, BTC $50+ | 60 | 55 | -$0.50 | 45 | -$0.81 |  | +$3.50 | -$2.75 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 48 | 45 | +$2.67 | 34 | +$1.19 |  | +$11.17 | +$11.78 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 138 | 91 | -$2.49 | 92 | -$2.97 |  | -$17.12 | -$13.80 |
| 5m underdog, 2 min left, 25-40c | 171 | 50 | +$1.12 | 105 | -$2.87 |  | +$5.08 | +$31.15 |
| 5m volatility gap 3 sigma, 4 min left | 50 | 48 | +$3.62 | 39 | +$3.63 |  | +$19.37 | +$20.68 |
| 15m momentum, 11 min left | 552 | 339 | +$12.00 | 461 | -$3.23 |  | +$17.39 | +$37.29 |
| 15m fade, 1 min left | 55 | 22 | -$22.60 | 40 | -$26.46 |  | -$40.52 | -$57.01 |
| 15m BTC-only model, 2 min left, 12c edge | 125 | 32 | -$23.80 | 92 | -$29.30 |  | -$37.02 | -$51.37 |
| 5m full model 2c edge, sell +50% / -50% | 1 | 1 | +$0.49 | 0 | +$0.00 |  | +$0.49 | +$0.49 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 281 | 252 | +$12.37 | 219 | +$7.45 |  | +$47.46 | +$61.04 |
| 5m buy the 15c dip, sell +10% | 1985 | 1437 | -$239.69 | 1699 | -$311.44 |  | -$654.18 | -$1001.17 |
| JUMP, sell when bid beats model [Up] | 739 | 479 | -$31.06 | 530 | -$27.47 | -$95.25 | -$87.51 | -$130.77 |
| JUMP, sell when bid beats model [No] | 791 | 501 | +$5.88 | 562 | -$5.27 | +$25.06 | +$12.65 | +$30.61 |
| JUMP, sell when bid beats model [Both] | 1315 | 855 | -$23.38 | 975 | -$21.39 | -$62.85 | -$85.67 | -$97.38 |
| JUMP, sell +50% / -50% [Up] | 739 | 508 | -$21.89 | 530 | -$28.95 | -$82.33 | -$31.20 | -$80.39 |
| JUMP, sell +50% / -50% [No] | 791 | 589 | +$6.45 | 562 | -$1.74 | +$21.71 | +$27.95 | +$28.82 |
| JUMP, sell +50% / -50% [Both] | 1315 | 958 | -$9.66 | 975 | -$19.45 | -$50.31 | +$11.40 | -$33.23 |
| JUMP, hold to end [Up] | 744 | 564 | -$40.03 | 534 | -$34.15 | -$135.14 | -$135.72 | -$178.55 |
| JUMP, hold to end [No] | 795 | 643 | +$2.86 | 564 | +$0.64 | +$41.63 | +$33.34 | +$5.69 |
| JUMP, hold to end [Both] | 1321 | 1060 | -$17.97 | 980 | -$18.95 | -$54.15 | -$34.81 | -$77.05 |
| JUMP any second, sell when bid beats model [Up] | 1435 | 756 | -$57.04 | 1427 | -$85.60 | -$94.76 | -$131.57 | -$202.98 |
| JUMP any second, sell when bid beats model [No] | 1436 | 669 | -$5.60 | 1429 | -$42.81 | +$8.00 | -$31.70 | -$26.21 |
| JUMP any second, sell when bid beats model [Both] | 2059 | 1111 | -$43.81 | 2050 | -$81.54 | -$51.88 | -$142.95 | -$172.29 |
| stream copy: lock at 92%+ | 1845 | 1699 | -$15.71 | 1835 | -$18.62 |  | -$57.15 | -$75.96 |
| stream copy: 92%+ or call at 1:00 | 2164 | 1922 | -$27.11 | 2147 | -$31.48 |  | -$61.86 | -$117.20 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 417 | 392 | +$2.16 | 333 | +$1.77 |  | +$2.61 | +$8.96 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 416 | 298 | +$1.22 | 332 | +$1.57 |  | -$6.57 | +$1.64 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 416 | 347 | +$2.64 | 332 | +$1.03 |  | +$4.77 | +$10.44 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 416 | 389 | +$1.98 | 332 | +$1.34 |  | -$0.42 | +$7.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 416 | 361 | +$6.06 | 332 | +$3.63 |  | +$19.01 | +$27.64 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 416 | 380 | +$5.07 | 332 | +$3.10 |  | +$12.00 | +$22.58 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 416 | 391 | +$2.59 | 332 | +$2.10 |  | +$4.42 | +$11.13 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 416 | 298 | +$1.19 | 332 | +$1.57 |  | -$6.73 | +$1.48 |
| SL 5m, 3 min left, fav 90-97c, no stop | 334 | 317 | +$6.92 | 292 | +$7.29 |  | +$28.88 | +$32.86 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 330 | 225 | +$0.41 | 290 | +$0.76 |  | -$0.61 | +$0.91 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 330 | 267 | +$2.19 | 290 | +$1.75 |  | -$2.18 | +$8.01 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 330 | 310 | +$5.57 | 290 | +$7.10 |  | +$24.06 | +$26.60 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 330 | 260 | +$2.55 | 290 | +$2.64 |  | +$4.24 | +$10.06 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 330 | 292 | +$3.45 | 290 | +$4.57 |  | +$3.68 | +$14.14 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 330 | 312 | +$6.48 | 290 | +$6.78 |  | +$25.86 | +$30.56 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 330 | 225 | +$0.41 | 290 | +$0.76 |  | -$0.61 | +$0.91 |
| SL 15m, 3 min left, fav 90-97c, no stop | 120 | 110 | -$1.96 | 102 | -$2.41 |  | -$11.68 | -$10.27 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 120 | 84 | +$0.90 | 102 | -$0.50 |  | +$1.19 | +$2.33 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 120 | 97 | +$0.29 | 102 | -$0.97 |  | +$1.39 | +$0.30 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 120 | 110 | +$0.30 | 102 | -$0.21 |  | -$0.66 | +$0.97 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 120 | 93 | -$0.69 | 102 | -$1.43 |  | -$5.28 | -$5.56 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 120 | 102 | -$1.38 | 102 | -$1.99 |  | -$4.17 | -$7.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 120 | 110 | -$0.88 | 102 | -$1.42 |  | -$6.25 | -$4.84 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 120 | 84 | +$0.90 | 102 | -$0.50 |  | +$1.19 | +$2.33 |
| SL 15m, 5 min left, fav 90-97c, no stop | 134 | 128 | +$3.10 | 124 | +$2.21 |  | +$9.81 | +$14.22 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 133 | 91 | +$1.10 | 123 | +$0.17 |  | +$4.24 | +$4.20 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 133 | 110 | +$1.80 | 123 | +$1.53 |  | +$5.78 | +$9.56 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 133 | 125 | +$2.71 | 123 | +$1.74 |  | +$7.17 | +$12.11 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 133 | 105 | +$2.38 | 123 | +$1.70 |  | +$7.36 | +$10.72 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 133 | 120 | +$3.08 | 123 | +$2.23 |  | +$9.06 | +$13.60 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 133 | 125 | +$2.65 | 123 | +$1.62 |  | +$6.83 | +$11.85 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 133 | 91 | +$1.10 | 123 | +$0.17 |  | +$4.24 | +$4.20 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 4236 | 2057 | -$411.49 |
| rest: favorite 70-90c | 2324 | 1644 | -$128.32 |
| rest: 3c under model | 4146 | 1967 | -$405.89 |
| rest: 15m at best bid | 1456 | 727 | -$67.62 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 17893 | $86704.10 | -$6884.10 | 74670 | 101c |
| pair bot: bid and 2c under | 29755 | $147280.10 | -$11560.10 | 128720 | 103c |
| pair bot: tight balance | 14686 | $74116.40 | -$5406.40 | 65250 | 104c |
| pair bot: all window, no balancing | 93924 | $406250.50 | -$36270.50 | 358100 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 11 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 5m early exit, 4 min left, 85-95c, stop 30c | +$7.45 | 113 | +$4.57 | 106 | +$2.88 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$7.29 | 156 | +$0.90 | 136 | +$6.40 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$7.10 | 156 | +$0.17 | 134 | +$6.93 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$6.78 | 156 | +$0.37 | 134 | +$6.41 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$4.57 | 156 | -$0.74 | 134 | +$5.32 | watch: only one half is positive |
| 5m volatility gap 3 sigma, 4 min left | +$3.63 | 16 | +$0.84 | 23 | +$2.79 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.63 | 158 | +$1.21 | 174 | +$2.42 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.10 | 158 | -$0.05 | 174 | +$3.15 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$2.64 | 156 | +$1.57 | 134 | +$1.08 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.23 | 59 | -$0.04 | 64 | +$2.27 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$2.21 | 60 | +$0.05 | 64 | +$2.16 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.10 | 158 | -$3.12 | 174 | +$5.22 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.77 | 158 | -$3.47 | 175 | +$5.24 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$1.75 | 156 | +$0.76 | 134 | +$0.99 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$1.74 | 59 | -$0.41 | 64 | +$2.16 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.70 | 59 | -$0.36 | 64 | +$2.06 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.62 | 59 | -$0.54 | 64 | +$2.16 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.57 | 158 | +$0.78 | 174 | +$0.79 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.57 | 158 | +$0.78 | 174 | +$0.79 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.53 | 59 | -$0.64 | 64 | +$2.17 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.34 | 158 | -$2.84 | 174 | +$4.18 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.19 | 18 | +$1.36 | 16 | -$0.17 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.03 | 158 | -$0.01 | 174 | +$1.04 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.76 | 156 | +$1.31 | 134 | -$0.55 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$0.76 | 156 | +$1.31 | 134 | -$0.55 | watch: only one half is positive |
| JUMP, hold to end [No] | +$0.64 | 267 | +$1.30 | 297 | -$0.66 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.60 | 30 | +$2.49 | 31 | -$1.89 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.17 | 59 | -$0.56 | 64 | +$0.73 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.17 | 59 | -$0.56 | 64 | +$0.73 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.21 | 42 | +$2.24 | 60 | -$2.46 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.50 | 42 | +$1.04 | 60 | -$1.54 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.50 | 42 | +$1.04 | 60 | -$1.54 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.81 | 25 | +$2.01 | 20 | -$2.83 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.97 | 42 | +$0.70 | 60 | -$1.67 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.42 | 42 | +$2.17 | 60 | -$3.60 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.43 | 42 | +$0.94 | 60 | -$2.37 | losing |
| JUMP, sell +50% / -50% [No] | -$1.74 | 266 | -$4.13 | 296 | +$2.39 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.99 | 42 | +$1.31 | 60 | -$3.30 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.41 | 42 | +$2.13 | 60 | -$4.54 | losing |
| 5m underdog, 2 min left, 25-40c | -$2.87 | 63 | +$9.97 | 42 | -$12.85 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$2.97 | 48 | -$0.78 | 44 | -$2.19 | losing |
| 15m momentum, 11 min left | -$3.23 | 228 | -$4.79 | 233 | +$1.56 | losing |
| JUMP, sell when bid beats model [No] | -$5.27 | 266 | -$3.21 | 296 | -$2.07 | losing |
| near close underdog 5m | -$5.33 | 4 | -$4.27 | 1 | -$1.07 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$18.62 | 933 | -$18.38 | 902 | -$0.24 | losing |
| JUMP, hold to end [Both] | -$18.95 | 467 | -$14.44 | 513 | -$4.51 | losing |
| JUMP, sell +50% / -50% [Both] | -$19.45 | 466 | -$17.90 | 509 | -$1.55 | losing |
| JUMP, sell when bid beats model [Both] | -$21.39 | 466 | -$15.14 | 509 | -$6.25 | losing |
| 15m fade, 1 min left | -$26.46 | 16 | -$9.91 | 24 | -$16.55 | losing |
| JUMP, sell when bid beats model [Up] | -$27.47 | 262 | -$19.95 | 268 | -$7.52 | losing |
| JUMP, sell +50% / -50% [Up] | -$28.95 | 262 | -$20.06 | 268 | -$8.89 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$29.30 | 43 | -$22.85 | 49 | -$6.44 | losing |
| stream copy: 92%+ or call at 1:00 | -$31.48 | 1073 | -$22.40 | 1074 | -$9.08 | losing |
| JUMP, hold to end [Up] | -$34.15 | 262 | -$23.53 | 272 | -$10.62 | losing |
| JUMP any second, sell when bid beats model [No] | -$42.81 | 719 | -$13.43 | 710 | -$29.39 | losing |
| JUMP any second, sell when bid beats model [Both] | -$81.54 | 1020 | -$42.17 | 1030 | -$39.37 | losing |
| JUMP any second, sell when bid beats model [Up] | -$85.60 | 715 | -$47.48 | 712 | -$38.12 | losing |
| 5m buy the 15c dip, sell +10% | -$311.44 | 842 | -$168.06 | 857 | -$143.38 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 435 | 292 | +$16.80 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 317 | 216 | +$6.03 | -$18.76 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 428 | 291 | +$18.79 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 310 | 216 | +$10.96 | -$17.71 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 401 | 288 | +$32.42 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 295 | 214 | +$20.69 | -$12.52 | -$1.62 |
