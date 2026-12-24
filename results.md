# Paper results

Updated 2026-12-24 00:04 UTC. 3781 windows traded. No real money.
Flat = $1 per trade; the other columns bet $1 to $5. Few trades means the result tells you little.

**Realistic** = 2s order delay, limit 1c above the price seen (else missed), full fee with no rebate. Its trade count can cover a few more windows than the first column.

| Rule | Trades | Wins | Flat $1 | Realistic trades | Realistic $1 | Jump size | Streak, reset | Streak, step down |
|---|---|---|---|---|---|---|---|---|
| near close leader 5m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 5m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 5m | 10 | 0 | -$10.20 | 7 | -$7.46 |  | -$10.20 | -$10.20 |
| near close leader 15m (your idea, Up only) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close leader 15m (both sides) | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| near close underdog 15m | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| 15m, 3 min left, 90-95c, BTC $30+ | 92 | 86 | +$1.28 | 76 | +$0.87 |  | +$6.52 | +$5.86 |
| 15m, 3 min left, 90-95c, BTC $50+ | 69 | 63 | -$0.78 | 54 | -$1.08 |  | +$1.12 | -$4.24 |
| 5m, 4 min left, 85-95c, 08-12 UTC | 54 | 51 | +$3.57 | 38 | +$1.81 |  | +$15.65 | +$16.26 |
| 5m, 4 min left, 60-75c, 04-08 UTC | 182 | 120 | -$4.31 | 122 | -$8.11 |  | -$22.83 | -$24.25 |
| 5m underdog, 2 min left, 25-40c | 228 | 68 | +$1.96 | 145 | -$9.16 |  | -$1.11 | +$27.54 |
| 5m volatility gap 3 sigma, 4 min left | 61 | 58 | +$4.27 | 47 | +$3.59 |  | +$21.39 | +$23.85 |
| 15m momentum, 11 min left | 719 | 443 | +$13.15 | 602 | -$3.21 |  | +$11.75 | +$25.10 |
| 15m fade, 1 min left | 72 | 30 | -$29.87 | 53 | -$32.05 |  | -$55.58 | -$85.45 |
| 15m BTC-only model, 2 min left, 12c edge | 160 | 41 | -$33.73 | 119 | -$37.60 |  | -$55.22 | -$71.59 |
| 5m full model 2c edge, sell +50% / -50% | 2 | 1 | -$0.07 | 0 | +$0.00 |  | -$0.62 | -$0.62 |
| 5m early exit, 4 min left, 85-95c, stop 30c | 344 | 309 | +$15.80 | 271 | +$10.32 |  | +$57.78 | +$77.44 |
| 5m buy the 15c dip, sell +10% | 2577 | 1884 | -$278.70 | 2203 | -$383.16 |  | -$787.36 | -$1195.58 |
| JUMP, sell when bid beats model [Up] | 980 | 659 | -$25.89 | 682 | -$24.38 | -$76.03 | -$84.53 | -$114.40 |
| JUMP, sell when bid beats model [No] | 1008 | 640 | +$2.94 | 725 | -$12.54 | +$23.31 | +$16.08 | +$21.62 |
| JUMP, sell when bid beats model [Both] | 1714 | 1134 | -$25.16 | 1264 | -$28.29 | -$56.19 | -$90.50 | -$107.86 |
| JUMP, sell +50% / -50% [Up] | 980 | 694 | -$15.58 | 682 | -$26.79 | -$66.87 | -$21.51 | -$54.63 |
| JUMP, sell +50% / -50% [No] | 1008 | 744 | +$3.27 | 725 | -$8.47 | +$16.97 | +$32.37 | +$22.40 |
| JUMP, sell +50% / -50% [Both] | 1714 | 1256 | -$9.56 | 1264 | -$26.02 | -$48.64 | +$22.84 | -$30.24 |
| JUMP, hold to end [Up] | 986 | 760 | -$44.17 | 687 | -$38.35 | -$139.62 | -$177.90 | -$206.79 |
| JUMP, hold to end [No] | 1014 | 818 | +$3.30 | 728 | -$2.21 | +$37.94 | +$43.08 | +$12.07 |
| JUMP, hold to end [Both] | 1723 | 1384 | -$26.94 | 1271 | -$31.81 | -$78.98 | -$56.50 | -$115.10 |
| JUMP any second, sell when bid beats model [Up] | 1866 | 1020 | -$32.72 | 1857 | -$71.88 | -$57.56 | -$69.69 | -$102.83 |
| JUMP any second, sell when bid beats model [No] | 1853 | 854 | -$19.74 | 1842 | -$65.63 | -$5.66 | -$59.23 | -$61.01 |
| JUMP any second, sell when bid beats model [Both] | 2675 | 1456 | -$43.47 | 2664 | -$89.80 | -$43.89 | -$140.63 | -$161.73 |
| stream copy: lock at 92%+ | 2401 | 2219 | -$10.97 | 2388 | -$15.07 |  | -$29.86 | -$50.43 |
| stream copy: 92%+ or call at 1:00 | 2813 | 2511 | -$23.76 | 2788 | -$23.85 |  | -$52.73 | -$100.53 |
| stream copy: 92%+ and 2c under model | 0 | 0 | +$0.00 | 0 | +$0.00 |  | +$0.00 | +$0.00 |
| SL 5m, 2 min left, fav 90-97c, no stop | 548 | 514 | +$1.72 | 440 | +$1.28 |  | -$3.56 | +$6.21 |
| SL 5m, 2 min left, fav 90-97c, stop -10c | 546 | 391 | +$1.72 | 438 | +$1.46 |  | -$4.14 | +$4.49 |
| SL 5m, 2 min left, fav 90-97c, stop -20c | 546 | 451 | +$2.38 | 438 | +$0.48 |  | +$4.30 | +$8.94 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | 546 | 509 | +$1.07 | 438 | +$0.33 |  | -$8.17 | +$2.50 |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | 546 | 469 | +$6.25 | 438 | +$2.96 |  | +$18.96 | +$27.95 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | 546 | 494 | +$4.21 | 438 | +$2.13 |  | +$9.24 | +$18.99 |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 546 | 512 | +$2.10 | 438 | +$1.54 |  | -$2.02 | +$8.12 |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | 546 | 391 | +$1.69 | 438 | +$1.46 |  | -$4.30 | +$4.32 |
| SL 5m, 3 min left, fav 90-97c, no stop | 429 | 409 | +$10.92 | 372 | +$11.33 |  | +$49.55 | +$52.52 |
| SL 5m, 3 min left, fav 90-97c, stop -10c | 425 | 297 | +$2.17 | 370 | +$2.10 |  | +$3.53 | +$8.06 |
| SL 5m, 3 min left, fav 90-97c, stop -20c | 425 | 351 | +$5.52 | 370 | +$4.80 |  | +$12.20 | +$23.98 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 425 | 402 | +$9.72 | 370 | +$11.23 |  | +$45.50 | +$47.03 |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | 425 | 343 | +$6.06 | 370 | +$5.68 |  | +$18.78 | +$26.96 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | 425 | 380 | +$7.43 | 370 | +$8.77 |  | +$20.98 | +$33.46 |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 425 | 404 | +$10.48 | 370 | +$10.82 |  | +$46.52 | +$50.22 |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 425 | 297 | +$2.17 | 370 | +$2.10 |  | +$3.53 | +$8.06 |
| SL 15m, 3 min left, fav 90-97c, no stop | 155 | 143 | -$1.80 | 132 | -$2.35 |  | -$12.62 | -$9.67 |
| SL 15m, 3 min left, fav 90-97c, stop -10c | 155 | 108 | +$1.00 | 132 | +$0.15 |  | +$0.50 | +$2.15 |
| SL 15m, 3 min left, fav 90-97c, stop -20c | 155 | 125 | +$0.19 | 132 | -$1.08 |  | +$0.47 | -$0.45 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | 155 | 143 | +$0.58 | 132 | -$0.08 |  | -$1.04 | +$2.14 |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | 155 | 122 | -$0.58 | 132 | -$1.54 |  | -$6.55 | -$5.44 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | 155 | 133 | -$1.76 | 132 | -$2.37 |  | -$7.75 | -$9.63 |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 155 | 143 | -$0.71 | 132 | -$1.36 |  | -$7.19 | -$4.24 |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | 155 | 108 | +$1.00 | 132 | +$0.15 |  | +$0.50 | +$2.15 |
| SL 15m, 5 min left, fav 90-97c, no stop | 175 | 167 | +$3.85 | 159 | +$3.40 |  | +$12.35 | +$17.91 |
| SL 15m, 5 min left, fav 90-97c, stop -10c | 174 | 123 | +$2.22 | 158 | +$0.90 |  | +$6.53 | +$9.22 |
| SL 15m, 5 min left, fav 90-97c, stop -20c | 174 | 145 | +$2.52 | 158 | +$1.93 |  | +$7.09 | +$12.97 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | 174 | 163 | +$3.32 | 158 | +$2.76 |  | +$8.17 | +$14.98 |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | 174 | 139 | +$2.30 | 158 | +$1.88 |  | +$5.33 | +$10.01 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | 174 | 157 | +$3.70 | 158 | +$2.83 |  | +$12.01 | +$16.85 |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | 174 | 163 | +$3.18 | 158 | +$2.28 |  | +$7.38 | +$14.28 |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | 174 | 123 | +$2.22 | 158 | +$0.90 |  | +$6.53 | +$9.22 |

