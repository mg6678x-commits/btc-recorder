"""Last-minute coin bot, PAPER ONLY: no keys, and no code that can place an order.

5-minute up/down markets for 8 coins. In the last minute it compares the odds with where the settle price is heading and
takes at most one pretend $1 bet per market, when its edge after the fee is 3 points or more. A bet only counts if the
price (or 1c worse) is still there about a second later, with enough shares on offer in the real order book."""
import csv, json, math, os, random, signal, statistics, subprocess, time
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
G, BN = "https://gateway.polymarket.us/v1", "https://data-api.binance.vision/api/v3/klines"
COINS = "btc eth sol xrp doge bnb zec hype".split()
N, LAG, WINDOW, SAVE_EVERY = 60, 1, 300, 1800
W, W0 = (1.2769, 0.3117, -0.0022, 0.0158, 0.0184), -0.0963      # learned on recorded days up to Dec 31 2026
EDGE, STAKE, FEE = .03, 1.0, .0695
COLS = ["time_utc", "market", "coin", "side", "seconds_left", "seen", "price", "chance", "edge", "shares_there", "status",
        "won", "profit", "size_conf", "profit_conf"]
S = requests.Session()
S.headers["User-Agent"] = "paper bot (no orders)"
S.mount("https://", requests.adapters.HTTPAdapter(pool_maxsize=32))


def log(*a):
    print(f"{datetime.now(timezone.utc):%H:%M:%S}", *a, flush=True)


def get(url, **p):
    try:
        r = S.get(url, params=p, timeout=3)
        return r.json() if r.status_code == 200 else None
    except (requests.RequestException, ValueError):
        return None


def val(x):
    v = x.get("value") if isinstance(x, dict) else x
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


lg = lambda p: math.log(min(max(p, .004), .996) / (1 - min(max(p, .004), .996)))
cdf = lambda z: .5 * (1 + math.erf(z / math.sqrt(2)))
fee = lambda p: FEE * p * (1 - p)


class Feed:
    """A coin's exchange price, one value a second, plus the last few values of the feed the market settles on."""

    def __init__(self, coin):
        self.coin, self.t0, self.p, self.gap = coin, None, [], deque(maxlen=3)

    def add(self, rows):
        for r in rows or []:
            t, c = int(r[0]) // 1000, float(r[4])
            if self.t0 is None:
                self.t0 = t
            k = t - self.t0
            if k < 0:
                continue
            while len(self.p) < k:                       # a missing second keeps the last price
                self.p.append(self.p[-1] if self.p else c)
            if k == len(self.p):
                self.p.append(c)
            else:
                self.p[k] = c
        if len(self.p) > 9000:
            cut = len(self.p) - 5000
            self.p, self.t0 = self.p[cut:], self.t0 + cut

    def history(self, now):
        for a in range(3000, 0, -1000):
            self.add(get(BN, symbol=self.coin.upper() + "USDT", interval="1s", limit=1000, startTime=int(now - a) * 1000))

    def update(self, now):
        behind = int(now) - (self.t0 + len(self.p)) if self.t0 is not None else 3000
        if behind > 900:
            self.t0, self.p = None, []
            return self.history(now)
        self.add(get(BN, symbol=self.coin.upper() + "USDT", interval="1s", limit=min(1000, behind + 4)))

    def settle_feed(self, now):
        d = get(f"{G}/asset-prices/history", assets=f"crypto:{self.coin}", **{"from": int(now) - 8}, bucket="ASSET_PRICE_BUCKET_1S")
        try:
            c = [c for c in d["series"][0]["candles"] if int(c.get("tickCount", 0)) > 0][-1]
            self.anchor(float(c["close"]), int(c["timestamp"]))
        except (TypeError, KeyError, IndexError, ValueError):
            pass

    def anchor(self, price, t):
        e = t - LAG - self.t0 if self.t0 is not None else -1
        if N <= e < len(self.p):
            self.gap.append(price - sum(self.p[e + 1 - N:e + 1]) / N)

    def speed(self, s, w):
        x = [(math.log(self.p[i + 10]) - math.log(self.p[i])) ** 2 for i in range(s - 10 - w, s - 10)]
        return math.sqrt(sum(x) / w / 10)

    def chance(self, end, strike, s=None):
        """Chance that the average over the last minute ends at or above the price to beat, from seconds that are over."""
        if s is None:
            s = len(self.p) - 1
        if not self.gap or s < 1900:
            return None
        last = end - 1 - LAG - self.t0
        left = last - s
        known = min(max(N - left, 0), N)
        ex = (sum(self.p[s + 1 - known:s + 1]) + (N - known) * self.p[s]) / N + statistics.median(self.gap)
        sg = math.sqrt(.5 * self.speed(s, 300) ** 2 + .5 * self.speed(s, 1800) ** 2)
        var = left - N + N / 3 if left >= N else max(left, 0) * (max(left, 0) / N) ** 2 / 3
        sd = sg * self.p[s] * math.sqrt(max(var, .02))
        sd = math.sqrt(sd ** 2 + ((.1 + .17 * math.sqrt(max(left, 0))) * self.p[s] / 48000) ** 2)
        return cdf((ex - strike) / sd)


