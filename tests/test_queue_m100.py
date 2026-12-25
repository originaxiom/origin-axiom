"""2026-11-29 (main's M100; the framework's thin path; register row P-885): two paths the queue lacked, and `depends`.

1. A correction of a sealed verdict's script (relays/claims/banking/CORRECTION_<id>.json on the banking seat's branch):
   read only when it names the sealed verdict by its SHA-256, is sighted after the verdict, and its new script passes the
   static checks and, rerun, gives the sealed verdict's own decisive lines. Then the verdict is checked with the new
   script; anything else is refused with the reason.
2. A substitute banking seat (queue/ROUTES.json on main): card -> the seat that banks in place of V1 or V2, refused when
   the substitute produced the card, peered it, is named by the card as built on, or is the other seat. K1 to K3 hold for
   it as for the seat it replaces.
4. `depends` is required of a peer note first sighted after M97 landed; a note filed before it holds, said so."""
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


BT = _load("banking_tests_for_m100", "tests/test_queue_banking.py")
SR = _load("small_record_for_test_queue_m100", "tests/queue_small_record.py")
EX = _load("exit_tests_for_m100", "tests/test_queue_banking_exit.py")
IN, BK, PT, T = BT.IN, BT.IN.BK, BT.PT, BT.T
PN = IN.PN
LS = _load("listen_for_m100", "scripts/seats/listen.py")


def _paths(tmp_path):
    return tmp_path / "repo", tmp_path / "queue", tmp_path / "BANKING_SEATS.json", PT._g(tmp_path / "repo")


def _correct(tmp_path, at="2026-11-26T21:00:00Z", script=None, sha=None, extra=None, reason="the script exited 3 to say "
             "RETURN; this one exits 0 and prints the same decisive lines"):
    """V1's correction on seat/v1: a new script (OWN unless given) for the sealed verdict, then a round"""
    repo, q, seats, g = _paths(tmp_path)
    cid = sorted(IN.read_queue_dir(q)[0])[0]
    script = BT.OWN if script is None else script
    g("checkout", "-q", "seat/v1")
    sealed = (repo / BK.paths(cid)["seal"]).read_text().strip()
    corr = {"card": cid, "verdict_sha256": sha or sealed, "reason": reason,
            "script": {"path": "bank/fixed.py", "sha256": hashlib.sha256(script.encode()).hexdigest()[:16],
                       "run_as": "python3 bank/fixed.py", "control": "python3 bank/fixed.py --plant"}}
    corr.update(extra or {})
    BT._put(repo, g, "seat/v1", {BK.paths(cid)["correction"]: json.dumps(corr), "bank/fixed.py": script})
    cards, _, att, report, status = BT._round(repo, q, seats, at)
    assert status == 0, report
    return cards[cid], att.get(cid, {}), report


def _refused_then(tmp_path):
    rec, att, report = BT._bank(tmp_path, {"V1": "RETURN", "V2": "ACCEPT"}, scripts={"V1": EX.EXITS_3})
    assert att["banking"]["V1"]["ok"] is False and BK.EXIT_RULE in att["banking"]["V1"]["reasons"][0]
    return rec


# ---- 1. the correction


def test_a_correction_with_a_script_that_gives_the_sealed_lines_validates_the_verdict(tmp_path):
    _refused_then(tmp_path)
    rec, att, report = _correct(tmp_path)
    g = att["banking"]["V1"]
    assert g["ok"] is True and g["verdict"] == "RETURN" and g["corrected"]["script"]["path"] == "bank/fixed.py", report
    assert rec["status"] == "SPLIT", report                     # the sealed RETURN beside V2's ACCEPT


