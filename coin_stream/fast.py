"""Faster last-minute coin bot, PAPER ONLY: no keys, and no code that can place an order.

Same markets, same chance and same 3-point edge as bot.py, but quicker:
  - coin prices arrive by live stream instead of being asked for once a second
  - odds are looked at about 7 times a second in the last minute
  - when an edge shows up, the real order book is read right away and again after 0.2, 0.5 and 1 second.
A limit order is pretended at each moment (never more than 1c above the price first seen), so the four results show what
each bit of speed is worth. One $1 bet per market."""
import csv, json, os, random, signal, statistics, subprocess, threading, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import bot as b
from bot import COINS, G, STAKE, WINDOW, decide, fee, get, log, val

HERE = os.path.dirname(os.path.abspath(__file__))
DELAYS, SLIP, EVERY = (0, .2, .5, 1.0), .01, .14
EXTRA = ()                   # the stream version adds fills read off the exchange's own clock
STREAM = "wss://data-stream.binance.vision/stream?streams=" + "/".join(f"{c}usdt@kline_1s" for c in COINS)
COLS = ["time_utc", "market", "coin", "side", "seconds_left", "seen", "chance", "edge", "won"] + [f"{k}_{d}" for d in DELAYS for k in ("price", "after", "profit")]


def fill(levels, limit, usd=STAKE):
    """Worst price we'd pay to get $usd worth at our limit or better, or None if there isn't enough."""
    got = 0.
    for p, q in sorted(levels):
        if p > limit + 1e-9:
            break
        got += p * q
        if got >= usd:
            return p
    return None