def decide(bid, ask, chance, left, widest):
    """(side, price, our chance, edge) or None."""
    if None in (bid, ask, chance) or not (bid > 0 and ask < 1 and 0 < ask - bid <= widest + 1e-9 and 3 <= left <= 60):
        return None
    L = lg((bid + ask) / 2)
    g = min(3, max(-3, lg(min(max(chance, .01), .99)) - L))
    z = W0 + sum(a * b for a, b in zip(W, (L, g, g * (left < 30), g * (left < 15), g * (abs(L) < 1))))
    q = 1 / (1 + math.exp(-z))
    up, dn = q - ask - fee(ask), bid - q - fee(1 - bid)
    side, px, p, e = ("Up", ask, q, up) if up >= dn else ("Down", 1 - bid, 1 - q, dn)
    return (side, round(px, 4), p, e) if e > EDGE and .03 <= px < .97 else None


class Bot:
    def __init__(self):
        self.state = self.read("state.json") or {"since": datetime.now(timezone.utc).isoformat(timespec="minutes"), "open": [],
                                                 "looks": 0, "missed": 0, "markets": 0}
        self.feeds, self.strike, self.done, self.wait, self.quit = {}, {}, {}, {}, False
        self.pool, self.save_at, self.settle_at = ThreadPoolExecutor(24), time.time() + SAVE_EVERY, 0

    def read(self, name):
        try:
            with open(f"{HERE}/{name}") as f:
                return json.load(f)
        except (FileNotFoundError, ValueError):
            return None

    def slug(self, coin, end):
        pre = "cpc-btc" if coin == "btc" else f"cpc{coin}-{coin}"
        return f"{pre}-updown-5m-{datetime.fromtimestamp(end - WINDOW, timezone.utc):%Y-%m-%d-%H%Mz}"

    def quotes(self, slugs):
        d = get(f"{G}/markets", slug=slugs, limit=100, _=time.time_ns())
        return {m["slug"]: (val(m.get("bestBidQuote")), val(m.get("bestAskQuote"))) for m in (d or {}).get("markets", [])}

    def target(self, slug):
        if slug not in self.strike:
            d = get(f"{G}/market/slug/{slug}", t=time.time_ns())
            try:
                v = val(d["market"]["assetPriceTerms"].get("priceToBeat"))
            except (TypeError, KeyError):
                v = None
            if v:
                self.strike[slug] = v
        return self.strike.get(slug)

    def there(self, slug, side, limit):
        """Shares really on offer at our limit or better."""
        d = (get(f"{G}/markets/{slug}/book", _=time.time_ns()) or {}).get("marketData") or {}
        lv = [(val(x["px"]), float(x["qty"])) for x in d.get("offers" if side == "Up" else "bids") or []]
        return sum(q for p, q in lv if (p if side == "Up" else 1 - p) <= limit + 1e-9)

    def look(self, now, end, n):
        slugs = {c: self.slug(c, end) for c in COINS}
        jobs = [self.pool.submit(self.feeds[c].update, now) for c in COINS]
        if n % 2 == 0:
            jobs += [self.pool.submit(self.feeds[c].settle_feed, now) for c in COINS]
        q = self.pool.submit(self.quotes, list(slugs.values()))
        for j in jobs:
            j.result()
        quotes, t = q.result(), time.time()
        self.state["looks"] += 1
        self.state["missed"] += not quotes
        for c, slug in slugs.items():
            if slug not in quotes:
                continue
            bid, ask = quotes[slug]
            if slug in self.wait:                        # seen a second ago: can it still be bought?
                b = self.wait[slug]
                if t - b["at"] < .8:
                    continue
                del self.wait[slug]
                px = ask if b["side"] == "Up" else None if bid is None else 1 - bid
                ok = px is not None and 0 < px < .99 and px <= b["seen"] + .0101
                if ok:
                    b["shares_there"] = round(self.there(slug, b["side"], b["seen"] + .01), 2)
                    ok = b["shares_there"] >= STAKE / px
                b.update(price=round(px, 4) if px is not None else None, status="bought" if ok else "gone")
                self.state["open"].append(b)
                log(b["status"], c, b["side"], b["seen"], "->", b["price"], f"chance {b['chance']:.2f} edge {b['edge']:.3f} {b['seconds_left']}s left")
                continue
            if slug in self.done or slug not in self.strike:
                continue
            f, left = self.feeds[c], end - t
            d = decide(bid, ask, f.chance(end, self.strike[slug]), left, .06 if c == "btc" else .12)
            if d:
                self.done[slug] = 1
                self.wait[slug] = dict(time_utc=datetime.fromtimestamp(t, timezone.utc).isoformat(timespec="seconds"), market=slug, coin=c,
                                       side=d[0], seconds_left=round(left), seen=d[1], chance=round(d[2], 4), edge=round(d[3], 4), at=t, end=end)

    def settle(self):
        keep, res = [], {}
        for b in self.state["open"]:
            if time.time() < b["end"] + 15:
                keep.append(b)
                continue
            if b["market"] not in res:
                res[b["market"]] = val((get(f"{G}/markets/{b['market']}/settlement") or {}).get("settlement"))
            v = res[b["market"]]
            if v is None:
                keep.append(b)
                continue
            b["won"] = v if b["side"] == "Up" else 1 - v
            if b["status"] == "bought":
                p = b["price"]
                per = (b["won"] - p - fee(p)) / p
                size = min(3, max(.25, STAKE * ((b["chance"] - p - fee(p)) / (1 - p)) / .33))  # about $1 on average
                b.update(profit=round(per * STAKE, 4), size_conf=round(size, 2), profit_conf=round(per * size, 4))
            path = f"{HERE}/bets.csv"
            new = not os.path.exists(path)
            with open(path, "a", newline="") as h:
                w = csv.DictWriter(h, COLS, extrasaction="ignore")
                if new:
                    w.writeheader()
                w.writerow(b)
        self.state["open"] = keep

    def report(self):
        rows = []
        if os.path.exists(f"{HERE}/bets.csv"):
            with open(f"{HERE}/bets.csv", newline="") as f:
                rows = list(csv.DictReader(f))
        B = [r for r in rows if r["status"] == "bought"]
        out = ["# Last-minute coin bot (paper, no orders)", "", f"Since {self.state['since']}. $1 a bet, full fee. {len(rows)} signals, {len(B)} could be bought.", "",
               "| Coin | Bets | Won | Avg price | Profit | Return | Range |", "|---|---|---|---|---|---|---|"]
        for c in ["all"] + COINS:
            g = [r for r in B if c in ("all", r["coin"])]
            if g:
                n, pl = len(g), sum(float(r["profit"]) for r in g)
                out.append(f"| {c} | {n} | {100 * sum(float(r['won']) for r in g) / n:.0f}% | {sum(float(r['price']) for r in g) / n:.2f} | {pl:+.2f} | {100 * pl / n:+.1f}% | {spread(g)} |")
        if B:
            s = sum(float(r["size_conf"]) for r in B)
            out += ["", f"Same bets sized by confidence: {sum(float(r['profit_conf']) for r in B):+.2f} on ${s:.0f} ({100 * sum(float(r['profit_conf']) for r in B) / s:+.1f}%)."]
            g = [r for r in rows if r["status"] == "gone"]
            out.append(f"Signals gone a second later: {len(g)}; {100 * sum(float(r['won']) for r in g) / max(1, len(g)):.0f}% of those won.")
        out.append(f"\nLooks with no answer: {100 * self.state['missed'] / max(1, self.state['looks']):.1f}%.")
        with open(f"{HERE}/SCOREBOARD.md", "w") as f:
            f.write("\n".join(out) + "\n")
        keep = ("time_utc", "coin", "side", "price", "won", "profit", "chance")
        with open(f"{HERE}/app.json", "w") as f:
            json.dump(dict(updated=int(time.time()), since=self.state["since"], signals=len(rows), bets=len(B), won=sum(float(r["won"]) for r in B),
                           profit=round(sum(float(r["profit"]) for r in B), 2), staked=round(STAKE * len(B), 2), range=spread(B),
                           conf=round(sum(float(r["profit_conf"]) for r in B), 2), conf_staked=round(sum(float(r["size_conf"]) for r in B), 2),
                           fills=[{k: r[k] for k in keep} for r in B[-1500:]],
                           open=[{k: b.get(k) for k in keep} for b in self.state["open"] if b["status"] == "bought"]), f)

    def save(self):
        with open(f"{HERE}/state.json", "w") as f:
            json.dump({**self.state, "updated": int(time.time())}, f)
        self.report()
        self.save_at = time.time() + SAVE_EVERY
        if not os.environ.get("GIT_SYNC"):
            return
        git = lambda *a: subprocess.run(["git", *a], cwd=HERE, capture_output=True, text=True, timeout=120)
        try:
            git("add", ".")
            git("commit", "-qm", "last60 paper bot: save")
            for _ in range(8):
                if git("push", "-q").returncode == 0:
                    return
                git("pull", "-q", "--rebase")
                time.sleep(random.uniform(1, 5))
        except subprocess.TimeoutExpired:
            pass
        log("could not save to GitHub, will try again")

    def run(self, seconds):
        stop, n, prepared = time.time() + seconds, 0, None
        self.feeds = {c: Feed(c) for c in COINS}
        list(self.pool.map(lambda c: self.feeds[c].history(time.time()), COINS))
        log("started, no orders possible;", {c: len(f.p) for c, f in self.feeds.items()})
        while time.time() < stop and not self.quit:
            now = time.time()
            end = int(now) // WINDOW * WINDOW + WINDOW
            left = end - now
            try:
                if left > 72:                            # quiet part: settle, save, wait
                    if now > self.settle_at:
                        self.settle()
                        self.settle_at = now + 20
                    if now > self.save_at:
                        self.save()
                    time.sleep(min(5, max(.2, left - 72)))
                    continue
                if prepared != end:                      # once per window, just before the last minute
                    prepared = end
                    list(self.pool.map(lambda c: self.target(self.slug(c, end)), COINS))
                    list(self.pool.map(lambda c: self.feeds[c].update(time.time()), COINS))
                    self.state["markets"] += len(COINS)
                    for d in (self.done, self.strike):
                        for k in list(d)[:-64]:
                            del d[k]
                    continue
                if left > 1.5:
                    self.look(now, end, n)
                    n += 1
            except Exception as e:  # one bad answer must not end the test
                log("problem:", repr(e)[:200])
            time.sleep(max(.05, 1 - (time.time() - now)))
        self.settle()
        self.save()


def spread(rows):
    g = {}
    for r in rows:
        g.setdefault(r["time_utc"][:13], []).append(float(r["profit"]))
    if len(g) < 12:
        return "too few yet"
    g, rnd, z = list(g.values()), random.Random(1), []
    for _ in range(500):
        s = [rnd.choice(g) for _ in g]
        z.append(100 * sum(map(sum, s)) / sum(map(len, s)))
    z.sort()
    return f"{z[25]:+.0f}% to {z[474]:+.0f}%"



if __name__ == "__main__":
    bot = Bot()
    for sig in (signal.SIGTERM, signal.SIGINT):
        signal.signal(sig, lambda *a: setattr(bot, "quit", True))
    bot.run(float(os.environ.get("RUN_SECONDS", 330 * 60)))
