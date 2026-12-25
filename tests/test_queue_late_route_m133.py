"""2026-12-23 (main's M133; register row P-885): a route made after the other seat's verdict is open does not stand.

On 2026-12-01 main routed V1's place on Q0016 and Q0099 to the substitute after V2's verdicts on both had been sighted. The
substitute then sealed while V2's verdict could be read, and the round refuses V2's verdict under K1 for ever, so no seat
is left to bank the two cards. A route in queue/ROUTES.json, or one an abstention makes, is now refused when the verdict of
the seat it does not replace was first sighted before the round first read the route; a route read before that sighting
stands. The round keeps when it first read a route of main's in the card's history, as it does an abstention's (M114).
The round, the landing tool and the listener read this through banking.route_problems."""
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


BT = _load("banking_tests_for_m133", "tests/test_queue_banking.py")
SR = _load("small_record_for_test_queue_late_route_m133", "tests/queue_small_record.py")
IN, BK, PT = BT.IN, BT.IN.BK, BT.PT
LS = _load("listen_for_m133", "scripts/seats/listen.py")
SEATS = BT.SEATS
SUB = {"code": "fam6-v1-high-01", "branch": "seat/v3"}
LATE = "the other seat's verdict is open; a substitute's seal now would make it fail K1"


class Bank:
    """a card at banking, and each step of its banking as main's M133 orders them, a round at a time"""

    def __init__(self, tmp_path):
        self.repo, self.q, self.cid, self.g, self.seats = BT._at_banking(tmp_path)
        self.seats.write_text(json.dumps(dict(SEATS, substitute=SUB)), encoding="utf-8")
        self.commit = IN.read_queue_dir(self.q)[0][self.cid]["commit"]
        self.rf, self.files = tmp_path / "ROUTES.json", {}
        self.route()

    def route(self, *routes):
        self.rf.write_text(json.dumps({"note": "n", "routes": [
            dict({"card": self.cid, "replaces": "V1", "why": "V1 abstains under D8"}, **r) for r in routes]}))

    def seal(self, *seats):
        for s in seats:
            data = self.files[s["branch"]] = BT._verdict(self.cid, self.commit, s["code"])
            BT._put(self.repo, self.g, s["branch"], {
                BK.paths(self.cid)["seal"]: hashlib.sha256(data).hexdigest() + "\n", "bank/own.py": BT.OWN,
                BK.paths(self.cid)["expect"]: "I expect twelve classes.\n"})

    def open(self, *seats):
        for s in seats:
            BT._put(self.repo, self.g, s["branch"], {BK.paths(self.cid)["verdict"]: self.files[s["branch"]]})

    def abstain(self, v):
        BT._put(self.repo, self.g, SEATS[v]["branch"], {BK.abstain_path(self.cid): json.dumps(
            {"card": self.cid, "seat": SEATS[v]["code"], "why": "the card rests on a premise of my own"})})

    def round(self, hour):
        """the round at `hour`:00 -> (the card's record, the report)"""
        refs = [("a", "origin/seat/a")] + [(s["branch"], "origin/" + s["branch"]) for s in list(SEATS.values()) + [SUB]]
        out = IN.round_(self.q, root=self.repo, record_root=SR.record(), refs=refs, codes=PT.CODES, at="2026-11-26T%02d:00:00Z" % hour, limit=60,
                        allow_static=True, seats_file=self.seats, routes_file=self.rf)
        assert out[4] == 0, out[3]
        IN.write(self.q, out[0], out[1], out[2])
        self.log = [json.loads(ln) for ln in out[1].splitlines()]
        return out[0][self.cid], out[3]

    def listeners_route(self):
        """the route the seats' listener keeps for the card, or None"""
        cards = IN.read_queue_dir(self.q)[0]
        return LS.round_banking(json.dumps(SEATS), self.rf.read_text(), cards, lambda c: "", self.log)[1].get(self.cid)


def _refused(report, cid):
    return [r for r in report if r.startswith("%s: its route in queue/ROUTES.json is refused: " % cid) and LATE in r]


def _notes(rec):
    return [(e["at"], e["note"]) for e in rec["history"] if e["note"].startswith("routed by")]


def test_q0016_s_order_v2_s_verdict_sighted_then_the_route_is_refused(tmp_path):
    b = Bank(tmp_path)
    b.seal(SEATS["V1"], SEATS["V2"])
    b.round(14)
    b.open(SEATS["V2"])
    b.round(15)
    b.route(SUB)
    rec, report = b.round(16)                                             # on main's head: the route stands
    assert _refused(report, b.cid), report
    assert "(V2's verdict was first sighted at 2026-11-26T15:00:00Z, and the route had not been read)" in _refused(
        report, b.cid)[0]
    assert not any("V1 is %s" % SUB["code"] in r for r in report) and _notes(rec) == []
    assert b.listeners_route() is None                                    # and the substitute is not asked
    # it stays refused, whatever the substitute seals, and V1, not replaced, may still bank the card
    b.seal(SUB)
    b.open(SEATS["V1"])
    rec, report = b.round(17)
    assert _refused(report, b.cid) and not any(e["branch"] == SUB["branch"] for e in b.log)
    assert rec["status"] == "VERIFIED", report


