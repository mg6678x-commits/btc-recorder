"""How long would a real order take to get there? Sends PREVIEW requests only: Polymarket US checks the order and answers, and nothing
is placed. This file has one address and it ends in /order/preview; there is no code here that can place an order.
One connection is kept open and warm, the way a fast bot would. The user OK'd using the key for this on Jan 2 2027."""
import base64, http.client, json, math, os, ssl, threading, time

HOST, PATH = "api.polymarket.us", "/v1/order/preview"


def body(slug, side, price, usd=1.):
    """A $1 buy at our limit. The book is quoted for Up, so a Down buy is written as 1 - price."""
    v = math.floor(price * 100 + 1e-6) if side == "Up" else math.ceil((1 - price) * 100 - 1e-6)
    return {"request": {"marketSlug": slug, "type": "ORDER_TYPE_LIMIT", "intent": "ORDER_INTENT_BUY_LONG" if side == "Up" else "ORDER_INTENT_BUY_SHORT",
                        "price": {"value": f"{min(max(v, 1), 99) / 100:.2f}", "currency": "USD"}, "quantity": round(usd / price, 2),
                        "tif": "TIME_IN_FORCE_IMMEDIATE_OR_CANCEL", "manualOrderIndicator": "MANUAL_ORDER_INDICATOR_AUTOMATIC"}}


def ready():
    return bool(os.environ.get("PM_US_SECRET") and os.environ.get("PM_US_KEY_ID"))


class Timer:
    def __init__(self):
        self.c, self.lock, self.key, self.used = None, threading.Lock(), None, 0.

    def headers(self):
        if self.key is None:
            from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
            self.key = Ed25519PrivateKey.from_private_bytes(base64.b64decode(os.environ["PM_US_SECRET"])[:32])
        ts = str(int(time.time() * 1000))
        return {"X-PM-Access-Key": os.environ["PM_US_KEY_ID"], "X-PM-Timestamp": ts, "Content-Type": "application/json",
                "X-PM-Signature": base64.b64encode(self.key.sign(f"{ts}POST{PATH}".encode())).decode()}

    def connect(self):
        proxy = os.environ.get("HTTPS_PROXY")
        self.c = http.client.HTTPSConnection(HOST, timeout=3, context=ssl.create_default_context()) if not proxy else None
        if self.c:
            self.c.connect()

    def preview(self, slug, side, price):
        """(seconds from sending to answer, status code, answer), or (None, 0, {}) if it failed. Never raises, never prints the request."""
        with self.lock:
            t = time.perf_counter()                      # a second try counts as waiting too
            for _ in range(2):
                try:
                    if self.c is None:
                        self.connect()
                    data, h = json.dumps(body(slug, side, price)), self.headers()
                    self.c.request("POST", PATH, data, h)
                    r = self.c.getresponse()
                    raw = r.read()
                    took = time.perf_counter() - t
                    self.used = time.time()
                    try:
                        return took, r.status, json.loads(raw or b"{}")
                    except ValueError:
                        return took, r.status, {}
                except Exception:
                    try:
                        self.c and self.c.close()
                    finally:
                        self.c = None
        return None, 0, {}


def main():
    """Hand test: time some previews on the coin markets that are open now, and show what an answer looks like (no keys)."""
    import statistics, requests
    from datetime import datetime, timezone
    import place
    print("Virginia and back:", place.away(), "ms")
    x, R, G = Timer(), [], []
    for i in range(45):
        c, end = ("btc", "eth", "sol", "xrp")[i % 4], int(time.time()) // 300 * 300 + 300
        slug = f"{'cpc-btc' if c == 'btc' else f'cpc{c}-{c}'}-updown-5m-{datetime.fromtimestamp(end - 300, timezone.utc):%Y-%m-%d-%H%Mz}"
        sent = time.time()
        took, code, a = x.preview(slug, "Up", .5)
        R.append((took, code))
        o = a.get("order") or {}
        if o.get("createTime"):                          # the exchange's own clock against ours
            t = o["createTime"].rstrip("Z").split(".")
            G.append(1000 * (datetime.fromisoformat(t[0] + "+00:00").timestamp() + float("0." + t[1][:6]) - sent))
        if i < 2:
            print(code, {k: o.get(k) for k in ("state", "cumQuantity", "avgPx", "createTime")} if o else str(a)[:300])
        time.sleep(1.2)
    R = R[1:]                                            # the first one also opens the connection
    g = sorted(1000 * t for t, s in R if t and s == 200)
    print("answers", len(R), "ok", len(g), "codes", {s: sum(c == s for _, c in R) for s in {c for _, c in R}})
    if g:
        print("ms from sending to answer: fastest", round(g[0]), "typical", round(statistics.median(g)), "9 of 10 faster than", round(g[int(.9 * len(g))]), "slowest", round(g[-1]))
    if G[1:]:
        print("ms until the exchange stamped it (two clocks, so rough):", round(statistics.median(G[1:])))


if __name__ == "__main__":
    main()
