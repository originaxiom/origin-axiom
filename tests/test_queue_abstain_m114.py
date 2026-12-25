"""2026-12-02 (main's M114; the framework's thin path; register row P-885): an abstention routes itself.

On 2026-12-02 V1 abstained under D8 from about twenty cards, each reason in its status line, and main routed each to the
substitute by hand in queue/ROUTES.json after checking route_problems: every one passed, and each waited on main. A
banking seat that abstains now writes relays/claims/banking/ABSTAIN_<card>.json on its banking branch, {card, seat, why}.
The round routes a card at banking that main's file does not name to the substitute queue/BANKING_SEATS.json names, as a
route of main's would be, where route_problems finds nothing; the card's history keeps the route, so the round, the
landing and the listener read it alike. Otherwise the report lists the abstention for main, with the problem. Main's
route wins; a card main's file names twice is routed by neither; two abstentions on one card leave it to main."""
import hashlib
import importlib.util
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


BT = _load("banking_tests_for_m114", "tests/test_queue_banking.py")
SR = _load("small_record_for_test_queue_abstain_m114", "tests/queue_small_record.py")
IN, BK, PT, T = BT.IN, BT.IN.BK, BT.PT, BT.T
LS = _load("listen_for_m114", "scripts/seats/listen.py")
SEATS = BT.SEATS
SUB = {"code": "fam6-v1-high-01", "branch": "seat/v3"}
WHY = "my own B1919 is the card's premise, so I abstain under D8"


def _abstain(repo, g, cid, v, why=WHY, d=None):
    s = SEATS[v]
    BT._put(repo, g, s["branch"], {BK.abstain_path(cid): json.dumps(
        d if d is not None else {"card": cid, "seat": s["code"], "why": why}, indent=1)})


def _setup(tmp_path, abstainers=("V1",), sub=SUB, routes=(), history=None):
    """a card at banking, the abstentions on the seats' branches, the substitute in queue/BANKING_SEATS.json"""
    repo, q, cid, g, seats = BT._at_banking(tmp_path)
    if history:
        cards, log = IN.read_queue_dir(q)
        history(cards[cid])
        IN.write(q, cards, log, {})
    seats.write_text(json.dumps(dict(SEATS, **({"substitute": sub} if sub else {}))), encoding="utf-8")
    for v in abstainers:
        _abstain(repo, g, cid, v)
    rf = tmp_path / "ROUTES.json"
    rf.write_text(json.dumps({"note": "n", "routes": [dict(r, card=cid) for r in routes]}))
    return repo, q, cid, g, seats, rf


def _refs(sub=SUB):
    return [("a", "origin/seat/a")] + [(v, "origin/" + s["branch"]) for v, s in SEATS.items()] + (
        [("S", "origin/" + sub["branch"])] if sub else [])


def _round(repo, q, seats, rf, at, sub=SUB):
    out = IN.round_(q, root=repo, record_root=SR.record(), refs=_refs(sub), codes=PT.CODES, at=at, limit=60, allow_static=True, seats_file=seats,
                    routes_file=rf)
    IN.write(q, out[0], out[1], out[2])
    return out


