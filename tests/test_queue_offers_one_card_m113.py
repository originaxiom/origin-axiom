"""2026-12-02 (main's M113; the framework's thin path; register row P-885): an offer of queue/OFFERS.json binds one card,
and a card offered to a seat taken out of the rotation is drafted again.

The rounds of 2026-12-01 at 23:20 and 23:35 UTC offered three refiles, Q0171 (refiling Q0045), Q0174 (Q0122) and Q0176
(Q0068), to fam2-v1-unset-01, which had left the peers' list on 2026-11-29. Each refile stands at its original's branch
and path, and the file's old offer for that path, keyed by branch and path, was spent by the original yet bound the
refile too. Point 1: an offer keyed by branch and path binds the card that first took it (its history says so), or,
while none has, the first waiting card at its path; every other card there is drafted by the rotation. An offer may also
name its card. Point 2: a card OFFERED to a seat not in the file's peers is drafted again by the rotation, its history
saying why, unless that seat's note for it was sighted; the file's offers to such a seat are not followed."""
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


OF = _load("offers_tests_for_m113", "tests/test_queue_offers.py")
PT, IN, OTHER, CODES = OF.PT, OF.IN, OF.OTHER, OF.CODES
FILE_NOTE = "offered to %s on %s (queue/OFFERS.json)"


def _first_round(tmp_path, peers, *offers):
    """a card on seat/a, REPRODUCED and OFFERED by the round, with seat/x and seat/p live peers"""
    repo, q, g = OF._reproduced(tmp_path)
    OF._pins(repo, g, "seat/x", "seat/p")
    cards, _, _, report, _ = OF._round(repo, q, OF._peers_file(OF._dir(tmp_path / "f1"), peers, *offers))
    (cid, rec), = cards.items()
    assert rec["status"] == "OFFERED", report
    return repo, q, g, cid, rec


