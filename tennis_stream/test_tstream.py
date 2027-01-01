import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tstream as T


def bot(tmp_path, long=True):
    b = T.Bot(str(tmp_path))
    b.ordinary = lambda s: None
    b.M["utr-x"] = dict(slug="utr-x", home="Moe, Kaya", away="Putilina, Anna", us=dict(slug="aec-x"), long=long, prior=.5, tour="women", level="UTR", z=None, at=0, pts="", srv="", over=False)
    b.by_us["aec-x"] = "utr-x"
    b.alive = b.scores_at = time.time()
    return b


def book(bid, ask, q=50, state="MARKET_STATE_OPEN"):
    px = lambda v: {"value": str(v), "currency": "USD"}
    return json.dumps({"marketData": {"marketSlug": "aec-x", "state": state, "transactTime": "2027-01-01T21:00:00.5Z", "bids": [{"px": px(bid), "qty": str(q)}], "offers": [{"px": px(ask), "qty": str(q)}]}})


score = lambda s, **k: dict(leagueAbbreviation="utr", slug="utr-x", live=True, ended=False, score=s, **k)
sigs = lambda b: [k.split("|")[0] for k in b.state["done"]]


def test_bets_on_the_player_who_is_ahead(tmp_path):
    b = bot(tmp_path)
    b.on_book(book(.58, .60))
    b.on_score(score("6-3, 1-0"))                 # first score we see: not a game that just ended
    assert sorted(set(sigs(b)) - {"points", "calm"}) == ["any", "own"]
    b.on_score(score("6-3, 2-0"))
    assert sorted(sigs(b)) == ["any", "fresh", "own"]


def test_other_side_when_home_is_second_on_us(tmp_path):
    b = bot(tmp_path, long=False)
    b.on_book(book(.40, .42))                     # second player costs 1 - .40
    assert b.side(b.M["utr-x"], True)[:2] == (.58, .60)
    b.on_score(score("6-3, 1-0"))
    assert sorted(set(sigs(b)) - {"points", "calm"}) == ["any", "own"]


def test_no_bet_when_price_is_fair_closed_or_wide(tmp_path):
    for k in (book(.91, .93), book(.58, .60, state="MARKET_STATE_SUSPENDED"), book(.40, .60)):
        b = bot(tmp_path)
        b.on_book(k)
        b.on_score(score("6-3, 1-0"))
        assert sigs(b) == []


def test_no_bet_on_old_prices(tmp_path):
    b = bot(tmp_path)
    b.on_book(book(.58, .60))
    b.alive = time.time() - 60
    b.on_score(score("6-3, 1-0"))
    assert sigs(b) == []


def test_cost_and_profit(tmp_path, monkeypatch):
    assert T.cost([(.60, 1), (.61, 50)], .6101) > .60 and T.cost([(.60, 1), (.70, 50)], .6101) is None and T.cost([], .6) is None
    b = bot(tmp_path)
    s = dict(rule="any", time_utc="2027-01-01T00:00:00+00:00", us_slug="aec-x", side="short", score="6-3 1-0", level="UTR", seen=.6, chance=.7, **{"price_0.2": .6, "price_1": None, "price_5": "cut", "price_60": .5})
    b.state["open"].append(s)
    monkeypatch.setattr(T, "get", lambda *a, **k: {"settlement": 0})
    b.settle()
    assert b.state["open"] == [] and abs(s["profit_0.2"] - (1 - .6 - T.fee(.6)) / .6) < 1e-4 and s["profit_1"] is None and s["profit_5"] is None
    text, d = b.report()
    assert d["any"]["delays"]["0.2"]["bets"] == 1 and d["any"]["delays"]["1"]["away"] == 1 and d["any"]["delays"]["5"] == dict(bets=0, away=0, won=0, profit=0, conf=0, conf_staked=0)


