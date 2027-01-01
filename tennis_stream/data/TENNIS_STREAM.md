# New tennis model on the live price stream (paper, no orders)

Since 2027-01-01T21:26:13+00:00. $1 a bet, full fee, Polymarket US prices. Same model and rule as the locked version.

## Any time

2 signals: 0 finished, 2 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 2 | 0 | - | - | - | - | - |
| 1 s | 2 | 0 | - | - | - | - | - |
| 5 s | 2 | 0 | - | - | - | - | - |
| 60 s | 0 | 2 | - | - | - | - | - |

## Only when a game just ended

0 signals: 0 finished, 0 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 0 | 0 | - | - | - | - | - |
| 1 s | 0 | 0 | - | - | - | - | - |
| 5 s | 0 | 0 | - | - | - | - | - |
| 60 s | 0 | 0 | - | - | - | - | - |

## Any time, without W15, W35 and set 3

2 signals: 0 finished, 2 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 2 | 0 | - | - | - | - | - |
| 1 s | 2 | 0 | - | - | - | - | - |
| 5 s | 2 | 0 | - | - | - | - | - |
| 60 s | 0 | 2 | - | - | - | - | - |

## Taught on our own data

1 signals: 0 finished, 1 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 1 | 0 | - | - | - | - | - |
| 1 s | 1 | 0 | - | - | - | - | - |
| 5 s | 1 | 0 | - | - | - | - | - |
| 60 s | 0 | 1 | - | - | - | - | - |

## Edge still there after 20 quiet seconds

0 signals: 0 finished, 0 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 0 | 0 | - | - | - | - | - |
| 1 s | 0 | 0 | - | - | - | - | - |
| 5 s | 0 | 0 | - | - | - | - | - |
| 60 s | 0 | 0 | - | - | - | - | - |

## After 20 quiet seconds, without W15, W35 and set 3

0 signals: 0 finished, 0 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 0 | 0 | - | - | - | - | - |
| 1 s | 0 | 0 | - | - | - | - | - |
| 5 s | 0 | 0 | - | - | - | - | - |
| 60 s | 0 | 0 | - | - | - | - | - |

## With the points and the server

0 signals: 0 finished, 0 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 0 | 0 | - | - | - | - | - |
| 1 s | 0 | 0 | - | - | - | - | - |
| 5 s | 0 | 0 | - | - | - | - | - |
| 60 s | 0 | 0 | - | - | - | - | - |

## With points and server, without W15, W35 and set 3

0 signals: 0 finished, 0 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 0 | 0 | - | - | - | - | - |
| 1 s | 0 | 0 | - | - | - | - | - |
| 5 s | 0 | 0 | - | - | - | - | - |
| 60 s | 0 | 0 | - | - | - | - | - |

## Our own data, without W15, W35 and set 3

1 signals: 0 finished, 1 still playing.

| Bet arrives after | Bought | Got away | Won | Avg price | Profit | Return | Range |
|---|---|---|---|---|---|---|---|
| 0.2 s | 1 | 0 | - | - | - | - | - |
| 1 s | 1 | 0 | - | - | - | - | - |
| 5 s | 1 | 0 | - | - | - | - | - |
| 60 s | 0 | 1 | - | - | - | - | - |

Matches watched: 14. 28638 price updates, typically 99 ms after the exchange's own time stamp.
Price check against the ordinary page at each signal: within 1c on 2 of 3.
Problems: scores WebSocketTimeoutException x2
