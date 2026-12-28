# Paper results

Updated 2026-12-28 16:41 UTC. 5583 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 139 | 130 | +$2.06 | 118 | +$2.24 |  | +$7.71 | +$9.54 |
| 15m, 3 min left, 90-95c, BTC $50+ | 95 | 87 | -$0.78 | 77 | -$1.34 |  | -$0.48 | -$4.38 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 82 | 76 | +$3.87 | 61 | +$1.42 |  | +$14.02 | +$17.31 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 269 | 184 | +$3.16 | 180 | -$4.31 |  | +$13.48 | +$8.76 |
| 5m underdog, 2 min left, 25-40c | 329 | 100 | +$0.58 | 216 | -$8.40 |  | -$12.21 | +$15.97 |
| 5m volatility gap 3 sigma, 4 min left | 97 | 91 | +$5.23 | 75 | +$3.53 |  | +$27.14 | +$28.41 |
| 15m momentum, 11 min left | 1049 | 640 | -$0.17 | 885 | -$22.18 |  | -$32.01 | -$49.80 |
| 15m fade, 1 min left | 98 | 39 | +$6.63 | 73 | +$8.69 |  | -$27.14 | -$58.03 |
| 15m BTC-only model, 2 min left, 12c edge | 234 | 64 | +$17.03 | 172 | -$21.87 |  | +$37.77 | +$32.39 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 483 | 429 | +$18.16 | 386 | +$12.10 |  | +$71.69 | +$89.19 |
| 5m buy the 15c dip, sell +10% | 3827 | 2774 | -$436.61 | 3273 | -$642.88 |  | -$1251.81 | -$1887.72 |
| JUMP, sell when bid beats model [Up] | 1473 | 1014 | -$24.14 | 1044 | -$29.34 | -$67.69 | -$93.51 | -$110.48 |
| JUMP, sell when bid beats model [No] | 1474 | 929 | +$0.99 | 1096 | -$15.85 | +$17.27 | +$9.13 | +$25.51 |
| JUMP, sell when bid beats model [Both] | 2551 | 1708 | -$22.27 | 1923 | -$35.34 | -$44.54 | -$73.97 | -$92.19 |
| JUMP, sell +50% / -50% [Up] | 1473 | 1058 | -$21.43 | 1044 | -$38.69 | -$67.29 | -$48.41 | -$82.10 |
| JUMP, sell +50% / -50% [No] | 1474 | 1080 | -$0.74 | 1096 | -$7.69 | +$11.20 | +$20.71 | +$17.52 |
| JUMP, sell +50% / -50% [Both] | 2551 | 1878 | -$15.47 | 1923 | -$34.79 | -$44.24 | +$6.35 | -$63.36 |
| JUMP, hold to end [Up] | 1479 | 1155 | -$50.90 | 1049 | -$51.75 | -$148.29 | -$214.71 | -$227.94 |
| JUMP, hold to end [No] | 1482 | 1186 | +$1.42 | 1099 | +$1.86 | +$37.40 | +$55.38 | +$4.98 |
| JUMP, hold to end [Both] | 2562 | 2057 | -$40.04 | 1930 | -$47.42 | -$95.78 | -$110.41 | -$184.14 |
| JUMP any second, sell when bid beats model [Up] | 2756 | 1518 | -$37.38 | 2743 | -$95.18 | -$46.62 | -$93.62 | -$144.66 |
| JUMP any second, sell when bid beats model [No] | 2719 | 1260 | -$34.22 | 2702 | -$100.30 | -$31.86 | -$87.95 | -$77.96 |
| JUMP any second, sell when bid beats model [Both] | 3952 | 2167 | -$48.57 | 3937 | -$119.94 | -$42.10 | -$178.28 | -$189.13 |
| stream copy: lock at 92%+ | 3540 | 3279 | -$8.40 | 3516 | -$12.67 |  | -$23.69 | -$36.42 |
| stream copy: 92%+ or call at 1:00 | 4164 | 3721 | -$30.42 | 4121 | -$28.29 |  | -$74.49 | -$129.55 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 773 | 726 | +$4.45 | 615 | +$3.03 |  | +$4.14 | +$18.91 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 768 | 546 | +$2.02 | 611 | -$0.51 |  | -$0.00 | +$6.98 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 768 | 631 | +$3.96 | 611 | -$0.32 |  | +$12.15 | +$17.23 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 768 | 717 | +$3.18 | 611 | +$1.43 |  | -$5.22 | +$12.10 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 768 | 652 | +$8.65 | 611 | +$3.48 |  | +$29.98 | +$40.01 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 768 | 696 | +$7.74 | 611 | +$2.75 |  | +$21.58 | +$35.45 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 768 | 720 | +$3.91 | 611 | +$2.25 |  | +$0.12 | +$16.19 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 768 | 546 | +$1.99 | 611 | -$0.51 |  | -$0.17 | +$6.81 |
| SL 5m, 3 min left, fav 90-97c, no stop | 631 | 598 | +$12.32 | 559 | +$12.81 |  | +$51.23 | +$58.45 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 627 | 442 | +$4.71 | 557 | +$3.84 |  | +$14.55 | +$19.54 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 627 | 524 | +$10.64 | 557 | +$8.02 |  | +$33.04 | +$48.42 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 627 | 589 | +$10.66 | 557 | +$12.50 |  | +$44.50 | +$50.45 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 627 | 512 | +$10.12 | 557 | +$9.35 |  | +$35.01 | +$46.81 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 627 | 562 | +$10.63 | 557 | +$10.22 |  | +$33.26 | +$49.28 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 627 | 592 | +$11.63 | 557 | +$12.00 |  | +$46.37 | +$54.92 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 627 | 442 | +$4.71 | 557 | +$3.84 |  | +$14.55 | +$19.54 |
| SL 15m, 3 min left, fav 90-97c, no stop | 237 | 220 | -$1.03 | 205 | -$0.52 |  | -$13.05 | -$6.24 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 236 | 158 | -$0.62 | 205 | +$0.35 |  | -$3.96 | -$4.37 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 236 | 187 | -$0.67 | 205 | -$0.63 |  | -$3.72 | -$5.76 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 236 | 217 | +$0.25 | 205 | +$1.15 |  | -$4.27 | -$0.11 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 236 | 183 | -$2.59 | 205 | -$2.83 |  | -$17.06 | -$16.75 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 236 | 204 | -$1.22 | 205 | -$0.45 |  | -$6.92 | -$7.72 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 236 | 218 | -$0.10 | 205 | +$0.13 |  | -$8.73 | -$1.72 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 236 | 158 | -$0.62 | 205 | +$0.35 |  | -$3.96 | -$4.37 |
| SL 15m, 5 min left, fav 90-97c, no stop | 258 | 249 | +$8.53 | 235 | +$7.52 |  | +$34.93 | +$41.25 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 256 | 183 | +$3.53 | 233 | +$2.15 |  | +$9.63 | +$14.30 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 256 | 217 | +$5.12 | 233 | +$4.40 |  | +$17.30 | +$25.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 256 | 243 | +$7.25 | 233 | +$6.13 |  | +$26.14 | +$34.45 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 256 | 205 | +$3.53 | 233 | +$3.26 |  | +$8.19 | +$15.11 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 256 | 232 | +$6.37 | 233 | +$5.30 |  | +$22.46 | +$29.67 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 256 | 243 | +$7.35 | 233 | +$5.79 |  | +$26.55 | +$34.94 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 256 | 183 | +$3.53 | 233 | +$2.15 |  | +$9.63 | +$14.30 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 8158 | 3977 | -$702.42 |
| rest: favorite 70-90c | 4411 | 3140 | -$220.28 |
| rest: 3c under model | 7984 | 3802 | -$726.77 |
| rest: 15m at best bid | 2792 | 1395 | -$144.24 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 34356 | $166535.20 | -$13025.20 | 143170 | 101c |
| pair bot: bid and 2c under | 57155 | $283118.70 | -$21748.70 | 247590 | 103c |
| pair bot: tight balance | 28238 | $142588.90 | -$10308.90 | 125450 | 104c |
| pair bot: all window, no balancing | 179547 | $774254.00 | -$72374.00 | 681030 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 23 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$12.81 | 287 | +$8.07 | 272 | +$4.74 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.50 | 285 | +$7.82 | 272 | +$4.68 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.10 | 209 | +$6.15 | 177 | +$5.96 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.00 | 285 | +$7.56 | 272 | +$4.44 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$10.22 | 285 | +$4.79 | 272 | +$5.44 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.35 | 285 | +$2.72 | 272 | +$6.64 | holding up |
| 15m fade, 1 min left | +$8.69 | 39 | -$25.44 | 34 | +$34.13 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.02 | 285 | +$2.14 | 272 | +$5.88 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$7.52 | 118 | +$1.80 | 117 | +$5.72 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$6.13 | 117 | +$1.33 | 116 | +$4.80 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.79 | 117 | +$1.21 | 116 | +$4.58 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$5.30 | 117 | +$2.65 | 116 | +$2.64 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.40 | 117 | +$1.95 | 116 | +$2.45 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.84 | 285 | +$0.88 | 272 | +$2.96 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.84 | 285 | +$0.88 | 272 | +$2.96 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.53 | 38 | +$3.47 | 37 | +$0.06 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.48 | 313 | +$3.85 | 298 | -$0.37 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.26 | 117 | +$1.94 | 116 | +$1.32 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$3.03 | 314 | +$2.72 | 301 | +$0.31 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.75 | 313 | +$3.76 | 298 | -$1.01 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.25 | 313 | +$3.05 | 298 | -$0.79 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.24 | 58 | +$0.41 | 60 | +$1.83 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.15 | 117 | +$0.82 | 116 | +$1.33 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.15 | 117 | +$0.82 | 116 | +$1.33 | holding up |
| JUMP, hold to end [No] | +$1.86 | 539 | -$0.85 | 560 | +$2.72 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$1.43 | 313 | +$2.28 | 298 | -$0.85 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.42 | 32 | +$0.91 | 29 | +$0.50 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$1.15 | 96 | -$0.07 | 109 | +$1.22 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.35 | 96 | +$0.30 | 109 | +$0.06 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.35 | 96 | +$0.30 | 109 | +$0.06 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$0.13 | 96 | -$1.29 | 109 | +$1.42 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.32 | 313 | +$1.50 | 298 | -$1.82 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.45 | 96 | -$0.89 | 109 | +$0.44 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.51 | 313 | +$2.09 | 298 | -$2.60 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.51 | 313 | +$2.09 | 298 | -$2.60 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$0.52 | 96 | -$1.73 | 109 | +$1.20 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.63 | 96 | -$0.20 | 109 | -$0.42 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.34 | 43 | -$0.93 | 34 | -$0.41 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$2.83 | 96 | -$0.78 | 109 | -$2.05 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.31 | 92 | -$2.97 | 88 | -$1.34 | losing |
| JUMP, sell +50% / -50% [No] | -$7.69 | 537 | -$2.67 | 559 | -$5.02 | losing |
| 5m underdog, 2 min left, 25-40c | -$8.40 | 102 | -$3.42 | 114 | -$4.97 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$12.67 | 1755 | -$16.65 | 1761 | +$3.98 | losing |
| JUMP, sell when bid beats model [No] | -$15.85 | 537 | -$5.72 | 559 | -$10.13 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$21.87 | 89 | -$26.15 | 83 | +$4.28 | losing |
| 15m momentum, 11 min left | -$22.18 | 448 | -$11.48 | 437 | -$10.70 | losing |
| stream copy: 92%+ or call at 1:00 | -$28.29 | 2056 | -$29.78 | 2065 | +$1.49 | losing |
| JUMP, sell when bid beats model [Up] | -$29.34 | 507 | -$28.70 | 537 | -$0.64 | losing |
| JUMP, sell +50% / -50% [Both] | -$34.79 | 931 | -$20.38 | 992 | -$14.41 | losing |
| JUMP, sell when bid beats model [Both] | -$35.34 | 931 | -$23.61 | 992 | -$11.73 | losing |
| JUMP, sell +50% / -50% [Up] | -$38.69 | 507 | -$28.10 | 537 | -$10.60 | losing |
| JUMP, hold to end [Both] | -$47.42 | 935 | -$22.12 | 995 | -$25.30 | losing |
| JUMP, hold to end [Up] | -$51.75 | 510 | -$33.93 | 539 | -$17.82 | losing |
| JUMP any second, sell when bid beats model [Up] | -$95.18 | 1374 | -$81.22 | 1369 | -$13.97 | losing |
| JUMP any second, sell when bid beats model [No] | -$100.30 | 1369 | -$40.54 | 1333 | -$59.76 | losing |
| JUMP any second, sell when bid beats model [Both] | -$119.94 | 1964 | -$82.84 | 1973 | -$37.11 | losing |
| 5m buy the 15c dip, sell +10% | -$642.88 | 1627 | -$294.43 | 1646 | -$348.45 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 785 | 512 | +$23.11 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 586 | 387 | +$6.40 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 774 | 508 | +$21.51 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 578 | 387 | +$12.39 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 719 | 499 | +$42.91 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 541 | 380 | +$27.87 | -$14.90 | -$1.62 |
