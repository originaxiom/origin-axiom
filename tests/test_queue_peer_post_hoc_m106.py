"""2026-12-01 (main's M106, raised by chat1's A101 section 2; the framework's thin path; register row P-885): a peer note
whose own sealed check failed on the peer's side, its support written post hoc.

Such a note could only say "extended", and its script, sharing nothing with the producer's, was graded re-derived: the
card would have moved up the banking order on it. The schema now has a finding for it, "extended, post hoc", graded
"post hoc", below "extended, re-derived"; it never moves the card in the banking order, and the round's line says so."""
import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


PT = _load("peer_tests_for_m106", "tests/test_queue_peer_note.py")
IN, PN = PT.IN, PT.PN


def _peered(tmp_path, finding):
    repo, q, cid, g = PT._setup(tmp_path)
    rec = IN.read_queue_dir(q)[0][cid]
    note = PT._note(cid, rec["commit"], finding=finding)
    note.update(covers=[1], note="my own sealed check failed; this support was written after it")
    PT._file_note(repo, g, note)
    cards, _, att, report, status = PT._round(repo, q)
    assert status == 0, report
    return cards[cid], att[cid]["peer"], report


def test_a_note_whose_own_sealed_check_failed_is_graded_post_hoc_and_moves_nothing(tmp_path):
    rec, peer, report = _peered(tmp_path, "extended, post hoc")
    cid = rec["id"]
    peered = [e["note"] for e in rec["history"] if e["status"] == "PEERED"]
    assert peer["ok"] and peer["grade"] == "post hoc" and peer["moves_up"] is False and len(peered) == 1, peer
    line = "%s PEERED (extended, post hoc, graded post hoc: the peer's own sealed check failed on its side and its " \
           "support was written after; the note does not move the card in the banking order)" % cid
    assert line in report, report
    assert "extended, post hoc, graded post hoc" in peered[0] and "re-derived" not in peered[0], peered


def test_the_same_note_said_extended_is_graded_re_derived_as_before(tmp_path):
    rec, peer, report = _peered(tmp_path, "extended")
    assert peer["grade"] == "re-derived" and peer["moves_up"] is True, peer
    assert "%s PEERED (extended, re-derived)" % rec["id"] in report and not any("post hoc" in r for r in report)


def test_the_finding_is_in_the_schema_and_ranks_below_extended_re_derived():
    assert "extended, post hoc" in PN.FINDINGS
    note = PT._note("Q0001", "a" * 40, finding="post hoc")
    assert any("finding 'post hoc' is not one of" in b for b in PN.form_problems(note))
    assert PN.GRADES.index("post hoc") > PN.GRADES.index("re-derived")
    assert PN.MOVES_UP == ("re-derived",)
