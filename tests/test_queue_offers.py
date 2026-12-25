"""2026-11-28 (the framework's thin path; register row P-885; main's M79): the offers to peers, main's
queue/OFFERS.json, and the runner's move from REPRODUCED to OFFERED.

The queue's branch is written by the runner's key alone, so main cannot offer a card by hand there. On a repository built
here: a REPRODUCED card whose offer holds is OFFERED by the runner, its note naming the peer; a card with no offer stays
REPRODUCED and the report says so; an offer to the card's own seat, its own family, or a branch that is not the code's is
refused; the offered peer's note is taken, and another seat's note, or a note in another code, is refused. The file's
form is planted rule by rule."""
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


PT = _load("peer_tests_for_the_offers", "tests/test_queue_peer_note.py")
SR = _load("small_record_for_test_queue_offers", "tests/queue_small_record.py")
IN, T = PT.IN, PT.T
OTHER = "fam4-v1-high-01"
CODES = {"seat/a": "fam2-v5-high-01", "seat/p": PT.PEER, "seat/x": OTHER, "seat/kin": "fam2-v6-high-02"}
REFS = [("a", "origin/seat/a"), ("p", "origin/seat/p"), ("x", "origin/seat/x")]


def _reproduced(tmp_path):
    repo, q = tmp_path / "repo", tmp_path / "queue"
    repo.mkdir(parents=True)
    g = PT._g(repo)
    g("init", "-q", "-b", "seat/a")
    (repo / "s_good.py").write_text(T._script("good"), encoding="utf-8")
    g("add", "-A")
    g("commit", "-q", "-m", "the script")
    stated = g("rev-parse", "HEAD").strip()
    (repo / "relays" / "claims").mkdir(parents=True)
    (repo / "relays" / "claims" / "CLAIM_good.md").write_text(T._card("a count that holds", "good", stated=stated),
                                                              encoding="utf-8")
    g("add", "-A")
    g("commit", "-q", "-m", "a card")
    g("update-ref", "refs/remotes/origin/seat/a", "HEAD")
    return repo, q, g


def _offers(tmp_path, *offers):
    f = tmp_path / "OFFERS.json"
    f.write_text(json.dumps({"note": "n", "offers": [
        {"branch": b, "path": "relays/claims/CLAIM_good.md", "peer": {"code": c, "branch": pb}} for b, c, pb in offers]}))
    return f


def _round(repo, q, offers, at="2026-11-26T12:00:00Z"):
    out = IN.round_(q, root=repo, record_root=SR.record(), refs=REFS, codes=CODES, at=at, limit=60, allow_static=True, offers_file=offers)
    IN.write(q, out[0], out[1], out[2])
    return out


def test_a_reproduced_card_with_an_offer_is_offered_by_the_runner_and_one_with_none_stays_m79(tmp_path):
    repo, q, g = _reproduced(tmp_path / "none")
    cards, _, _, report, status = _round(repo, q, _offers(tmp_path / "none"))
    (cid, rec), = cards.items()
    assert status == 0 and rec["status"] == "REPRODUCED", report
    assert "%s REPRODUCED, and queue/OFFERS.json offers it to no peer yet" % cid in report
    repo, q, g = _reproduced(tmp_path / "one")
    cards, _, _, report, status = _round(repo, q, _offers(tmp_path / "one", ("seat/a", PT.PEER, "seat/p")))
    (cid, rec), = cards.items()
    assert rec["status"] == "OFFERED" and rec["history"][-1]["by"] == "runner", report
    assert rec["history"][-1]["note"] == "offered to %s on seat/p (queue/OFFERS.json)" % PT.PEER
    assert IN.offered_to(rec) == (PT.PEER, "seat/p")
    assert IN.QS.queue_problems({k: json.dumps(v) for k, v in cards.items()}) == []


