"""2026-11-30 (main's M102; the framework's thin path; register row P-885; door rule D6): a refiled card stops being a
premise; its refile takes its place.

Main's Q0006 split, its settlement was refused (a split on main's own card is settled by the auditor or the author), and
Q0121 refiles it, so the round takes Q0006 no further. D6 still named Q0006 as a premise of Q0007 and Q0017, which waited
for a card that will never end. D6 now reads a premise through its refile, following a chain of refiles to its last, and
the round's line says so. A premise withdrawn, not refiled, returns the card at intake, as before."""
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


T = _load("intake_tests_for_m102", "tests/test_queue_intake.py")
SR = _load("small_record_for_test_queue_d6_refiles", "tests/queue_small_record.py")
IN, RC = T.IN, T.IN.RC


def _rec(cid, status, refiles=()):
    r = T._premise(status)
    return dict(r, id=cid, refiles=list(refiles), card_path="relays/claims/CLAIM_%s.md" % cid.lower())


def _round(tmp_path, records):
    """the intake's test repository, whose card CLAIM_waits.md names Q0099 among its premises, with the queue's records"""
    repo, q = tmp_path / "repo", tmp_path / "q"
    repo.mkdir(parents=True)
    T._repo(repo)
    (q / "cards").mkdir(parents=True)
    for r in records:
        (q / "cards" / ("%s.json" % r["id"])).write_text(json.dumps(r), encoding="utf-8")
    cards, _, att, report, st = IN.round_(q, root=repo, record_root=SR.record(), refs=[("a", "origin/seat/a")], codes=T.CODES, at=T.AT, limit=60,
                                          allow_static=True)
    assert st == 0, report
    rec = T._by_path(cards)["CLAIM_waits.md"]
    return rec, att.get(rec["id"], {}), report


def test_a_card_whose_premise_is_refiled_waits_only_on_the_refile(tmp_path):
    rec, att, report = _round(tmp_path, [_rec("Q0099", "AT_BANKING"), _rec("Q0100", "AT_BANKING", ["Q0099"])])
    cid = rec["id"]
    assert rec["status"] == "FILED" and att["waits_on"] == ["Q0100"], report
    assert "%s waits on Q0100 (D6; Q0099 is refiled by Q0100, read in its place)" % cid in report, report
    assert att["premises_refiled"] == [["Q0099", "Q0100"]]


def test_it_moves_when_the_refile_ends_verified_and_is_returned_when_it_ends_otherwise(tmp_path):
    rec, att, report = _round(tmp_path / "v", [_rec("Q0099", "AT_BANKING"), _rec("Q0100", "VERIFIED", ["Q0099"])])
    assert rec["status"] != "RETURNED_AT_INTAKE" and att["waits_on"] == [], report
    assert any("Q0099 is refiled by Q0100, read in its place" in r for r in report), report
    rec, att, report = _round(tmp_path / "r", [_rec("Q0099", "AT_BANKING"), _rec("Q0100", "RETURNED", ["Q0099"])])
    assert rec["status"] == "RETURNED_AT_INTAKE" and "its premise Q0100 ended RETURNED" in rec["history"][-1]["note"], report


def test_a_chain_of_refiles_is_followed_to_its_last(tmp_path):
    rec, att, report = _round(tmp_path, [_rec("Q0099", "AT_BANKING"), _rec("Q0100", "AT_BANKING", ["Q0099"]),
                                         _rec("Q0101", "AT_BANKING", ["Q0100"])])
    assert att["waits_on"] == ["Q0101"] and att["premises_refiled"] == [["Q0099", "Q0101"]], report
    # CHANGED 2026-12-01 (Review 92; main's M104 point 2): a chain that comes back on itself stops at its last card before
    # one would repeat, and the test says which. The line as it stood accepted either card of the loop, so it could not
    # fail: assert RC.refiled_to(loop, "Q0001") in ("Q0001", "Q0002")
    loop = {"Q0001": {"refiles": ["Q0002"]}, "Q0002": {"refiles": ["Q0001"]}}
    assert RC.refiled_to(loop, "Q0001") == "Q0002" and RC.refiled_to(loop, "Q0002") == "Q0001"
    three = {"Q0001": {"refiles": ["Q0003"]}, "Q0002": {"refiles": ["Q0001"]}, "Q0003": {"refiles": ["Q0002"]}}
    assert [RC.refiled_to(three, q) for q in ("Q0001", "Q0002", "Q0003")] == ["Q0003", "Q0001", "Q0002"]
    into = {"Q0001": {"refiles": ["Q0002", "Q0009"]}, "Q0002": {"refiles": ["Q0001"]}}      # a chain that runs into a loop
    assert RC.refiled_to(into, "Q0009") == "Q0002"


def test_a_premise_withdrawn_not_refiled_returns_the_card_at_intake_as_before(tmp_path):
    w = _rec("Q0099", "RETURNED_AT_INTAKE")
    w["history"] = [w["history"][0], {"at": "2026-11-25T11:00:00Z", "status": "WITHDRAWN", "by": w["seat_code"],
                                      "note": "withdrawn by its own seat"}]
    w.update(status="WITHDRAWN", deciding=None)
    rec, att, report = _round(tmp_path, [w])
    assert rec["status"] == "RETURNED_AT_INTAKE" and "its premise Q0099 ended WITHDRAWN" in rec["history"][-1]["note"], report
    assert att["premises_refiled"] == []