## Resting orders (we post a price and wait)

A fill counts only if the market moved 1c past our price. Up and down are separate orders.

| Rule | Fills | Wins | Flat $1 |
|---|---|---|---|
| rest: at best bid | 5514 | 2685 | -$486.89 |
| rest: favorite 70-90c | 3025 | 2133 | -$177.70 |
| rest: 3c under model | 5401 | 2571 | -$489.35 |
| rest: 15m at best bid | 1892 | 945 | -$85.74 |

## Pair bot copies (10 shares a fill)

Resting bids on both sides. Matched = one Up plus one Down share, which always pays $1.

| Rule | Fills | $ bought | Profit | Matched pairs | Avg pair cost |
|---|---|---|---|---|---|
| pair bot: at best bid | 23389 | $113424.50 | -$8804.50 | 97690 | 101c |
| pair bot: bid and 2c under | 38911 | $192725.30 | -$14945.30 | 168710 | 103c |
| pair bot: tight balance | 19143 | $96691.40 | -$7081.40 | 85070 | 104c |
| pair bot: all window, no balancing | 122512 | $529431.10 | -$47191.10 | 467590 | 94c |

## Which results to trust (realistic fills, split by time)

Rules are picked after seeing the data, so a good total alone proves little, and 'holding up' is not proof. Holding up needs 30+ realistic trades, 10+ in each half of the data, and profit in both halves. Rules that share an entry (the SL stop variants) trade the same windows, so count them as one idea.