def test_the_same_route_made_first_stands_and_the_card_banks(tmp_path):
    b = Bank(tmp_path)
    b.route(SUB)
    rec, report = b.round(14)
    note = "routed by queue/ROUTES.json: V1 is %s on %s in place of %s" % (SUB["code"], SUB["branch"], SEATS["V1"]["code"])
    assert _notes(rec) == [("2026-11-26T14:00:00Z", note)] and rec["history"][-1]["by"] == "runner"
    assert IN.QS.queue_problems({b.cid: json.dumps(rec)}) == []
    b.seal(SUB, SEATS["V2"])
    rec, report = b.round(15)
    assert len(_notes(rec)) == 1                                          # noted once
    b.open(SUB, SEATS["V2"])
    rec, report = b.round(16)
    assert rec["status"] == "VERIFIED" and not _refused(report, b.cid), report


def test_a_route_read_first_stands_though_v2_then_opens_before_the_substitute_begins(tmp_path):
    b = Bank(tmp_path)
    b.route(SUB)
    b.round(14)
    b.seal(SEATS["V2"])
    b.open(SEATS["V2"])
    for hour in (15, 16):
        rec, report = b.round(hour)
        assert not _refused(report, b.cid) and any("V1 is %s on" % SUB["code"] in r for r in report), report
        assert b.listeners_route()["code"] == SUB["code"]


def test_a_verdict_open_by_the_round_that_first_reads_the_route_refuses_it(tmp_path):
    b = Bank(tmp_path)
    b.seal(SEATS["V1"], SEATS["V2"])
    b.round(14)
    b.open(SEATS["V2"])
    b.route(SUB)
    rec, report = b.round(15)                     # both new to this round: the substitute's seal could only come after
    assert _refused(report, b.cid) and _notes(rec) == [], report


def test_a_changed_route_is_a_new_route_and_v2_s_place_is_read_against_v1_s_verdict(tmp_path):
    b = Bank(tmp_path / "changed")
    b.route(SUB)
    b.round(14)
    b.seal(SEATS["V2"])
    b.open(SEATS["V2"])
    b.round(15)
    b.route({"code": "fam7-v1-high-01", "branch": "seat/v4"})
    assert _refused(b.round(16)[1], b.cid)
    b.route(SUB)                                                          # the first route, read in time, stands again
    assert not _refused(b.round(17)[1], b.cid)
    b = Bank(tmp_path / "v2")
    b.seal(SEATS["V1"], SEATS["V2"])
    b.round(14)
    b.open(SEATS["V2"])
    b.round(15)
    b.route(dict(SUB, replaces="V2"))                                     # V2's own verdict is not the other seat's
    assert not _refused(b.round(16)[1], b.cid)
    b = Bank(tmp_path / "v1")
    b.seal(SEATS["V1"], SEATS["V2"])
    b.round(14)
    b.open(SEATS["V1"])
    b.round(15)
    b.route(dict(SUB, replaces="V2"))
    report = b.round(16)[1]
    assert _refused(report, b.cid) and "V1's verdict was first sighted" in _refused(report, b.cid)[0]


def test_an_abstention_after_the_other_verdict_is_open_routes_nothing_and_one_before_it_stands(tmp_path):
    for name, together in (("after", False), ("together", True)):
        b = Bank(tmp_path / name)
        b.seal(SEATS["V1"], SEATS["V2"])
        b.round(14)
        b.open(SEATS["V2"])
        if not together:
            b.round(15)
        b.abstain("V1")
        rec, report = b.round(16)                                         # on main's head: routed
        assert _notes(rec) == [] and any(
            r.startswith("%s: V1 abstains (" % b.cid) and "is refused: " + LATE in r and r.endswith(": for main")
            for r in report), (name, report)
    b = Bank(tmp_path / "before")
    b.abstain("V1")
    rec, _ = b.round(14)
    assert len(_notes(rec)) == 1
    b.seal(SEATS["V2"])
    b.open(SEATS["V2"])
    b.round(15)
    rec, report = b.round(16)
    assert not any(LATE in r for r in report) and len(_notes(rec)) == 1, report
    assert any("V1 is %s on" % SUB["code"] in r for r in report), report


def _entry(at, branch, path, blob="b" * 40):
    return {"at": at, "branch": branch, "commit": "c" * 40, "path": path, "blob": blob, "what": "verdict"}


