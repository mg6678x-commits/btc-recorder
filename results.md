# Paper results

Updated 2026-12-27 04:29 UTC. 5003 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 121 | 114 | +$2.70 | 102 | +$1.99 |  | +$12.76 | +$12.91 |
| 15m, 3 min left, 90-95c, BTC $50+ | 87 | 80 | -$0.29 | 69 | -$0.87 |  | +$2.72 | -$1.84 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 73 | 68 | +$3.77 | 52 | +$1.38 |  | +$14.89 | +$16.92 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 234 | 156 | -$3.64 | 157 | -$7.67 |  | -$20.02 | -$24.06 |
| 5m underdog, 2 min left, 25-40c | 297 | 92 | +$7.60 | 193 | -$3.97 |  | +$0.37 | +$28.07 |
| 5m volatility gap 3 sigma, 4 min left | 86 | 81 | +$4.71 | 65 | +$3.24 |  | +$25.57 | +$25.95 |
| 15m momentum, 11 min left | 943 | 575 | +$3.19 | 797 | -$18.66 |  | -$37.87 | -$46.65 |
| 15m fade, 1 min left | 86 | 34 | +$10.81 | 64 | +$10.18 |  | -$18.90 | -$49.79 |
| 15m BTC-only model, 2 min left, 12c edge | 210 | 56 | -$18.26 | 154 | -$50.86 |  | -$31.69 | -$39.92 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 444 | 393 | +$15.36 | 350 | +$9.90 |  | +$60.90 | +$75.60 |
| 5m buy the 15c dip, sell +10% | 3428 | 2493 | -$382.75 | 2927 | -$551.91 |  | -$1095.59 | -$1655.86 |
| JUMP, sell when bid beats model [Up] | 1327 | 907 | -$26.09 | 939 | -$26.49 | -$72.81 | -$93.88 | -$117.09 |
| JUMP, sell when bid beats model [No] | 1319 | 828 | +$0.31 | 972 | -$13.71 | +$21.84 | +$9.37 | +$27.20 |
| JUMP, sell when bid beats model [Both] | 2284 | 1520 | -$24.48 | 1717 | -$31.04 | -$48.95 | -$79.68 | -$100.34 |
| JUMP, sell +50% / -50% [Up] | 1327 | 948 | -$21.51 | 939 | -$34.93 | -$71.14 | -$48.25 | -$79.89 |
| JUMP, sell +50% / -50% [No] | 1319 | 968 | +$1.05 | 972 | -$4.83 | +$17.78 | +$33.67 | +$29.43 |
| JUMP, sell +50% / -50% [Both] | 2284 | 1676 | -$16.00 | 1717 | -$30.53 | -$50.76 | +$2.86 | -$63.49 |
| JUMP, hold to end [Up] | 1333 | 1036 | -$51.00 | 944 | -$49.57 | -$151.37 | -$203.86 | -$223.32 |
| JUMP, hold to end [No] | 1327 | 1067 | +$8.40 | 975 | +$8.43 | +$51.79 | +$76.36 | +$40.22 |
| JUMP, hold to end [Both] | 2295 | 1843 | -$34.70 | 1724 | -$42.14 | -$90.87 | -$86.93 | -$155.43 |
| JUMP any second, sell when bid beats model [Up] | 2478 | 1360 | -$36.76 | 2466 | -$89.45 | -$37.77 | -$101.67 | -$147.63 |
| JUMP any second, sell when bid beats model [No] | 2445 | 1123 | -$29.01 | 2430 | -$91.21 | -$27.28 | -$81.65 | -$70.38 |
| JUMP any second, sell when bid beats model [Both] | 3544 | 1928 | -$51.73 | 3529 | -$117.72 | -$39.81 | -$184.47 | -$202.37 |
| stream copy: lock at 92%+ | 3171 | 2935 | -$9.35 | 3150 | -$15.18 |  | -$31.82 | -$42.97 |
| stream copy: 92%+ or call at 1:00 | 3729 | 3334 | -$24.96 | 3692 | -$24.00 |  | -$59.41 | -$104.46 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 702 | 661 | +$5.84 | 557 | +$5.22 |  | +$12.53 | +$26.24 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 698 | 497 | +$2.19 | 553 | +$1.01 |  | -$0.72 | +$6.90 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 698 | 577 | +$4.45 | 553 | +$0.82 |  | +$11.46 | +$19.04 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 698 | 653 | +$4.19 | 553 | +$3.20 |  | +$2.29 | +$17.51 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 698 | 593 | +$8.20 | 553 | +$3.88 |  | +$26.86 | +$37.26 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 698 | 634 | +$7.97 | 553 | +$4.30 |  | +$23.48 | +$37.20 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 698 | 656 | +$5.15 | 553 | +$4.36 |  | +$8.22 | +$22.75 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 698 | 497 | +$2.15 | 553 | +$1.01 |  | -$0.89 | +$6.74 |
| SL 5m, 3 min left, fav 90-97c, no stop | 560 | 531 | +$10.85 | 494 | +$10.74 |  | +$47.81 | +$51.43 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 556 | 393 | +$3.72 | 492 | +$3.29 |  | +$10.86 | +$14.75 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 556 | 466 | +$9.31 | 492 | +$7.15 |  | +$29.15 | +$42.81 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 556 | 523 | +$9.55 | 492 | +$10.84 |  | +$43.53 | +$45.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 556 | 455 | +$9.00 | 492 | +$7.40 |  | +$30.51 | +$41.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 556 | 498 | +$9.29 | 492 | +$9.00 |  | +$28.97 | +$42.79 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 556 | 526 | +$10.60 | 492 | +$10.42 |  | +$45.77 | +$50.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 556 | 393 | +$3.72 | 492 | +$3.29 |  | +$10.86 | +$14.75 |
| SL 15m, 3 min left, fav 90-97c, no stop | 210 | 195 | -$0.94 | 182 | -$1.19 |  | -$10.84 | -$5.62 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 210 | 146 | +$1.12 | 182 | +$1.15 |  | -$0.65 | +$2.03 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 210 | 169 | +$0.39 | 182 | +$0.08 |  | +$0.74 | +$0.08 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 210 | 194 | +$1.08 | 182 | +$0.96 |  | -$1.07 | +$4.28 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 210 | 165 | -$1.25 | 182 | -$1.55 |  | -$11.25 | -$9.33 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 210 | 182 | -$0.85 | 182 | -$0.99 |  | -$4.67 | -$5.55 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 210 | 194 | +$0.01 | 182 | -$0.54 |  | -$6.42 | -$1.00 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 210 | 146 | +$1.12 | 182 | +$1.15 |  | -$0.65 | +$2.03 |
| SL 15m, 5 min left, fav 90-97c, no stop | 231 | 222 | +$6.74 | 211 | +$5.94 |  | +$25.98 | +$32.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 229 | 162 | +$2.90 | 209 | +$1.33 |  | +$8.03 | +$11.50 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 229 | 192 | +$3.96 | 209 | +$3.14 |  | +$12.63 | +$19.77 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 229 | 216 | +$5.46 | 209 | +$4.55 |  | +$17.19 | +$25.49 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 229 | 183 | +$2.90 | 209 | +$2.38 |  | +$5.92 | +$12.23 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 229 | 206 | +$4.93 | 209 | +$4.00 |  | +$15.60 | +$22.56 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 229 | 216 | +$5.55 | 209 | +$4.20 |  | +$17.60 | +$25.98 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 229 | 162 | +$2.90 | 209 | +$1.33 |  | +$8.03 | +$11.50 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7307 | 3561 | -$613.57 |
| rest: favorite 70-90c | 3966 | 2815 | -$206.02 |
| rest: 3c under model | 7150 | 3403 | -$638.20 |
| rest: 15m at best bid | 2502 | 1250 | -$127.02 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 30937 | $149978.50 | -$11448.50 | 129160 | 101c |
| pair bot: bid and 2c under | 51559 | $255299.50 | -$19269.50 | 223600 | 102c |
| pair bot: tight balance | 25458 | $128515.30 | -$9195.30 | 113190 | 104c |
| pair bot: all window, no balancing | 161790 | $698399.70 | -$64099.70 | 615300 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 28 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.84 | 265 | +$7.22 | 227 | +$3.61 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.74 | 267 | +$7.51 | 227 | +$3.23 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.42 | 265 | +$7.00 | 227 | +$3.43 | holding up |
| 15m fade, 1 min left | +$10.18 | 37 | -$24.99 | 27 | +$35.18 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.90 | 195 | +$6.72 | 155 | +$3.18 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.00 | 265 | +$3.80 | 227 | +$5.21 | holding up |
| JUMP, hold to end [No] | +$8.43 | 484 | +$0.27 | 491 | +$8.15 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.40 | 265 | +$2.23 | 227 | +$5.17 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.15 | 265 | +$2.32 | 227 | +$4.83 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.94 | 108 | +$1.23 | 103 | +$4.71 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.22 | 278 | +$2.18 | 279 | +$3.04 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$4.55 | 107 | +$0.77 | 102 | +$3.79 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.36 | 277 | +$2.51 | 276 | +$1.85 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.30 | 277 | +$3.52 | 276 | +$0.79 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.20 | 107 | +$0.64 | 102 | +$3.57 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$4.00 | 107 | +$2.09 | 102 | +$1.92 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.88 | 277 | +$4.26 | 276 | -$0.38 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.29 | 265 | +$0.90 | 227 | +$2.39 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.29 | 265 | +$0.90 | 227 | +$2.39 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.24 | 33 | +$2.71 | 32 | +$0.53 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.20 | 277 | +$2.48 | 276 | +$0.72 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$3.14 | 107 | +$1.39 | 102 | +$1.75 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.38 | 107 | +$1.37 | 102 | +$1.01 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.99 | 49 | +$1.92 | 53 | +$0.07 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.38 | 31 | +$0.72 | 21 | +$0.66 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.33 | 107 | +$0.58 | 102 | +$0.75 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.33 | 107 | +$0.58 | 102 | +$0.75 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.15 | 84 | +$0.64 | 98 | +$0.51 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.15 | 84 | +$0.64 | 98 | +$0.51 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.01 | 277 | +$1.25 | 276 | -$0.24 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.01 | 277 | +$1.25 | 276 | -$0.24 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.96 | 84 | +$0.06 | 98 | +$0.90 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.82 | 277 | +$1.40 | 276 | -$0.58 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | +$0.08 | 84 | +$0.38 | 98 | -$0.30 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.54 | 84 | -$0.25 | 98 | -$0.29 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.87 | 37 | +$0.81 | 32 | -$1.68 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.99 | 84 | -$0.11 | 98 | -$0.89 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.19 | 84 | -$0.50 | 98 | -$0.69 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.55 | 84 | -$0.24 | 98 | -$1.31 | losing |
| 5m underdog, 2 min left, 25-40c | -$3.97 | 91 | +$8.13 | 102 | -$12.10 | losing |
| JUMP, sell +50% / -50% [No] | -$4.83 | 483 | -$1.04 | 489 | -$3.79 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$7.67 | 76 | -$0.28 | 81 | -$7.39 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$13.71 | 483 | -$3.66 | 489 | -$10.05 | losing |
| stream copy: lock at 92%+ | -$15.18 | 1596 | -$12.82 | 1554 | -$2.37 | losing |
| 15m momentum, 11 min left | -$18.66 | 405 | -$14.06 | 392 | -$4.60 | losing |
| stream copy: 92%+ or call at 1:00 | -$24.00 | 1853 | -$18.00 | 1839 | -$6.00 | losing |
| JUMP, sell when bid beats model [Up] | -$26.49 | 461 | -$26.26 | 478 | -$0.22 | losing |
| JUMP, sell +50% / -50% [Both] | -$30.53 | 841 | -$16.80 | 876 | -$13.73 | losing |
| JUMP, sell when bid beats model [Both] | -$31.04 | 841 | -$21.04 | 876 | -$10.00 | losing |
| JUMP, sell +50% / -50% [Up] | -$34.93 | 461 | -$23.40 | 478 | -$11.53 | losing |
| JUMP, hold to end [Both] | -$42.14 | 844 | -$19.74 | 880 | -$22.40 | losing |
| JUMP, hold to end [Up] | -$49.57 | 463 | -$32.97 | 481 | -$16.60 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$50.86 | 72 | -$27.08 | 82 | -$23.78 | losing |
| JUMP any second, sell when bid beats model [Up] | -$89.45 | 1249 | -$67.94 | 1217 | -$21.51 | losing |
| JUMP any second, sell when bid beats model [No] | -$91.21 | 1230 | -$32.61 | 1200 | -$58.61 | losing |
| JUMP any second, sell when bid beats model [Both] | -$117.72 | 1768 | -$71.60 | 1761 | -$46.12 | losing |
| 5m buy the 15c dip, sell +10% | -$551.91 | 1465 | -$260.37 | 1462 | -$291.54 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 717 | 470 | +$26.88 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 530 | 350 | +$8.20 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 706 | 466 | +$25.28 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 522 | 350 | +$14.18 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 661 | 460 | +$45.76 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 492 | 345 | +$29.15 | -$14.90 | -$1.62 |