Holding up so far: 13 rule(s).

| Rule | Total | 1st half trades | 1st half $ | 2nd half trades | 2nd half $ | Verdict |
|---|---|---|---|---|---|---|
| SL 5m, 3 min left, fav 90-97c, no stop | +$11.33 | 209 | +$3.72 | 163 | +$7.62 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + BTC crossed | +$11.23 | 208 | +$3.35 | 162 | +$7.88 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$10.82 | 208 | +$3.15 | 162 | +$7.67 | holding up |
| 5m early exit, 4 min left, 85-95c, stop 30c | +$10.32 | 154 | +$5.31 | 117 | +$5.01 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c + model agrees | +$8.77 | 208 | +$1.56 | 162 | +$7.21 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c held 10s | +$5.68 | 208 | +$1.95 | 162 | +$3.73 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -20c | +$4.80 | 208 | +$1.51 | 162 | +$3.29 | holding up |
| 5m volatility gap 3 sigma, 4 min left | +$3.59 | 24 | +$1.71 | 23 | +$1.88 | holding up |
| SL 15m, 5 min left, fav 90-97c, no stop | +$3.40 | 80 | -$0.73 | 79 | +$4.13 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c held 10s | +$2.96 | 204 | +$3.66 | 234 | -$0.70 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + model agrees | +$2.83 | 79 | +$0.13 | 79 | +$2.70 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c + BTC crossed | +$2.76 | 79 | -$1.19 | 79 | +$3.94 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$2.28 | 79 | -$1.32 | 79 | +$3.60 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + model agrees | +$2.13 | 204 | +$3.11 | 234 | -$0.98 | watch: only one half is positive |
| SL 5m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$2.10 | 208 | +$0.76 | 162 | +$1.35 | holding up |
| SL 5m, 3 min left, fav 90-97c, stop -10c | +$2.10 | 208 | +$0.76 | 162 | +$1.35 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -20c | +$1.93 | 79 | -$0.25 | 79 | +$2.18 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c held 10s | +$1.88 | 79 | -$0.09 | 79 | +$1.97 | watch: only one half is positive |
| 5m, 4 min left, 85-95c, 08-12 UTC | +$1.81 | 23 | -$0.29 | 15 | +$2.11 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + crossed + held 10s + model | +$1.54 | 204 | +$0.40 | 234 | +$1.15 | holding up |
| SL 5m, 2 min left, fav 90-97c, stop -10c, not in last 20s | +$1.46 | 204 | +$1.87 | 234 | -$0.41 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c | +$1.46 | 204 | +$1.87 | 234 | -$0.41 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, no stop | +$1.28 | 205 | +$0.08 | 235 | +$1.20 | holding up |
| SL 15m, 5 min left, fav 90-97c, stop -10c, not in last 20s | +$0.90 | 79 | -$0.14 | 79 | +$1.04 | watch: only one half is positive |
| SL 15m, 5 min left, fav 90-97c, stop -10c | +$0.90 | 79 | -$0.14 | 79 | +$1.04 | watch: only one half is positive |
| 15m, 3 min left, 90-95c, BTC $30+ | +$0.87 | 38 | +$3.18 | 38 | -$2.31 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -20c | +$0.48 | 204 | +$1.47 | 234 | -$0.99 | watch: only one half is positive |
| SL 5m, 2 min left, fav 90-97c, stop -10c + BTC crossed | +$0.33 | 204 | +$0.67 | 234 | -$0.34 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c, not in last 20s | +$0.15 | 58 | +$0.62 | 74 | -$0.47 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c | +$0.15 | 58 | +$0.62 | 74 | -$0.47 | watch: only one half is positive |
| SL 15m, 3 min left, fav 90-97c, stop -10c + BTC crossed | -$0.08 | 58 | +$0.46 | 74 | -$0.55 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -20c | -$1.08 | 58 | -$0.38 | 74 | -$0.70 | losing |
| 15m, 3 min left, 90-95c, BTC $50+ | -$1.08 | 32 | +$2.60 | 22 | -$3.68 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + crossed + held 10s + model | -$1.36 | 58 | +$0.22 | 74 | -$1.59 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c held 10s | -$1.54 | 58 | -$0.84 | 74 | -$0.70 | losing |
| JUMP, hold to end [No] | -$2.21 | 353 | -$2.35 | 375 | +$0.14 | losing |
| SL 15m, 3 min left, fav 90-97c, no stop | -$2.35 | 58 | +$0.03 | 74 | -$2.38 | losing |
| SL 15m, 3 min left, fav 90-97c, stop -10c + model agrees | -$2.37 | 58 | -$0.53 | 74 | -$1.84 | losing |
| 15m momentum, 11 min left | -$3.21 | 304 | -$9.56 | 298 | +$6.35 | losing |
| near close underdog 5m | -$7.46 | 4 | -$4.27 | 3 | -$3.20 | unproven: under 30 trades |
| 5m, 4 min left, 60-75c, 04-08 UTC | -$8.11 | 57 | -$3.74 | 65 | -$4.37 | losing |
| JUMP, sell +50% / -50% [No] | -$8.47 | 352 | -$8.40 | 373 | -$0.07 | losing |
| 5m underdog, 2 min left, 25-40c | -$9.16 | 73 | +$6.89 | 72 | -$16.05 | losing |
| JUMP, sell when bid beats model [No] | -$12.54 | 352 | -$4.37 | 373 | -$8.17 | losing |
| stream copy: lock at 92%+ | -$15.07 | 1222 | -$12.36 | 1166 | -$2.71 | losing |
| stream copy: 92%+ or call at 1:00 | -$23.85 | 1402 | -$13.62 | 1386 | -$10.23 | losing |
| JUMP, sell when bid beats model [Up] | -$24.38 | 337 | -$23.37 | 345 | -$1.01 | losing |
| JUMP, sell +50% / -50% [Both] | -$26.02 | 614 | -$24.98 | 650 | -$1.04 | losing |
| JUMP, sell +50% / -50% [Up] | -$26.79 | 337 | -$23.64 | 345 | -$3.15 | losing |
| JUMP, sell when bid beats model [Both] | -$28.29 | 614 | -$19.83 | 650 | -$8.46 | losing |
| JUMP, hold to end [Both] | -$31.81 | 615 | -$20.75 | 656 | -$11.05 | losing |
| 15m fade, 1 min left | -$32.05 | 22 | -$15.16 | 31 | -$16.88 | losing |
| 15m BTC-only model, 2 min left, 12c edge | -$37.60 | 52 | -$14.25 | 67 | -$23.36 | losing |
| JUMP, hold to end [Up] | -$38.35 | 337 | -$26.43 | 350 | -$11.93 | losing |
| JUMP any second, sell when bid beats model [No] | -$65.63 | 932 | -$22.42 | 910 | -$43.21 | losing |
| JUMP any second, sell when bid beats model [Up] | -$71.88 | 932 | -$47.51 | 925 | -$24.37 | losing |
| JUMP any second, sell when bid beats model [Both] | -$89.80 | 1334 | -$47.28 | 1330 | -$42.53 | losing |
| 5m buy the 15c dip, sell +10% | -$383.16 | 1094 | -$219.24 | 1109 | -$163.92 | losing |

## Combos (several rules at once, one bet per window)

The first rule listed gets the window when more than one fires. Biggest drop = largest fall from a high point; lowest = lowest running total.

| Combo | Fill | Trades | Wins | Profit $1 | Biggest drop | Lowest |
|---|---|---|---|---|---|---|
| COMBO: 5m underdog, else early exit | simple | 553 | 365 | +$20.73 | -$22.24 | -$2.64 |
| COMBO: 5m underdog, else early exit | realistic | 407 | 271 | +$2.27 | -$19.66 | -$1.62 |
| COMBO + pause underdog 1h after 6 losses | simple | 543 | 362 | +$20.40 | -$20.21 | -$2.64 |
| COMBO + pause underdog 1h after 6 losses | realistic | 400 | 271 | +$7.21 | -$21.27 | -$1.62 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | simple | 505 | 357 | +$38.67 | -$15.30 | -$2.64 |
| COMBO + no underdog 06-12 UTC (1-7 AM ET) | realistic | 373 | 266 | +$20.42 | -$12.52 | -$1.62 |
