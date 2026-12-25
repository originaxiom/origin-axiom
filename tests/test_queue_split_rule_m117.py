"""2026-12-02 (main's M117; the framework's thin path; register row P-885): a seat's split settles itself by the author's
rule.

The author's rule for a seat's split: RETURNED when the returning reason holds or cannot be shown wrong; VERIFIED only
after main recomputes the disputed point. In practice main settled RETURNED by hand and seats waited: Q0155 waited three
rounds after main thought it settled, because main had signed the entry with its seat code. A SPLIT card of a seat's that
queue/SETTLEMENTS.json names in no entry 6 hours after the round that split it is now moved RETURNED by the round, its
history quoting the returning verdict's reason; main's entry before then wins; main's own cards never move by the rule."""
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


ST = _load("settlement_tests_for_m117", "tests/test_queue_settlements.py")
SR = _load("small_record_for_test_queue_split_rule_m117", "tests/queue_small_record.py")
IN = ST.IN
RULE = "settled by the author's rule (main wrote no VERIFIED after a recomputation)"


def _round(main, q, f, at):
    out = IN.round_(q, root=main, record_root=main, refs=[], codes={"seat/a": ST.SEAT}, at=at, limit=60, allow_static=True,
                    settlements_file=f, offers_file=main / "queue" / "OFFERS.json")
    IN.write(q, out[0], out[1], out[2])
    return out


def test_a_seats_split_with_no_settlement_moves_returned_at_six_hours(tmp_path):
    """split at 15:00: at 20:59 it waits, the report naming when the rule returns it; at 21:00 the round moves it
    RETURNED, by the runner, its note naming the rule; the queue holds its schema; the producer's listener is told"""
    main, q, f, _ = ST._setup(tmp_path, {"Q0001": ST._card("Q0001")}, [])
    cards, _, _, report, status = _round(main, q, f, "2026-11-28T20:59:00Z")
    assert status == 0 and cards["Q0001"]["status"] == "SPLIT", report
    assert "Q0001: by the author's rule the round returns it from 2026-11-28T21:00:00Z, 6 hours after its split, unless main " \
           "settles it first" in report
    cards, _, _, report, status = _round(main, q, f, "2026-11-28T21:00:00Z")
    rec = cards["Q0001"]
    assert status == 0 and rec["status"] == "RETURNED", report
    last = rec["history"][-1]
    assert last["by"] == "runner" and last["at"] == "2026-11-28T21:00:00Z"
    assert last["note"].startswith(RULE + ": 6 hours after the split of 2026-11-28T15:00:00Z, queue/SETTLEMENTS.json names "
                                   "no settlement; ")
    assert any(r.startswith("Q0001 RETURNED (%s; " % RULE) for r in report), report
    assert IN.QS.queue_problems({k: json.dumps(v) for k, v in cards.items()}) == []
    L = _load("listen_for_m117", "scripts/seats/listen.py")
    assert any("Q0001" in k for k in L.queue_asks(cards, [], ST.SEAT, {}))


def test_mains_entry_before_six_hours_wins(tmp_path):
    """an entry in the file wins, VERIFIED after a recomputation or RETURNED; an entry the round refuses, or one naming
    the card twice, holds the rule back too: main's file speaks for the card, and the report says what is wrong"""
    main, q, f, _ = ST._setup(tmp_path / "v", {"Q0001": ST._card("Q0001")},
                              [ST._s(outcome="VERIFIED", why="main recomputed the disputed point: it holds as filed")])
    cards, _, _, report, _ = _round(main, q, f, "2026-11-28T21:00:00Z")
    assert cards["Q0001"]["status"] == "VERIFIED" and cards["Q0001"]["history"][-1]["by"] == "main", report
    for i, entries in enumerate(([ST._s(by=IN.QS.MAIN_CODE)], [ST._s(), ST._s(outcome="VERIFIED")])):
        main, q, f, _ = ST._setup(tmp_path / str(i), {"Q0001": ST._card("Q0001")}, entries)
        cards, _, _, report, _ = _round(main, q, f, "2026-11-29T09:00:00Z")
        assert cards["Q0001"]["status"] == "SPLIT", (entries, report)
        assert not any(RULE in r for r in report)
        assert "Q0001: the author's rule waits: queue/SETTLEMENTS.json names Q0001 in an entry the round does not take " \
               "(said above)" in report, report


def test_mains_own_split_never_moves_by_the_rule(tmp_path):
    main, q, f, _ = ST._setup(tmp_path, {"Q0001": ST._card("Q0001", code=IN.QS.MAIN_CODE)}, [])
    cards, _, _, report, _ = _round(main, q, f, "2026-12-05T09:00:00Z")
    assert cards["Q0001"]["status"] == "SPLIT", report
    assert not any(RULE in r or "by the author's rule" in r for r in report)
    assert "Q0001 SPLIT, waits for its settlement: queue/SETTLEMENTS.json on main settles it not yet" in report
    assert "Q0001: a split on main's own card waits for the author or the auditor; the author's rule does not move it" \
        in report


import pytest


@pytest.mark.parametrize("v1, v2, quoted", [("ACCEPT", "RETURN", "V2's RETURN"), ("REFUSE", "RETURN", "V2's RETURN"),
                                            ("ACCEPT", "REFUSE", "V2's REFUSE")])
def test_the_note_quotes_the_returning_verdicts_reason(tmp_path, v1, v2, quoted):
    """through banking, six hours after the split: the note quotes the verdict that does not accept, a RETURN before a
    REFUSE, and never an ACCEPT"""
    BT = _load("banking_tests_for_m117", "tests/test_queue_banking.py")
    rec, att, report = BT._bank(tmp_path, {"V1": v1, "V2": v2})
    assert rec["status"] == "SPLIT", report
    since = IN.split_at(rec)
    q, repo = tmp_path / "queue", tmp_path / "repo"
    refs = [("a", "origin/seat/a")] + [(v, "origin/" + s["branch"]) for v, s in BT.SEATS.items()]
    at = IN._later(since, IN.SPLIT_HOURS)
    out = IN.round_(q, root=repo, record_root=SR.record(), refs=refs, codes=BT.PT.CODES, at=at, limit=60, allow_static=True,
                    seats_file=tmp_path / "BANKING_SEATS.json", settlements_file=tmp_path / "none.json")
    rec = out[0][rec["id"]]
    assert rec["status"] == "RETURNED", out[3]
    reason = "recomputed the count with code of my own; it holds as filed."
    assert rec["history"][-1]["note"].endswith(quoted + ": " + reason), rec["history"][-1]["note"]


def test_the_schema_lets_the_runner_return_a_seats_split_and_nothing_more():
    def card(code, last):
        c = ST._card("Q0001", code=code)
        c["history"].append({"at": "2026-11-28T21:00:00Z", "status": last, "by": "runner", "note": RULE})
        c["status"] = last
        return {"Q0001": json.dumps(c)}
    assert IN.QS.queue_problems(card(ST.SEAT, "RETURNED")) == []
    assert any("settled by" in b for b in IN.QS.queue_problems(card(ST.SEAT, "VERIFIED")))
    assert any("settled by" in b for b in IN.QS.queue_problems(card(IN.QS.MAIN_CODE, "RETURNED")))
