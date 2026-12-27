# Paper results

Updated 2026-12-27 20:34 UTC. 5261 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 130 | 122 | +$2.33 | 110 | +$1.56 |  | +$10.21 | +$11.02 |
| 15m, 3 min left, 90-95c, BTC $50+ | 91 | 83 | -$1.06 | 73 | -$1.62 |  | -$1.79 | -$5.75 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 77 | 71 | +$3.16 | 56 | +$0.73 |  | +$10.65 | +$13.74 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 248 | 169 | +$1.71 | 166 | -$4.36 |  | +$4.50 | +$2.12 |
| 5m underdog, 2 min left, 25-40c | 315 | 97 | +$5.67 | 208 | -$3.03 |  | -$4.07 | +$24.11 |
| 5m volatility gap 3 sigma, 4 min left | 91 | 85 | +$4.62 | 69 | +$2.95 |  | +$25.15 | +$25.52 |
| 15m momentum, 11 min left | 990 | 604 | -$0.96 | 831 | -$22.47 |  | -$30.82 | -$44.28 |
| 15m fade, 1 min left | 91 | 36 | +$10.41 | 68 | +$12.92 |  | -$21.32 | -$52.21 |
| 15m BTC-only model, 2 min left, 12c edge | 220 | 59 | -$8.69 | 162 | -$47.90 |  | -$16.19 | -$22.18 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 460 | 407 | +$15.77 | 364 | +$10.13 |  | +$61.39 | +$77.42 |
| 5m buy the 15c dip, sell +10% | 3604 | 2624 | -$396.38 | 3071 | -$583.90 |  | -$1151.72 | -$1721.35 |
| JUMP, sell when bid beats model [Up] | 1397 | 956 | -$27.65 | 991 | -$28.80 | -$76.66 | -$100.97 | -$125.53 |
| JUMP, sell when bid beats model [No] | 1383 | 867 | -$0.63 | 1026 | -$16.45 | +$17.69 | +$6.90 | +$21.96 |
| JUMP, sell when bid beats model [Both] | 2402 | 1599 | -$26.86 | 1813 | -$35.55 | -$50.20 | -$86.44 | -$109.51 |
| JUMP, sell +50% / -50% [Up] | 1397 | 999 | -$23.43 | 991 | -$37.31 | -$72.99 | -$52.52 | -$90.09 |
| JUMP, sell +50% / -50% [No] | 1383 | 1011 | -$2.83 | 1026 | -$9.54 | +$11.58 | +$22.33 | +$11.12 |
| JUMP, sell +50% / -50% [Both] | 2402 | 1761 | -$19.87 | 1813 | -$35.76 | -$48.88 | -$5.48 | -$81.44 |
| JUMP, hold to end [Up] | 1403 | 1093 | -$50.88 | 996 | -$49.36 | -$148.85 | -$214.20 | -$225.14 |
| JUMP, hold to end [No] | 1391 | 1113 | +$2.67 | 1029 | +$1.34 | +$41.06 | +$59.29 | +$13.85 |
| JUMP, hold to end [Both] | 2413 | 1935 | -$39.34 | 1820 | -$45.73 | -$91.45 | -$113.29 | -$180.53 |
| JUMP any second, sell when bid beats model [Up] | 2615 | 1440 | -$34.17 | 2602 | -$89.55 | -$40.22 | -$97.64 | -$144.89 |
| JUMP any second, sell when bid beats model [No] | 2555 | 1174 | -$30.69 | 2539 | -$95.22 | -$30.83 | -$82.98 | -$65.24 |
| JUMP any second, sell when bid beats model [Both] | 3725 | 2031 | -$49.09 | 3710 | -$117.69 | -$41.98 | -$173.12 | -$190.19 |
| stream copy: lock at 92%+ | 3326 | 3078 | -$10.69 | 3303 | -$15.62 |  | -$33.50 | -$48.74 |
| stream copy: 92%+ or call at 1:00 | 3922 | 3506 | -$23.42 | 3882 | -$22.50 |  | -$47.99 | -$95.51 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 739 | 696 | +$6.18 | 585 | +$5.15 |  | +$12.76 | +$27.83 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 734 | 520 | +$1.36 | 581 | -$0.54 |  | -$2.31 | +$3.96 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 734 | 604 | +$3.57 | 581 | -$0.09 |  | +$11.07 | +$15.54 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 734 | 687 | +$4.50 | 581 | +$3.14 |  | +$2.34 | +$18.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 734 | 624 | +$8.50 | 581 | +$3.85 |  | +$29.08 | +$38.78 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 734 | 667 | +$7.94 | 581 | +$3.82 |  | +$23.42 | +$36.81 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 734 | 690 | +$5.46 | 581 | +$4.29 |  | +$8.27 | +$24.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 734 | 520 | +$1.33 | 581 | -$0.54 |  | -$2.47 | +$3.79 |
| SL 5m, 3 min left, fav 90-97c, no stop | 587 | 555 | +$10.05 | 519 | +$9.87 |  | +$40.49 | +$47.18 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 583 | 410 | +$3.69 | 517 | +$2.87 |  | +$10.50 | +$14.66 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 583 | 485 | +$8.82 | 517 | +$6.28 |  | +$26.27 | +$39.60 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 583 | 546 | +$8.39 | 517 | +$9.56 |  | +$34.42 | +$39.22 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 583 | 473 | +$8.47 | 517 | +$7.31 |  | +$28.54 | +$39.01 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 583 | 520 | +$8.41 | 517 | +$7.89 |  | +$23.85 | +$38.34 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 583 | 549 | +$9.37 | 517 | +$9.05 |  | +$36.28 | +$43.69 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 583 | 410 | +$3.69 | 517 | +$2.87 |  | +$10.50 | +$14.66 |
| SL 15m, 3 min left, fav 90-97c, no stop | 222 | 206 | -$1.19 | 192 | -$1.54 |  | -$12.83 | -$6.94 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 221 | 150 | -$0.26 | 192 | +$0.65 |  | -$2.76 | -$2.15 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 221 | 176 | -$0.51 | 192 | -$0.53 |  | -$2.33 | -$4.71 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 221 | 203 | +$0.09 | 192 | +$0.14 |  | -$4.04 | -$0.82 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 221 | 172 | -$2.29 | 192 | -$2.66 |  | -$14.38 | -$14.80 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 221 | 191 | -$1.21 | 192 | -$0.96 |  | -$5.43 | -$7.50 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 221 | 204 | -$0.26 | 192 | -$0.89 |  | -$8.51 | -$2.42 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 221 | 150 | -$0.26 | 192 | +$0.65 |  | -$2.76 | -$2.15 |
| SL 15m, 5 min left, fav 90-97c, no stop | 247 | 238 | +$7.81 | 224 | +$6.80 |  | +$31.29 | +$37.61 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 245 | 176 | +$3.57 | 222 | +$2.01 |  | +$10.12 | +$14.72 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 245 | 207 | +$4.73 | 222 | +$4.00 |  | +$15.66 | +$23.54 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 245 | 232 | +$6.52 | 222 | +$5.41 |  | +$22.51 | +$30.81 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 245 | 197 | +$3.51 | 222 | +$3.03 |  | +$7.96 | +$15.12 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 245 | 222 | +$5.99 | 222 | +$4.87 |  | +$20.92 | +$27.88 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 245 | 232 | +$6.62 | 222 | +$5.07 |  | +$22.92 | +$31.30 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 245 | 176 | +$3.57 | 222 | +$2.01 |  | +$10.12 | +$14.72 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7689 | 3750 | -$641.02 |
| rest: favorite 70-90c | 4165 | 2960 | -$211.29 |
| rest: 3c under model | 7526 | 3586 | -$663.67 |
| rest: 15m at best bid | 2632 | 1315 | -$136.72 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 32489 | $157598.90 | -$12188.90 | 135590 | 101c |
| pair bot: bid and 2c under | 54146 | $268294.60 | -$20474.60 | 234790 | 103c |
| pair bot: tight balance | 26709 | $134900.40 | -$9720.40 | 118720 | 104c |
| pair bot: all window, no balancing | 169781 | $732593.60 | -$68253.60 | 644620 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 25 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$12.92 | 39 | -$25.44 | 29 | +$38.36 | watch: only one half is positive |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.13 | 202 | +$6.81 | 162 | +$3.32 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.87 | 276 | +$8.26 | 243 | +$1.61 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.56 | 274 | +$7.97 | 243 | +$1.59 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.05 | 274 | +$7.75 | 243 | +$1.31 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$7.89 | 274 | +$4.54 | 243 | +$3.35 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.31 | 274 | +$2.28 | 243 | +$5.03 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$6.80 | 110 | +$1.34 | 114 | +$5.46 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.28 | 274 | +$2.29 | 243 | +$3.99 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$5.41 | 109 | +$0.88 | 113 | +$4.54 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.15 | 296 | +$2.36 | 289 | +$2.79 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.07 | 109 | +$0.75 | 113 | +$4.32 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$4.87 | 109 | +$2.20 | 113 | +$2.67 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.29 | 295 | +$2.69 | 286 | +$1.60 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.00 | 109 | +$1.50 | 113 | +$2.51 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.85 | 295 | +$3.71 | 286 | +$0.15 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.82 | 295 | +$3.62 | 286 | +$0.19 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.14 | 295 | +$1.90 | 286 | +$1.24 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$3.03 | 109 | +$1.48 | 113 | +$1.55 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.95 | 33 | +$2.71 | 36 | +$0.24 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.87 | 274 | +$0.86 | 243 | +$2.01 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.87 | 274 | +$0.86 | 243 | +$2.01 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.01 | 109 | +$0.69 | 113 | +$1.32 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.01 | 109 | +$0.69 | 113 | +$1.32 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.56 | 52 | +$1.06 | 58 | +$0.49 | holding up |
| JUMP, hold to end [No] | +$1.34 | 514 | -$1.62 | 515 | +$2.96 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.73 | 31 | +$0.72 | 25 | +$0.02 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.65 | 88 | +$0.71 | 104 | -$0.06 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.65 | 88 | +$0.71 | 104 | -$0.06 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.14 | 88 | -$0.19 | 104 | +$0.33 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.09 | 295 | +$1.04 | 286 | -$1.13 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.53 | 88 | +$0.17 | 104 | -$0.69 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$0.54 | 295 | +$1.36 | 286 | -$1.90 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$0.54 | 295 | +$1.36 | 286 | -$1.90 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.89 | 88 | -$1.05 | 104 | +$0.16 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$0.96 | 88 | -$0.40 | 104 | -$0.55 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.54 | 88 | -$1.30 | 104 | -$0.24 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.62 | 38 | -$0.20 | 35 | -$1.42 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$2.66 | 88 | -$0.23 | 104 | -$2.44 | losing |
| 5m underdog, 2 min left, 25-40c | -$3.03 | 93 | +$6.03 | 115 | -$9.06 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.36 | 76 | -$0.28 | 90 | -$4.07 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell +50% / -50% [No] | -$9.54 | 512 | -$1.89 | 514 | -$7.65 | losing |
| stream copy: lock at 92%+ | -$15.62 | 1667 | -$11.22 | 1636 | -$4.40 | losing |
| JUMP, sell when bid beats model [No] | -$16.45 | 512 | -$3.58 | 514 | -$12.86 | losing |
| 15m momentum, 11 min left | -$22.47 | 424 | -$15.38 | 407 | -$7.09 | losing |
| stream copy: 92%+ or call at 1:00 | -$22.50 | 1946 | -$19.63 | 1936 | -$2.87 | losing |
| JUMP, sell when bid beats model [Up] | -$28.80 | 483 | -$26.52 | 508 | -$2.28 | losing |
| JUMP, sell when bid beats model [Both] | -$35.55 | 886 | -$20.23 | 927 | -$15.32 | losing |
| JUMP, sell +50% / -50% [Both] | -$35.76 | 886 | -$16.77 | 927 | -$18.99 | losing |
| JUMP, sell +50% / -50% [Up] | -$37.31 | 483 | -$24.29 | 508 | -$13.02 | losing |
| JUMP, hold to end [Both] | -$45.73 | 890 | -$22.92 | 930 | -$22.81 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$47.90 | 80 | -$32.15 | 82 | -$15.75 | losing |
| JUMP, hold to end [Up] | -$49.36 | 486 | -$32.31 | 510 | -$17.05 | losing |
| JUMP any second, sell when bid beats model [Up] | -$89.55 | 1304 | -$71.22 | 1298 | -$18.33 | losing |
| JUMP any second, sell when bid beats model [No] | -$95.22 | 1294 | -$35.14 | 1245 | -$60.08 | losing |
| JUMP any second, sell when bid beats model [Both] | -$117.69 | 1858 | -$72.56 | 1852 | -$45.13 | losing |
| 5m buy the 15c dip, sell +10% | -$583.90 | 1543 | -$280.70 | 1528 | -$303.20 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 749 | 488 | +$25.96 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 557 | 366 | +$9.93 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 738 | 484 | +$24.36 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 549 | 366 | +$15.92 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 688 | 476 | +$43.02 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 515 | 359 | +$28.26 | -$14.90 | -$1.62 |
