"""2026-12-01 (Review 92's finding, confirmed by main on the live tree; main's M104 point 1; register row P-885): the
listener reads main's queue/ROUTES.json through the round's own reader and its refusals.

What failed: scripts/seats/listen.py keyed the routes by card itself, so a card routed twice went to its last entry's
substitute, where the round's reader (banking.read_routes) routes it to neither; and it asked a substitute for a route
the round refuses (banking.route_problems: the substitute produced the card, peered it, or is named among the card's
premises, or is the other banking seat). Each test below failed on the listener as it stood."""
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


T = _load("listener_queue_tests_for_m104", "tests/test_seat_listener_queue.py")
ME, OTHER = T.ME, T.OTHER                       # seat x's code, a producer's code
A, B, C = "fam1-v1-unset-07", "fam3-v1-high-07", "fam2-v1-unset-07"
SEATS = {"note": "", "V1": {"code": A, "branch": "a/banking"}, "V2": {"code": B, "branch": "b/banking"}}
AT_BANKING = [("FILED", ""), ("REPRODUCED", ""), ("OFFERED", "offered to `%s` on c/peer (queue/OFFERS.json)" % C),
              ("PEERED", "the peer's note on c/peer at abc1234: reran"), ("AT_BANKING", "to banking after the peer's note")]


def _route(card, code, branch, replaces="V1"):
    return {"card": card, "replaces": replaces, "code": code, "branch": branch, "why": "the seat it replaces cannot reach it"}


def _world(tmp_path, routes, cards, claims=None):
    origin, clone = T._setup(tmp_path)
    (origin / "queue" / "BANKING_SEATS.json").write_text(json.dumps(SEATS), encoding="utf-8")
    (origin / "queue" / "ROUTES.json").write_text(json.dumps({"note": "n", "routes": routes}), encoding="utf-8")
    T._git(origin, "add", "-A")
    T._git(origin, "commit", "-q", "-m", "seats and routes")
    T._write_queue(origin, cards)
    if claims:
        T._git(origin, "checkout", "-q", "queue")
        (origin / "queue" / "claims").mkdir(parents=True, exist_ok=True)
        for cid, text in claims.items():
            (origin / "queue" / "claims" / ("%s.md" % cid)).write_text(text, encoding="utf-8")
        T._git(origin, "add", "-A")
        T._git(origin, "commit", "-q", "-m", "the cards' texts")
        T._git(origin, "checkout", "-q", "main")
    return T._listen(clone)


def test_a_card_routed_twice_asks_neither_substitute(tmp_path):
    card = T._card("Q0001", "AT_BANKING", OTHER, AT_BANKING)
    r = _world(tmp_path, [_route("Q0001", C, "c2/banking"), _route("Q0001", ME, "x/banking")], {"Q0001": card})
    assert "Q0001 AT_BANKING, you are" not in r.stdout, r.stdout


def test_a_route_the_round_refuses_asks_no_substitute(tmp_path):
    # its substitute peered the card: the PEERED entry names the substitute's branch
    peered = AT_BANKING[:3] + [("PEERED", "the peer's note on x/banking at abc1234: reran"), AT_BANKING[4]]
    r = _world(tmp_path / "peered", [_route("Q0002", ME, "x/banking")], {"Q0002": T._card("Q0002", "AT_BANKING", OTHER, peered)})
    assert "Q0002 AT_BANKING, you are" not in r.stdout, r.stdout
    # the card is built on the substitute's work: its text on the queue's branch names the substitute's code
    text = "# CLAIM CARD — a count\n\n- premises on main: B335 and %s's count\n" % ME
    r = _world(tmp_path / "built", [_route("Q0003", ME, "x/banking")], {"Q0003": T._card("Q0003", "AT_BANKING", OTHER, AT_BANKING)},
               claims={"Q0003": text})
    assert "Q0003 AT_BANKING, you are" not in r.stdout, r.stdout
    # the substitute is the other banking seat
    r = _world(tmp_path / "other", [_route("Q0004", B, "x/banking")], {"Q0004": T._card("Q0004", "AT_BANKING", OTHER, AT_BANKING)})
    assert "Q0004 AT_BANKING, you are" not in r.stdout, r.stdout


def test_a_route_the_round_holds_asks_its_substitute_in_place_of_the_seat_it_replaces(tmp_path):
    r = _world(tmp_path, [_route("Q0005", ME, "x/banking")], {"Q0005": T._card("Q0005", "AT_BANKING", OTHER, AT_BANKING)},
               claims={"Q0005": "# CLAIM CARD — a count\n\n- premises on main: B335\n"})
    assert "Q0005 AT_BANKING, you are V1: your expectation and seal are asked" in r.stdout, r.stdout


def test_the_listener_and_the_round_read_the_same_routes():
    """the listener's routes are the round's: banking.read_routes, then banking.route_problems"""
    L, BK = T.L, T.L._banking()
    routes = json.dumps({"note": "n", "routes": [_route("Q0001", C, "c2/banking"), _route("Q0001", ME, "x/banking"),
                                                 _route("Q0006", ME, "x/banking"), _route("Q0007", A, "a/banking", "V2")]})
    cards = {cid: T._card(cid, "AT_BANKING", OTHER, AT_BANKING) for cid in ("Q0001", "Q0006", "Q0007")}
    seats, held = L.round_banking(json.dumps(SEATS), routes, cards, lambda cid: "")
    assert seats == BK.seats(text=json.dumps(SEATS)) and set(seats) == {"V1", "V2"}
    assert set(held) == {"Q0006"}                        # Q0001 routed twice; Q0007's substitute is the other seat
    assert set(BK.read_routes(text=routes)[0]) == {"Q0006", "Q0007"}
    assert L.round_banking(None, routes, cards, lambda cid: "") == ({}, {})        # no seats named: no route holds
