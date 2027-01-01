import base64, json, os, re, time
import bot as b, stream as s

def fresh(mp, tmp):
    mp.setattr(s, "OUT", str(tmp)); mp.setattr(b.Bot, "read", lambda *a: None)        # never start from the real saved state
def msg(slug, bid, ask, qty="50"): return json.dumps({"requestId": "x", "subscriptionType": "SUBSCRIPTION_TYPE_MARKET_DATA", "marketData": {"marketSlug": slug, "bids": [{"px": {"value": str(bid), "currency": "USD"}, "qty": qty}], "offers": [{"px": {"value": str(ask), "currency": "USD"}, "qty": qty}], "transactTime": "2027-01-01T20:00:00.250Z"}})
def test_pushed_book_makes_a_signal_and_is_followed(monkeypatch, tmp_path):
    fresh(monkeypatch, tmp_path); monkeypatch.setattr(s.f, "DELAYS", (0, .05)); x = s.Stream(); x.end = int(time.time()) + 40; slug = x.slug("btc", x.end); x.strike[slug] = 1; x.heard = time.time(); x.feeds["btc"].chance = lambda *a: .97
    x.book(msg(slug, .60, .62)); x.book(msg(slug, .69, .70)); [t.join() for t in x.tasks]
    o = x.state["open"]; assert len(o) == 1 and o[0]["side"] == "Up" and o[0]["seen"] == .62 and o[0]["price_0.05"] is None and x.state["msgs"] == 2
def test_coin_trade_updates_this_second(monkeypatch, tmp_path):
    fresh(monkeypatch, tmp_path); x = s.Stream(); x.feeds["eth"].add([[1000, 0, 0, 0, "5"]]); x.hear(json.dumps({"data": {"e": "aggTrade", "s": "ETHUSDT", "p": "6.5", "T": 2300}})); x.hear(json.dumps({"data": {"e": "aggTrade", "s": "ETHUSDT", "p": "7", "T": 2900}})); assert x.feeds["eth"].p == [5., 7.]
def test_key_only_opens_the_price_stream(monkeypatch):
    monkeypatch.setenv("PM_US_KEY_ID", "id"); monkeypatch.setenv("PM_US_SECRET", base64.b64encode(b"1" * 32).decode()); h = s.sign_in(); assert set(h) == {"X-PM-Access-Key", "X-PM-Timestamp", "X-PM-Signature"}
    src = open(s.__file__).read() + open(s.f.__file__).read() + open(b.__file__).read(); assert ".post(" not in src and "/orders" not in src and "requests.put" not in src and src.count("PM_US_SECRET") == 1 and re.findall(r'WS_PATH = .*"(/v1[^"]*)"', src) == ["/v1/ws/markets"]