class Fast(b.Bot):
    def __init__(self):
        self.state = self.read("fast_state.json") or {"since": datetime.now(timezone.utc).isoformat(timespec="minutes"), "open": [], "looks": 0, "lost": 0, "age": []}
        self.feeds, self.strike, self.done, self.quit = {c: b.Feed(c) for c in COINS}, {}, {}, False
        self.pool, self.save_at, self.lock = ThreadPoolExecutor(40), time.time() + b.SAVE_EVERY, threading.Lock()
        self.heard, self.sent, self.tasks = 0., 0., []

    # coin prices, pushed to us
    def hear(self, text):
        k = json.loads(text)["data"]["k"]
        with self.lock:
            self.feeds[k["s"][:-4].lower()].add([[k["t"], 0, 0, 0, k["c"]]])
        self.heard = time.time()

    def stream(self):
        import websocket
        while not self.quit:
            try:
                w = websocket.create_connection(STREAM, timeout=8, **self.proxy())
                while not self.quit:
                    self.hear(w.recv())
            except Exception as e:
                log("stream dropped, reconnecting:", type(e).__name__)
                time.sleep(1)

    def proxy(self):
        from urllib.parse import urlparse
        u = urlparse(os.environ.get("HTTPS_PROXY", ""))
        o = dict(http_proxy_host=u.hostname, http_proxy_port=u.port, proxy_type="http") if u.hostname else {}
        if u.hostname and os.environ.get("SSL_CERT_FILE"):
            o["sslopt"] = {"ca_certs": os.environ["SSL_CERT_FILE"]}
        return o

    def refill(self, c, now):
        """Seconds the stream missed."""
        f = self.feeds[c]
        rows = []
        if f.t0 is None or int(now) - (f.t0 + len(f.p)) > 900:
            f.t0, f.p = None, []
            for a in range(3000, 0, -1000):
                rows += get(b.BN, symbol=c.upper() + "USDT", interval="1s", limit=1000, startTime=int(now - a) * 1000) or []
        else:
            rows = get(b.BN, symbol=c.upper() + "USDT", interval="1s", limit=320) or []
        with self.lock:
            f.add(rows)

    # one signal, followed for a second
    def levels(self, slug, side):
        d = (get(f"{G}/markets/{slug}/book", _=time.time_ns()) or {}).get("marketData") or {}
        up = side == "Up"
        return [(val(x["px"]) if up else 1 - val(x["px"]), float(x["qty"])) for x in d.get("offers" if up else "bids") or []]

    def follow(self, s, at):
        def one(d):
            time.sleep(max(0, at + d - time.time()))
            p = fill(self.levels(s["market"], s["side"]), s["seen"] + SLIP)
            s[f"price_{d}"], s[f"after_{d}"] = (round(p, 4) if p is not None else None), round(time.time() - at, 2)
        list(self.pool.map(one, DELAYS))
        log(s["coin"], s["side"], s["seen"], f"edge {s['edge']:.3f}", f"{s['seconds_left']}s left", [s[f"price_{d}"] for d in DELAYS])

    def check(self, quotes, t, end):
        for c in COINS:
            slug = self.slug(c, end)
            if slug not in quotes or slug in self.done or slug not in self.strike:
                continue
            bid, ask = quotes[slug]
            d = decide(bid, ask, self.feeds[c].chance(end, self.strike[slug]), end - t, .06 if c == "btc" else .12)
            if d:
                self.done[slug] = 1
                s = dict(time_utc=datetime.fromtimestamp(t, timezone.utc).isoformat(timespec="milliseconds"), market=slug, coin=c, side=d[0], seconds_left=round(end - t), seen=d[1],
                         chance=round(d[2], 4), edge=round(d[3], 4), end=end)
                self.state["open"].append(s)
                self.tasks.append(threading.Thread(target=self.follow, args=(s, t), daemon=True))
                self.tasks[-1].start()

    def ask(self, end):
        a = time.time()
        q = self.quotes([self.slug(c, end) for c in COINS])
        with self.lock:
            self.state["looks"] += 1
            self.state["lost"] += not q
            if not q or a < self.sent or time.time() - self.heard > 4:      # late answers and a silent stream don't count
                return
            self.sent = a
            self.state["age"] = (self.state["age"] + [round(time.time() - a, 3)])[-400:]
            self.check(q, time.time(), end)

    def settle(self):
        keep, res = [], {}
        for s in self.state["open"]:
            m = s["market"]
            if time.time() > s["end"] + 15 and m not in res:
                res[m] = val((get(f"{G}/markets/{m}/settlement") or {}).get("settlement"))
            if res.get(m) is None:
                keep.append(s)
                continue
            s["won"] = res[m] if s["side"] == "Up" else 1 - res[m]
            for d in (*DELAYS, *EXTRA):
                p = s.get(f"price_{d}")
                s[f"profit_{d}"] = None if p is None else round((s["won"] - p - fee(p)) / p * STAKE, 4)
            path = f"{HERE}/fast_bets.csv"
            new = not os.path.exists(path)
            with open(path, "a", newline="") as h:
                w = csv.DictWriter(h, COLS, extrasaction="ignore")
                if new:
                    w.writeheader()
                w.writerow(s)
        self.state["open"] = keep

    def report(self):
        rows = []
        if os.path.exists(f"{HERE}/fast_bets.csv"):
            with open(f"{HERE}/fast_bets.csv", newline="") as f:
                rows = list(csv.DictReader(f))
        out = ["# Faster last-minute coin bot (paper, no orders)", "", f"Since {self.state['since']}. $1 a bet, full fee. {len(rows)} signals.", "", "| Order reaches the book | Filled | Won | Profit | Return | Range |", "|---|---|---|---|---|---|"]
        js = dict(updated=int(time.time()), since=self.state["since"], signals=len(rows), delays={})
        for d in DELAYS:
            g = [r for r in rows if r[f"profit_{d}"] not in ("", None)]
            n, pl = len(g), sum(float(r[f"profit_{d}"]) for r in g)
            js["delays"][str(d)] = dict(bets=n, won=sum(float(r["won"]) for r in g), profit=round(pl, 2))
            if n:
                out.append(f"| {'right away' if not d else f'{d} s later'} (really {statistics.median(float(r[f'after_{d}']) for r in g):.2f} s) | {n} of {len(rows)} | {100 * sum(float(r['won']) for r in g) / n:.0f}% | {pl:+.2f} | {100 * pl / n:+.1f}% | {b.spread([dict(time_utc=r['time_utc'], profit=r[f'profit_{d}']) for r in g])} |")
        a = self.state["age"]
        out.append(f"\nOdds answer in {1000 * statistics.median(a):.0f} ms; no answer {100 * self.state['lost'] / max(1, self.state['looks']):.1f}% of the time." if a else "")
        with open(f"{HERE}/FAST.md", "w") as f:
            f.write("\n".join(out) + "\n")
        with open(f"{HERE}/fast.json", "w") as f:
            json.dump(js, f)

    def save(self):
        with open(f"{HERE}/fast_state.json", "w") as f:
            json.dump({**self.state, "updated": int(time.time())}, f)
        self.report()
        self.save_at = time.time() + b.SAVE_EVERY
        if not os.environ.get("GIT_SYNC"):
            return
        git = lambda *a: subprocess.run(["git", *a], cwd=HERE, capture_output=True, text=True, timeout=120)
        try:
            git("add", ".")
            git("commit", "-qm", "last60 fast paper bot: save")
            for _ in range(8):
                if git("push", "-q").returncode == 0:
                    return
                git("pull", "-q", "--rebase")
                time.sleep(random.uniform(1, 5))
        except subprocess.TimeoutExpired:
            pass
        log("could not save to GitHub, will try again")

    def run(self, seconds):
        stop, ready, settled, anchored = time.time() + seconds, None, 0, 0
        list(self.pool.map(lambda c: self.refill(c, time.time()), COINS))
        threading.Thread(target=self.stream, daemon=True).start()
        log("started, no orders possible;", {c: len(f.p) for c, f in self.feeds.items()})
        while time.time() < stop and not self.quit:
            now = time.time()
            end = int(now) // WINDOW * WINDOW + WINDOW
            left = end - now
            try:
                if left > 72:
                    if now > settled + 20:
                        self.settle()
                        settled = now
                    if now > self.save_at:
                        self.save()
                    time.sleep(min(5, max(.2, left - 72)))
                elif ready != end:
                    ready = end
                    self.tasks = [t for t in self.tasks if t.is_alive()]
                    list(self.pool.map(lambda c: self.target(self.slug(c, end)), COINS))
                    list(self.pool.map(lambda c: self.refill(c, time.time()), COINS))
                    for d in (self.done, self.strike):
                        for k in list(d)[:-64]:
                            del d[k]
                else:
                    if now > anchored + 2:                   # what the market settles on, a side job
                        anchored = now
                        for c in COINS:
                            self.pool.submit(self.feeds[c].settle_feed, now)
                    if 1.5 < left <= 61:
                        self.pool.submit(self.ask, end)
                    time.sleep(EVERY)
            except Exception as e:  # one bad answer must not end the test
                log("problem:", repr(e)[:200])
                time.sleep(.5)
        for t in self.tasks:
            t.join(3)
        self.settle()
        self.save()


if __name__ == "__main__":
    x = Fast()
    for g in (signal.SIGTERM, signal.SIGINT):
        signal.signal(g, lambda *_: setattr(x, "quit", True))
    x.run(float(os.environ.get("RUN_SECONDS", 340 * 60)))
