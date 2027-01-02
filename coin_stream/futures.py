"""Futures prices and who is buying or selling, for the "futures" version of the stream bot. Watches prices only.

What it adds to the plain bot's chance: OKX's perpetual futures often move a moment before the coin, and so does heavy buying or
selling. futures.json holds how much each sign has been worth (learned on past trades up to Dec 31 2026, separately for each coin
and for how much time is left). Nothing here is tuned on our own results."""
import csv, io, json, math, os, threading, time, zipfile
import numpy as np
import requests
from bot import BN, COINS, get, log

HERE = os.path.dirname(os.path.abspath(__file__))
OKX_WS, OKX = "wss://ws.okx.com:8443/ws/v5/public", "https://www.okx.com/api/v5/market/"
BN_BOOK = "wss://data-stream.binance.vision/stream?streams=" + "/".join(f"{c}usdt@bookTicker" for c in COINS)
DAYS = "https://data.binance.vision/data/spot/daily/klines/{0}USDT/1s/{0}USDT-1s-{1}.zip"
W, V = (1, 2, 5, 10, 30, 60), (2, 5, 15, 60)


class Line:
    """One price line, a row a second: last price, money traded, money that bought."""

    def __init__(self, keep=5400):
        self.t0, self.p, self.v, self.b, self.keep = None, [], [], [], keep

    def grow(self, t):
        if self.t0 is None:
            self.t0 = t
        while self.t0 + len(self.p) <= t:                # a quiet second keeps the last price
            self.p.append(self.p[-1] if self.p else None)
            self.v.append(0.)
            self.b.append(0.)
        if len(self.p) > self.keep + 1800:
            k = len(self.p) - self.keep
            self.p, self.v, self.b, self.t0 = self.p[k:], self.v[k:], self.b[k:], self.t0 + k

    def trade(self, t, price, money, bought):
        self.grow(t)
        k = t - self.t0
        if k < 0:
            return
        self.p[k] = price
        self.v[k] += money
        self.b[k] += money if bought else 0.
        k += 1
        while k < len(self.p) and self.v[k] == 0:        # a late trade also fixes the quiet seconds after it
            self.p[k] = price
            k += 1

    def fill(self, rows):
        """Whole seconds from history: [second, price, money, bought money or None]. Never replaces seconds we heard live."""
        rows = sorted(r for r in rows if self.t0 is None or r[0] < self.t0)
        if not rows:
            return
        old, t1 = Line(10 ** 9), self.t0
        for t, p, v, bought in rows:
            old.grow(t)
            old.p[-1], old.v[-1], old.b[-1] = p, v, v / 2 if bought is None else bought
        if t1 is not None:
            old.grow(t1 - 1)
            old.p, old.v, old.b = old.p + [x if x is not None else old.p[-1] for x in self.p], old.v + self.v, old.b + self.b
        self.t0, self.p, self.v, self.b = old.t0, old.p, old.v, old.b

    def last(self, t, n):
        """The n seconds ending at second t as (log price, money, net bought), or None."""
        if self.t0 is None or t - n + 1 < self.t0:
            return None
        self.grow(t)
        a, z = t - n + 1 - self.t0, t + 1 - self.t0
        if self.p[a] is None:
            return None
        v = np.array(self.v[a:z])
        return np.log(np.array(self.p[a:z], dtype=float)), v, 2 * np.array(self.b[a:z]) - v


def spread(L):
    """How jumpy the price is: half the last 5 minutes, half the last 30 (same as the plain bot)."""
    d = (L[10:] - L[:-10]) ** 2
    return math.sqrt(.5 * d[-301:-1].mean() / 10 + .5 * d[-1801:-1].mean() / 10) + 1e-9


def signs(spot, fut, bspot, bfut):
    """The signals, named as in futures.json. Each line is (log price, money, net bought), oldest first, 1,830 seconds."""
    sg, sb, d = spread(spot[0]), spread(bspot[0]), {}
    clip = lambda x: float(min(6, max(-6, x)))
    for w in W:
        for k, (L, _, _), s in (("m", spot, sg), ("fm", fut, sg), ("bm", bfut, sb)):
            d[f"{k}{w}"] = clip((L[-1] - L[-1 - w]) / s / w ** .5)
    for w in V:
        for k, (_, v, n) in (("n", spot), ("fn", fut), ("bn", bfut)):
            d[f"{k}{w}"] = clip(n[-w:].sum() / (v[-w:].sum() + 1e-9))
        for k, (_, v, n) in (("q", spot), ("fq", fut)):
            d[f"{k}{w}"] = clip(n[-w:].sum() / (v[-1800:].mean() * w ** .5 + 1e-9))
    for k, F, S, s in (("basis", fut, spot, sg), ("bbasis", bfut, bspot, sb)):
        g = F[0][-300:] - S[0][-300:]
        d[k] = clip((g[-1] - g.mean()) / s)
    return d, sg