def test_a_correction_is_refused_unless_every_condition_holds(tmp_path):
    for i, (kw, words) in enumerate((
            (dict(sha="0" * 64), "it names the verdict"),
            (dict(reason="x"), "it says no reason"),
            (dict(extra={"other": 1}), "it holds exactly"),
            (dict(script=EX.EXITS_3), "the seat's own run exited 3"),                       # the new script must run
            (dict(script=BT.OWN.replace("12", "13")), "the seat's own run"),                # its lines must be the sealed ones
            (dict(script=T._script("good")), "shares a file with the producer's (K2)"))):   # the static checks hold for it
        _refused_then(tmp_path / str(i))
        rec, att, report = _correct(tmp_path / str(i), **kw)
        why = "; ".join(att["banking"]["V1"]["reasons"])
        assert att["banking"]["V1"]["ok"] is False and words in why and rec["status"] == "AT_BANKING", (kw, why)


def test_a_correction_sighted_in_the_verdicts_own_round_is_refused(tmp_path):
    _refused_then(tmp_path)                      # the verdict first sighted in the round of 18:00
    rec, att, report = _correct(tmp_path, at="2026-11-26T18:00:00Z")
    why = "; ".join(att["banking"]["V1"]["reasons"])
    assert att["banking"]["V1"]["ok"] is False and "not sighted after the verdict it corrects" in why, why


def test_a_correction_after_the_verdict_changed_is_not_read(tmp_path):
    _refused_then(tmp_path)
    repo, q, seats, g = _paths(tmp_path)
    cid = sorted(IN.read_queue_dir(q)[0])[0]
    BT._put(repo, g, "seat/v1", {BK.paths(cid)["verdict"]: BT._verdict(cid, IN.read_queue_dir(q)[0][cid]["commit"],
                                                                         BT.SEATS["V1"]["code"], "ACCEPT")})
    rec, att, report = _correct(tmp_path)
    why = "; ".join(att["banking"]["V1"]["reasons"])
    assert att["banking"]["V1"]["ok"] is False and "does not hash to its seal" in why, why


# ---- 2. the substitute banking seat

SUB = {"code": "fam6-v1-high-01", "branch": "seat/v3"}


def _routed(tmp_path, route_extra=None, verdicts=None, sub=SUB):
    """a card at banking, V1 replaced by the substitute SUB through queue/ROUTES.json; SUB and V2 seal, then open"""
    repo, q, cid, g, seats = BT._at_banking(tmp_path)
    commit = IN.read_queue_dir(q)[0][cid]["commit"]
    route = dict({"card": cid, "replaces": "V1", "code": sub["code"], "branch": sub["branch"],
                  "why": "V1 abstains from this card under D8"}, **(route_extra or {}))
    routes = tmp_path / "ROUTES.json"
    routes.write_text(json.dumps({"note": "n", "routes": [route]}))
    banks = {"V1": sub, "V2": BT.SEATS["V2"]}
    files = {}
    for v, s in banks.items():
        data = BT._verdict(cid, commit, s["code"], (verdicts or {}).get(v, "ACCEPT"))
        files[v] = data
        BT._put(repo, g, s["branch"], {BK.paths(cid)["seal"]: hashlib.sha256(data).hexdigest() + "\n", "bank/own.py": BT.OWN,
                                       BK.paths(cid)["expect"]: "I expect twelve classes.\n"})
    refs = [("a", "origin/seat/a")] + [(v, "origin/" + s["branch"]) for v, s in list(banks.items()) + [("V1o", BT.SEATS["V1"])]]

    def rnd(at):
        out = IN.round_(q, root=repo, record_root=SR.record(), refs=refs, codes=PT.CODES, at=at, limit=60, allow_static=True, seats_file=seats,
                        routes_file=routes)
        IN.write(q, out[0], out[1], out[2])
        return out
    rnd("2026-11-26T15:00:00Z")
    for v, s in banks.items():
        BT._put(repo, g, s["branch"], {BK.paths(cid)["verdict"]: files[v]})
    cards, _, att, report, status = rnd("2026-11-26T18:00:00Z")
    assert status == 0, report
    return cards[cid], att.get(cid, {}), report


