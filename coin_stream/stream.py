"""Last-minute coin bot on Polymarket's live price stream, PAPER ONLY. There is no code here that can place an order.

The stream needs the account's API key even just to watch prices. Here the key is used for one thing: signing the request
that opens the market-data stream (see sign_in). timing.py uses it for PREVIEW requests, which place nothing. Everything else is fast.py / bot.py, with two changes:
  - the order book is pushed to us the moment it changes, and coin trades too, so nothing is asked for on a timer
  - a picky version runs next to the plain rule (see picky): it only bets when five signs line up
  - an order is pretended to reach the book right away and after 0.1, 0.2, 0.5 and 1 second, using the streamed book
  - since Jan 1 2027, 5:45 PM ET also the last minute of the 15-minute markets (all coins) and the 1-hour ones (BTC, ETH, SOL, XRP).
    They settle the same way, on the average of the last 60 seconds; their bets are counted apart (column "kind")
  - since Jan 1 2027, 10:26 PM ET a "futures" version runs next to them on the 5- and 15-minute markets (see futures.py). Rules, set
    before its first bet: the chance also counts OKX futures prices and who's buying or selling; edge of 5%+ after the fee; 30 to 60
    seconds left; not in the wildest third of the last two weeks; one coin per end time, the first that qualifies
  - since Jan 2 2027 a "books" version: exactly the same rules as "futures", but the newest price is the middle of the live order
    book (Binance and OKX) instead of the last trade, and it looks again whenever that middle moves. Fixed before its first bet
  - Jan 2 2027, about 1:10 PM ET: HYPE dropped from "futures" and "books" (the others still bet it). Its earlier bets stay counted
  - since Jan 2 2027, afternoon, an "agree" version: the "futures" rules, but only when the futures part of the chance pushes the same
    way as the bet, or when our side costs more than 85c. Fixed before its first bet
  - from then on every bet also sends a PREVIEW (timing.py, nothing is placed). Its answer carries the exchange's own time, so the
    fill is read from the order book as it stood at that moment on the exchange: "real". "held" is the same with a 150 ms wait, which
    Polymarket's main site puts on coin bets; the US site doesn't mention one"""
import base64, csv, json, math, os, random, signal, statistics, subprocess, threading, time
from datetime import datetime, timezone
import bot as b
import fast as f
import futures
import timing
from bot import COINS, STAKE, WINDOW, decide, fee, log, val

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = f"{HERE}/data"
WS_HOST, WS_PATH = "wss://api.polymarket.us", "/v1/ws/markets"
f.DELAYS = DELAYS = (0, .1, .2, .5, 1.0)
f.EXTRA = EXTRA = ("real", "held")
HOLD = .15
KINDS = {"5m": 300, "15m": 900, "1h": 3600}
HOURLY = ("btc", "eth", "sol", "xrp")
f.COLS = COLS = ["rule", "kind", "time_utc", "market", "coin", "side", "seconds_left", "seen", "chance", "edge", "won"] + [f"{k}_{d}" for d in DELAYS for k in ("price", "after", "profit")] + ["moved", "jumpy", "home"] + [f"{k}_{d}" for d in EXTRA for k in ("price", "after", "profit")] + ["answer_ms"]
NEW_EDGE, NEW_LEFT, NEW_KINDS = .05, 30, ("5m", "15m")
HEAVY = .85
NEW_SKIP = ("hype",)          # dropped from the futures and books versions Jan 2 2027: lost 9.5% on 224 past bets and was losing live too
f.STREAM = "wss://data-stream.binance.vision/stream?streams=" + "/".join(f"{c}usdt@kline_1s/{c}usdt@aggTrade" for c in COINS)


CALM = {'bnb': 7.55e-05, 'btc': 7.03e-05, 'doge': 9.59e-05, 'eth': 7.71e-05, 'hype': 0.000118, 'sol': 8.78e-05, 'xrp': 7.75e-05, 'zec': 0.000205}      # each coin's usual jumpiness, Dec 18-31 2026


def edge_now(bid, ask, chance, left):
    """(side, edge) whatever its size; same math as bot.decide."""
    L = b.lg((bid + ask) / 2)
    g = min(3, max(-3, b.lg(min(max(chance, .01), .99)) - L))
    q = 1 / (1 + math.exp(-(b.W0 + sum(x * y for x, y in zip(b.W, (L, g, g * (left < 30), g * (left < 15), g * (abs(L) < 1)))))))
    up, dn = q - ask - fee(ask), bid - q - fee(1 - bid)
    return ("Up", up) if up >= dn else ("Down", dn)


