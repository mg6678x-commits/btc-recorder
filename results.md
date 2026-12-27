# Paper results

Updated 2026-12-27 02:29 UTC. 4971 windows traded. No real money.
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
| 15m, 3 min left, 90-95c, BTC $30+ | 120 | 113 | +$2.60 | 101 | +$1.90 |  | +$12.27 | +$12.42 |
| 15m, 3 min left, 90-95c, BTC $50+ | 87 | 80 | -$0.29 | 69 | -$0.87 |  | +$2.72 | -$1.84 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 73 | 68 | +$3.77 | 52 | +$1.38 |  | +$14.89 | +$16.92 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 232 | 154 | -$4.66 | 155 | -$8.83 |  | -$24.74 | -$29.20 |
| 5m underdog, 2 min left, 25-40c | 295 | 91 | +$6.92 | 192 | -$5.63 |  | +$0.71 | +$28.41 |
| 5m volatility gap 3 sigma, 4 min left | 85 | 80 | +$4.42 | 65 | +$3.24 |  | +$24.10 | +$24.48 |
| 15m momentum, 11 min left | 936 | 571 | +$3.69 | 792 | -$16.46 |  | -$34.83 | -$41.87 |
| 15m fade, 1 min left | 86 | 34 | +$10.81 | 64 | +$10.18 |  | -$18.90 | -$49.79 |
| 15m BTC-only model, 2 min left, 12c edge | 207 | 55 | -$19.37 | 153 | -$54.57 |  | -$31.79 | -$39.09 |
| 5m full model 2c edge, sell +50% / -50% | 3 | 2 | +$0.26 | 1 | +$0.32 |  | -$0.29 | -$0.29 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 442 | 392 | +$15.90 | 348 | +$10.47 |  | +$64.15 | +$78.45 |
| 5m buy the 15c dip, sell +10% | 3404 | 2474 | -$382.85 | 2906 | -$549.33 |  | -$1091.38 | -$1654.90 |
| JUMP, sell when bid beats model [Up] | 1318 | 903 | -$24.61 | 935 | -$26.52 | -$69.31 | -$89.27 | -$109.97 |
| JUMP, sell when bid beats model [No] | 1309 | 823 | +$1.41 | 964 | -$14.01 | +$19.27 | +$8.55 | +$31.44 |
| JUMP, sell when bid beats model [Both] | 2270 | 1514 | -$21.97 | 1707 | -$30.77 | -$45.05 | -$75.30 | -$91.66 |
| JUMP, sell +50% / -50% [Up] | 1318 | 942 | -$21.64 | 935 | -$35.11 | -$70.96 | -$47.25 | -$79.83 |
| JUMP, sell +50% / -50% [No] | 1309 | 963 | +$2.89 | 964 | -$4.82 | +$16.91 | +$34.93 | +$36.90 |
| JUMP, sell +50% / -50% [Both] | 2270 | 1669 | -$13.63 | 1707 | -$30.14 | -$47.48 | +$7.41 | -$54.49 |
| JUMP, hold to end [Up] | 1324 | 1030 | -$50.32 | 940 | -$49.61 | -$149.11 | -$199.24 | -$218.58 |
| JUMP, hold to end [No] | 1317 | 1059 | +$8.10 | 967 | +$8.90 | +$47.65 | +$72.40 | +$38.78 |
| JUMP, hold to end [Both] | 2281 | 1834 | -$31.56 | 1714 | -$41.11 | -$85.46 | -$78.98 | -$141.53 |
| JUMP any second, sell when bid beats model [Up] | 2456 | 1350 | -$34.50 | 2444 | -$86.79 | -$36.23 | -$94.91 | -$136.27 |
| JUMP any second, sell when bid beats model [No] | 2426 | 1118 | -$26.65 | 2411 | -$89.60 | -$24.76 | -$79.07 | -$66.41 |
| JUMP any second, sell when bid beats model [Both] | 3520 | 1920 | -$47.41 | 3505 | -$112.91 | -$35.55 | -$176.92 | -$193.38 |
| stream copy: lock at 92%+ | 3154 | 2920 | -$8.40 | 3133 | -$14.10 |  | -$25.52 | -$38.10 |
| stream copy: 92%+ or call at 1:00 | 3706 | 3314 | -$24.83 | 3669 | -$23.33 |  | -$59.45 | -$103.74 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 698 | 658 | +$6.65 | 554 | +$6.08 |  | +$16.19 | +$30.38 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 694 | 495 | +$2.27 | 550 | +$1.15 |  | -$0.37 | +$7.34 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 694 | 575 | +$4.83 | 550 | +$1.29 |  | +$12.81 | +$20.99 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 694 | 650 | +$4.84 | 550 | +$3.95 |  | +$5.33 | +$20.87 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 694 | 591 | +$8.34 | 550 | +$4.12 |  | +$27.37 | +$37.92 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 694 | 631 | +$8.48 | 550 | +$4.86 |  | +$25.90 | +$39.78 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 694 | 653 | +$5.96 | 550 | +$5.22 |  | +$11.88 | +$26.88 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 694 | 495 | +$2.23 | 550 | +$1.15 |  | -$0.53 | +$7.17 |
| SL 5m, 3 min left, fav 90-97c, no stop | 560 | 531 | +$10.85 | 494 | +$10.74 |  | +$47.81 | +$51.43 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 556 | 393 | +$3.72 | 492 | +$3.29 |  | +$10.86 | +$14.75 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 556 | 466 | +$9.31 | 492 | +$7.15 |  | +$29.15 | +$42.81 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 556 | 523 | +$9.55 | 492 | +$10.84 |  | +$43.53 | +$45.27 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 556 | 455 | +$9.00 | 492 | +$7.40 |  | +$30.51 | +$41.12 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 556 | 498 | +$9.29 | 492 | +$9.00 |  | +$28.97 | +$42.79 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 556 | 526 | +$10.60 | 492 | +$10.42 |  | +$45.77 | +$50.11 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 556 | 393 | +$3.72 | 492 | +$3.29 |  | +$10.86 | +$14.75 |
| SL 15m, 3 min left, fav 90-97c, no stop | 208 | 193 | -$1.13 | 181 | -$1.28 |  | -$11.81 | -$6.59 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 208 | 144 | +$0.92 | 181 | +$1.06 |  | -$1.13 | +$1.06 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 208 | 167 | +$0.19 | 181 | -$0.02 |  | -$0.23 | -$0.89 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 208 | 192 | +$0.89 | 181 | +$0.87 |  | -$2.04 | +$3.31 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 208 | 163 | -$1.45 | 181 | -$1.64 |  | -$11.74 | -$10.30 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 208 | 180 | -$1.04 | 181 | -$1.09 |  | -$5.64 | -$6.52 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 208 | 192 | -$0.18 | 181 | -$0.63 |  | -$7.39 | -$1.97 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 208 | 144 | +$0.92 | 181 | +$1.06 |  | -$1.13 | +$1.06 |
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
| rest: at best bid | 7259 | 3537 | -$614.37 |
| rest: favorite 70-90c | 3938 | 2796 | -$203.56 |
| rest: 3c under model | 7103 | 3380 | -$639.04 |
| rest: 15m at best bid | 2486 | 1242 | -$126.37 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 30727 | $148918.70 | -$11378.70 | 128240 | 101c |
| pair bot: bid and 2c under | 51203 | $253486.10 | -$19136.10 | 222050 | 102c |
| pair bot: tight balance | 25285 | $127622.70 | -$9152.70 | 112410 | 104c |
| pair bot: all window, no balancing | 160594 | $693096.00 | -$63566.00 | 610530 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 26 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$10.84 | 265 | +$7.22 | 227 | +$3.61 | holding up |
| SL 5m, 3 min left, fav 90-97c, no stop | +$10.74 | 267 | +$7.51 | 227 | +$3.23 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.47 | 195 | +$6.72 | 153 | +$3.75 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.42 | 265 | +$7.00 | 227 | +$3.43 | holding up |
| 15m fade, 1 min left | +$10.18 | 37 | -$24.99 | 27 | +$35.18 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$9.00 | 265 | +$3.80 | 227 | +$5.21 | holding up |
| JUMP, hold to end [No] | +$8.90 | 480 | -$1.31 | 487 | +$10.21 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$7.40 | 265 | +$2.23 | 227 | +$5.17 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$7.15 | 265 | +$2.32 | 227 | +$4.83 | holding up |
| SL 5m, 2 min left, fav 90-97c, no stop | +$6.08 | 277 | +$2.13 | 277 | +$3.95 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$5.94 | 107 | +$1.19 | 104 | +$4.75 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$5.22 | 276 | +$2.46 | 274 | +$2.76 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$4.86 | 276 | +$3.47 | 274 | +$1.40 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$4.55 | 106 | +$0.73 | 103 | +$3.83 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$4.20 | 106 | +$0.60 | 103 | +$3.60 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$4.12 | 276 | +$4.21 | 274 | -$0.09 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$4.00 | 106 | +$2.05 | 103 | +$1.96 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$3.95 | 276 | +$2.43 | 274 | +$1.51 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$3.29 | 265 | +$0.90 | 227 | +$2.39 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$3.29 | 265 | +$0.90 | 227 | +$2.39 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.24 | 33 | +$2.71 | 32 | +$0.53 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$3.14 | 106 | +$1.35 | 103 | +$1.79 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$2.38 | 106 | +$1.33 | 103 | +$1.05 | holding up |
| 15m, 3 min left, 90-95c, BTC $30+ | +$1.90 | 49 | +$1.92 | 52 | -$0.02 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.38 | 31 | +$0.72 | 21 | +$0.66 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$1.33 | 106 | +$0.54 | 103 | +$0.79 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$1.33 | 106 | +$0.54 | 103 | +$0.79 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$1.29 | 276 | +$1.36 | 274 | -$0.06 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.15 | 276 | +$1.20 | 274 | -$0.05 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.15 | 276 | +$1.20 | 274 | -$0.05 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$1.06 | 84 | +$0.64 | 97 | +$0.42 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$1.06 | 84 | +$0.64 | 97 | +$0.42 | holding up |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$0.87 | 84 | +$0.06 | 97 | +$0.81 | holding up |
| 5m full model 2c edge, sell +50% / -50% | +$0.32 | 0 | +$0.00 | 1 | +$0.32 | unproven: under 30 trades |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$0.02 | 84 | +$0.38 | 97 | -$0.39 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$0.63 | 84 | -$0.25 | 97 | -$0.38 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$0.87 | 37 | +$0.81 | 32 | -$1.68 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$1.09 | 84 | -$0.11 | 97 | -$0.98 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$1.28 | 84 | -$0.50 | 97 | -$0.78 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.64 | 84 | -$0.24 | 97 | -$1.41 | losing |
| JUMP, sell +50% / -50% [No] | -$4.82 | 479 | -$2.12 | 485 | -$2.70 | losing |
| 5m underdog, 2 min left, 25-40c | -$5.63 | 89 | +$10.23 | 103 | -$15.85 | losing |
| near close underdog 5m | -$8.53 | 5 | -$5.33 | 3 | -$3.19 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.83 | 76 | -$0.28 | 79 | -$8.54 | losing |
| JUMP, sell when bid beats model [No] | -$14.01 | 479 | -$3.94 | 485 | -$10.07 | losing |
| stream copy: lock at 92%+ | -$14.10 | 1588 | -$13.38 | 1545 | -$0.72 | losing |
| 15m momentum, 11 min left | -$16.46 | 403 | -$13.57 | 389 | -$2.88 | losing |
| stream copy: 92%+ or call at 1:00 | -$23.33 | 1841 | -$18.12 | 1828 | -$5.20 | losing |
| JUMP, sell when bid beats model [Up] | -$26.52 | 458 | -$26.88 | 477 | +$0.37 | losing |
| JUMP, sell +50% / -50% [Both] | -$30.14 | 836 | -$17.20 | 871 | -$12.93 | losing |
| JUMP, sell when bid beats model [Both] | -$30.77 | 836 | -$22.06 | 871 | -$8.71 | losing |
| JUMP, sell +50% / -50% [Up] | -$35.11 | 458 | -$23.40 | 477 | -$11.71 | losing |
| JUMP, hold to end [Both] | -$41.11 | 839 | -$20.22 | 875 | -$20.89 | losing |
| JUMP, hold to end [Up] | -$49.61 | 460 | -$33.04 | 480 | -$16.57 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$54.57 | 71 | -$26.03 | 82 | -$28.54 | losing |
| JUMP any second, sell when bid beats model [Up] | -$86.79 | 1241 | -$68.12 | 1203 | -$18.67 | losing |
| JUMP any second, sell when bid beats model [No] | -$89.60 | 1223 | -$32.36 | 1188 | -$57.24 | losing |
| JUMP any second, sell when bid beats model [Both] | -$112.91 | 1757 | -$72.00 | 1748 | -$40.91 | losing |
| 5m buy the 15c dip, sell +10% | -$549.33 | 1457 | -$260.42 | 1449 | -$288.91 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 713 | 468 | +$26.75 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 527 | 348 | +$7.11 | -$24.98 | -$3.37 |
| COMBO + pause underdog 1h after 6 losses | simple | 702 | 464 | +$25.15 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 519 | 348 | +$13.09 | -$25.54 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 657 | 458 | +$45.63 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 489 | 343 | +$28.06 | -$14.90 | -$1.62 |