def test_names_scores_levels():
    assert T.same_match(("Anna Putilina", "Kaya Moe"), "Moe, Kaya", "Putilina, Anna") is False
    assert T.same_match(("Anna Putilina", "Kaya Moe"), "Moe, Kaya", "Smith, Jo") is None
    assert T.same_match(("Anna Siskova", "Anna-Lena Friedsam"), "Anna-Lena Friedsam", "Anna Siskova") is False
    assert T.parse("7-6(7-4), 2-1") == [(7, 6), (2, 1)] and T.parse("2-1") is None and T.parse("3-1") == [(3, 1)]
    assert T.level_of("itfwo-a-b", "Pune Open ITF Womens W35 Tennis Tournament") == "W35" and T.level_of("utr-a-b", "UTR Nashville W01") == "UTR"
    assert T.tour_of("utr-a", "UTR Nashville W01") == "women" and T.tour_of("itf-a", "M25 Bali") == "men"


def test_points_and_server():
    import numpy as np
    p = np.array([.6]); g = lambda a, b: float(T.game_from(a, b, p)[0])
    assert abs(g(0, 0) - float(T.Model(.6, .05).ha[40])) < 1e-6 and g(3, 0) > g(2, 1) > g(0, 0) > g(0, 3) and g(4, 3) > g(3, 3) > g(3, 4)
    f = lambda pts, srv, z=((6, 3), (2, 2)): T.with_points("men", .5, list(z), pts, srv)
    assert f("40-0", "home") > f("0-0", "home") > f("0-40", "home") and f("0-0", "home") > 0 and f("0-40", "away") < f("0-0", "away") < f("40-0", "away")
    assert abs((f("0-0", "home") + f("0-0", "away")) / 2 - T.chance("men", .5, [(6, 3), (2, 2)])) < .01       # not knowing who serves = the plain model
    swap = T.with_points("men", .5, [(3, 6), (2, 2)], "0-40", "away"); assert abs(f("40-0", "home") - (1 - swap)) < 1e-6    # same from the other side
    assert f("7-3", "home") is None and f("", "home") is None and f("0-0", "") is None and f("0-0", "home", ((6, 3), (6, 6))) is None


def test_points_rule_looks_when_a_point_is_played(tmp_path):
    b = bot(tmp_path)
    tn = lambda h, a, sv: dict(liveState=dict(tennis=dict(homePoints=h, awayPoints=a, serving=sv)))
    b.on_book(book(.83, .85))
    b.on_score(score("6-3, 2-2", **tn("0", "40", "home"))); assert "points" not in sigs(b)
    b.on_score(score("6-3, 2-2", **tn("40", "0", "home")))
    b.on_book(book(.70, .72)); assert "points" in sigs(b)


def test_calm_waits_and_starts_over(tmp_path):
    b = bot(tmp_path); m = b.M["utr-x"]; go = lambda t: b.judge(m, t, False); now = time.time()
    b.alive = b.scores_at = now + 100
    b.on_book(book(.58, .60), now); m["z"] = [(6, 3), (1, 0)]
    go(now); go(now + 19); assert "calm" not in sigs(b)
    b.on_book(book(.55, .57), now + 19.5); go(now + 21); assert "calm" not in sigs(b)            # the price fell 3c: wait again
    m["z"] = [(6, 3), (1, 1)]; go(now + 30); go(now + 49); assert "calm" not in sigs(b)           # a new game: wait again
    go(now + 51); assert "calm" in sigs(b)


def test_points_from_the_page(tmp_path):
    b = bot(tmp_path, long=False); m = b.M["utr-x"]
    b.on_score(score("6-3, 2-2", liveState=dict(tennis=dict(homePoints=None, awayPoints=None, serving="home"))))
    assert m["blank"] and m["pts"] == ""
    b.on_page("utr-x", "3-6, 2-2:15-40", {}); assert m["pts"] == "40-15"                           # the page lists the other player first
    b.on_page("utr-x", "3-6, 2-3:0-15", {}); assert m["pts"] == ""                                 # page already at the next game
    b.on_score(score("6-3, 3-2", liveState=dict(tennis=dict(homePoints=None, awayPoints=None, serving="away")))); assert m["pts"] == "0-0"