def sign_in():
    """Headers that open the market-data stream, and nothing else."""
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    ts = str(int(time.time() * 1000))
    key = Ed25519PrivateKey.from_private_bytes(base64.b64decode(os.environ["PM_US_SECRET"])[:32])
    return {"X-PM-Access-Key": os.environ["PM_US_KEY_ID"], "X-PM-Timestamp": ts, "X-PM-Signature": base64.b64encode(key.sign(f"{ts}GET{WS_PATH}".encode())).decode()}


def when(x):
    """Seconds since 1970 of an exchange time stamp like 2027-01-02T18:34:05.944999448Z, or None."""
    try:
        t = x.rstrip("Z").split(".")
        return datetime.fromisoformat(t[0] + "+00:00").timestamp() + float("0." + (t[1][:6] if len(t) > 1 else "0"))
    except (AttributeError, ValueError, IndexError):
        return None


class Stream(f.Fast):
    def __init__(self):
        super().__init__()
        os.makedirs(OUT, exist_ok=True)
        self.state = self.read("data/state.json") or {"since": datetime.now(timezone.utc).isoformat(timespec="minutes"), "open": [], "windows": 0, "silent": 0, "msgs": 0, "lag": [], "same": 0, "differ": 0, "errors": {}}
        self.hist, self.done2, self.done3, self.calm_now = {}, {}, {}, {}
        self.fx, self.done4, self.looked2, self.home = futures.Futures(OUT), {}, {}, os.environ.get("PLACE_MS", "")
        self.done5, self.timers = {}, [timing.Timer() for _ in range(3)] if timing.ready() else []
        self.fx.on_mid = self.mid_moved
        self.books, self.looked, self.end, self.past, self.sizes, self.of = {}, {}, None, {}, [], {}

    def slug_of(self, kind, coin, end):
        return self.slug(coin, end).replace("-5m-" + self.slug(coin, end).split("-5m-")[1], f"-{kind}-{datetime.fromtimestamp(end - KINDS[kind], timezone.utc):%Y-%m-%d-%H%Mz}")

    def markets(self, end):
        """{market: (kind, coin)} of everything that ends at this moment."""
        return {self.slug_of(k, c, end): (k, c) for k, w in KINDS.items() if end % w == 0 for c in COINS if k != "1h" or c in HOURLY}

    # coin prices: every trade, plus the one-second summaries the model learned on
    def hear(self, text):
        d = json.loads(text)["data"]
        if d["e"] == "kline":
            t, c, coin = d["k"]["t"], d["k"]["c"], d["k"]["s"]
        else:
            t, c, coin = d["T"], d["p"], d["s"]
        coin = coin[:-4].lower()
        with self.lock:
            self.feeds[coin].add([[t, 0, 0, 0, c]])
            self.heard = time.time()
            if d["e"] == "aggTrade" and "q" in d:
                self.fx.coin_trade(coin, d["T"], float(d["p"]), float(d["p"]) * float(d["q"]), not d["m"])
            self.judge(coin)

    # Polymarket's book, pushed to us
    def book(self, text, now=None):
        d = (json.loads(text) or {}).get("marketData") or {}
        slug = d.get("marketSlug")
        if not slug:
            return
        now = now or time.time()
        lv = lambda k: [(val(x["px"]), float(x["qty"])) for x in d.get(k) or [] if val(x["px"]) is not None and float(x["qty"]) > 0]
        bids, offers = lv("bids"), lv("offers")
        with self.lock:
            self.state["msgs"] += 1
            self.past.setdefault(slug, {})[d.get("transactTime")] = (sorted(bids), sorted(offers))
            self.sizes = (self.sizes + [len(bids) + len(offers)])[-2000:]
            self.books[slug] = dict(bids=bids, offers=offers, bid=max((p for p, _ in bids), default=None), ask=min((p for p, _ in offers), default=None), at=now)
            try:
                at = datetime.fromisoformat(d["transactTime"].replace("Z", "+00:00").split(".")[0].replace("+00:00", "") + "+00:00").timestamp() + float("0." + (d["transactTime"].split(".")[1].rstrip("Z")[:6] if "." in d["transactTime"] else "0"))
                if 0 < self.end - now < 70:
                    self.state["lag"] = (self.state["lag"] + [round(now - at, 3)])[-400:]
            except (KeyError, ValueError, AttributeError, TypeError):
                pass
            if slug in self.of:
                self.judge(self.of[slug][1], slug)

    def judge(self, coin, only=None):
        """Called on every price change; the lock is already held."""
        now = time.time()
        if self.end is None or not 1.5 < self.end - now <= 61 or now - self.heard > 4 or (not only and now - self.looked.get(coin, 0) < .05):
            return
        self.looked[coin] = now
        for slug in [only] if only else [s for s, (_, c) in self.of.items() if c == coin]:
            k = self.books.get(slug)
            if not (k and k["bid"] and k["ask"]):
                continue
            before = len(self.state["open"])
            self.check({slug: (k["bid"], k["ask"])}, now, self.end)
            if len(self.state["open"]) > before:
                log("signal", self.of[slug][0], self.state["open"][-1]["rule"], coin, self.state["open"][-1]["side"], self.state["open"][-1]["seen"])

    def picky(self, coin, slug, side, bid, ask, chance, now):
        """Five signs, all needed: calm market, our own math 85%+ sure, and none of the three warnings (the odds or the coin
        moved against us over the last two looks, or the edge has been sitting there for two looks already)."""
        fd, sg = self.feeds[coin], 1 if side == "Up" else -1
        s, gap = len(fd.p) - 1, 1 if coin == "btc" else 2             # the past data had a look every 1 s (BTC) or 2 s (others)
        if s < 1900:
            return False
        calm = math.sqrt(.5 * fd.speed(s, 300) ** 2 + .5 * fd.speed(s, 1800) ** 2) <= CALM[coin]
        h = self.hist.get(slug, [])
        one, two = (next((x for x in reversed(h) if now - x[0] >= k * gap - .05), None) for k in (1, 2))
        if two and now - two[0] > 2 * gap + 3:
            two = None
        moved = two and ((bid + ask) / 2 - two[1]) * sg < -.005
        coin_moved = two and 1e4 * math.log(fd.p[s] / two[2]) * sg < -.3
        stale = one and two and one[3] == side == two[3] and one[4] > .02 and two[4] > .02
        return bool(calm and (chance if side == "Up" else 1 - chance) >= .85 and not moved and not coin_moved and not stale)

    def mid_moved(self, coin):
        """The order book moved: look at this coin again, for the "books" version only."""
        now = time.time()
        if self.end is None or not NEW_LEFT <= self.end - now <= 60.5 or now - self.heard > 4 or now - self.looked2.get(coin, 0) < .03:
            return
        self.looked2[coin] = now
        with self.lock:
            for slug in [s for s, (_, c) in self.of.items() if c == coin]:
                self.try_new("books", slug, coin, now, self.end)

    def try_new(self, rule, slug, coin, t, end):
        kind, done = self.of[slug][0], {"futures": self.done3, "books": self.done4, "agree": self.done5}[rule]
        k = self.books.get(slug)
        if slug in self.strike and k and k["bid"] and k["ask"] and (kind, end) not in done:
            n = self.with_futures(slug, kind, coin, t, end, rule == "books")
            if n and (rule != "agree" or n["moved"] * (1 if n["side"] == "Up" else -1) > 0 or n["seen"] > HEAVY):
                done[(kind, end)] = slug
                self.bet(rule, kind, slug, coin, t, end, **n)

    def plain(self, coin, end, strike, price=None):
        """The plain bot's chance as a distance from 50/50, and how much of its doubt is the coin moving (the rest is the feed)."""
        fd, N = self.feeds[coin], b.N
        s = len(fd.p) - 1
        if not fd.gap or s < 1900:
            return None
        left = end - 1 - b.LAG - fd.t0 - s
        known = min(max(N - left, 0), N)
        ex = (sum(fd.p[s + 1 - known:s + 1]) + (N - known) * (price or fd.p[s])) / N + statistics.median(fd.gap)
        var = left - N + N / 3 if left >= N else max(left, 0) * (max(left, 0) / N) ** 2 / 3
        coin_sd = math.sqrt(.5 * fd.speed(s, 300) ** 2 + .5 * fd.speed(s, 1800) ** 2) * fd.p[s] * math.sqrt(max(var, .02))
        sd = math.hypot(coin_sd, (.1 + .17 * math.sqrt(max(left, 0))) * fd.p[s] / 48000)
        return (ex - strike) / sd, coin_sd / sd

    def with_futures(self, slug, kind, coin, t, end, books=False):
        """The futures version's bet for this market right now (books=True: with order book prices), or None."""
        left = end - t
        if coin in NEW_SKIP or kind not in NEW_KINDS or not NEW_LEFT <= left <= 60.5 or self.calm_now.get((coin, end)) is False:
            return None
        k = self.books[slug]
        ask, no = f.fill(k["offers"], 1, STAKE), f.fill([(1 - p, q) for p, q in k["bids"]], 1, STAKE)       # prices with $1 really on offer
        if ask is None or no is None or not 0 < ask - (1 - no) <= (.06 if coin == "btc" else .12) + 1e-9:
            return None
        price = self.fx.middle("spot", coin) if books else None
        if books and price is None:
            return None
        z, r = self.plain(coin, end, self.strike[slug], price), self.fx.read(coin, int(t), left, books)
        if z is None or r is None:
            return None
        if (coin, end) not in self.calm_now:             # calm or wild is decided once, at the start of the last minute
            self.calm_now[(coin, end)] = r[1] < 1
            self.state["looked"] = self.state.get("looked", 0) + 1
            self.state["wild"] = self.state.get("wild", 0) + (r[1] >= 1)
            if r[1] >= 1:
                return None
        ch = b.cdf(z[0] + r[0] * z[1])
        side, edge = edge_now(1 - no, ask, ch, left)
        px = ask if side == "Up" else no
        if edge < NEW_EDGE or not .03 <= px < .97:
            return None
        return dict(side=side, seen=round(px, 4), chance=round(px + fee(px) + edge, 4), edge=round(edge, 4), moved=round(r[0], 3), jumpy=round(r[1], 2))

    def bet(self, rule, kind, slug, coin, t, end, **d):
        s = dict(rule=rule, kind=kind, time_utc=datetime.fromtimestamp(t, timezone.utc).isoformat(timespec="milliseconds"), market=slug, coin=coin, seconds_left=round(end - t), end=end, home=self.home, **d)
        self.state["open"].append(s)
        self.tasks.append(threading.Thread(target=self.follow, args=(s, t), daemon=True))
        self.tasks[-1].start()

    def check(self, quotes, t, end):
        for slug, (bid, ask) in quotes.items():
            kind, coin = self.of.get(slug, (None, None))
            if coin is None or slug not in self.strike:
                continue
            self.try_new("futures", slug, coin, t, end)
            self.try_new("books", slug, coin, t, end)
            self.try_new("agree", slug, coin, t, end)
            if slug in self.done and slug in self.done2:
                continue
            ch, left = self.feeds[coin].chance(end, self.strike[slug]), end - t
            d = decide(bid, ask, ch, left, .06 if coin == "btc" else .12)
            for rule, done in (("all", self.done), ("picky", self.done2)):
                if d and slug not in done and (rule == "all" or self.picky(coin, slug, d[0], bid, ask, ch, t)):
                    done[slug] = 1
                    self.bet(rule, kind, slug, coin, t, end, side=d[0], seen=d[1], chance=round(d[2], 4), edge=round(d[3], 4))
            h = self.hist.setdefault(slug, [])
            if ch is not None and self.feeds[coin].p and 0 < bid < ask < 1 and (not h or t - h[-1][0] >= .5):
                h.append((t, (bid + ask) / 2, self.feeds[coin].p[-1], *edge_now(bid, ask, ch, left)))

    def warm(self, end):
        """Opens the preview connections just before the last minute, like a bot that wants to be quick."""
        slug = next(iter(self.markets(end)))
        for x in self.timers:
            x.preview(slug, "Up", .5)

    def follow(self, s, at):
        w = threading.Thread(target=self.time_it, args=(s, at), daemon=True)
        w.start()
        super().follow(s, at)
        w.join(3)
        self.real_fill(s, at)

    def time_it(self, s, at):
        """One preview at the moment of the bet: how long until the answer, and the exchange's own time for it."""
        x = next((x for x in self.timers if not x.lock.locked()), None) or (self.timers or [None])[0]
        if x is None:
            return
        took, code, a = x.preview(s["market"], s["side"], min(s["seen"] + f.SLIP, .99))
        made = when((a.get("order") or {}).get("createTime"))
        if took is not None and code == 200 and made and abs(made - at) < 3:
            s["answer_ms"], s["landed"] = round(1000 * took), made
        else:
            self.state["no_preview"] = self.state.get("no_preview", 0) + 1

    def real_fill(self, s, at):
        """What was on offer on the exchange when our order would have landed, by the exchange's own clock (0 after = not measured)."""
        landed = s.pop("landed", None)
        if landed is None:
            return
        with self.lock:
            past = list(self.past.get(s["market"], {}).items())
        past = sorted((w, k) for w, k in ((when(x), k) for x, k in past) if w)
        for name, wait in (("real", 0), ("held", HOLD)):
            k = next((k for w, k in reversed(past) if w <= landed + wait), None)
            if k is None:
                continue
            p = f.fill(k[1] if s["side"] == "Up" else [(1 - p, q) for p, q in k[0]], s["seen"] + f.SLIP)
            s[f"price_{name}"], s[f"after_{name}"] = (round(p, 4) if p is not None else None), round(landed + wait - at, 3)

    def levels(self, slug, side):
        with self.lock:
            k = self.books.get(slug) or {}
            return [(p if side == "Up" else 1 - p, q) for p, q in k.get("offers" if side == "Up" else "bids", [])]

    def watch(self, end):
        """One connection per 5-minute market, opened just before its last minute."""
        import websocket
        slugs, got = list(self.markets(end)), 0
        while time.time() < end - 2 and not self.quit:
            w = None
            try:
                w = websocket.create_connection(WS_HOST + WS_PATH, timeout=6, header=sign_in(), **self.proxy())
                w.send(json.dumps({"subscribe": {"requestId": f"w{end}", "subscriptionType": "SUBSCRIPTION_TYPE_MARKET_DATA", "marketSlugs": slugs}}))
                while time.time() < end and not self.quit:
                    try:
                        m = w.recv()
                    except websocket.WebSocketTimeoutException:
                        continue
                    if m:
                        if '"marketData"' in m:
                            got += 1
                        elif got == 0 and "error" in m.lower():
                            self.trouble("stream said: " + m[:160])
                        self.book(m)
            except Exception as e:                               # never print the request: it holds the key id
                self.trouble(f"{type(e).__name__} {getattr(e, 'status_code', '')}".strip())
                time.sleep(2)
            finally:
                if w:
                    w.close()
        self.state["windows"] += 1
        self.state["silent"] += got == 0

    def trouble(self, what):
        self.state["errors"][what] = self.state["errors"].get(what, 0) + 1
        log("stream problem:", what)

    def compare(self, end):
        """Does the stream's best price match the ordinary one?"""
        q = self.quotes([self.slug(c, end) for c in COINS])
        with self.lock:
            for s, (bid, ask) in q.items():
                k = self.books.get(s)
                if k and bid and ask and k["bid"] and k["ask"]:
                    same = abs(k["bid"] - bid) < .011 and abs(k["ask"] - ask) < .011
                    self.state["same" if same else "differ"] += 1

        for c in ("btc", "eth"):                                 # the exact test: same exchange time stamp, same whole book?
            s = self.slug(c, end)
            d = (b.get(f"{b.G}/markets/{s}/book", _=time.time_ns()) or {}).get("marketData") or {}
            time.sleep(.3)                                       # let the stream catch up if the ordinary answer was newer
            lv = lambda k: sorted((val(x["px"]), float(x["qty"])) for x in d.get(k) or [] if float(x["qty"]) > 0)
            with self.lock:
                p = self.past.get(s, {}).get(d.get("transactTime"))
                e = self.state.setdefault("exact", {"same": 0, "differ": 0, "no match": 0})
                e["no match" if p is None else "same" if p == (lv("bids"), lv("offers")) else "differ"] += 1
                if p is not None and p != (lv("bids"), lv("offers")) and len(self.state.setdefault("odd", [])) < 3:
                    self.state["odd"].append(dict(stream=[len(p[0]), len(p[1]), p[0][-2:], p[1][:2]], ordinary=[len(lv("bids")), len(lv("offers")), lv("bids")[-2:], lv("offers")[:2]]))

    def upgrade(self):
        """Bets saved before the picky version or the longer markets existed belong to the plain rule and the 5-minute markets."""
        p = f"{OUT}/fast_bets.csv"
        if os.path.exists(p):
            with open(p, newline="") as h:
                rows = list(csv.DictReader(h))
            if rows and not {"rule", "kind", "moved", "home"} <= set(rows[0]) or rows and "answer_ms" not in rows[0]:
                with open(p, "w", newline="") as h:
                    w = csv.DictWriter(h, COLS, extrasaction="ignore")
                    w.writeheader()
                    w.writerows({"rule": "all", "kind": "5m", **r} for r in rows)
        for r in self.state["open"]:
            r.setdefault("rule", "all")
            r.setdefault("kind", "5m")

    def settle(self):
        f.HERE, keep = OUT, f.HERE
        try:
            super().settle()
        finally:
            f.HERE = keep

    def save(self):
        with open(f"{OUT}/state.json", "w") as h:
            json.dump({**self.state, "updated": int(time.time())}, h)
        rows = []
        if os.path.exists(f"{OUT}/fast_bets.csv"):
            with open(f"{OUT}/fast_bets.csv", newline="") as h:
                rows = list(csv.DictReader(h))
        s = self.state
        out = ["# Last-minute coin bot on the live stream (paper, no orders)", "", f"Since {s['since']}. $1 a bet, full fee."]
        js = dict(updated=int(time.time()), since=s["since"])
        for key, rule, kind, name in (("all", "all", "5m", "Every 3-point edge"), ("picky", "picky", "5m", "Picky: only when five signs line up (since Jan 1, evening)"),
                                      ("m15", "all", "15m", "15-minute markets, every 3-point edge"), ("h1", "all", "1h", "1-hour markets, every 3-point edge"),
                                      ("m15_picky", "picky", "15m", "15-minute markets, picky"), ("h1_picky", "picky", "1h", "1-hour markets, picky"),
                                      ("new5", "futures", "5m", "5-minute markets with futures (since Jan 1, 10:26 PM ET)"), ("new15", "futures", "15m", "15-minute markets with futures (since Jan 1, 10:26 PM ET)"),
                                      ("book5", "books", "5m", "5-minute markets with futures and the live order book (since Jan 2)"), ("book15", "books", "15m", "15-minute markets with futures and the live order book (since Jan 2)"),
                                      ("agree5", "agree", "5m", "5-minute markets, futures agree with the bet (since Jan 2, afternoon)"), ("agree15", "agree", "15m", "15-minute markets, futures agree with the bet (since Jan 2, afternoon)")):
            R = [r for r in rows if r["rule"] == rule and r["kind"] == kind]
            out += ["", f"## {name}", "", f"{len(R)} signals.", "", "| Order reaches the book | Filled | Won | Profit | Return | Range |", "|---|---|---|---|---|---|"]
            k = js if key == "all" else js.setdefault(key, {})
            k.update(signals=len(R), delays={})
            for d in (*DELAYS, *EXTRA):
                g = [r for r in R if r.get(f"profit_{d}") not in ("", None)]
                n, pl = len(g), sum(float(r[f"profit_{d}"]) for r in g)
                k["delays"][str(d)] = dict(bets=n, won=sum(float(r["won"]) for r in g), profit=round(pl, 2))
                if d in EXTRA:
                    k["delays"][d]["tried"] = sum(r.get(f"after_{d}") not in ("", None) for r in R)
                if n:
                    out.append(f"| {d if d in EXTRA else f'{d} s'} | {n} of {k['delays'][d]['tried'] if d in EXTRA else len(R)} | {100 * k['delays'][str(d)]['won'] / n:.0f}% | {pl:+.2f} | {100 * pl / n:+.1f}% | {b.spread([dict(time_utc=r['time_utc'], profit=r[f'profit_{d}']) for r in g])} |")
        out += ["", f"Markets watched: {s['windows']} rounds, {s['silent']} with no stream. {s['msgs']} price updates" + (f", typically {1000 * statistics.median(s['lag']):.0f} ms after the exchange's own time stamp." if s["lag"] else ".")]
        out.append(f"Same best price as the ordinary feed: {s['same']} of {s['same'] + s['differ']} checks.")
        out.append(f"Whole book with the same time stamp: {s.get('exact')}. Price levels per update: {statistics.median(self.sizes) if self.sizes else 0:.0f}. {s.get('odd') or ''}")
        g = [float(r["answer_ms"]) for r in rows if r.get("answer_ms")]
        if g:
            z = [1000 * float(r["after_real"]) for r in rows if r.get("after_real")]
            js["answer_ms"] = dict(n=len(g), typical=round(statistics.median(g)), slow=round(sorted(g)[int(.9 * len(g))]), landed=round(statistics.median(z)) if z else None)
            out.append(f"Preview orders (nothing placed) at each bet: answer in {js['answer_ms']['typical']} ms, 9 of 10 within {js['answer_ms']['slow']} ms; no answer {s.get('no_preview', 0)} times. \"real\" = the offers on the exchange at that moment, \"held\" = 150 ms later.")
        if self.home:
            out.append(f"This machine is {self.home} ms from Virginia, where Polymarket US seems to be (2 ms = next door, 60 ms = West Coast).")
        if self.fx.late:
            out.append(f"Futures prices typically arrive {1000 * statistics.median(self.fx.late):.0f} ms after the trade; stream dropped {self.fx.drops} times. Skipped as wild: {s.get('wild', 0)} of {s.get('looked', 0)} coin looks.")
        if s["errors"]:
            out.append("Problems: " + "; ".join(f"{k} x{v}" for k, v in s["errors"].items()))
        with open(f"{OUT}/STREAM.md", "w") as h:
            h.write("\n".join(out) + "\n")
        with open(f"{OUT}/stream.json", "w") as h:
            json.dump(js, h)
        self.save_at = time.time() + b.SAVE_EVERY
        if not os.environ.get("GIT_SYNC"):
            return
        git = lambda *a: subprocess.run(["git", *a], cwd=OUT, capture_output=True, text=True, timeout=120)
        try:
            git("add", ".")
            git("commit", "-qm", "coin stream (paper): save")
            for _ in range(8):
                if git("push", "-q").returncode == 0:
                    return
                git("pull", "-q", "--rebase")
                time.sleep(random.uniform(1, 5))
        except subprocess.TimeoutExpired:
            pass
        log("could not save to GitHub, will try again")

    def run(self, seconds):
        stop, ready, settled, anchored, compared, w = time.time() + seconds, None, 0, 0, 0, None
        list(self.pool.map(lambda c: self.refill(c, time.time()), COINS))
        threading.Thread(target=self.stream, daemon=True).start()
        self.upgrade()
        threading.Thread(target=self.fx.start, args=(self.proxy(),), daemon=True).start()
        log("started, no orders possible;", {c: len(x.p) for c, x in self.feeds.items()})
        while time.time() < stop and not self.quit:
            now = time.time()
            end = int(now) // WINDOW * WINDOW + WINDOW
            left = end - now
            try:
                if left > 76:
                    if now > settled + 20:
                        self.settle()
                        settled = now
                    if now > self.save_at:
                        self.save()
                    time.sleep(min(1, max(.2, left - 76)))
                elif ready != end:
                    ready = end
                    list(self.pool.map(self.target, self.markets(end)))
                    list(self.pool.map(lambda c: self.refill(c, time.time()), COINS))
                    with self.lock:
                        self.end, self.books, self.past, self.hist, self.of = end, {}, {}, {}, self.markets(end)
                        for d in (self.done, self.done2, self.done3, self.done4, self.done5, self.calm_now, self.strike):
                            for k in list(d)[:-64]:
                                del d[k]
                    w = threading.Thread(target=self.watch, args=(end,), daemon=True)
                    w.start()
                    threading.Thread(target=self.warm, args=(end,), daemon=True).start()
                else:
                    if now > anchored + 2:
                        anchored = now
                        for c in COINS:
                            self.pool.submit(self.feeds[c].settle_feed, now)
                    if now > compared + 7 and 3 < left < 60:
                        compared = now
                        self.pool.submit(self.compare, end)
                    time.sleep(.1)
            except Exception as e:
                log("problem:", type(e).__name__)
                time.sleep(.5)
        if self.quit:                                    # told to stop: there are only seconds left, so save before anything else
            self.save()
        if w:
            w.join(5)
        time.sleep(1.2)
        self.settle()
        self.save()


if __name__ == "__main__":
    x = Stream()
    for g in (signal.SIGTERM, signal.SIGINT):
        signal.signal(g, lambda *_: setattr(x, "quit", True))
    x.run(float(os.environ.get("RUN_SECONDS") or 340 * 60))