def test_an_abstention_routes_the_card_to_the_substitute_and_it_banks(tmp_path):
    """point 2: V1's abstention, sighted on its branch; the round routes the card to the substitute, its history and the
    report saying so with the abstention's why; the substitute and V2 bank it; the listener asks the substitute"""
    repo, q, cid, g, seats, rf = _setup(tmp_path)
    cards, log, _, report, status = _round(repo, q, seats, rf, "2026-11-26T14:00:00Z")
    rec = cards[cid]
    assert status == 0 and "%s routed by V1's abstention to %s on %s, in its place (%s)" % (cid, SUB["code"],
                                                                                         SUB["branch"], WHY) in report, report
    last = rec["history"][-1]
    assert rec["status"] == "AT_BANKING" and last["status"] == "AT_BANKING" and last["by"] == "runner"
    assert last["note"] == "routed by an abstention: V1 is %s on %s in place of %s, which abstains (%s on %s): %s" % (
        SUB["code"], SUB["branch"], SEATS["V1"]["code"], BK.abstain_path(cid), SEATS["V1"]["branch"], WHY)
    assert BK.abstention_route(rec) == {"card": cid, "replaces": "V1", "code": SUB["code"], "branch": SUB["branch"],
                                        "why": "V1 abstains: " + WHY}
    assert IN.QS.queue_problems({k: json.dumps(v) for k, v in cards.items()}) == []
    assert any(e["what"] == "abstain" and e["branch"] == SEATS["V1"]["branch"] and e["path"] == BK.abstain_path(cid)
               for e in (json.loads(l) for l in log.splitlines() if l.strip()))
    # the listener: the substitute is asked, the seat that abstained is not
    banking, routes = LS.round_banking(json.dumps(SEATS), json.dumps({"note": "n", "routes": []}), cards, lambda c: "")
    assert routes[cid]["code"] == SUB["code"]
    assert any(k.startswith("banking:" + cid) for k in LS.queue_asks(cards, [], SUB["code"], banking, routes))
    assert not any(k.startswith("banking:" + cid) for k in LS.queue_asks(cards, [], SEATS["V1"]["code"], banking, routes))
    # the substitute and V2 seal, then open: the card banks, the route read back from its history
    commit = rec["commit"]
    files = {}
    for v, s in (("V1", SUB), ("V2", SEATS["V2"])):
        files[v] = BT._verdict(cid, commit, s["code"], "ACCEPT")
        BT._put(repo, g, s["branch"], {BK.paths(cid)["seal"]: hashlib.sha256(files[v]).hexdigest() + "\n",
                                       "bank/own.py": BT.OWN, BK.paths(cid)["expect"]: "I expect twelve classes.\n"})
    _round(repo, q, seats, rf, "2026-11-26T15:00:00Z")
    for v, s in (("V1", SUB), ("V2", SEATS["V2"])):
        BT._put(repo, g, s["branch"], {BK.paths(cid)["verdict"]: files[v]})
    cards, _, att, report, _ = _round(repo, q, seats, rf, "2026-11-26T18:00:00Z")
    assert cards[cid]["status"] == "VERIFIED", report
    assert any("V1 is %s on %s in place of" % (SUB["code"], SUB["branch"]) in r for r in report), report
    # once routed, the abstention is not routed again
    assert sum(1 for e in cards[cid]["history"] if BK.ABSTAINED.match(e["note"])) == 1


def test_an_abstention_is_refused_for_each_of_route_problems_reasons_and_left_for_main(tmp_path, monkeypatch):
    """point 2: the substitute produced the card, peered it, is named by its premises, or is the other banking seat; or
    there is no substitute: the card is not routed, and the report lists the abstention for main with the problem"""
    peered = ("its substitute peered the card",
              lambda rec: rec["history"].insert(-1, {"at": "2026-11-26T13:20:00Z", "status": "PEERED", "by": "runner",
                                                     "note": "the peer note on %s at abcdef123: reproduced" % SUB["branch"]}))
    cases = [("produced the card", {"code": "fam2-v5-high-01", "branch": "seat/v3"}, None),
             ("peered the card", SUB, peered[1]),
             ("built on its substitute's work", SUB, "premises"),
             ("is the other banking seat", SEATS["V2"], None),
             ("names no substitute", None, None)]
    for i, (words, sub, extra) in enumerate(cases):
        if extra == "premises":
            text = T._card("a count that holds", "good", premises="B335, and %s's lemma" % SUB["code"])
            monkeypatch.setattr(IN, "_card_text", lambda root, rec: text)
        else:
            monkeypatch.undo()
        repo, q, cid, g, seats, rf = _setup(tmp_path / str(i), sub=sub, history=extra if callable(extra) else None)
        cards, _, _, report, _ = _round(repo, q, seats, rf, "2026-11-26T14:00:00Z", sub=sub)
        assert not any(BK.ABSTAINED.match(e["note"]) for e in cards[cid]["history"]), (words, report)
        assert any(r.startswith("%s: V1 abstains (%s)" % (cid, WHY)) and words in r and r.endswith("for main")
                   for r in report), (words, report)
    monkeypatch.undo()


