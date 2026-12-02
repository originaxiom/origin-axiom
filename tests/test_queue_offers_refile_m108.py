"""2026-12-01 (main's M108; the framework's thin path; register row P-885): the round left three REPRODUCED cards
unoffered that `scripts/queue/offers.py` on main could place.

The cause: Q0101, Q0119 and Q0136 are refiles, each at its original's branch and path (Q0089, Q0110, Q0109), and each
original was offered by the round's own rule, its offer kept in its history. The round read the offers made from the
cards' histories keyed by branch and path, as queue/OFFERS.json is keyed, so each refile counted as offered already: the
draft passed over it, and the round's line said the rule found no live peer, naming only the seats it left out. The tool
on main reads queue/OFFERS.json alone, and drafted all three. An offer read from a card's history is now that card's
alone: it still moves the rotation, and no other card at its path counts as offered by it. A card the rule cannot place
gets a line naming each live peer the rule found and why each is refused, with the seats left out."""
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


IN = _load("intake_for_m108", "scripts/queue/intake.py")
OT = _load("offers_tests_for_m108", "tests/test_queue_offers_tool.py")
C, A2, P = OT.C, OT.A2, OT.P
PATH = "relays/claims/CLAIM_2026-11-29_row1_census.md"
PEERS = [(A2, "agy-002/verify"), (C, "chat1/web-seat"), (P, "audit/physical-bridge-2026-09-05")]


def _card(cid, status, notes, code=C, branch="chat1/web-seat", path=PATH):
    hist = [{"at": "2026-11-29T1%d:00:00Z" % i, "status": s, "by": "runner", "note": n} for i, (s, n) in enumerate(notes)]
    return {"id": cid, "status": status, "seat_code": code, "branch": branch, "card_path": path, "history": hist}


def _refile_pair():
    """Q0110, offered by the round's rule and ended NOT_BANKED; Q0119, its refile at the same branch and path"""
    q0110 = _card("Q0110", "NOT_BANKED", [("FILED", "found"), ("REPRODUCED", "rerun"), (
        "OFFERED", "offered to %s on audit/physical-bridge-2026-09-05 (the runner, by the offers tool's rule)" % P),
        ("NOT_BANKED", "it decides nothing")])
    q0119 = _card("Q0119", "REPRODUCED", [("FILED", "found on its branch; refiles Q0110"), ("REPRODUCED", "rerun")])
    return {"Q0110": q0110, "Q0119": q0119}


def _by_the_rule(tmp_path, monkeypatch, cards, peers=PEERS, why=("fam1-v1-unset-06: no branch of it in the Pins table",)):
    O = IN._offers_tool()
    monkeypatch.setattr(O, "peers_now", lambda root, at, order, codes, banking: (list(peers), list(why)))
    monkeypatch.setattr(IN, "_offers_tool", lambda: O)
    offers_file = tmp_path / "OFFERS.json"
    offers_file.write_text(json.dumps({"note": "", "offers": [], "peers": [p[0] for p in peers]}), encoding="utf-8")
    return IN.by_the_rule(cards, {}, OT.CODES, ROOT, OT.AT, offers_file, None)


def test_a_refile_at_its_originals_path_is_offered_by_the_rule(tmp_path, monkeypatch):
    got = _by_the_rule(tmp_path, monkeypatch, _refile_pair())
    # the old code passed over Q0119: its original's offer, keyed by branch and path, counted as its own ({} here)
    assert got[0] == {"Q0119": {"code": A2, "branch": "agy-002/verify"}}, got[0]
    assert got[1] == ["fam1-v1-unset-06: no branch of it in the Pins table"] and got[2] == PEERS


def test_an_offer_from_a_cards_history_still_moves_the_rotation_and_marks_that_card_alone():
    cards = _refile_pair()
    cards["Q0120"] = _card("Q0120", "REPRODUCED", [("FILED", "found"), ("REPRODUCED", "rerun")],
                           code=OT.A, branch="agy/cusp-action-2026-11-20", path="relays/claims/CLAIM_other.md")
    by_card = {"Q0110": {"code": A2, "branch": "agy-002/verify"}}
    _, drafts, _ = IN._offers_tool().draft(cards, {}, PEERS, OT.CODES, statuses=("REPRODUCED",), by_card=by_card)
    got = {d["card"]: (d["peer"] or {}).get("code") for d in drafts}
    # Q0110's offer to A2 moves the rotation past A2, to C: Q0119, chat1's own (C), goes on to P; Q0120 (fam3, as A2 is)
    # then passes A2 and takes C. Read from the history as not made, the rotation would give Q0119 A2.
    assert got == {"Q0119": P, "Q0120": C}, got


def test_a_cards_own_offer_outranks_a_path_keyed_offer_at_its_path_r93():
    """ADDED 2026-12-02 (Review 93's R93-1; main's M111): a card that holds both an offer of its own, from its history, and
    a path-keyed offer in queue/OFFERS.json at the same branch and path naming another peer: the draft moves the rotation
    past the card's own peer. Review 93 planted the two reads in the other order, `offers.get(...) or by_card.get(cid)`,
    and every offers test passed; with that line this test fails (Q0120 is drafted to A2, not C)."""
    q0110 = _refile_pair()["Q0110"]
    cards = {"Q0110": q0110,
             "Q0120": _card("Q0120", "REPRODUCED", [("FILED", "found"), ("REPRODUCED", "rerun")],
                            code=P.replace("unset-01", "unset-09"), branch="audit/other", path="relays/claims/CLAIM_other.md")}
    by_card = {"Q0110": {"code": A2, "branch": "agy-002/verify"}}                    # its own offer, from its history
    file_offers = {(q0110["branch"], q0110["card_path"]): {"code": P, "branch": "audit/physical-bridge-2026-09-05"}}
    _, drafts, _ = IN._offers_tool().draft(cards, file_offers, PEERS, OT.CODES, statuses=("REPRODUCED",), by_card=by_card)
    # past A2, Q0110's own peer, the rotation stands at C, which Q0120 (of P's family, fam2) takes. Past P, the file's
    # peer, it would stand at A2, and Q0120 would take A2.
    assert {d["card"]: (d["peer"] or {}).get("code") for d in drafts} == {"Q0120": C}


def test_a_card_the_rule_cannot_place_names_the_peers_it_found_and_why_each_is_refused():
    rec = _refile_pair()["Q0119"]
    line = IN.no_peer_line("Q0119", rec, [(C, "chat1/web-seat")], ["fam1-v1-unset-06: no branch of it in the Pins table"],
                           OT.CODES)
    assert line == ("Q0119: the offers tool's rule offers it to no peer; the live peers it found: %s on chat1/web-seat "
                    "(it is offered to the card's own seat %s); left out: fam1-v1-unset-06: no branch of it in the Pins "
                    "table" % (C, C))
    assert IN.no_peer_line("Q0119", rec, [], [], OT.CODES) == (
        "Q0119: the offers tool's rule offers it to no peer; the live peers it found: none")


def test_the_rounds_line_is_the_new_one():
    body = (ROOT / "scripts" / "queue" / "intake.py").read_text(encoding="utf-8")
    assert "report.append(no_peer_line(cid, rec, auto_peers, auto_why, the_codes))" in body
    assert "finds no live peer of another family" not in body