def test_a_substitute_banks_in_place_of_the_seat_it_replaces(tmp_path):
    rec, att, report = _routed(tmp_path)
    assert rec["status"] == "VERIFIED", report
    assert any("V1 is fam6-v1-high-01 on seat/v3 in place of" in r for r in report), report
    assert att["banking"]["V1"]["ok"] is True


def test_k1_to_k3_hold_for_the_substitute(tmp_path):
    repo, q, cid, g, seats = BT._at_banking(tmp_path)
    route = {"card": cid, "replaces": "V1", "code": SUB["code"], "branch": SUB["branch"], "why": "V1 abstains under D8"}
    (tmp_path / "ROUTES.json").write_text(json.dumps({"note": "n", "routes": [route]}))
    commit = IN.read_queue_dir(q)[0][cid]["commit"]
    # the substitute pushes seal and verdict together: opened before both seals were in (K1)
    data = BT._verdict(cid, commit, SUB["code"], "ACCEPT")
    BT._put(repo, g, SUB["branch"], {BK.paths(cid)["seal"]: hashlib.sha256(data).hexdigest() + "\n", "bank/own.py": BT.OWN,
                                     BK.paths(cid)["expect"]: "x\n", BK.paths(cid)["verdict"]: data})
    refs = [("a", "origin/seat/a"), ("V1", "origin/" + SUB["branch"]), ("V2", "origin/seat/v2")]
    out = IN.round_(q, root=repo, record_root=SR.record(), refs=refs, codes=PT.CODES, at="2026-11-26T15:00:00Z", limit=60, allow_static=True,
                    seats_file=seats, routes_file=tmp_path / "ROUTES.json")
    assert any("before both seals were in (K1)" in r for r in out[3]), out[3]


def test_a_route_is_refused_for_each_tie_to_the_card(tmp_path):
    card = T._card("x", "good", premises="B335, and fam7-v1-high-01's Q0009")
    rec = {"id": "Q0001", "seat_code": "fam2-v5-high-01",
           "history": [{"status": "PEERED", "by": "runner", "note": "the peer note on seat/p at abcdef123: reproduced"}]}
    cards = {"Q0009": {"seat_code": "fam8-v1-high-01"}}
    base = {"card": "Q0001", "replaces": "V1", "why": "V1 abstains under D8"}
    for code, branch, words in (("fam2-v5-high-01", "seat/x", "produced the card"),
                                ("fam6-v1-high-01", "seat/p", "peered the card"),
                                ("fam7-v1-high-01", "seat/y", "built on its substitute's work"),
                                ("fam8-v1-high-01", "seat/z", "built on its substitute's work"),
                                (BT.SEATS["V2"]["code"], "seat/w", "the other banking seat")):
        why = BK.route_problems(rec, dict(base, code=code, branch=branch), card, cards, BT.SEATS)
        assert any(words in w for w in why), (code, why)
    assert BK.route_problems(rec, dict(base, **SUB), card, cards, BT.SEATS) == []
    # through a round: the route refused, said, and the card banked by the seats of BANKING_SEATS.json
    rec, att, report = _routed(tmp_path, sub={"code": "fam2-v5-high-01", "branch": "seat/v3"})
    assert any("its route in queue/ROUTES.json is refused: its substitute fam2-v5-high-01 produced the card" in r
               for r in report), report


def test_the_routes_file_holds_its_form(tmp_path):
    good = {"card": "Q0001", "replaces": "V1", "code": SUB["code"], "branch": SUB["branch"], "why": "V1 abstains under D8"}
    f = tmp_path / "ROUTES.json"
    for routes, words in (([dict(good, replaces="V3")], "not V1 or V2"), ([dict(good, code="sm")], "its code"),
                          ([dict(good, branch="a..b")], "not a branch's name"), ([dict(good, why="x")], "no reason"),
                          ([dict(good, extra=1)], "holds exactly"), ([good, dict(good, why="another reason, given")],
                                                                     "routed twice")):
        f.write_text(json.dumps({"note": "n", "routes": routes}))
        got, bad = BK.read_routes(f)
        assert "Q0001" not in got and any(words in b for b in bad), (routes, bad)
    f.write_text(json.dumps({"note": "n", "routes": [good]}))
    assert BK.read_routes(f) == ({"Q0001": good}, [])
    assert BK.seats_for(BT.SEATS, good) == {"V1": SUB, "V2": BT.SEATS["V2"]}