def _refile(q, cid, at="2026-11-26T13:00:00Z"):
    """the card returned by its peer, and a refile of it at the same branch and path, REPRODUCED and waiting for its offer
    (as Q0171 stood to Q0045)"""
    d = q / "cards"
    old = json.loads((d / ("%s.json" % cid)).read_text(encoding="utf-8"))
    new_id = "Q%04d" % (int(cid[1:]) + 1)
    old["history"].append({"at": at, "status": "RETURNED", "by": "runner", "note": "the peer's note did not hold"})
    old["status"] = "RETURNED"
    new = dict(old, id=new_id, status="REPRODUCED", refiles=[cid], history=[
        {"at": at, "status": "FILED", "by": "runner", "note": "found on its branch; refiles %s" % cid},
        {"at": at, "status": "REPRODUCED", "by": "runner", "note": "the rerun at the sealed commit"}])
    (d / ("%s.json" % cid)).write_text(json.dumps(old, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    (d / ("%s.json" % new_id)).write_text(json.dumps(new, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    claims = q / "claims"
    if (claims / ("%s.md" % cid)).is_file():
        (claims / ("%s.md" % new_id)).write_text((claims / ("%s.md" % cid)).read_text(encoding="utf-8"), encoding="utf-8")
    return new_id


def test_a_refile_at_a_path_whose_offer_its_original_took_is_drafted_by_the_rotation(tmp_path):
    """point 1: the file's offer to seat/p was taken by the original; the refile at its path takes the rotation's next
    peer, not the file's. Main's code offered it to seat/p again, from the file (as Q0171, Q0174 and Q0176 were)"""
    peers, offer = [OTHER, PT.PEER], ("seat/a", PT.PEER, "seat/p")
    repo, q, g, cid, rec = _first_round(tmp_path / "one", peers, offer)
    assert rec["history"][-1]["note"] == FILE_NOTE % (PT.PEER, "seat/p")
    new = _refile(q, cid)
    cards, _, _, report, _ = OF._round(repo, q, OF._peers_file(OF._dir(tmp_path / "one" / "f2"), peers, offer),
                                       at="2026-11-26T14:00:00Z")
    assert cards[new]["status"] == "OFFERED", report
    assert cards[new]["history"][-1]["note"] == "offered to %s on seat/x (%s)" % (OTHER, IN.BY_THE_RULE), report
    assert "%s OFFERED to %s on seat/x (by the offers tool's rule)" % (new, OTHER) in report
    assert cards[cid]["status"] == "RETURNED" and IN.offered_to(cards[cid]) == (PT.PEER, "seat/p")


def test_an_offer_written_for_the_refile_binds_it(tmp_path):
    """point 1, main's hand offers for refiles (Q0101, Q0119, Q0136): an offer at the path to a peer no card there took
    from the file binds the first waiting card, the refile; and an offer naming its card binds that card, even to the
    peer its original took (the only way to give a refile its original's peer again)"""
    peers = [OTHER, PT.PEER]
    repo, q, g, cid, _ = _first_round(tmp_path / "new", peers, ("seat/a", PT.PEER, "seat/p"))
    new = _refile(q, cid)
    cards, _, _, report, _ = OF._round(repo, q, OF._peers_file(OF._dir(tmp_path / "new" / "f2"), peers,
                                                                ("seat/a", OTHER, "seat/x")), at="2026-11-26T14:00:00Z")
    assert cards[new]["history"][-1]["note"] == FILE_NOTE % (OTHER, "seat/x"), report
    repo, q, g, cid, _ = _first_round(tmp_path / "card", peers, ("seat/a", PT.PEER, "seat/p"))
    new = _refile(q, cid)
    f = OF._peers_file(OF._dir(tmp_path / "card" / "f2"), peers, ("seat/a", PT.PEER, "seat/p"))
    d = json.loads(f.read_text())
    d["offers"].append(dict(d["offers"][0], card=new))
    f.write_text(json.dumps(d))
    cards, _, _, report, _ = OF._round(repo, q, f, at="2026-11-26T14:00:00Z")
    assert cards[new]["history"][-1]["note"] == FILE_NOTE % (PT.PEER, "seat/p"), report


def test_which_card_an_offer_binds_on_todays_cards():
    """the three shapes of 2026-12-01: Q0045 took the file's offer and Q0171, its refile, is the rotation's; Q0110 was
    offered by the rule, so main's later offer at its path binds Q0119, and Q0168 after it is the rotation's; an offer
    no card took binds the first card at its path that waits"""
    P, A2 = "fam2-v1-unset-01", "fam3-v1-high-03"
    path, path2, path3, path4 = ("relays/claims/CLAIM_%s.md" % x for x in "abcd")

    def card(cid, status, path, *offers):
        hist = [{"at": "2026-12-01T%02d:00:00Z" % (i + 10), "status": "OFFERED", "note": n} for i, n in enumerate(offers)]
        return {"id": cid, "status": status, "branch": "chat1/web-seat", "card_path": path, "history": hist}
    cards = {"Q0045": card("Q0045", "AT_BANKING", path, FILE_NOTE % (P, "audit/p")),
             "Q0171": card("Q0171", "OFFERED", path, FILE_NOTE % (P, "audit/p")),
             "Q0110": card("Q0110", "NOT_BANKED", path2, "offered to %s on audit/p (%s)" % (P, IN.BY_THE_RULE)),
             "Q0119": card("Q0119", "RETURNED", path2, FILE_NOTE % (A2, "agy-002/verify")),
             "Q0168": card("Q0168", "AT_BANKING", path2, FILE_NOTE % (A2, "agy-002/verify")),
             "Q0011": card("Q0011", "RETURNED_AT_INTAKE", path3), "Q0012": card("Q0012", "FILED", path3),
             "Q0013": card("Q0013", "REPRODUCED", path3),
             "Q0089": card("Q0089", "WITHDRAWN", path4, "offered to %s on audit/p (%s)" % (P, IN.BY_THE_RULE)),
             "Q0101": card("Q0101", "REPRODUCED", path4)}
    offers = {("chat1/web-seat", path): {"code": P, "branch": "audit/p"},
              ("chat1/web-seat", path2): {"code": A2, "branch": "agy-002/verify"},
              ("chat1/web-seat", path3): {"code": A2, "branch": "agy-002/verify"},
              ("chat1/web-seat", path4): {"code": P, "branch": "audit/p"}}
    # Q0089's offer to the same peer was the rule's, not the file's: the file's offer is Q0101's
    assert IN.file_offers(offers, cards) == {"Q0045": offers[("chat1/web-seat", path)],
                                             "Q0119": offers[("chat1/web-seat", path2)],
                                             "Q0013": offers[("chat1/web-seat", path3)],
                                             "Q0101": offers[("chat1/web-seat", path4)]}
    # with none waiting but a FILED card (the offers tool's --all), the FILED card
    del cards["Q0013"]
    assert IN.file_offers(offers, cards)["Q0012"] == offers[("chat1/web-seat", path3)]


def test_a_card_offered_to_a_seat_out_of_the_rotation_is_drafted_again(tmp_path):
    """point 2: seat/p's code leaves the file's peers; the card OFFERED to it is offered again by the rotation, its
    history saying why, the old peer told by its listener; and the file's offer to seat/p is not followed. Main's code
    left it OFFERED to seat/p"""
    repo, q, g, cid, rec = _first_round(tmp_path / "out", [OTHER, PT.PEER], ("seat/a", PT.PEER, "seat/p"))
    cards, _, _, report, _ = OF._round(repo, q, OF._peers_file(OF._dir(tmp_path / "out" / "f2"), [OTHER],
                                                                ("seat/a", PT.PEER, "seat/p")), at="2026-11-26T14:00:00Z")
    rec = cards[cid]
    assert rec["status"] == "OFFERED" and IN.offered_to(rec) == (OTHER, "seat/x"), report
    last = rec["history"][-1]
    assert last["by"] == "runner" and last["at"] == "2026-11-26T14:00:00Z"
    assert last["note"] == "offered to %s on seat/x (%s) again: drafted again from %s on seat/p, which %s" % (
        OTHER, IN.BY_THE_RULE, PT.PEER, IN.OUT_OF_ROTATION)
    assert "%s OFFERED again, to %s on seat/x (from %s, which %s; by the offers tool's rule)" % (
        cid, OTHER, PT.PEER, IN.OUT_OF_ROTATION) in report
    assert "queue/OFFERS.json: 1 offer(s) name a seat not in its peers (%s), and are not followed" % PT.PEER in report
    assert IN.QS.queue_problems({k: json.dumps(v) for k, v in cards.items()}) == []
    L = _load("listen_for_m113", "scripts/seats/listen.py")
    assert any(k.startswith("reoffered:%s:" % cid) for k in L.queue_asks(cards, [], PT.PEER, {}))
    assert any(k.startswith("offered:%s:" % cid) for k in L.queue_asks(cards, [], OTHER, {}))
    # the next round leaves it where it is: the file's offer to seat/p does not take it back
    cards, _, _, report, _ = OF._round(repo, q, OF._peers_file(OF._dir(tmp_path / "out" / "f3"), [OTHER],
                                                                ("seat/a", PT.PEER, "seat/p")), at="2026-11-26T15:00:00Z")
    assert cards[cid]["history"][-1] == last, report


def test_a_card_whose_out_of_rotation_peer_sighted_its_note_stays(tmp_path):
    """point 2: once the seat's note for the card was sighted, the card stays with it, and the round says so"""
    repo, q, g, cid, rec = _first_round(tmp_path / "seen", [OTHER, PT.PEER], ("seat/a", PT.PEER, "seat/p"))
    PT._file_note(repo, g, PT._note(cid, rec["commit"], lines="DECISIVE: good = 13\n"))     # sighted, and refused
    cards, _, _, report, _ = OF._round(repo, q, OF._peers_file(OF._dir(tmp_path / "seen" / "f2"), [OTHER, PT.PEER]),
                                       at="2026-11-26T15:00:00Z")
    assert cards[cid]["status"] == "OFFERED" and any("peer note" in r and "refused" in r for r in report), report
    cards, _, _, report, _ = OF._round(repo, q, OF._peers_file(OF._dir(tmp_path / "seen" / "f3"), [OTHER]),
                                       at="2026-11-26T16:00:00Z")
    assert IN.offered_to(cards[cid]) == (PT.PEER, "seat/p"), report
    assert "%s stays with %s, which %s: its note on seat/p was sighted" % (cid, PT.PEER, IN.OUT_OF_ROTATION) in report


def test_the_offers_file_may_name_a_card_and_the_tool_drafts_so(tmp_path):
    """the file's form: "card" is allowed and must be a card's id; the same branch and path may then be offered once by
    path and once for each card named. The offers tool drafts an offer that names its card at a path the file holds,
    so that main can commit its draft as it stands (it drafted a second offer by path, which the file refuses)"""
    f = tmp_path / "OFFERS.json"
    one = {"branch": "seat/a", "path": "relays/claims/CLAIM_x.md", "peer": {"code": OTHER, "branch": "seat/x"}}
    f.write_text(json.dumps({"offers": [one, dict(one, card="Q0002"), dict(one, card="Q2"), dict(one, card="Q0002")]}))
    offers, bad = IN.read_offers(f)
    assert set(offers) == {("seat/a", "relays/claims/CLAIM_x.md"), ("seat/a", "relays/claims/CLAIM_x.md", "Q0002")}
    assert bad == ["offer 3: its card is not a card's id (Q and four digits or more)", "offer 4: the card is offered twice"]
    O = IN._offers_tool()
    cards = {"Q0001": {"id": "Q0001", "status": "RETURNED", "seat_code": "fam2-v5-high-01", "branch": "seat/a",
                       "card_path": "relays/claims/CLAIM_x.md",
                       "history": [{"at": "t", "status": "OFFERED", "note": FILE_NOTE % (OTHER, "seat/x")}]},
             "Q0002": {"id": "Q0002", "status": "REPRODUCED", "seat_code": "fam2-v5-high-01", "branch": "seat/a",
                       "card_path": "relays/claims/CLAIM_x.md", "history": []}}
    _, drafts, new = O.draft(cards, {("seat/a", "relays/claims/CLAIM_x.md"): one["peer"]},
                             [(OTHER, "seat/x"), (PT.PEER, "seat/p")], CODES)
    assert [d["card"] for d in drafts] == ["Q0002"] and new == [
        {"branch": "seat/a", "path": "relays/claims/CLAIM_x.md", "card": "Q0002", "peer": {"code": PT.PEER, "branch": "seat/p"}}]
    f.write_text(json.dumps({"offers": [one] + new}))
    assert IN.read_offers(f)[1] == []


def test_a_card_offered_at_a_path_another_card_s_file_offer_binds_still_moves_the_rotation(tmp_path, monkeypatch):
    """the offers each card's history holds all move the rotation, also where the file's offer at the path binds another
    card: Q0171, offered by the rule to A2 at the path whose file offer Q0045 took, moves the rotation past A2, so the next
    card takes C (it took A2 again when Q0171's own offer was not read, the file's offer being at its path)"""
    M108 = _load("m108_for_m113", "tests/test_queue_offers_refile_m108.py")
    P, A2, C = M108.P, M108.A2, M108.C
    peers = [(A2, "agy-002/verify"), (C, "chat1/web-seat"), (P, "audit/physical-bridge-2026-09-05")]
    cards = {"Q0045": M108._card("Q0045", "AT_BANKING", [("OFFERED", FILE_NOTE % (P, "audit/physical-bridge-2026-09-05"))],
                                 code="fam4-v1-high-01"),
             "Q0171": M108._card("Q0171", "OFFERED", [("OFFERED", "offered to %s on agy-002/verify (%s)" % (A2, IN.BY_THE_RULE))],
                                 code="fam4-v1-high-01"),
             "Q0200": M108._card("Q0200", "REPRODUCED", [("REPRODUCED", "rerun")], code="fam4-v1-high-01",
                                 path="relays/claims/CLAIM_other.md")}
    O = IN._offers_tool()
    monkeypatch.setattr(O, "peers_now", lambda root, at, order, codes, banking: (list(peers), []))
    monkeypatch.setattr(IN, "_offers_tool", lambda: O)
    f = tmp_path / "OFFERS.json"
    f.write_text(json.dumps({"note": "", "offers": [], "peers": [p[0] for p in peers]}), encoding="utf-8")
    offers = {(cards["Q0045"]["branch"], cards["Q0045"]["card_path"]): {"code": P, "branch": "audit/physical-bridge-2026-09-05"}}
    auto, _, _ = IN.by_the_rule(cards, offers, M108.OT.CODES, ROOT, M108.OT.AT, f, None)
    assert auto == {"Q0200": {"code": C, "branch": "chat1/web-seat"}}, auto


def test_a_card_offered_out_of_the_rotation_that_a_live_offer_of_the_file_binds_is_re_offered_by_the_file(tmp_path):
    """point 2 beside main's file: main re-pointed the paths of Q0171, Q0174 and Q0176 to live peers on 2026-12-02. A card
    OFFERED to a seat out of the rotation that a live offer of the file binds is offered again by the file (M91's
    re-offer), once, not drafted by the rotation first and re-offered after"""
    repo, q, g, cid, rec = _first_round(tmp_path / "file", [OTHER, PT.PEER], ("seat/a", PT.PEER, "seat/p"))
    n = len(rec["history"])
    cards, _, _, report, _ = OF._round(repo, q, OF._peers_file(OF._dir(tmp_path / "file" / "f2"), [OTHER],
                                                                ("seat/a", OTHER, "seat/x")), at="2026-11-26T14:00:00Z")
    rec = cards[cid]
    assert IN.offered_to(rec) == (OTHER, "seat/x") and len(rec["history"]) == n + 1, report
    assert rec["history"][-1]["note"].startswith(FILE_NOTE % (OTHER, "seat/x") + " again: re-offered from %s" % PT.PEER)
    assert "%s OFFERED again, to %s on seat/x (from %s)" % (cid, OTHER, PT.PEER) in report
