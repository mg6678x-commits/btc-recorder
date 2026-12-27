# Paper results

Updated 2026-12-27 06:30 UTC. 5035 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 122 | 115 | +$2.80 | 103 | +$2.08 |  | +$13.24 | +$13.39 |
| 15m, 3 min left, 90-95c, BTC $50+ | 87 | 80 | -$0.29 | 69 | -$0.87 |  | +$2.72 | -$1.84 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 73 | 68 | +$3.77 | 52 | +$1.38 |  | +$14.89 | +$16.92 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 242 | 164 | +$0.36 | 162 | -$4.84 |  | -$0.03 | -$4.07 |
| 5m underdog, 2 min left, 25-40c | 299 | 92 | +$5.57 | 195 | -$6.07 |  | -$1.66 | +$26.04 |
| 5m volatility gap 3 sigma, 4 min left | 87 | 82 | +$4.81 | 66 | +$3.33 |  | +$26.05 | +$26.43 |
| 15m momentum, 11 min left | 949 | 577 | +$0.02 | 802 | -$20.92 |  | -$43.39 | -$58.55 |
| 15m fade, 1 min left | 89 | 35 | +$11.10 | 66 | +$13.65 |  | -$19.63 | -$50.52 |
| 15m BTC-only model, 2 min left, 12c edge | 212 | 57 | -$11.96 | 155 | -$51.92 |  | -$20.11 | -$22.04 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 446 | 394 | +$14.75 | 352 | +$9.36 |  | +$58.96 | +$72.55 |
| 5m buy the 15c dip, sell +10% | 3450 | 2512 | -$381.27 | 2944 | -$553.99 |  | -$1095.41 | -$1649.72 |
| JUMP, sell when bid beats model [Up] | 1335 | 911 | -$27.16 | 946 | -$28.03 | -$75.00 | -$96.06 | -$121.61 |
| JUMP, sell when bid beats model [No] | 1326 | 831 | -$0.43 | 978 | -$14.08 | +$17.00 | +$7.33 | +$24.36 |
| JUMP, sell when bid beats model [Both] | 2296 | 1527 | -$25.02 | 1728 | -$32.12 | -$49.87 | -$82.99 | -$103.39 |
| JUMP, sell +50% / -50% [Up] | 1335 | 951 | -$23.86 | 946 | -$36.74 | -$75.96 | -$53.87 | -$90.66 |
| JUMP, sell +50% / -50% [No] | 1326 | 972 | +$0.30 | 978 | -$4.09 | +$14.80 | +$30.63 | +$25.70 |
| JUMP, sell +50% / -50% [Both] | 2296 | 1683 | -$17.24 | 1728 | -$30.30 | -$51.46 | -$0.96 | -$70.12 |
| JUMP, hold to end [Up] | 1341 | 1041 | -$53.12 | 951 | -$51.56 | -$153.51 | -$213.70 | -$234.62 |
| JUMP, hold to end [No] | 1334 | 1071 | +$6.35 | 981 | +$7.10 | +$44.19 | +$73.17 | +$32.99 |
| JUMP, hold to end [Both] | 2307 | 1851 | -$37.30 | 1735 | -$43.41 | -$96.78 | -$96.48 | -$168.49 |
| JUMP any second, sell when bid beats model [Up] | 2493 | 1369 | -$37.08 | 2481 | -$89.78 | -$37.88 | -$104.22 | -$150.26 |
| JUMP any second, sell when bid beats model [No] | 2459 | 1129 | -$29.80 | 2444 | -$92.62 | -$28.84 | -$83.05 | -$72.36 |
| JUMP any second, sell when bid beats model [Both] | 3566 | 1942 | -$51.56 | 3551 | -$117.86 | -$39.66 | -$184.87 | -$202.14 |
| stream copy: lock at 92%+ | 3190 | 2952 | -$10.04 | 3169 | -$16.05 |  | -$32.10 | -$45.72 |
| stream copy: 92%+ or call at 1:00 | 3753 | 3353 | -$28.20 | 3715 | -$27.91 |  | -$75.59 | -$120.76 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 706 | 665 | +$6.14 | 560 | +$5.63 |  | +$13.99 | +$27.74 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 701 | 497 | +$1.61 | 556 | +$0.54 |  | -$1.30 | +$5.92 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 701 | 578 | +$4.02 | 556 | +$0.28 |  | +$10.72 | +$17.19 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 701 | 656 | +$4.46 | 556 | +$3.62 |  | +$3.57 | +$18.85 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 701 | 595 | +$7.98 | 556 | +$3.76 |  | +$26.74 | +$36.51 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 701 | 637 | +$8.24 | 556 | +$4.72 |  | +$24.76 | +$38.55 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 701 | 659 | +$5.41 | 556 | +$4.78 |  | +$9.50 | +$24.09 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 701 | 497 | +$1.58 | 556 | +$0.54 |  | -$1.46 | +$5.76 |
| SL 5m, 3 min left, fav 90-97c, no stop | 561 | 532 | +$10.91 | 495 | +$10.79 |  | +$48.13 | +$51.74 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 557 | 394 | +$3.78 | 493 | +$3.34 |  | +$10.93 | +$15.00 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 557 | 467 | +$9.37 | 493 | +$7.20 |  | +$29.46 | +$43.13 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 557 | 524 | +$9.61 | 493 | +$10.88 |  | +$43.85 | +$45.58 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 557 | 456 | +$9.06 | 493 | +$7.45 |  | +$30.58 | +$41.37 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 557 | 499 | +$9.35 | 493 | +$9.05 |  | +$29.28 | +$43.10 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 557 | 527 | +$10.66 | 493 | +$10.47 |  | +$46.09 | +$50.43 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 557 | 394 | +$3.78 | 493 | +$3.34 |  | +$10.93 | +$15.00 |
| SL 15m, 3 min left, fav 90-97c, no stop | 213 | 198 | -$0.77 | 184 | -$1.05 |  | -$10.00 | -$4.78 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 212 | 147 | +$1.05 | 184 | +$1.03 |  | -$1.02 | +$1.71 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 212 | 170 | +$0.19 | 184 | -$0.24 |  | -$0.25 | -$0.91 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 212 | 195 | +$0.51 | 184 | +$0.63 |  | -$3.92 | +$1.42 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 212 | 166 | -$1.34 | 184 | -$1.65 |  | -$11.74 | -$9.76 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 212 | 183 | -$1.10 | 184 | -$1.30 |  | -$5.93 | -$6.81 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 212 | 196 | +$0.16 | 184 | -$0.40 |  | -$5.68 | -$0.25 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 212 | 147 | +$1.05 | 184 | +$1.03 |  | -$1.02 | +$1.71 |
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
| rest: at best bid | 7357 | 3586 | -$614.74 |
| rest: favorite 70-90c | 3997 | 2839 | -$206.02 |
| rest: 3c under model | 7200 | 3428 | -$640.55 |
| rest: 15m at best bid | 2518 | 1258 | -$129.27 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 31152 | $151032.20 | -$11512.20 | 130090 | 101c |
| pair bot: bid and 2c under | 51919 | $257079.60 | -$19369.60 | 225210 | 102c |
| pair bot: tight balance | 25639 | $129442.90 | -$9222.90 | 114020 | 104c |
| pair bot: all window, no balancing | 162895 | $703243.50 | -$64653.50 | 619550 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 27 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| 15m fade, 1 min left | +$13.65 | 37 | -$24.99 | 29 | +$38.65 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.88 | 265 | +$7.22 | 228 | +$3.66 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.79 | 267 | +$7.51 | 228 | +$3.28 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.47 | 265 | +$7.00 | 228 | +$3.47 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$9.36 | 198 | +$6.31 | 154 | +$3.05 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.05 | 265 | +$3.80 | 228 | +$5.26 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.45 | 265 | +$2.23 | 228 | +$5.22 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.20 | 265 | +$2.32 | 228 | +$4.88 | holding up |
| JUMP, hold to end [No] | +$7.10 | 489 | -$1.22 | 492 | +$8.32 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.94 | 108 | +$1.23 | 103 | +$4.71 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.63 | 280 | +$2.32 | 280 | +$3.31 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.78 | 279 | +$2.65 | 277 | +$2.12 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.72 | 279 | +$3.66 | 277 | +$1.06 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$4.55 | 107 | +$0.77 | 102 | +$3.79 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.20 | 107 | +$0.64 | 102 | +$3.57 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$4.00 | 107 | +$2.09 | 102 | +$1.92 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.76 | 279 | +$4.41 | 277 | -$0.64 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.62 | 279 | +$2.63 | 277 | +$0.99 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.34 | 265 | +$0.90 | 228 | +$2.44 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.34 | 265 | +$0.90 | 228 | +$2.44 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.33 | 33 | +$2.71 | 33 | +$0.62 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$3.14 | 107 | +$1.39 | 102 | +$1.75 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.38 | 107 | +$1.37 | 102 | +$1.01 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$2.08 | 49 | +$1.92 | 54 | +$0.17 | holding up |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.38 | 31 | +$0.72 | 21 | +$0.66 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.33 | 107 | +$0.58 | 102 | +$0.75 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.33 | 107 | +$0.58 | 102 | +$0.75 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.03 | 84 | +$0.64 | 100 | +$0.38 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.03 | 84 | +$0.64 | 100 | +$0.38 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.63 | 84 | +$0.06 | 100 | +$0.56 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$0.54 | 279 | +$1.29 | 277 | -$0.75 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$0.54 | 279 | +$1.29 | 277 | -$0.75 | watch: only one half is positive |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.28 | 279 | +$1.55 | 277 | -$1.27 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.24 | 84 | +$0.38 | 100 | -$0.62 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.40 | 84 | -$0.25 | 100 | -$0.14 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.87 | 37 | +$0.81 | 32 | -$1.68 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.05 | 84 | -$0.50 | 100 | -$0.55 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.30 | 84 | -$0.11 | 100 | -$1.19 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.65 | 84 | -$0.24 | 100 | -$1.42 | losing |
| JUMP, sell +50% / -50% [No] | -$4.09 | 488 | -$1.86 | 490 | -$2.24 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$4.84 | 76 | -$0.28 | 86 | -$4.56 | losing |
| 5m underdog, 2 min left, 25-40c | -$6.07 | 91 | +$8.13 | 104 | -$14.20 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| JUMP, sell when bid beats model [No] | -$14.08 | 488 | -$4.13 | 490 | -$9.95 | losing |
| stream copy: lock at 92%+ | -$16.05 | 1606 | -$12.12 | 1563 | -$3.93 | losing |
| 15m momentum, 11 min left | -$20.92 | 408 | -$14.51 | 394 | -$6.40 | losing |
| stream copy: 92%+ or call at 1:00 | -$27.91 | 1865 | -$19.35 | 1850 | -$8.56 | losing |
| JUMP, sell when bid beats model [Up] | -$28.03 | 464 | -$27.35 | 482 | -$0.68 | losing |
| JUMP, sell +50% / -50% [Both] | -$30.30 | 847 | -$17.56 | 881 | -$12.73 | losing |
| JUMP, sell when bid beats model [Both] | -$32.12 | 847 | -$21.46 | 881 | -$10.66 | losing |
| JUMP, sell +50% / -50% [Up] | -$36.74 | 464 | -$24.84 | 482 | -$11.90 | losing |
| JUMP, hold to end [Both] | -$43.41 | 850 | -$21.19 | 885 | -$22.23 | losing |
| JUMP, hold to end [Up] | -$51.56 | 466 | -$31.42 | 485 | -$20.14 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$51.92 | 74 | -$29.21 | 81 | -$22.71 | losing |
| JUMP any second, sell when bid beats model [Up] | -$89.78 | 1257 | -$69.03 | 1224 | -$20.75 | losing |
| JUMP any second, sell when bid beats model [No] | -$92.62 | 1240 | -$33.14 | 1204 | -$59.48 | losing |
| JUMP any second, sell when bid beats model [Both] | -$117.86 | 1780 | -$71.65 | 1771 | -$46.20 | losing |
| 5m buy the 15c dip, sell +10% | -$553.99 | 1474 | -$261.34 | 1470 | -$292.65 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 720 | 470 | +$24.13 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 533 | 350 | +$5.43 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 709 | 466 | +$22.53 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 525 | 350 | +$11.42 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 664 | 460 | +$43.01 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 495 | 345 | +$26.39 | -$14.90 | -$1.62 |