def test_mains_route_outranks_an_abstention_and_a_card_routed_twice_is_routed_by_neither(tmp_path):
    """point 3: a route main writes wins, whether written before the abstention or after its route was made; a card main's
    file names twice is routed by neither, the abstention's route included"""
    other = {"replaces": "V1", "code": "fam7-v1-high-01", "branch": "seat/v4", "why": "V1 abstains under D8, by main's hand"}
    repo, q, cid, g, seats, rf = _setup(tmp_path / "main", routes=[other])
    cards, _, _, report, _ = _round(repo, q, seats, rf, "2026-11-26T14:00:00Z")
    assert not any(BK.ABSTAINED.match(e["note"]) for e in cards[cid]["history"]), report
    assert any("V1 is fam7-v1-high-01 on seat/v4 in place of" in r for r in report), report
    repo, q, cid, g, seats, rf = _setup(tmp_path / "twice", routes=[other, dict(other, why="again, a second reason")])
    cards, _, _, report, _ = _round(repo, q, seats, rf, "2026-11-26T14:00:00Z")
    assert not any(BK.ABSTAINED.match(e["note"]) for e in cards[cid]["history"]), report
    assert not any(" in place of " in r and r.startswith(cid) for r in report), report
    # main's route written after the abstention's: main's is read, by the round and the listener alike
    repo, q, cid, g, seats, rf = _setup(tmp_path / "after")
    cards, _, _, report, _ = _round(repo, q, seats, rf, "2026-11-26T14:00:00Z")
    assert BK.abstention_route(cards[cid])["code"] == SUB["code"]
    rf.write_text(json.dumps({"note": "n", "routes": [dict(other, card=cid)]}))
    cards, _, _, report, _ = _round(repo, q, seats, rf, "2026-11-26T15:00:00Z")
    assert any("V1 is fam7-v1-high-01 on seat/v4 in place of" in r for r in report), report
    routes = BK.card_routes(BK.read_routes(rf)[0], cards, BK.named_in_routes(rf))
    assert routes[cid]["code"] == "fam7-v1-high-01"
    assert LS.round_banking(json.dumps(SEATS), rf.read_text(), cards, lambda c: "")[1][cid]["code"] == "fam7-v1-high-01"
    rf.write_text(json.dumps({"note": "n", "routes": [dict(other, card=cid), dict(other, card=cid, why="twice, again here")]}))
    assert cid not in BK.card_routes(BK.read_routes(rf)[0], cards, BK.named_in_routes(rf))


def test_two_abstentions_on_one_card_leave_it_to_main(tmp_path):
    """point 4: V1 and V2 both abstain: neither seat banks it, and the report says so for main; and a second abstention
    after the first was routed is reported too"""
    repo, q, cid, g, seats, rf = _setup(tmp_path / "two", abstainers=("V1", "V2"))
    cards, _, _, report, _ = _round(repo, q, seats, rf, "2026-11-26T14:00:00Z")
    assert not any(BK.ABSTAINED.match(e["note"]) for e in cards[cid]["history"]), report
    assert "%s: V1 and V2 both abstain (V1: %s; V2: %s), so neither seat banks it: for main" % (cid, WHY, WHY) in report
    repo, q, cid, g, seats, rf = _setup(tmp_path / "later")
    _round(repo, q, seats, rf, "2026-11-26T14:00:00Z")
    _abstain(repo, g, cid, "V2")
    cards, _, _, report, _ = _round(repo, q, seats, rf, "2026-11-26T15:00:00Z")
    assert BK.abstention_route(cards[cid])["replaces"] == "V1"
    assert "%s: V2 abstains too, where V1's abstention routed the card: for main" % cid in report, report


