# Paper results

Updated 2026-12-31 03:07 UTC. 6518 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 12 | 0 | -$12.23 | 9 | -$9.59 |  | -$12.23 | -$12.23 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 162 | 148 | -$1.48 | 135 | -$1.85 |  | -$5.96 | -$7.75 |
| 15m, 3 min left, 90-95c, BTC $50+ | 109 | 100 | -$0.80 | 88 | -$1.63 |  | -$1.16 | -$4.50 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 92 | 83 | +$1.71 | 69 | -$0.99 |  | +$3.56 | +$6.22 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 296 | 200 | -$0.41 | 198 | -$6.10 |  | +$13.02 | +$4.44 |
| 5m underdog, 2 min left, 25-40c | 374 | 114 | -$0.42 | 244 | -$17.51 |  | -$16.83 | +$6.25 |
| 5m volatility gap 3 sigma, 4 min left | 107 | 100 | +$5.22 | 85 | +$3.62 |  | +$25.49 | +$28.08 |
| 15m momentum, 11 min left | 1219 | 748 | +$3.56 | 1033 | -$18.75 |  | +$1.15 | -$41.93 |
| 15m fade, 1 min left | 111 | 45 | +$3.43 | 83 | +$7.27 |  | -$36.40 | -$70.11 |
| 15m BTC-only model, 2 min left, 12c edge | 265 | 71 | +$2.24 | 192 | -$31.63 |  | +$16.78 | +$7.33 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 566 | 501 | +$18.88 | 454 | +$12.38 |  | +$76.69 | +$92.97 |
| 5m buy the 15c dip, sell +10% | 4463 | 3234 | -$497.07 | 3825 | -$777.67 |  | -$1403.67 | -$2140.18 |
| JUMP, sell when bid beats model [Up] | 1730 | 1193 | -$28.95 | 1236 | -$31.18 | -$94.65 | -$98.71 | -$119.11 |
| JUMP, sell when bid beats model [No] | 1716 | 1080 | +$1.21 | 1273 | -$19.68 | +$37.04 | +$4.74 | +$28.56 |
| JUMP, sell when bid beats model [Both] | 2990 | 2006 | -$22.94 | 2260 | -$37.40 | -$31.89 | -$66.26 | -$85.48 |
| JUMP, sell +50% / -50% [Up] | 1730 | 1243 | -$27.92 | 1236 | -$46.13 | -$101.77 | -$49.73 | -$103.24 |
| JUMP, sell +50% / -50% [No] | 1716 | 1248 | -$12.02 | 1273 | -$16.59 | +$5.49 | -$17.42 | -$28.97 |
| JUMP, sell +50% / -50% [Both] | 2990 | 2198 | -$25.55 | 2260 | -$46.72 | -$56.31 | -$12.10 | -$99.37 |
| JUMP, hold to end [Up] | 1738 | 1365 | -$52.87 | 1243 | -$55.60 | -$163.56 | -$199.88 | -$228.62 |
| JUMP, hold to end [No] | 1728 | 1380 | -$3.87 | 1279 | -$1.16 | +$45.24 | +$27.51 | -$19.32 |
| JUMP, hold to end [Both] | 3006 | 2417 | -$47.63 | 2271 | -$52.82 | -$106.54 | -$137.93 | -$223.80 |
| JUMP any second, sell when bid beats model [Up] | 3220 | 1765 | -$61.29 | 3204 | -$131.50 | -$60.56 | -$137.64 | -$216.25 |
| JUMP any second, sell when bid beats model [No] | 3164 | 1466 | -$38.05 | 3144 | -$112.91 | -$31.82 | -$86.04 | -$86.01 |
| JUMP any second, sell when bid beats model [Both] | 4616 | 2531 | -$64.75 | 4598 | -$149.70 | -$46.66 | -$202.07 | -$220.19 |
| stream copy: lock at 92%+ | 4122 | 3819 | -$10.38 | 4097 | -$16.31 |  | -$52.29 | -$49.08 |
| stream copy: 92%+ or call at 1:00 | 4862 | 4341 | -$28.58 | 4816 | -$24.21 |  | -$77.36 | -$122.84 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 891 | 837 | +$5.62 | 716 | +$5.31 |  | +$13.06 | +$25.17 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 886 | 620 | -$0.20 | 712 | -$1.89 |  | -$3.34 | +$0.18 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 886 | 725 | +$3.45 | 712 | -$0.50 |  | +$9.99 | +$13.72 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 886 | 827 | +$3.77 | 712 | +$3.63 |  | -$0.14 | +$15.31 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 886 | 747 | +$8.02 | 712 | +$3.53 |  | +$25.42 | +$36.16 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 886 | 801 | +$8.57 | 712 | +$3.76 |  | +$22.47 | +$39.07 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 886 | 831 | +$5.09 | 712 | +$4.54 |  | +$9.04 | +$22.45 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 886 | 620 | -$0.23 | 712 | -$1.89 |  | -$3.50 | +$0.02 |
| SL 5m, 3 min left, fav 90-97c, no stop | 729 | 691 | +$13.80 | 639 | +$13.18 |  | +$55.01 | +$65.45 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 724 | 511 | +$5.61 | 636 | +$5.72 |  | +$15.70 | +$22.76 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 724 | 605 | +$11.49 | 636 | +$8.72 |  | +$36.00 | +$52.77 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 724 | 680 | +$11.58 | 636 | +$12.30 |  | +$44.71 | +$54.57 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 724 | 594 | +$11.27 | 636 | +$9.80 |  | +$39.40 | +$52.33 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 724 | 647 | +$10.52 | 636 | +$9.40 |  | +$33.61 | +$49.18 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 724 | 684 | +$13.12 | 636 | +$12.30 |  | +$50.18 | +$61.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 724 | 511 | +$5.61 | 636 | +$5.72 |  | +$15.70 | +$22.76 |
| SL 15m, 3 min left, fav 90-97c, no stop | 276 | 254 | -$3.76 | 238 | -$3.81 |  | -$24.93 | -$20.36 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 275 | 181 | -$1.68 | 238 | -$0.86 |  | -$7.24 | -$7.88 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 275 | 215 | -$1.94 | 238 | -$2.76 |  | -$9.00 | -$12.39 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 275 | 251 | -$1.64 | 238 | -$1.49 |  | -$13.96 | -$10.03 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 275 | 210 | -$5.04 | 238 | -$5.35 |  | -$24.41 | -$27.44 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 275 | 234 | -$3.30 | 238 | -$2.89 |  | -$15.93 | -$18.79 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 275 | 252 | -$2.54 | 238 | -$2.87 |  | -$19.71 | -$14.37 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 275 | 181 | -$1.68 | 238 | -$0.86 |  | -$7.24 | -$7.88 |
| SL 15m, 5 min left, fav 90-97c, no stop | 301 | 291 | +$10.35 | 276 | +$10.17 |  | +$43.40 | +$50.27 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 299 | 211 | +$3.33 | 274 | +$2.45 |  | +$7.61 | +$12.96 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 299 | 252 | +$5.38 | 274 | +$4.93 |  | +$17.34 | +$26.44 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 299 | 284 | +$8.46 | 274 | +$7.97 |  | +$30.92 | +$40.41 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 299 | 236 | +$2.64 | 274 | +$2.51 |  | +$3.26 | +$10.36 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 299 | 271 | +$7.25 | 274 | +$6.68 |  | +$24.02 | +$33.81 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 299 | 284 | +$8.72 | 274 | +$7.84 |  | +$32.12 | +$41.70 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 299 | 211 | +$3.33 | 274 | +$2.45 |  | +$7.61 | +$12.96 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 9522 | 4640 | -$842.59 |
| rest: favorite 70-90c | 5135 | 3641 | -$277.29 |
| rest: 3c under model | 9311 | 4428 | -$874.51 |
| rest: 15m at best bid | 3260 | 1629 | -$171.90 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 40024 | $194002.40 | -$15062.40 | 166560 | 102c |
| pair bot: bid and 2c under | 66706 | $330471.30 | -$25251.30 | 288850 | 103c |
| pair bot: tight balance | 32955 | $166328.90 | -$12018.90 | 146280 | 104c |
| pair bot: all window, no balancing | 209659 | $904813.50 | -$84573.50 | 794920 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 23 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$13.18 | 317 | +$9.19 | 322 | +$3.98 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$12.38 | 239 | +$8.66 | 215 | +$3.72 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$12.30 | 315 | +$8.68 | 321 | +$3.61 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$12.30 | 315 | +$9.00 | 321 | +$3.30 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$10.17 | 137 | +$2.96 | 139 | +$7.21 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$9.80 | 315 | +$3.59 | 321 | +$6.21 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.40 | 315 | +$5.56 | 321 | +$3.85 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$8.72 | 315 | +$2.74 | 321 | +$5.98 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$7.97 | 136 | +$2.50 | 138 | +$5.47 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$7.84 | 136 | +$2.37 | 138 | +$5.47 | holding up |
| 15m fade, 1 min left | +$7.27 | 45 | -$28.10 | 38 | +$35.37 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$6.68 | 136 | +$2.98 | 138 | +$3.70 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$5.72 | 315 | +$0.93 | 321 | +$4.79 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$5.72 | 315 | +$0.93 | 321 | +$4.79 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$5.31 | 380 | +$1.21 | 336 | +$4.10 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$4.93 | 136 | +$1.98 | 138 | +$2.96 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.54 | 378 | +$1.47 | 334 | +$3.07 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$3.76 | 378 | +$1.54 | 334 | +$2.21 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.63 | 378 | +$0.17 | 334 | +$3.46 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.62 | 41 | +$2.75 | 44 | +$0.87 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$3.53 | 378 | +$3.43 | 334 | +$0.09 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.51 | 136 | +$2.13 | 138 | +$0.38 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$2.45 | 136 | +$0.42 | 138 | +$2.03 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$2.45 | 136 | +$0.42 | 138 | +$2.03 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 5m, 2 min left, fav 90-97c, stop -20c | -$0.50 | 378 | +$1.13 | 334 | -$1.63 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | -$0.86 | 116 | -$0.16 | 122 | -$0.70 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c | -$0.86 | 116 | -$0.16 | 122 | -$0.70 | losing |
| 5m, 4 min left, 85-95c, 08-12 UTC | -$0.99 | 35 | +$1.31 | 34 | -$2.30 | losing |
| JUMP, hold to end [No] | -$1.16 | 637 | +$3.42 | 642 | -$4.58 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$1.49 | 116 | -$0.23 | 122 | -$1.26 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.63 | 51 | -$1.35 | 37 | -$0.28 | losing |
| 15m, 3 min left, 90-95c, BTC $30+ | -$1.85 | 68 | +$0.13 | 67 | -$1.98 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | -$1.89 | 378 | +$1.53 | 334 | -$3.42 | losing |
| SL 5m, 2 min left, fav 90-97c, stop -10c | -$1.89 | 378 | +$1.53 | 334 | -$3.42 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$2.76 | 116 | -$1.16 | 122 | -$1.60 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$2.87 | 116 | -$1.44 | 122 | -$1.43 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.89 | 116 | -$1.86 | 122 | -$1.03 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$3.81 | 116 | -$2.42 | 122 | -$1.38 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$5.35 | 116 | -$1.58 | 122 | -$3.77 | losing |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$6.10 | 106 | -$3.65 | 92 | -$2.45 | losing |
| near close underdog 5m | -$9.59 | 6 | -$6.40 | 3 | -$3.20 | unproven: under 30 trades |
| stream copy: lock at 92%+ | -$16.31 | 2043 | -$17.65 | 2054 | +$1.35 | losing |
| JUMP, sell +50% / -50% [No] | -$16.59 | 634 | -$1.82 | 639 | -$14.77 | losing |
| 5m underdog, 2 min left, 25-40c | -$17.51 | 127 | -$0.86 | 117 | -$16.65 | losing |
| 15m momentum, 11 min left | -$18.75 | 519 | -$8.86 | 514 | -$9.90 | losing |
| JUMP, sell when bid beats model [No] | -$19.68 | 634 | -$5.63 | 639 | -$14.06 | losing |
| stream copy: 92%+ or call at 1:00 | -$24.21 | 2391 | -$28.58 | 2425 | +$4.37 | losing |
| JUMP, sell when bid beats model [Up] | -$31.18 | 593 | -$30.23 | 643 | -$0.95 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$31.63 | 101 | -$23.25 | 91 | -$8.38 | losing |
| JUMP, sell when bid beats model [Both] | -$37.40 | 1096 | -$24.53 | 1164 | -$12.87 | losing |
| JUMP, sell +50% / -50% [Up] | -$46.13 | 593 | -$31.07 | 643 | -$15.06 | losing |
| JUMP, sell +50% / -50% [Both] | -$46.72 | 1096 | -$21.87 | 1164 | -$24.85 | losing |
| JUMP, hold to end [Both] | -$52.82 | 1102 | -$26.45 | 1169 | -$26.37 | losing |
| JUMP, hold to end [Up] | -$55.60 | 597 | -$43.85 | 646 | -$11.75 | losing |
| JUMP any second, sell when bid beats model [No] | -$112.91 | 1592 | -$47.75 | 1552 | -$65.15 | losing |
| JUMP any second, sell when bid beats model [Up] | -$131.50 | 1596 | -$83.69 | 1608 | -$47.81 | losing |
| JUMP any second, sell when bid beats model [Both] | -$149.70 | 2287 | -$85.62 | 2311 | -$64.07 | losing |
| 5m buy the 15c dip, sell +10% | -$777.67 | 1893 | -$346.88 | 1932 | -$430.79 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 910 | 595 | +$22.48 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 680 | 449 | -$2.64 | -$26.50 | -$4.88 |
| COMBO + pause underdog 1h after 6 losses | simple | 898 | 591 | +$21.90 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 672 | 449 | +$3.34 | -$27.06 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 840 | 582 | +$44.45 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 632 | 442 | +$21.97 | -$14.90 | -$1.62 |