def test_an_offer_to_the_cards_own_seat_its_own_family_or_a_branch_not_the_codes_is_refused_m79(tmp_path):
    for i, (code, branch, words) in enumerate((("fam2-v5-high-01", "seat/a", "the card's own seat"),
                                               ("fam2-v6-high-02", "seat/kin", "the card's own family (fam2)"),
                                               (OTHER, "seat/p", "seat/p is %s in queue/SEAT_CODES.json, not %s" % (PT.PEER, OTHER)),
                                               (OTHER, "seat/nowhere", "is not in queue/SEAT_CODES.json"))):
        repo, q, g = _reproduced(tmp_path / str(i))
        cards, _, _, report, _ = _round(repo, q, _offers(tmp_path / str(i), ("seat/a", code, branch)))
        (cid, rec), = cards.items()
        assert rec["status"] == "REPRODUCED" and any("its offer in queue/OFFERS.json is refused" in r and words in r
                                                     for r in report), (words, report)


def test_only_the_offered_peers_note_is_taken_m79(tmp_path):
    # the offered peer's note is taken
    repo, q, g = _reproduced(tmp_path / "ok")
    offers = _offers(tmp_path / "ok", ("seat/a", PT.PEER, "seat/p"))
    cards, *_ = _round(repo, q, offers)
    (cid, rec), = cards.items()
    PT._file_note(repo, g, PT._note(cid, rec["commit"]))
    cards, _, att, report, _ = _round(repo, q, offers, at="2026-11-26T14:00:00Z")
    assert "PEERED" in [e["status"] for e in cards[cid]["history"]], report
    # another seat's note, on its own branch, is refused, and the card stays OFFERED
    repo, q, g = _reproduced(tmp_path / "other")
    offers = _offers(tmp_path / "other", ("seat/a", PT.PEER, "seat/p"))
    cards, *_ = _round(repo, q, offers)
    (cid, rec), = cards.items()
    PT._file_note(repo, g, PT._note(cid, rec["commit"], peer=OTHER), branch="seat/x")
    cards, _, att, report, _ = _round(repo, q, offers, at="2026-11-26T14:00:00Z")
    assert cards[cid]["status"] == "OFFERED", report
    assert any("on origin/seat/x is refused: the card is offered to %s on seat/p" % PT.PEER in r for r in report), report
    # a note on the offered branch in another seat's code is refused too
    repo, q, g = _reproduced(tmp_path / "code")
    offers = _offers(tmp_path / "code", ("seat/a", PT.PEER, "seat/p"))
    cards, *_ = _round(repo, q, offers)
    (cid, rec), = cards.items()
    PT._file_note(repo, g, PT._note(cid, rec["commit"], peer=OTHER))
    cards, _, att, report, _ = _round(repo, q, offers, at="2026-11-26T14:00:00Z")
    assert cards[cid]["status"] == "OFFERED" and "is not the offered peer" in att[cid]["peer"]["reasons"][0], report


def test_the_offers_file_form_and_the_one_shipped(tmp_path):
    f = tmp_path / "o.json"
    good = {"branch": "seat/a", "path": "relays/claims/CLAIM_good.md", "peer": {"code": PT.PEER, "branch": "seat/p"}}
    for offers, words in (([dict(good, name="x")], "holds exactly branch, path and peer"),
                          ([dict(good, peer={"code": PT.PEER})], "holds exactly branch, path and peer"),
                          ([dict(good, peer={"code": "a name", "branch": "seat/p"})], "the peer's code"),
                          ([dict(good, path="docs/x.md")], "not under relays/claims/"),
                          ([dict(good, branch="../x")], "the card's branch is not a branch's name"),
                          ([good, dict(good)], "the card is offered twice")):
        f.write_text(json.dumps({"note": "n", "offers": offers}))
        offers_read, bad = IN.read_offers(f)
        assert any(words in b for b in bad), (words, bad)
    f.write_text("not json")
    assert IN.read_offers(f) == ({}, ["queue/OFFERS.json is not JSON"])
    assert IN.read_offers(tmp_path / "absent.json") == ({}, [])
    shipped, bad = IN.read_offers(ROOT / "queue" / "OFFERS.json")
    assert bad == [], bad