def test_the_substitute_is_asked_and_the_seat_it_replaces_is_not():
    cards = {"Q0001": {"status": "AT_BANKING", "history": [{"status": "AT_BANKING", "note": "x"}], "seat_code": "fam2-v5-high-01"}}
    routes = {"Q0001": {"card": "Q0001", "replaces": "V1", "code": SUB["code"], "branch": SUB["branch"], "why": "w"}}
    assert any(k.startswith("banking:Q0001") for k in LS.queue_asks(cards, [], SUB["code"], BT.SEATS, routes))
    assert not any(k.startswith("banking:Q0001") for k in LS.queue_asks(cards, [], BT.SEATS["V1"]["code"], BT.SEATS, routes))
    assert any(k.startswith("banking:Q0001") for k in LS.queue_asks(cards, [], BT.SEATS["V1"]["code"], BT.SEATS))


# ---- 4. depends required after M97


def _peered(tmp_path, depends_from, depends=None):
    tmp_path.mkdir(parents=True, exist_ok=True)
    repo, q, cid, g = PT._setup(tmp_path)
    rec = IN.read_queue_dir(q)[0][cid]
    n = PT._note(cid, rec["commit"])
    if depends is not None:
        n["script"]["depends"] = depends
    PT._file_note(repo, g, n)
    real = PT.IN.PN.depends_required_from          # the peer tests' round reads its own copy of the intake
    PT.IN.PN.depends_required_from = lambda root: depends_from
    try:
        cards, _, att, report, _ = PT._round(repo, q)
    finally:
        PT.IN.PN.depends_required_from = real
    return cards[cid], att[cid]["peer"], report


def test_depends_is_required_of_a_note_sighted_after_m97_landed(tmp_path):
    rec, peer, report = _peered(tmp_path / "after", "2026-11-26T13:30:00Z")
    assert peer["ok"] is False and any("does not state its script's dependencies" in r for r in peer["reasons"]), peer
    rec, peer, report = _peered(tmp_path / "with", "2026-11-26T13:30:00Z", depends=["the standard library"])
    assert peer["ok"] is True and not peer.get("depends_unstated")
    rec, peer, report = _peered(tmp_path / "before", "2026-11-27T00:00:00Z")
    assert peer["ok"] is True and peer["depends_unstated"] is True
    assert "its script's dependencies not stated (filed before M97)" in [e for e in rec["history"] if e["status"] == "PEERED"][0]["note"]
    rec, peer, report = _peered(tmp_path / "none", None)                # M97 not landed: not required
    assert peer["ok"] is True


def test_the_time_m97_landed_is_read_from_mains_history():
    t = PN.depends_required_from(ROOT)
    assert t is None or IN.QS.AT.fullmatch(t)


def test_the_landing_derives_a_routed_card_with_its_substitute_and_refuses_a_route_that_does_not_stand(tmp_path, monkeypatch):
    LT = _load("land_tests_for_m100", "tests/test_queue_land.py")
    o = LT._origin(tmp_path, monkeypatch)
    rec = json.loads(LT._g(o, "show", "queue:queue/cards/Q0001.json"))
    (o / "queue" / "ROUTES.json").write_text(json.dumps({"note": "n", "routes": [
        {"card": "Q0001", "replaces": "V1", "code": rec["seat_code"], "branch": "seat/x", "why": "a route that cannot stand"}]}))
    LT._g(o, "add", "-A")
    LT._g(o, "commit", "-q", "-m", "a route")
    status, report, _ = LT._land(tmp_path, o, LT._landing(tmp_path))
    assert status == 1 and any("its route in queue/ROUTES.json does not stand: its substitute" in r and "produced the card" in r
                               for r in report), report
