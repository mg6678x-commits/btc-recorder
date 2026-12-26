# Paper results

Updated 2026-12-26 20:27 UTC. 4875 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 11 | 0 | -$11.21 | 8 | -$8.53 |  | -$11.21 | -$11.21 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 117 | 110 | +$2.38 | 98 | +$1.70 |  | +$11.17 | +$11.31 |
| 15m, 3 min left, 90-95c, BTC $50+ | 85 | 78 | -$0.44 | 67 | -$1.01 |  | +$1.98 | -$2.58 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 73 | 68 | +$3.77 | 52 | +$1.38 |  | +$14.89 | +$16.92 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 232 | 154 | -$4.66 | 155 | -$8.83 |  | -$24.74 | -$29.20 |
| 5m underdog, 2 min left, 25-40c | 291 | 89 | +$4.50 | 188 | -$8.27 |  | -$1.44 | +$27.27 |
| 5m volatility gap 3 sigma, 4 min left | 83 | 78 | +$4.06 | 63 | +$2.90 |  | +$22.34 | +$22.72 |
| 15m momentum, 11 min left | 920 | 561 | -$1.00 | 777 | -$20.72 |  | -$33.18 | -$56.32 |
| 15m fade, 1 min left | 84 | 34 | +$12.85 | 62 | +$12.31 |  | -$16.86 | -$47.75 |
| 15m BTC-only model, 2 min left, 12c edge | 203 | 53 | -$21.77 | 150 | -$56.94 |  | -$32.15 | -$44.24 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 433 | 383 | +$14.67 | 341 | +$9.47 |  | +$58.00 | +$72.30 |
| 5m buy the 15c dip, sell +10% | 3338 | 2423 | -$383.21 | 2848 | -$542.79 |  | -$1101.48 | -$1659.27 |
| JUMP, sell when bid beats model [Up] | 1288 | 882 | -$24.53 | 911 | -$26.21 | -$69.74 | -$85.72 | -$109.11 |
| JUMP, sell when bid beats model [No] | 1282 | 808 | +$0.46 | 941 | -$14.83 | +$12.91 | +$8.73 | +$30.34 |
| JUMP, sell when bid beats model [Both] | 2222 | 1484 | -$21.26 | 1669 | -$29.62 | -$44.47 | -$67.62 | -$84.95 |
| JUMP, sell +50% / -50% [Up] | 1288 | 921 | -$20.39 | 911 | -$34.78 | -$69.40 | -$40.81 | -$73.35 |
| JUMP, sell +50% / -50% [No] | 1282 | 943 | +$1.53 | 941 | -$6.09 | +$10.30 | +$33.28 | +$31.73 |
| JUMP, sell +50% / -50% [Both] | 2222 | 1635 | -$12.05 | 1669 | -$29.28 | -$45.39 | +$19.43 | -$43.71 |
| JUMP, hold to end [Up] | 1294 | 1007 | -$49.49 | 916 | -$48.18 | -$147.74 | -$192.91 | -$214.63 |
| JUMP, hold to end [No] | 1290 | 1038 | +$6.71 | 944 | +$6.66 | +$42.74 | +$67.56 | +$32.86 |
| JUMP, hold to end [Both] | 2233 | 1798 | -$28.35 | 1676 | -$37.50 | -$79.43 | -$58.17 | -$123.87 |
| JUMP any second, sell when bid beats model [Up] | 2411 | 1323 | -$37.03 | 2400 | -$88.46 | -$45.55 | -$100.43 | -$141.01 |
| JUMP any second, sell when bid beats model [No] | 2376 | 1096 | -$26.63 | 2362 | -$87.78 | -$21.07 | -$83.87 | -$67.78 |
| JUMP any second, sell when bid beats model [Both] | 3452 | 1886 | -$45.64 | 3439 | -$109.84 | -$32.32 | -$172.06 | -$185.07 |
| stream copy: lock at 92%+ | 3098 | 2868 | -$8.13 | 3078 | -$14.22 |  | -$21.38 | -$36.43 |
| stream copy: 92%+ or call at 1:00 | 3634 | 3252 | -$20.12 | 3599 | -$20.94 |  | -$40.43 | -$80.22 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 686 | 647 | +$6.85 | 547 | +$6.68 |  | +$17.95 | +$31.44 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 682 | 486 | +$2.50 | 543 | +$1.60 |  | -$0.04 | +$8.31 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 682 | 565 | +$4.97 | 543 | +$1.47 |  | +$12.95 | +$21.67 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 682 | 639 | +$5.01 | 543 | +$4.53 |  | +$6.93 | +$21.77 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 682 | 582 | +$8.55 | 543 | +$4.69 |  | +$27.76 | +$38.86 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 682 | 620 | +$8.23 | 543 | +$5.04 |  | +$25.46 | +$38.64 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 682 | 642 | +$6.13 | 543 | +$5.82 |  | +$13.53 | +$27.83 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 682 | 486 | +$2.47 | 543 | +$1.60 |  | -$0.21 | +$8.15 |
| SL 5m, 3 min left, fav 90-97c, no stop | 555 | 526 | +$10.51 | 489 | +$10.44 |  | +$46.12 | +$49.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 551 | 389 | +$3.65 | 487 | +$3.26 |  | +$10.50 | +$14.38 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 551 | 461 | +$8.97 | 487 | +$6.85 |  | +$27.46 | +$41.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 551 | 518 | +$9.21 | 487 | +$10.53 |  | +$41.84 | +$43.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 551 | 451 | +$8.89 | 487 | +$7.34 |  | +$29.98 | +$40.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 551 | 493 | +$8.95 | 487 | +$8.70 |  | +$27.28 | +$41.10 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 551 | 521 | +$10.26 | 487 | +$10.12 |  | +$44.08 | +$48.42 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 551 | 389 | +$3.65 | 487 | +$3.26 |  | +$10.50 | +$14.38 |
| SL 15m, 3 min left, fav 90-97c, no stop | 200 | 186 | -$0.55 | 173 | -$0.67 |  | -$8.34 | -$3.62 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 200 | 139 | +$1.03 | 173 | +$1.35 |  | -$0.41 | +$1.77 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 200 | 160 | +$0.02 | 173 | -$0.14 |  | -$0.70 | -$1.69 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 200 | 185 | +$1.47 | 173 | +$1.49 |  | +$1.43 | +$6.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 200 | 157 | -$0.81 | 173 | -$1.13 |  | -$7.67 | -$6.99 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 200 | 173 | -$0.85 | 173 | -$0.85 |  | -$4.15 | -$5.52 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 200 | 185 | +$0.40 | 173 | -$0.01 |  | -$3.92 | +$1.00 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 200 | 139 | +$1.03 | 173 | +$1.35 |  | -$0.41 | +$1.77 |
| SL 15m, 5 min left, fav 90-97c, no stop | 226 | 217 | +$6.32 | 206 | +$5.54 |  | +$23.88 | +$30.20 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 224 | 158 | +$2.71 | 204 | +$1.18 |  | +$7.80 | +$10.65 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 224 | 187 | +$3.54 | 204 | +$2.74 |  | +$10.53 | +$17.68 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 224 | 211 | +$5.04 | 204 | +$4.15 |  | +$15.10 | +$23.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 224 | 178 | +$2.48 | 204 | +$1.98 |  | +$3.82 | +$10.13 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 224 | 201 | +$4.51 | 204 | +$3.61 |  | +$13.51 | +$20.47 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 224 | 211 | +$5.14 | 204 | +$3.81 |  | +$15.51 | +$23.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 224 | 158 | +$2.71 | 204 | +$1.18 |  | +$7.80 | +$10.65 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7118 | 3468 | -$604.37 |
| rest: favorite 70-90c | 3865 | 2746 | -$196.88 |
| rest: 3c under model | 6967 | 3316 | -$630.88 |
| rest: 15m at best bid | 2438 | 1218 | -$124.39 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 30178 | $146258.20 | -$11038.20 | 126090 | 101c |
| pair bot: bid and 2c under | 50283 | $248928.20 | -$18638.20 | 218160 | 102c |
| pair bot: tight balance | 24814 | $125254.10 | -$8914.10 | 110360 | 104c |
| pair bot: all window, no balancing | 157686 | $680859.40 | -$61909.40 | 600280 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 30 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$12.31 | 36 | -$25.05 | 26 | +$37.36 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.53 | 262 | +$6.93 | 225 | +$3.60 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.44 | 264 | +$7.22 | 225 | +$3.22 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.12 | 262 | +$6.71 | 225 | +$3.41 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.47 | 192 | +$6.15 | 149 | +$3.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.70 | 262 | +$3.50 | 225 | +$5.20 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.34 | 262 | +$1.94 | 225 | +$5.40 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.85 | 262 | +$2.03 | 225 | +$4.82 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.68 | 272 | +$1.83 | 275 | +$4.85 | holding up |
| JUMP, hold to end [No] | +$6.66 | 471 | -$1.81 | 473 | +$8.47 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.82 | 271 | +$2.16 | 272 | +$3.66 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.54 | 107 | +$1.19 | 99 | +$4.35 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$5.04 | 271 | +$3.17 | 272 | +$1.87 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.69 | 271 | +$3.91 | 272 | +$0.77 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$4.53 | 271 | +$2.13 | 272 | +$2.39 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$4.15 | 106 | +$0.73 | 98 | +$3.43 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$3.81 | 106 | +$0.60 | 98 | +$3.21 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$3.61 | 106 | +$2.05 | 98 | +$1.56 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.26 | 262 | +$0.61 | 225 | +$2.65 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.26 | 262 | +$0.61 | 225 | +$2.65 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.90 | 32 | +$2.57 | 31 | +$0.33 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$2.74 | 106 | +$1.35 | 98 | +$1.39 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.98 | 106 | +$1.33 | 98 | +$0.65 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.70 | 49 | +$1.92 | 49 | -$0.22 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.60 | 271 | +$1.31 | 272 | +$0.29 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.60 | 271 | +$1.31 | 272 | +$0.29 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.49 | 84 | +$0.06 | 89 | +$1.43 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.47 | 271 | +$1.25 | 272 | +$0.23 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.38 | 31 | +$0.72 | 21 | +$0.66 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.35 | 84 | +$0.64 | 89 | +$0.70 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.35 | 84 | +$0.64 | 89 | +$0.70 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.18 | 106 | +$0.54 | 98 | +$0.63 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.18 | 106 | +$0.54 | 98 | +$0.63 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.01 | 84 | -$0.25 | 89 | +$0.24 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.14 | 84 | +$0.38 | 89 | -$0.52 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.67 | 84 | -$0.50 | 89 | -$0.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.85 | 84 | -$0.11 | 89 | -$0.74 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.01 | 37 | +$0.81 | 30 | -$1.82 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.13 | 84 | -$0.24 | 89 | -$0.89 | losing |
| JUMP, sell +50% / -50% [No] | -$6.09 | 470 | -$2.87 | 471 | -$3.23 | losing |
| 5m underdog, 2 min left, 25-40c | -$8.27 | 87 | +$12.32 | 101 | -$20.60 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.83 | 76 | -$0.28 | 79 | -$8.54 | losing |
| stream copy: lock at 92%+ | -$14.22 | 1562 | -$14.09 | 1516 | -$0.13 | losing |
| JUMP, sell when bid beats model [No] | -$14.83 | 470 | -$3.11 | 471 | -$11.72 | losing |
| 15m momentum, 11 min left | -$20.72 | 396 | -$10.56 | 381 | -$10.16 | losing |
| stream copy: 92%+ or call at 1:00 | -$20.94 | 1807 | -$17.38 | 1792 | -$3.56 | losing |
| JUMP, sell when bid beats model [Up] | -$26.21 | 447 | -$28.55 | 464 | +$2.34 | losing |
| JUMP, sell +50% / -50% [Both] | -$29.28 | 816 | -$20.04 | 853 | -$9.24 | losing |
| JUMP, sell when bid beats model [Both] | -$29.62 | 816 | -$22.90 | 853 | -$6.71 | losing |
| JUMP, sell +50% / -50% [Up] | -$34.78 | 447 | -$25.48 | 464 | -$9.29 | losing |
| JUMP, hold to end [Both] | -$37.50 | 819 | -$23.01 | 857 | -$14.49 | losing |
| JUMP, hold to end [Up] | -$48.18 | 449 | -$35.33 | 467 | -$12.86 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$56.94 | 71 | -$26.03 | 79 | -$30.91 | losing |
| JUMP any second, sell when bid beats model [No] | -$87.78 | 1198 | -$28.16 | 1164 | -$59.63 | losing |
| JUMP any second, sell when bid beats model [Up] | -$88.46 | 1217 | -$69.43 | 1183 | -$19.03 | losing |
| JUMP any second, sell when bid beats model [Both] | -$109.84 | 1724 | -$69.84 | 1715 | -$40.00 | losing |
| 5m buy the 15c dip, sell +10% | -$542.79 | 1431 | -$256.63 | 1417 | -$286.17 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 701 | 458 | +$23.27 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 517 | 340 | +$3.63 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 690 | 454 | +$21.67 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 509 | 340 | +$9.61 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 645 | 448 | +$42.15 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 479 | 335 | +$24.58 | -$14.90 | -$1.62 |