def _pins(repo, g, *branches):
    """a Pins table naming the peers' branches, each branch with a commit of its own (moved now, so live)"""
    rows = "".join("| p%d | `origin/%s` | `%s` | today | test |\n" % (i, b, "0" * 9) for i, b in enumerate(branches))
    (repo / "docs").mkdir(exist_ok=True)
    (repo / "docs" / "HARVEST_LEDGER.md").write_text("# ledger\n\n## Pins\n\n| seat | branch | pin | pinned at | by arc |\n"
                                                     "|---|---|---|---|---|\n" + rows + "\n## The rows\n", encoding="utf-8")
    for b in branches:
        g("update-ref", "refs/remotes/origin/%s" % b, "HEAD")


def _peers_file(tmp_path, peers, *offers):
    f = _offers(tmp_path, *offers)
    d = json.loads(f.read_text())
    f.write_text(json.dumps(dict(d, peers=peers)))
    return f


def test_the_round_offers_a_card_the_file_does_not_by_the_offers_tools_rule_m87(tmp_path):
    """main's M87 A: no card waits for main to commit queue/OFFERS.json. The round offers each REPRODUCED card the file
    does not, by the offers tool's own rule (main's peers in main's order, each on its live branch of the Pins table,
    another family than the card's), its note saying so and read back as the offered peer; main's file still decides
    where it offers; and with no live peer the card waits, saying why"""
    repo, q, g = _reproduced(tmp_path / "rule")
    _pins(repo, g, "seat/x", "seat/p")
    offers = _peers_file(tmp_path / "rule", [OTHER, PT.PEER])
    cards, _, _, report, status = _round(repo, q, offers)
    (cid, rec), = cards.items()
    assert status == 0 and rec["status"] == "OFFERED", report
    note = rec["history"][-1]["note"]
    assert note == "offered to %s on seat/x (%s)" % (OTHER, IN.BY_THE_RULE) and rec["history"][-1]["by"] == "runner"
    assert IN.offered_to(rec) == (OTHER, "seat/x")                       # the peer note is taken from this peer alone
    assert "%s OFFERED to %s on seat/x (by the offers tool's rule)" % (cid, OTHER) in report
    # the same rule as the tool's own draft
    O = IN._offers_tool()
    the_peers, _ = O.peers_now(repo, "2026-11-26T12:00:00Z", [OTHER, PT.PEER], CODES, IN.BK.seats())
    assert the_peers[0] == (OTHER, "seat/x")
    # main's file still decides: an offer there is the one made
    repo, q, g = _reproduced(tmp_path / "file")
    _pins(repo, g, "seat/x", "seat/p")
    cards, _, _, report, _ = _round(repo, q, _peers_file(tmp_path / "file", [OTHER, PT.PEER], ("seat/a", PT.PEER, "seat/p")))
    (cid, rec), = cards.items()
    assert rec["history"][-1]["note"] == "offered to %s on seat/p (queue/OFFERS.json)" % PT.PEER
    # no live peer of another family: the card waits, and the report says why
    repo, q, g = _reproduced(tmp_path / "none")
    _pins(repo, g, "seat/kin")
    cards, _, _, report, _ = _round(repo, q, _peers_file(tmp_path / "none", ["fam2-v6-high-02"]))
    (cid, rec), = cards.items()
    assert rec["status"] == "REPRODUCED" and "%s REPRODUCED, and queue/OFFERS.json offers it to no peer yet" % cid in report
    # CHANGED 2026-12-01 (main's M108): the line's words; it read "the offers tool's rule finds no live peer of another family"
    assert any(r.startswith("%s: the offers tool's rule offers it to no peer; the live peers it found:" % cid) for r in report)


def test_the_rule_s_rotation_counts_the_offers_the_round_made_before_m87(tmp_path):
    """an offer the round made earlier (read from the card's own history) moves the rotation as the file's offers do, so
    the next card takes the next peer"""
    repo, q, g = _reproduced(tmp_path)
    _pins(repo, g, "seat/x", "seat/p")
    offers = _peers_file(tmp_path, [OTHER, PT.PEER])
    one = {"branch": "seat/a", "card_path": "relays/claims/CLAIM_1.md", "status": "OFFERED", "seat_code": "fam2-v5-high-01",
           "history": [{"status": "OFFERED", "note": "offered to %s on seat/x (%s)" % (OTHER, IN.BY_THE_RULE)}]}
    two = dict(one, card_path="relays/claims/CLAIM_2.md", status="REPRODUCED", history=[{"status": "REPRODUCED", "note": ""}])
    # CHANGED 2026-12-01 (main's M108): by_the_rule also returns the live peers found; it read "auto, _ = ..."
    auto, _, _ = IN.by_the_rule({"Q0001": one, "Q0002": two}, {}, CODES, repo, "2026-11-26T12:00:00Z", offers)
    assert auto == {"Q0002": {"code": PT.PEER, "branch": "seat/p"}}
    assert IN.offered_to(one) == (OTHER, "seat/x")


