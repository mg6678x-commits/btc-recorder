# Paper results

Updated 2026-12-27 16:33 UTC. 5197 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 128 | 120 | +$2.16 | 108 | +$1.39 |  | +$9.35 | +$10.17 |
| 15m, 3 min left, 90-95c, BTC $50+ | 91 | 83 | -$1.06 | 73 | -$1.62 |  | -$1.79 | -$5.75 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 77 | 71 | +$3.16 | 56 | +$0.73 |  | +$10.65 | +$13.74 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 248 | 169 | +$1.71 | 166 | -$4.36 |  | +$4.50 | +$2.12 |
| 5m underdog, 2 min left, 25-40c | 311 | 97 | +$9.73 | 205 | +$0.11 |  | -$0.01 | +$29.19 |
| 5m volatility gap 3 sigma, 4 min left | 91 | 85 | +$4.62 | 69 | +$2.95 |  | +$25.15 | +$25.52 |
| 15m momentum, 11 min left | 983 | 597 | -$5.68 | 828 | -$24.41 |  | -$54.39 | -$67.84 |
| 15m fade, 1 min left | 91 | 36 | +$10.41 | 68 | +$12.92 |  | -$21.32 | -$52.21 |
| 15m BTC-only model, 2 min left, 12c edge | 215 | 57 | -$15.00 | 158 | -$55.07 |  | -$23.15 | -$28.13 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 457 | 404 | +$15.39 | 362 | +$9.87 |  | +$59.51 | +$75.54 |
| 5m buy the 15c dip, sell +10% | 3561 | 2589 | -$397.82 | 3033 | -$579.81 |  | -$1148.07 | -$1725.25 |
| JUMP, sell when bid beats model [Up] | 1377 | 941 | -$27.96 | 975 | -$27.91 | -$77.26 | -$100.88 | -$126.29 |
| JUMP, sell when bid beats model [No] | 1368 | 859 | +$1.63 | 1013 | -$14.23 | +$20.69 | +$11.84 | +$31.26 |
| JUMP, sell when bid beats model [Both] | 2372 | 1580 | -$24.44 | 1788 | -$32.05 | -$48.65 | -$85.13 | -$102.22 |
| JUMP, sell +50% / -50% [Up] | 1377 | 984 | -$23.52 | 975 | -$36.34 | -$72.82 | -$51.82 | -$89.73 |
| JUMP, sell +50% / -50% [No] | 1368 | 1002 | -$0.60 | 1013 | -$6.89 | +$14.02 | +$27.98 | +$21.12 |
| JUMP, sell +50% / -50% [Both] | 2372 | 1741 | -$17.50 | 1788 | -$31.99 | -$47.83 | -$3.62 | -$72.34 |
| JUMP, hold to end [Up] | 1383 | 1076 | -$52.61 | 980 | -$50.03 | -$152.21 | -$219.13 | -$233.37 |
| JUMP, hold to end [No] | 1376 | 1102 | +$3.30 | 1016 | +$1.29 | +$37.83 | +$66.46 | +$18.24 |
| JUMP, hold to end [Both] | 2383 | 1911 | -$40.52 | 1795 | -$46.58 | -$101.57 | -$112.81 | -$185.24 |
| JUMP any second, sell when bid beats model [Up] | 2579 | 1420 | -$33.91 | 2566 | -$87.92 | -$37.28 | -$93.41 | -$144.14 |
| JUMP any second, sell when bid beats model [No] | 2527 | 1164 | -$26.15 | 2512 | -$89.84 | -$22.45 | -$75.30 | -$55.28 |
| JUMP any second, sell when bid beats model [Both] | 3679 | 2009 | -$45.43 | 3664 | -$112.55 | -$34.59 | -$165.86 | -$181.24 |
| stream copy: lock at 92%+ | 3290 | 3045 | -$9.99 | 3268 | -$15.93 |  | -$33.75 | -$46.00 |
| stream copy: 92%+ or call at 1:00 | 3874 | 3461 | -$27.88 | 3835 | -$27.89 |  | -$73.69 | -$118.61 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 729 | 687 | +$6.61 | 576 | +$5.61 |  | +$15.75 | +$30.07 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 724 | 514 | +$1.76 | 572 | +$0.17 |  | -$1.49 | +$5.76 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 724 | 597 | +$4.29 | 572 | +$0.75 |  | +$11.36 | +$18.21 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 724 | 678 | +$4.93 | 572 | +$3.60 |  | +$5.33 | +$21.18 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 724 | 616 | +$9.02 | 572 | +$4.42 |  | +$30.67 | +$41.57 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 724 | 659 | +$8.74 | 572 | +$4.73 |  | +$26.63 | +$40.98 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 724 | 681 | +$5.89 | 572 | +$4.75 |  | +$11.26 | +$26.42 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 724 | 514 | +$1.73 | 572 | +$0.17 |  | -$1.66 | +$5.59 |
| SL 5m, 3 min left, fav 90-97c, no stop | 585 | 553 | +$9.89 | 517 | +$9.68 |  | +$39.69 | +$46.38 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 581 | 410 | +$4.21 | 515 | +$3.34 |  | +$11.02 | +$16.39 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 581 | 484 | +$9.10 | 515 | +$6.55 |  | +$26.91 | +$41.07 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 581 | 545 | +$8.77 | 515 | +$9.91 |  | +$36.31 | +$41.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 581 | 473 | +$9.21 | 515 | +$7.86 |  | +$29.29 | +$41.37 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 581 | 519 | +$8.91 | 515 | +$8.38 |  | +$26.34 | +$40.84 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 581 | 548 | +$9.76 | 515 | +$9.43 |  | +$38.23 | +$45.65 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 581 | 410 | +$4.21 | 515 | +$3.34 |  | +$11.02 | +$16.39 |
| SL 15m, 3 min left, fav 90-97c, no stop | 219 | 203 | -$1.40 | 189 | -$1.74 |  | -$13.89 | -$8.00 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 218 | 148 | -$0.19 | 189 | +$0.74 |  | -$2.44 | -$1.83 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 218 | 174 | -$0.43 | 189 | -$0.43 |  | -$2.01 | -$4.17 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 218 | 200 | -$0.12 | 189 | -$0.07 |  | -$5.10 | -$1.88 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 218 | 170 | -$2.30 | 189 | -$2.66 |  | -$14.23 | -$14.68 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 218 | 188 | -$1.42 | 189 | -$1.16 |  | -$6.49 | -$8.56 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 218 | 201 | -$0.47 | 189 | -$1.09 |  | -$9.57 | -$3.48 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 218 | 148 | -$0.19 | 189 | +$0.74 |  | -$2.44 | -$1.83 |
| SL 15m, 5 min left, fav 90-97c, no stop | 244 | 235 | +$7.66 | 221 | +$6.64 |  | +$30.57 | +$36.89 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 242 | 173 | +$3.43 | 219 | +$1.85 |  | +$9.40 | +$14.00 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 242 | 204 | +$4.58 | 219 | +$3.84 |  | +$14.94 | +$22.82 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 242 | 229 | +$6.38 | 219 | +$5.26 |  | +$21.79 | +$30.09 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 242 | 194 | +$3.36 | 219 | +$2.87 |  | +$7.24 | +$14.40 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 242 | 219 | +$5.85 | 219 | +$4.71 |  | +$20.20 | +$27.16 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 242 | 229 | +$6.47 | 219 | +$4.91 |  | +$22.20 | +$30.58 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 242 | 173 | +$3.43 | 219 | +$1.85 |  | +$9.40 | +$14.00 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 7593 | 3702 | -$632.05 |
| rest: favorite 70-90c | 4110 | 2923 | -$206.27 |
| rest: 3c under model | 7432 | 3540 | -$651.85 |
| rest: 15m at best bid | 2600 | 1299 | -$133.54 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 32077 | $155529.90 | -$11949.90 | 133870 | 101c |
| pair bot: bid and 2c under | 53478 | $264874.50 | -$20064.50 | 231940 | 103c |
| pair bot: tight balance | 26374 | $133173.00 | -$9543.00 | 117240 | 104c |
| pair bot: all window, no balancing | 167724 | $723686.30 | -$67016.30 | 637160 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 27 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$12.92 | 39 | -$25.44 | 29 | +$38.36 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$9.91 | 272 | +$7.83 | 243 | +$2.08 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.87 | 202 | +$6.81 | 160 | +$3.06 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$9.68 | 274 | +$8.12 | 243 | +$1.57 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$9.43 | 272 | +$7.60 | 243 | +$1.83 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.38 | 272 | +$4.40 | 243 | +$3.98 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.86 | 272 | +$2.39 | 243 | +$5.47 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$6.64 | 108 | +$1.23 | 113 | +$5.41 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$6.55 | 272 | +$2.14 | 243 | +$4.40 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.61 | 291 | +$1.88 | 285 | +$3.73 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$5.26 | 107 | +$0.77 | 112 | +$4.49 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.91 | 107 | +$0.64 | 112 | +$4.27 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.75 | 290 | +$2.22 | 282 | +$2.54 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.73 | 290 | +$3.15 | 282 | +$1.58 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$4.71 | 107 | +$2.09 | 112 | +$2.62 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.42 | 290 | +$3.46 | 282 | +$0.96 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$3.84 | 107 | +$1.39 | 112 | +$2.46 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.60 | 290 | +$1.42 | 282 | +$2.18 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.34 | 272 | +$0.95 | 243 | +$2.40 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.34 | 272 | +$0.95 | 243 | +$2.40 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$2.95 | 33 | +$2.71 | 36 | +$0.24 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.87 | 107 | +$1.37 | 112 | +$1.50 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.85 | 107 | +$0.58 | 112 | +$1.27 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.85 | 107 | +$0.58 | 112 | +$1.27 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.39 | 52 | +$1.06 | 56 | +$0.33 | holding up |
| JUMP, hold to end [No] | +$1.29 | 508 | -$1.74 | 508 | +$3.03 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.75 | 290 | +$0.86 | 282 | -$0.11 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.74 | 87 | +$0.65 | 102 | +$0.09 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.74 | 87 | +$0.65 | 102 | +$0.09 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$0.73 | 31 | +$0.72 | 25 | +$0.02 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.17 | 290 | +$1.13 | 282 | -$0.96 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.17 | 290 | +$1.13 | 282 | -$0.96 | watch: only one half is positive |
| 5m underdog, 2 min left, 25-40c | +$0.11 | 92 | +$7.08 | 113 | -$6.97 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.07 | 87 | -$0.25 | 102 | +$0.19 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.43 | 87 | +$0.11 | 102 | -$0.54 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.09 | 87 | -$1.11 | 102 | +$0.02 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.16 | 87 | -$0.46 | 102 | -$0.69 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.62 | 38 | -$0.20 | 35 | -$1.42 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.74 | 87 | -$1.36 | 102 | -$0.38 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$2.66 | 87 | -$0.29 | 102 | -$2.37 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.36 | 76 | -$0.28 | 90 | -$4.07 | losing |
| JUMP, sell +50% / -50% [No] | -$6.89 | 506 | -$2.37 | 507 | -$4.52 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$14.23 | 506 | -$3.27 | 507 | -$10.95 | losing |
| stream copy: lock at 92%+ | -$15.93 | 1651 | -$12.31 | 1617 | -$3.62 | losing |
| 15m momentum, 11 min left | -$24.41 | 420 | -$15.04 | 408 | -$9.37 | losing |
| stream copy: 92%+ or call at 1:00 | -$27.89 | 1923 | -$17.21 | 1912 | -$10.68 | losing |
| JUMP, sell when bid beats model [Up] | -$27.91 | 476 | -$27.80 | 499 | -$0.11 | losing |
| JUMP, sell +50% / -50% [Both] | -$31.99 | 873 | -$18.90 | 915 | -$13.09 | losing |
| JUMP, sell when bid beats model [Both] | -$32.05 | 873 | -$21.20 | 915 | -$10.85 | losing |
| JUMP, sell +50% / -50% [Up] | -$36.34 | 476 | -$25.94 | 499 | -$10.40 | losing |
| JUMP, hold to end [Both] | -$46.58 | 877 | -$23.01 | 918 | -$23.56 | losing |
| JUMP, hold to end [Up] | -$50.03 | 479 | -$32.28 | 501 | -$17.75 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$55.07 | 77 | -$30.58 | 81 | -$24.49 | losing |
| JUMP any second, sell when bid beats model [Up] | -$87.92 | 1289 | -$69.66 | 1277 | -$18.26 | losing |
| JUMP any second, sell when bid beats model [No] | -$89.84 | 1277 | -$33.69 | 1235 | -$56.15 | losing |
| JUMP any second, sell when bid beats model [Both] | -$112.55 | 1835 | -$70.66 | 1829 | -$41.88 | losing |
| 5m buy the 15c dip, sell +10% | -$579.81 | 1525 | -$276.01 | 1508 | -$303.80 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 742 | 485 | +$29.64 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 552 | 364 | +$12.82 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 731 | 481 | +$28.04 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 544 | 364 | +$18.81 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 681 | 473 | +$46.70 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 510 | 357 | +$31.15 | -$14.90 | -$1.62 |