def test_a_route_read_before_m133_is_dated_by_the_substitute_s_first_file_and_main_s_two_are_read_as_they_were():
    def why(cid, entries, history=()):
        rec = {"id": cid, "seat_code": "fam2-v5-high-01", "history": list(history)}
        route = dict(SUB, card=cid, replaces="V1", why="V1 abstains under D8")
        return BK.route_problems(rec, route, "", {}, SEATS, entries)
    verdict, expect = BK.paths("Q0033")["verdict"], BK.paths("Q0033")["expect"]
    opened = _entry("2026-11-30T00:06:57Z", SEATS["V2"]["branch"], verdict)
    assert why("Q0033", [_entry("2026-11-29T23:24:02Z", SUB["branch"], expect), opened]) == []
    assert LATE in why("Q0033", [opened, _entry("2026-12-02T23:15:35Z", SUB["branch"], expect)])[0]
    assert LATE in why("Q0033", [opened])[0]
    # a file of the substitute's on another card, the replaced seat's verdict, and another hand's note date nothing
    other = _entry("2026-11-29T23:24:02Z", SUB["branch"], BK.paths("Q0034")["expect"])
    note = {"at": "2026-11-29T20:00:00Z", "status": "AT_BANKING", "note": BK.main_routed_note(
        dict(SUB, card="Q0033", replaces="V1"), SEATS)}
    assert LATE in why("Q0033", [other, opened], [dict(note, by="fam5-v1-high-01")])[0]
    assert why("Q0033", [opened], [dict(note, by="runner")]) == []
    assert why("Q0033", [_entry("2026-11-29T00:00:00Z", SEATS["V1"]["branch"], verdict)]) == []
    # main's two routes of 2026-12-01: read as they were, for the verdict they came after and for no other
    assert sorted(BK.READ_BEFORE_M133) == ["Q0016", "Q0099"]
    for cid, blob in BK.READ_BEFORE_M133.items():
        path = BK.paths(cid)["verdict"]
        assert why(cid, [_entry("2026-11-28T20:50:53Z", SEATS["V2"]["branch"], path, blob)]) == []
        assert LATE in why(cid, [_entry("2026-11-28T20:50:53Z", SEATS["V2"]["branch"], path)])[0]


def test_the_landing_refuses_a_late_route(tmp_path, monkeypatch):
    LT = _load("land_tests_for_m133", "tests/test_queue_land.py")
    o = LT._origin(tmp_path, monkeypatch)
    (o / "queue" / "ROUTES.json").write_text(json.dumps({"note": "n", "routes": [
        dict(SUB, card="Q0001", replaces="V1", why="V1 abstains, after V2's verdict is open")]}))
    LT._g(o, "add", "-A")
    LT._g(o, "commit", "-q", "-m", "a route")
    status, report, _ = LT._land(tmp_path, o, LT._landing(tmp_path))
    assert status == 1 and any("its route in queue/ROUTES.json does not stand: " + LATE in r for r in report), report


def test_the_listener_as_a_seat_runs_it_does_not_ask_the_substitute_of_a_late_route(tmp_path):
    """through the listener's own command, the sighting log read from the queue's branch"""
    M = _load("listener_routes_for_m133", "tests/test_seat_listener_routes_m104.py")
    path = BK.paths("Q0005")
    for name, sighted, asked in (("late", "verdict", False), ("in-time", "seal", True)):
        origin, clone = M.T._setup(tmp_path / name)
        (origin / "queue" / "BANKING_SEATS.json").write_text(json.dumps(M.SEATS), encoding="utf-8")
        (origin / "queue" / "ROUTES.json").write_text(json.dumps(
            {"note": "n", "routes": [M._route("Q0005", M.ME, "x/banking")]}), encoding="utf-8")
        M.T._git(origin, "add", "-A")
        M.T._git(origin, "commit", "-q", "-m", "seats and a route")
        M.T._write_queue(origin, {"Q0005": M.T._card("Q0005", "AT_BANKING", M.OTHER, M.AT_BANKING)})
        M.T._git(origin, "checkout", "-q", "queue")
        (origin / "queue" / "SIGHTINGS.jsonl").write_text(json.dumps(dict(
            _entry("2026-11-28T20:50:53Z", M.SEATS["V2"]["branch"], path[sighted]), what=sighted)) + "\n", encoding="utf-8")
        M.T._git(origin, "add", "-A")
        M.T._git(origin, "commit", "-q", "-m", "the log")
        M.T._git(origin, "checkout", "-q", "main")
        r = M.T._listen(clone)
        assert ("Q0005 AT_BANKING, you are V1" in r.stdout) is asked, (name, r.stdout, r.stderr)