def _dir(p):
    p.mkdir(parents=True, exist_ok=True)
    return p


def test_an_offered_card_with_no_note_sighted_is_offered_again_to_the_file_s_new_peer_m91(tmp_path):
    """main's M91 (a): an OFFERED card whose peer has sighted no note is offered again when queue/OFFERS.json names another
    peer; OFFERED to OFFERED, its 72 hours starting again, the old peer told by its listener; once the old peer's note
    was sighted, the card stays with it"""
    repo, q, g = _reproduced(tmp_path / "again")
    cards, _, _, report, _ = _round(repo, q, _offers(tmp_path / "again", ("seat/a", PT.PEER, "seat/p")))
    (cid, rec), = cards.items()
    assert rec["status"] == "OFFERED" and IN.offered_to(rec) == (PT.PEER, "seat/p")
    cards, _, _, report, _ = _round(repo, q, _offers(_dir(tmp_path / "again2"), ("seat/a", OTHER, "seat/x")),
                                    at="2026-11-29T12:00:00Z")
    rec = cards[cid]
    assert rec["status"] == "OFFERED" and IN.offered_to(rec) == (OTHER, "seat/x"), report
    last = rec["history"][-1]
    assert last["by"] == "runner" and last["at"] == "2026-11-29T12:00:00Z" and "re-offered from %s on seat/p" % PT.PEER in last["note"]
    assert "%s OFFERED again, to %s on seat/x (from %s)" % (cid, OTHER, PT.PEER) in report
    assert IN.QS.queue_problems({k: __import__("json").dumps(v) for k, v in cards.items()}) == []
    # the 72 hours count from the re-offer: 71 hours after it, the card is still offered
    cards, _, _, report, _ = _round(repo, q, _offers(_dir(tmp_path / "again3"), ("seat/a", OTHER, "seat/x")),
                                    at="2026-12-02T11:00:00Z")
    assert cards[cid]["status"] == "OFFERED", report
    # the listener: the old peer is told its note is no longer asked, the new one that it is
    L = _load("listen_for_the_reoffer", "scripts/seats/listen.py")
    old = L.queue_asks(cards, [], PT.PEER, {})
    assert any(k.startswith("reoffered:%s:" % cid) for k in old) and not any(k.startswith("offered:") for k in old)
    assert any(k.startswith("offered:%s:" % cid) for k in L.queue_asks(cards, [], OTHER, {}))


def test_a_card_whose_peer_s_note_was_sighted_is_not_offered_again_m91(tmp_path):
    repo, q, g = _reproduced(tmp_path / "seen")
    cards, _, _, _, _ = _round(repo, q, _offers(tmp_path / "seen", ("seat/a", PT.PEER, "seat/p")))
    (cid, rec), = cards.items()
    PT._file_note(repo, g, PT._note(cid, rec["commit"], lines="DECISIVE: good = 13\n"))     # sighted, and refused
    cards, _, _, report, _ = _round(repo, q, _offers(_dir(tmp_path / "seen2"), ("seat/a", PT.PEER, "seat/p")),
                                    at="2026-11-26T15:00:00Z")
    assert cards[cid]["status"] == "OFFERED" and any("peer note" in r and "refused" in r for r in report), report
    cards, _, _, report, _ = _round(repo, q, _offers(_dir(tmp_path / "seen3"), ("seat/a", OTHER, "seat/x")),
                                    at="2026-11-26T16:00:00Z")
    assert IN.offered_to(cards[cid]) == (PT.PEER, "seat/p")
    assert "%s: its re-offer to %s is refused: %s's note on seat/p was sighted" % (cid, OTHER, PT.PEER) in report