def test_the_abstentions_form(tmp_path):
    """point 1: {card, seat, why}, the card's id, the seat's own code, a why that says something; and JSON"""
    good = {"card": "Q0001", "seat": SEATS["V1"]["code"], "why": WHY}
    assert BK.abstain_problems(good, "Q0001", SEATS["V1"]["code"]) == []
    for d, words in ((dict(good, card="Q0002"), "is not Q0001"), (dict(good, seat=SEATS["V2"]["code"]), "not the banking seat"),
                     (dict(good, why="D8"), "no reason"), (dict(good, extra=1), "holds exactly"), ([good], "holds exactly")):
        assert any(words in b for b in BK.abstain_problems(d, "Q0001", SEATS["V1"]["code"])), d
    repo, q, cid, g, seats, rf = _setup(tmp_path, abstainers=())
    BT._put(repo, g, SEATS["V1"]["branch"], {BK.abstain_path(cid): "{not json"})
    cards, _, _, report, _ = _round(repo, q, seats, rf, "2026-11-26T14:00:00Z")
    assert "%s: V1's abstention on %s is refused: it is not JSON" % (cid, SEATS["V1"]["branch"]) in report
    _abstain(repo, g, cid, "V1", d=dict(good, card=cid, seat=SEATS["V2"]["code"]))
    cards, _, _, report, _ = _round(repo, q, seats, rf, "2026-11-26T15:00:00Z")
    assert any(r.startswith("%s: V1's abstention on %s is refused: its seat" % (cid, SEATS["V1"]["branch"])) for r in report)
    assert not any(BK.ABSTAINED.match(e["note"]) for e in cards[cid]["history"])
    # the substitute's entry in queue/BANKING_SEATS.json, and the one main names
    assert BK.substitute(text=json.dumps(dict(SEATS, substitute=SUB))) == SUB
    for bad in ({"code": "sm3", "branch": "x"}, {"code": SUB["code"]}, {"code": SUB["code"], "branch": "a..b"}):
        assert BK.substitute(text=json.dumps(dict(SEATS, substitute=bad))) is None
    assert BK.substitute(ROOT / "queue" / "BANKING_SEATS.json") == {"code": "fam1-v1-unset-06", "branch": "sm3/banking"}
    assert BK.seats(ROOT / "queue" / "BANKING_SEATS.json")["V1"]["code"] == "fam1-v1-unset-04"


def test_the_landing_reads_a_route_an_abstention_made(tmp_path, monkeypatch):
    """the landing derives with the route the card's history keeps, as the round banked it, and refuses one the round
    would refuse"""
    LT = _load("land_tests_for_m114", "tests/test_queue_land.py")
    o = LT._origin(tmp_path, monkeypatch)
    LT._g(o, "checkout", "-q", "queue")
    f = o / "queue" / "cards" / "Q0001.json"
    rec = json.loads(f.read_text())
    i = max(k for k, e in enumerate(rec["history"]) if e["status"] == "AT_BANKING")
    rec["history"].insert(i + 1, {"at": rec["history"][i]["at"], "status": "AT_BANKING", "by": "runner",
                                  "note": BK.routed_note("Q0001", "V1", {"code": rec["seat_code"], "branch": "seat/x"},
                                                         SEATS["V1"], WHY)})
    f.write_text(json.dumps(rec, indent=1, sort_keys=True) + "\n")
    LT._g(o, "add", "-A")
    LT._g(o, "commit", "-q", "-m", "a route by an abstention")
    LT._g(o, "checkout", "-q", "main")
    status, report, _ = LT._land(tmp_path, o, LT._landing(tmp_path))
    assert status == 1 and any("does not stand: its substitute" in r and "produced the card" in r for r in report), report


def test_only_the_runners_note_at_banking_makes_a_route():
    """a note in the routed words routes nothing unless it is the runner's, at AT_BANKING: not a peer's words quoted at
    PEERED, not a settlement's by main"""
    note = BK.routed_note("Q0001", "V1", SUB, SEATS["V1"], WHY)
    for status, by in (("PEERED", "runner"), ("AT_BANKING", "main"), ("VERIFIED", "main")):
        rec = {"id": "Q0001", "history": [{"status": "FILED", "by": "runner", "note": ""},
                                          {"status": status, "by": by, "note": note}]}
        assert BK.abstention_route(rec) is None, (status, by)
    rec = {"id": "Q0001", "history": [{"status": "AT_BANKING", "by": "runner", "note": note}]}
    assert BK.abstention_route(rec)["code"] == SUB["code"]
