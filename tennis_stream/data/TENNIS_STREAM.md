# New tennis model on the live price stream (paper, no orders)

Since 2027-01-01T21:26:13+00:00. $1 a bet, full fee, Polymarket US prices. Same model and rule as the locked version.

## Any time

9 signals: 3 finished, 6 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 9 | 0 | 100% of 3 | 0.72 | +1.21 | +40.3% | too few days yet |
| 1 s | 9 | 0 | 100% of 3 | 0.72 | +1.21 | +40.3% | too few days yet |
| 5 s | 9 | 0 | 100% of 3 | 0.72 | +1.21 | +40.3% | too few days yet |
| 60 s | 6 | 3 | - | - | - | - | - |

## Only when a game just ended

1 signals: 0 finished, 1 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 1 | 0 | - | - | - | - | - |
| 1 s | 1 | 0 | - | - | - | - | - |
| 5 s | 0 | 1 | - | - | - | - | - |
| 60 s | 0 | 1 | - | - | - | - | - |

## Any time, without W15, W35 and set 3

9 signals: 3 finished, 6 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 9 | 0 | 100% of 3 | 0.72 | +1.21 | +40.3% | too few days yet |
| 1 s | 9 | 0 | 100% of 3 | 0.72 | +1.21 | +40.3% | too few days yet |
| 5 s | 9 | 0 | 100% of 3 | 0.72 | +1.21 | +40.3% | too few days yet |
| 60 s | 6 | 3 | - | - | - | - | - |

## Taught on our own data

11 signals: 3 finished, 8 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 11 | 0 | 100% of 3 | 0.76 | +0.96 | +32.1% | too few days yet |
| 1 s | 11 | 0 | 100% of 3 | 0.76 | +0.96 | +32.1% | too few days yet |
| 5 s | 11 | 0 | 100% of 3 | 0.76 | +0.96 | +32.1% | too few days yet |
| 60 s | 8 | 3 | 100% of 2 | 0.69 | +0.88 | +43.9% | too few days yet |

## Edge still there after 20 quiet seconds

6 signals: 1 finished, 5 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 5 | 1 | 100% of 1 | 0.67 | +0.47 | +47.0% | too few days yet |
| 1 s | 5 | 1 | 100% of 1 | 0.68 | +0.45 | +45.0% | too few days yet |
| 5 s | 5 | 1 | 100% of 1 | 0.67 | +0.47 | +47.0% | too few days yet |
| 60 s | 5 | 1 | - | - | - | - | - |

## After 20 quiet seconds, without W15, W35 and set 3

6 signals: 1 finished, 5 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 5 | 1 | 100% of 1 | 0.67 | +0.47 | +47.0% | too few days yet |
| 1 s | 5 | 1 | 100% of 1 | 0.68 | +0.45 | +45.0% | too few days yet |
| 5 s | 5 | 1 | 100% of 1 | 0.67 | +0.47 | +47.0% | too few days yet |
| 60 s | 5 | 1 | - | - | - | - | - |

## With the points and the server

3 signals: 0 finished, 3 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 2 | 1 | - | - | - | - | - |
| 1 s | 2 | 1 | - | - | - | - | - |
| 5 s | 2 | 1 | - | - | - | - | - |
| 60 s | 3 | 0 | - | - | - | - | - |

## With points and server, without W15, W35 and set 3

3 signals: 0 finished, 3 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 2 | 1 | - | - | - | - | - |
| 1 s | 2 | 1 | - | - | - | - | - |
| 5 s | 2 | 1 | - | - | - | - | - |
| 60 s | 3 | 0 | - | - | - | - | - |

## Our own data, without W15, W35 and set 3

11 signals: 3 finished, 8 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 11 | 0 | 100% of 3 | 0.76 | +0.96 | +32.1% | too few days yet |
| 1 s | 11 | 0 | 100% of 3 | 0.76 | +0.96 | +32.1% | too few days yet |
| 5 s | 11 | 0 | 100% of 3 | 0.76 | +0.96 | +32.1% | too few days yet |
| 60 s | 8 | 3 | 100% of 2 | 0.69 | +0.88 | +43.9% | too few days yet |

Matches watched: 24. 162347 price updates, typically 95 ms after the exchange's own time stamp.
Price check against the ordinary page at each signal: within 1c on 16 of 28.
Problems: scores WebSocketTimeoutException x2
