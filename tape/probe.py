"""Shows what the light price stream and the trade stream look like, on live markets. Read only; the key only opens the stream."""
import json, os, sys, time
import requests
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tennis_stream"))
import tstream as T
import websocket
ev = (requests.get(T.US + "/events", params=dict(closed="false", active="true", live="true", limit=100, _=time.time_ns()), timeout=20).json() or {}).get("events") or []
games = [m["slug"] for e in ev if (e.get("eventState") or {}).get("live") for m in e.get("markets") or [] if m.get("sportsMarketType") and not m.get("closed")]
t = int(time.time()) // 300 * 300
coin = "cpc-btc-updown-5m-" + time.strftime("%Y-%m-%d-%H%Mz", time.gmtime(t))
print("live games", len(games), "first", games[:5])
w = websocket.create_connection(T.WS_HOST + T.WS_PATH, timeout=5, header=T.sign_in())
for i, k in enumerate(("SUBSCRIPTION_TYPE_MARKET_DATA_LITE", "SUBSCRIPTION_TYPE_TRADE")):
    w.send(json.dumps({"subscribe": {"requestId": f"p{i}", "subscriptionType": k, "marketSlugs": (games[:60] + [coin])}}))
seen, n, end = {}, {}, time.time() + 45
while time.time() < end:
    try:
        m = w.recv()
    except websocket.WebSocketTimeoutException:
        continue
    d = json.loads(m)
    k = ",".join(sorted(d))
    n[k] = n.get(k, 0) + 1
    if seen.setdefault(k, 0) < 3:
        seen[k] += 1
        print("EXAMPLE", m[:700])
print("counts", n)
