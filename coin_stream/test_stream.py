import base64, json, os, re, time
import bot as b, stream as s

def fresh(mp, tmp):
    mp.setattr(s, "OUT", str(tmp)); mp.setattr(b.Bot, "read", lambda *a: None)        # never start from the real saved state
def msg(slug, bid, ask, qty="50"): return json.dumps({"requestId": "x", "subscriptionType": "SUBSCRIPTION_TYPE_MARKET_DATA", "marketData": {"marketSlug": slug, "bids": [{"px": {"value": str(bid), "currency": "USD"}, "qty": qty}], "offers": [{"px": {"value": str(ask), "currency": "USD"}, "qty": qty}], "transactTime": "2027-01-01T20:00:00.250Z"}})
def test_pushed_book_makes_a_signal_and_is_followed(monkeypatch, tmp_path):
    fresh(monkeypatch, tmp_path); monkeypatch.setattr(s.f, "DELAYS", (0, .05)); x = s.Stream(); x.end = int(time.time()) + 40; slug = x.slug("btc", x.end); x.of = {slug: ("5m", "btc")}; x.strike[slug] = 1; x.heard = time.time(); x.feeds["btc"].chance = lambda *a: .97
    x.book(msg(slug, .60, .62)); x.book(msg(slug, .69, .70)); [t.join() for t in x.tasks]
    o = x.state["open"]; assert len(o) == 1 and o[0]["side"] == "Up" and o[0]["seen"] == .62 and o[0]["price_0.05"] is None and x.state["msgs"] == 2
def test_coin_trade_updates_this_second(monkeypatch, tmp_path):
    fresh(monkeypatch, tmp_path); x = s.Stream(); x.feeds["eth"].add([[1000, 0, 0, 0, "5"]]); x.hear(json.dumps({"data": {"e": "aggTrade", "s": "ETHUSDT", "p": "6.5", "T": 2300}})); x.hear(json.dumps({"data": {"e": "aggTrade", "s": "ETHUSDT", "p": "7", "T": 2900}})); assert x.feeds["eth"].p == [5., 7.]
def test_key_only_opens_the_price_stream(monkeypatch):
    monkeypatch.setenv("PM_US_KEY_ID", "id"); monkeypatch.setenv("PM_US_SECRET", base64.b64encode(b"1" * 32).decode()); h = s.sign_in(); assert set(h) == {"X-PM-Access-Key", "X-PM-Timestamp", "X-PM-Signature"}
    src = open(s.__file__).read() + open(s.f.__file__).read() + open(b.__file__).read(); assert ".post(" not in src and "/orders" not in src and "requests.put" not in src and src.count("PM_US_SECRET") == 1 and re.findall(r'WS_PATH = .*"(/v1[^"]*)"', src) == ["/v1/ws/markets"]
def test_picky_needs_all_five_signs(monkeypatch, tmp_path):
    fresh(monkeypatch, tmp_path); x = s.Stream(); k = x.feeds["btc"]; k.p = [100.] * 3000; now = 1000.; go = lambda ch=.9, side="Up", bid=.70, ask=.72: x.picky("btc", "m", side, bid, ask, ch, now)
    assert go() and not go(ch=.84) and go(ch=.1, side="Down", bid=.28, ask=.30)
    x.hist["m"] = [(998., .71, 100., "Up", .01), (999., .71, 100., "Up", .04)]; assert go()
    x.hist["m"] = [(998., .71, 100., "Up", .03), (999., .71, 100., "Up", .04)]; assert not go()                   # edge has been sitting there
    x.hist["m"] = [(998., .73, 100., "Up", .01), (999., .71, 100., "Up", .0)]; assert not go()                     # odds fell on us
    x.hist["m"] = [(998., .71, 100.01, "Up", .01), (999., .71, 100., "Up", .0)]; assert not go()                   # coin fell on us
    x.hist["m"] = []; k.speed = lambda *a: 1.; assert not go()                                                    # wild market
def test_edge_now_matches_decide():
    for ch in (.2, .6, .97):
        d, e = b.decide(.60, .62, ch, 40, .06), s.edge_now(.60, .62, ch, 40); assert d is None and e[1] <= b.EDGE or d[0] == e[0] and abs(d[3] - e[1]) < 1e-9
def test_old_bets_are_kept_as_plain_rule(monkeypatch, tmp_path):
    fresh(monkeypatch, tmp_path); old = [c for c in s.COLS if c not in ("rule", "kind")]; open(tmp_path / "fast_bets.csv", "w").write(",".join(old) + "\n" + ",".join(["1"] * len(old)) + "\n"); x = s.Stream(); x.upgrade(); x.save()
    j = json.load(open(tmp_path / "stream.json")); assert j["signals"] == 1 and j["picky"]["signals"] == 0 and j["delays"]["0.1"]["bets"] == 1
def test_longer_markets_join_when_they_end(monkeypatch, tmp_path):
    fresh(monkeypatch, tmp_path); x = s.Stream(); hour = 1798844400 - 1798844400 % 3600; m = x.markets(hour); assert len(m) == 20 and [len(x.markets(hour + k * 300)) for k in (1, 2, 3)] == [8, 8, 16]
    assert x.slug_of("15m", "btc", 1798842600) == "cpc-btc-updown-15m-2027-01-01-2215z" and x.slug_of("1h", "xrp", 1798844400) == "cpcxrp-xrp-updown-1h-2027-01-01-2200z" and x.slug_of("5m", "sol", 1798842600) == x.slug("sol", 1798842600)
    x.end = int(time.time()) + 40; x.of = {"a": ("5m", "sol"), "b": ("15m", "sol")}; x.strike.update(a=1, b=1); x.heard = time.time(); x.feeds["sol"].chance = lambda *a: .97; monkeypatch.setattr(s.f, "DELAYS", (0,))
    x.books["b"] = dict(bids=[(.60, 50)], offers=[(.62, 50)], bid=.60, ask=.62, at=time.time()); x.judge("sol"); [q.join() for q in x.tasks]; assert [(o["kind"], o["market"]) for o in x.state["open"] if o["rule"] == "all"] == [("15m", "b")]
