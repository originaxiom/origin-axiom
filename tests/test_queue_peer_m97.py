"""2026-11-29 (main's M97; the framework's thin path; register row P-885): three points from chat1's peer notes.

1. The run written for the rerun from a note said "depends on the standard library" whatever the note's script imports;
   it now states the note's own `depends`, refused when one is not an allowed package.
2. The other-family flag saw only the card's own seat: Q0021 and Q0023, second computations of fam1-v1-unset-04's cards,
   were checked "from another family" by a peer of that seat's family. The flag now sees through to the seats whose cards
   a card verifies (its `second computation` field: seat codes, and queue ids), and the round's line says so.
3. A note graded re-derived counted whatever share of the card it covered. The note may say which of the card's decisive
   lines it checks (`covers`); "re-derived" stands only when it covers them all, and is otherwise "re-derived in part";
   the check, which the banking seats read, records the coverage."""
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


PT = _load("peer_tests_for_m97", "tests/test_queue_peer_note.py")
SR = _load("small_record_for_test_queue_peer_m97", "tests/queue_small_record.py")
IN, PN, T = PT.IN, PT.PN, PT.T
TWO = ("import sys\nif '--plant' in sys.argv:\n    raise SystemExit(1)\nprint('DECISIVE: good = 12')\n"
       "print('DECISIVE: twice = 24')\n")
PEER_TWO = ("import sys\nif '--plant' in sys.argv:\n    raise SystemExit(1)\nn = sum(1 for _ in range(12))\n"
            "print('DECISIVE: good =', n)\n")


def _setup(tmp_path, second="none"):
    """a producer's card with two decisive lines and the second-computation field given, reproduced and offered"""
    repo, q = tmp_path / "repo", tmp_path / "queue"
    repo.mkdir(parents=True)
    g = PT._g(repo)
    g("init", "-q", "-b", "seat/a")
    (repo / "s_good.py").write_text(TWO, encoding="utf-8")
    g("add", "-A")
    g("commit", "-q", "-m", "the script")
    stated = g("rev-parse", "HEAD").strip()
    n, d = IN.RR.decisive("DECISIVE: good = 12\nDECISIVE: twice = 24\n")
    text = T._card("a count that holds", "good", h=hashlib.sha256(TWO.encode()).hexdigest()[:16], stated=stated)
    text = text.replace("- decisive lines: 1 lines", "- decisive lines: %d lines" % n)
    text = "\n".join(("- decisive lines: %d lines marked \"DECISIVE:\", SHA-256 %s" % (n, d)) if l.startswith("- decisive lines:")
                     else ("- second computation: %s" % second) if l.startswith("- second computation:") else l
                     for l in text.split("\n"))
    (repo / "relays" / "claims").mkdir(parents=True)
    (repo / "relays" / "claims" / "CLAIM_good.md").write_text(text, encoding="utf-8")
    g("add", "-A")
    g("commit", "-q", "-m", "a card")
    g("update-ref", "refs/remotes/origin/seat/a", "HEAD")
    cards, log, att, rep, st = IN.round_(q, root=repo, record_root=SR.record(), refs=[("a", "origin/seat/a")], codes=PT.CODES,
                                         at="2026-11-26T12:00:00Z", limit=60, allow_static=True)
    (cid, rec), = cards.items()
    assert st == 0 and rec["status"] == "REPRODUCED", rep
    rec["history"].append({"at": "2026-11-26T13:00:00Z", "status": "OFFERED", "by": "runner",
                           "note": "offered to %s on seat/p (queue/OFFERS.json)" % PT.PEER})
    rec["status"] = "OFFERED"
    IN.write(q, cards, log, att)
    return repo, q, cid, g, rec


def _peer(tmp_path, second="none", other=None, **note):
    repo, q, cid, g, rec = _setup(tmp_path, second)
    if other:                                     # another card in the queue, of the seat `other`, as Q0002
        cards, log = IN.read_queue_dir(q)
        cards["Q0002"] = dict(json.loads(json.dumps(rec)), id="Q0002", seat_code=other)
        IN.write(q, cards, log, {})
    n = PT._note(cid, rec["commit"], script_text=PEER_TWO, finding=note.pop("finding", "extended"))
    if "depends" in note:
        n["script"]["depends"] = note.pop("depends")
    n.update(note)
    PT._file_note(repo, g, n, script_text=PEER_TWO)
    cards, _, att, report, status = PT._round(repo, q)
    assert status == 0, report
    return cards[cid], att[cid]["peer"], report


def test_the_run_written_for_the_rerun_states_the_notes_own_dependencies():
    n = PT._note("Q0001", "0" * 40)
    assert "depends on what the note does not state," in PN._as_card(n)
    n["script"]["depends"] = ["mpmath", "sympy"]
    card = PN._as_card(n)
    assert "depends on mpmath and sympy, run as" in card
    m = IN.CF.SCRIPT.match(IN.CF.read(card)[1]["decisive script"])          # the card form reads it as a card's
    assert m and m.group(2) == "mpmath and sympy"
    for bad, words in ((["mpmath", "pandas"], "depends on what is not allowed: pandas"), ([], "is not a list"),
                       (["mpmath", "mpmath"], "each named once"), ("mpmath", "is not a list")):
        n["script"]["depends"] = bad
        assert any(words in b for b in PN.form_problems(n)), (bad, words)
    n["script"]["depends"] = ["the standard library", "python-flint"]
    assert PN.form_problems(n) == []
    n["script"]["other"] = 1
    assert any("script is not" in b for b in PN.form_problems(n))


