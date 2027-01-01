# New tennis model on the live price stream (paper, no orders)

Since 2027-01-01T21:26:13+00:00. $1 a bet, full fee, Polymarket US prices. Same model and rule as the locked version.

## Any time

3 signals: 2 finished, 1 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 3 | 0 | 100% of 2 | 0.74 | +0.74 | +37.0% | too few days yet |
| 1 s | 3 | 0 | 100% of 2 | 0.74 | +0.74 | +37.0% | too few days yet |
| 5 s | 3 | 0 | 100% of 2 | 0.74 | +0.74 | +37.0% | too few days yet |
| 60 s | 1 | 2 | - | - | - | - | - |

## Only when a game just ended

0 signals: 0 finished, 0 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 0 | 0 | - | - | - | - | - |
| 1 s | 0 | 0 | - | - | - | - | - |
| 5 s | 0 | 0 | - | - | - | - | - |
| 60 s | 0 | 0 | - | - | - | - | - |

## Any time, without W15, W35 and set 3

3 signals: 2 finished, 1 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 3 | 0 | 100% of 2 | 0.74 | +0.74 | +37.0% | too few days yet |
| 1 s | 3 | 0 | 100% of 2 | 0.74 | +0.74 | +37.0% | too few days yet |
| 5 s | 3 | 0 | 100% of 2 | 0.74 | +0.74 | +37.0% | too few days yet |
| 60 s | 1 | 2 | - | - | - | - | - |

## Taught on our own data

3 signals: 2 finished, 1 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 3 | 0 | 100% of 2 | 0.78 | +0.56 | +27.8% | too few days yet |
| 1 s | 3 | 0 | 100% of 2 | 0.78 | +0.56 | +27.8% | too few days yet |
| 5 s | 3 | 0 | 100% of 2 | 0.78 | +0.56 | +27.8% | too few days yet |
| 60 s | 2 | 1 | 100% of 1 | 0.70 | +0.41 | +40.8% | too few days yet |

## Edge still there after 20 quiet seconds

1 signals: 0 finished, 1 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 0 | 1 | - | - | - | - | - |
| 1 s | 0 | 1 | - | - | - | - | - |
| 5 s | 0 | 1 | - | - | - | - | - |
| 60 s | 1 | 0 | - | - | - | - | - |

## After 20 quiet seconds, without W15, W35 and set 3

1 signals: 0 finished, 1 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 0 | 1 | - | - | - | - | - |
| 1 s | 0 | 1 | - | - | - | - | - |
| 5 s | 0 | 1 | - | - | - | - | - |
| 60 s | 1 | 0 | - | - | - | - | - |

## With the points and the server

1 signals: 0 finished, 1 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 0 | 1 | - | - | - | - | - |
| 1 s | 0 | 1 | - | - | - | - | - |
| 5 s | 0 | 1 | - | - | - | - | - |
| 60 s | 1 | 0 | - | - | - | - | - |

## With points and server, without W15, W35 and set 3

1 signals: 0 finished, 1 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 0 | 1 | - | - | - | - | - |
| 1 s | 0 | 1 | - | - | - | - | - |
| 5 s | 0 | 1 | - | - | - | - | - |
| 60 s | 1 | 0 | - | - | - | - | - |

## Our own data, without W15, W35 and set 3

3 signals: 2 finished, 1 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 3 | 0 | 100% of 2 | 0.78 | +0.56 | +27.8% | too few days yet |
| 1 s | 3 | 0 | 100% of 2 | 0.78 | +0.56 | +27.8% | too few days yet |
| 5 s | 3 | 0 | 100% of 2 | 0.78 | +0.56 | +27.8% | too few days yet |
| 60 s | 2 | 1 | 100% of 1 | 0.70 | +0.41 | +40.8% | too few days yet |

Matches watched: 17. 60157 price updates, typically 96 ms after the exchange's own time stamp.
Price check against the ordinary page at each signal: within 1c on 6 of 8.
Problems: scores WebSocketTimeoutException x2