class Futures:
    """Keeps the price lines fresh and answers: how far should the plain chance be moved, and is this a wild market?"""

    def __init__(self, folder):
        with open(f"{HERE}/futures.json") as f:
            self.model = json.load(f)
        self.folder, self.lock, self.quit = folder, threading.Lock(), False
        self.spot, self.fut = {c: Line() for c in COINS}, {c: Line() for c in COINS}
        self.heard, self.late, self.drops = 0., [], 0
        self.mid, self.on_mid = {}, None                 # middle of the best bid and offer, (price, when we heard it)
        self.wild = dict(self.model["wild"])             # jumpiness a third of the last two weeks was above
        self.wild_day = None
        try:
            with open(f"{folder}/wild.json") as f:
                d = json.load(f)
            self.wild.update(d["wild"])
            self.wild_day = d["day"]
        except (OSError, ValueError, KeyError):
            pass

    # the coin itself: fed by the bot's own stream
    def coin_trade(self, coin, ms, price, money, bought):
        with self.lock:
            self.spot[coin].trade(ms // 1000, price, money, bought)

    # OKX
    def hear(self, text, now=None):
        d = json.loads(text)
        with self.lock:
            for x in d.get("data") or []:
                c = x["instId"].split("-")[0].lower()
                if c in self.fut:
                    ms, p = int(x["ts"]), float(x["px"])
                    self.fut[c].trade(ms // 1000, p, p * float(x["sz"]), x["side"] == "buy")
                    self.heard = now or time.time()
                    self.late = (self.late + [round(self.heard - ms / 1000, 3)])[-500:]

    def listen(self, proxy):
        import websocket
        while not self.quit:
            w = None
            try:
                w = websocket.create_connection(OKX_WS, timeout=20, **proxy)
                w.send(json.dumps({"op": "subscribe", "args": [{"channel": "trades", "instId": f"{c.upper()}-USDT-SWAP"} for c in COINS]}))
                while not self.quit:
                    self.hear(w.recv())
            except Exception as e:
                self.drops += 1
                log("futures stream dropped, reconnecting:", type(e).__name__)
                time.sleep(1)
            finally:
                if w:
                    w.close()

    def hear_book(self, text, now=None):
        """Best bid and offer, straight from the order books. They move before the next trade does."""
        d, now = json.loads(text), now or time.time()
        x = d.get("data")
        if isinstance(x, dict) and "b" in x and "a" in x:            # Binance, the coin itself
            k, p = ("spot", x["s"][:-4].lower()), (float(x["b"]) + float(x["a"])) / 2
        elif isinstance(x, list) and x and x[0].get("bids") and x[0].get("asks"):       # OKX futures
            k, p = ("fut", d["arg"]["instId"].split("-")[0].lower()), (float(x[0]["bids"][0][0]) + float(x[0]["asks"][0][0])) / 2
        else:
            return
        if k[1] not in self.fut:
            return
        moved = self.mid.get(k, (None,))[0] != p
        self.mid[k] = (p, now)
        if moved and self.on_mid:
            self.on_mid(k[1])

    def listen_books(self, proxy, url, hello=None):
        import websocket
        while not self.quit:
            w = None
            try:
                w = websocket.create_connection(url, timeout=20, **proxy)
                if hello:
                    w.send(json.dumps(hello))
                while not self.quit:
                    self.hear_book(w.recv())
            except Exception as e:
                self.drops += 1
                log("order book stream dropped, reconnecting:", type(e).__name__)
                time.sleep(1)
            finally:
                if w:
                    w.close()

    def middle(self, kind, c):
        p, at = self.mid.get((kind, c), (None, 0))
        return p if p and time.time() - at < 5 else None

    def history(self, c):
        """The last half hour, so the signals work from the first minutes."""
        now, rows = int(time.time()), []
        for a in range(3000, 0, -1000):
            rows += [[int(r[0]) // 1000, float(r[4]), float(r[7]), float(r[10])] for r in get(BN, symbol=c.upper() + "USDT", interval="1s", limit=1000, startTime=(now - a) * 1000) or []]
        with self.lock:
            self.spot[c].fill(rows)
        rows, after = [], ""
        for k in range(14):                              # the newest 24 minutes come 300 at a time, older ones 100 at a time
            d = []
            for page, n in (("candles", 300), ("history-candles", 100))[len(rows) >= 1400:]:
                d = (get(OKX + page, instId=f"{c.upper()}-USDT-SWAP", bar="1s", limit=n, **({"after": after} if after else {})) or {}).get("data") or []
                if d:
                    break
            if not d or len(rows) > 1900:
                break
            rows += [[int(r[0]) // 1000, float(r[4]), float(r[4]) * float(r[5]), None] for r in d]
            after = d[-1][0]
            time.sleep(.1)
        with self.lock:
            self.fut[c].fill(rows)
        return len(rows)

    def start(self, proxy):
        threading.Thread(target=self.listen, args=(proxy,), daemon=True).start()
        threading.Thread(target=self.listen_books, args=(proxy, BN_BOOK), daemon=True).start()
        threading.Thread(target=self.listen_books, args=(proxy, OKX_WS, {"op": "subscribe", "args": [{"channel": "bbo-tbt", "instId": f"{c.upper()}-USDT-SWAP"} for c in COINS]}), daemon=True).start()
        time.sleep(1)
        log("futures history:", {c: self.history(c) for c in COINS})
        threading.Thread(target=self.measure_wild, daemon=True).start()

    def measure_wild(self, today=None):
        """Once a day: how jumpy was each coin over the last two weeks? Above the 67% mark counts as wild."""
        day = time.strftime("%Y-%m-%d", time.gmtime(today or time.time()))
        if self.wild_day == day:
            return
        new = {}
        for c in COINS:
            o = []
            for k in range(1, 16):
                x = self.one_day(c, time.strftime("%Y-%m-%d", time.gmtime((today or time.time()) - 86400 * k)))
                if x is not None:
                    d = (np.log(x[10:]) - np.log(x[:-10])) ** 2
                    s = np.r_[0, np.cumsum(d)]
                    e = np.arange(1900, len(s) - 1, 300)
                    o += list(np.sqrt(.5 * (s[e] - s[e - 300]) / 3000 + .5 * (s[e] - s[e - 1800]) / 18000))
            if len(o) > 288 * 7:
                new[c] = float(np.quantile(o, .67))
        if len(new) == len(COINS):
            self.wild, self.wild_day = new, day
            with open(f"{self.folder}/wild.json", "w") as f:
                json.dump(dict(day=day, wild=new), f)
        log("wild marks:", day, {c: f"{v:.2e}" for c, v in new.items()})

    def one_day(self, c, d):
        try:
            r = requests.get(DAYS.format(c.upper(), d), timeout=60)
            if r.status_code != 200:
                return None
            z = zipfile.ZipFile(io.BytesIO(r.content))
            p = np.full(86400, np.nan)
            for x in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
                if x[0].isdigit():
                    t = int(x[0])
                    p[(t // 10 ** 6 if t > 10 ** 14 else t // 1000) % 86400] = float(x[4])
            i = np.where(np.isnan(p), 0, np.arange(86400))
            return p[np.maximum.accumulate(i)] if not np.isnan(p[0]) else np.where(np.isnan(p), np.nanmedian(p), p)
        except (requests.RequestException, OSError, ValueError, zipfile.BadZipFile):
            return None

    def read(self, coin, t, left, books=False):
        """(how far to move the plain bot's z, jumpiness against the wild mark), or None while anything is missing or old.
        books=True: the newest price of each line is the middle of its order book instead of its last trade."""
        with self.lock:
            if time.time() - self.heard > 4:
                return None
            x = [q.last(t, 1830) for q in (self.spot[coin], self.fut[coin], self.spot["btc"], self.fut["btc"])]
        if any(q is None for q in x):
            return None
        if books:
            for q, k in zip(x, (("spot", coin), ("fut", coin), ("spot", "btc"), ("fut", "btc"))):
                p = self.middle(*k)
                if p is None:
                    return None
                q[0][-1] = math.log(p)
        d, sg = signs(*x)
        m = self.model["coins"][coin]
        k = min(m, key=lambda n: abs(int(n) - left))
        return m[k][0] + sum(a * d[n] for n, a in zip(self.model["signs"], m[k][1])), sg / self.wild[coin]