def test_a_note_covering_every_decisive_line_is_re_derived_and_one_covering_part_is_re_derived_in_part(tmp_path):
    rec, peer, _ = _peer(tmp_path / "all", covers=[1, 2])
    assert peer["grade"] == "re-derived" and peer["covers"] == {"lines": [1, 2], "of": 2, "whole": True}
    assert "graded re-derived;" in [e for e in rec["history"] if e["status"] == "PEERED"][0]["note"] + ";"
    rec, peer, _ = _peer(tmp_path / "part", covers=[1])
    assert peer["grade"] == "re-derived in part" and peer["covers"] == {"lines": [1], "of": 2, "whole": False}
    line = [e for e in rec["history"] if e["status"] == "PEERED"][0]["note"]
    assert "graded re-derived in part (covering lines 1 of the card's 2 decisive lines)" in line, line
    rec, peer, _ = _peer(tmp_path / "unsaid")
    assert peer["grade"] == "re-derived in part" and peer["covers"]["lines"] is None
    assert "(covering none stated of the card's 2 decisive lines)" in [e for e in rec["history"] if e["status"] == "PEERED"][0]["note"]
    rec, peer, report = _peer(tmp_path / "beyond", covers=[1, 3])
    assert rec["status"] == "OFFERED" and any("covers line 3 of the card's decisive lines, and the card has 2" in r
                                              for r in report), report


def test_a_reproduced_note_covers_the_whole_card_and_may_not_say_otherwise(tmp_path):
    repo, q, cid, g, rec = _setup(tmp_path / "r")
    n = PT._note(cid, rec["commit"], script_text=TWO, lines="DECISIVE: good = 12\nDECISIVE: twice = 24\n")
    n["script"]["path"] = "peer/two.py"
    n["script"].update(run_as="python3 peer/two.py", control="python3 peer/two.py --plant")
    PT._file_note(repo, g, n, script_text=TWO)
    cards, _, att, report, _ = PT._round(repo, q)
    assert att[cid]["peer"]["covers"] == {"lines": [1, 2], "of": 2, "whole": True}, report
    repo, q, cid, g, rec = _setup(tmp_path / "r1")
    n = dict(n, card=cid, card_commit=rec["commit"], covers=[1])
    PT._file_note(repo, g, n, script_text=TWO)
    cards, _, att, report, _ = PT._round(repo, q)
    assert cards[cid]["status"] == "OFFERED" and any("says reproduced, which matches every decisive line" in r for r in report)
    for covers in ([], [0], [2, 1], [1, 1], ["1"], 1, [True]):
        assert any("covers is not" in b for b in PN.form_problems(dict(n, covers=covers))), covers


def test_the_other_family_is_held_against_the_seats_whose_cards_the_card_verifies(tmp_path):
    rec, peer, _ = _peer(tmp_path / "plain", covers=[1, 2])
    assert peer["other_family"] is True and peer["verified_seats"] == []
    # the peer is fam3; the card verifies a fam3 seat's cards: not a check from another family, and the line says why
    rec, peer, _ = _peer(tmp_path / "through", covers=[1, 2],
                         second="the independent second computation verifying fam3-v1-high-02 on origin/x: SM-C11")
    assert peer["other_family"] is False and peer["verified_seats"] == ["fam3-v1-high-02"]
    line = [e for e in rec["history"] if e["status"] == "PEERED"][0]["note"]
    assert "not a check from another family: the peer is of fam3, as the card's seat or fam3-v1-high-02, whose cards it " \
           "verifies, is" in line, line
    # a seat of a fourth family verified: the peer's family is still another one, and the line names the seat
    rec, peer, _ = _peer(tmp_path / "fourth", covers=[1, 2], second="verifies fam4-v2-max-01's cards")
    assert peer["other_family"] is True
    assert "a check from another family than the card's seat and fam4-v2-max-01, whose cards it verifies" in \
        [e for e in rec["history"] if e["status"] == "PEERED"][0]["note"]


def test_the_round_resolves_a_queue_card_named_in_the_field_to_its_seat(tmp_path):
    rec, peer, report = _peer(tmp_path / "q", covers=[1, 2], second="recomputes Q0002's count", other="fam3-v1-high-02")
    assert peer["verified_seats"] == ["fam3-v1-high-02"] and peer["other_family"] is False, report


def test_the_seats_a_card_verifies_are_read_from_codes_and_from_the_queues_cards():
    card = T._card("x", "good").replace("- second computation: none",
                                        "- second computation: recomputes Q0007 and fam1-v1-unset-04's SM-R581, and Q0999")
    rec = {"seat_code": "fam2-v5-high-01"}
    cards = {"Q0007": {"seat_code": "fam5-v1-high-01"}, "Q0008": {"seat_code": "fam6-v1-high-01"}}
    assert PN.verified_seats(card, rec, cards) == ["fam1-v1-unset-04", "fam5-v1-high-01"]
    assert PN.verified_seats(card, rec) == ["fam1-v1-unset-04"]                 # without the queue, the codes alone
    own = card.replace("fam1-v1-unset-04", "fam2-v5-high-01")
    assert PN.verified_seats(own, rec, cards) == ["fam5-v1-high-01"]           # the card's own seat is not among them
    assert PN.verified_seats(T._card("x", "good"), rec, cards) == []
