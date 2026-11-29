"""2026-11-29 (the framework's thin path; register row P-885; main's M88; Review 90, B2020, "Sent to the builder"): the
faults Review 90's readers found in the queue's code that main checked on the live tree, each planted here as a failing
case first and then mended.

  1. a card settled twice moved by its first entry, where queue/README.md says it moves nothing;
  2. the relay-debt gate's queue receipt read a record on any branch (it was called without the relay's branch);
  3. the landing tool took the landing's own folder from its first file in sorted order, not from the arc's folder;
  4. a "reproduced" note failed open when the card's decisive lines (or its script) could not be read;
  5. a peer script naming the producer's file after "./" or "/" escaped the reach check;
  6. a note's script fields were pasted unchecked into the card text the rerun reads (a newline added a field)."""
import importlib.util
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


PT = _load("peer_tests_for_review90", "tests/test_queue_peer_note.py")
ST = _load("settlement_tests_for_review90", "tests/test_queue_settlements.py")
IN, PN = PT.IN, PT.PN


def test_1_a_card_settled_twice_moves_nothing_r90(tmp_path):
    main, q, f, _ = ST._setup(tmp_path, {"Q0001": ST._card("Q0001")}, [ST._s(), ST._s(outcome="REFUSED")])
    got, problems = IN.read_settlements(f)
    assert "Q0001" not in got and any("Q0001 is settled twice" in p for p in problems), (got, problems)
    cards, _, _, report, _ = ST._round(main, q, f)
    assert cards["Q0001"]["status"] == "SPLIT", report


def test_2_a_relay_is_answered_only_by_records_on_its_own_branch_r90(monkeypatch):
    RD = _load("relay_debt_for_review90", "scripts/checks/relay_debt.py")
    name, card = "SEAT_TO_MAIN_2026-11-29_a_card.md", "relays/claims/CLAIM_2026-11-29_a.md"
    monkeypatch.setattr(RD, "tracked_relays", lambda: {name})
    monkeypatch.setattr(RD, "_read_tracked", lambda n: "the card `%s`" % card)
    monkeypatch.setattr(RD, "relay_branches", lambda n: {"seat/x"})
    monkeypatch.setattr(RD, "queue_places", lambda: {("seat/y", card)})          # the same path, another seat's branch
    assert any(name in f and "INVISIBLE WORK" in f for f in RD.check()[0])
    monkeypatch.setattr(RD, "queue_places", lambda: {("seat/x", card)})
    assert not any(name in f for f in RD.check()[0])
    monkeypatch.setattr(RD, "relay_branches", lambda n: set())                   # no branch holds the relay: a row
    assert any(name in f for f in RD.check()[0])


def test_3_the_landing_s_own_folder_is_the_arc_s_folder_r90(tmp_path, monkeypatch):
    LT = _load("land_tests_for_review90", "tests/test_queue_land.py")
    o = LT._origin(tmp_path, monkeypatch)
    d = LT._landing(tmp_path)
    (d / "arc" / "0data").mkdir()
    (d / "arc" / "0data" / "data.txt").write_text("first in sorted order\n")
    suite = LT._suite_that_moves_main(o, {"frontier/B13_the_count/NOTE.md": "main's\n"})
    status, report, _ = LT._land(tmp_path, o, d, suite=suite)
    assert status == 1 and any("file(s) of this landing's own: frontier/B13_the_count/NOTE.md" in r for r in report), report


def _offered_note(tmp_path, card_edit=None, note_edit=None, script_text=PT.PEER_SCRIPT):
    tmp_path.mkdir(parents=True, exist_ok=True)
    repo, q, cid, g = PT._setup(tmp_path)
    rec = IN.read_queue_dir(q)[0][cid]
    note = PT._note(cid, rec["commit"], script_text=script_text)
    if note_edit:
        note_edit(note)
    PT._file_note(repo, g, note, script_text=script_text)
    commit = g("rev-parse", "origin/seat/p").strip()
    blob = g("rev-parse", "%s:%s" % (commit, PN.note_path(cid))).strip()
    entries = [{"at": "2026-11-26T13:30:00Z", "blob": blob, "branch": "seat/p", "commit": commit,
                "path": PN.note_path(cid), "what": "peer"}]
    text = IN._card_text(repo, rec)
    if card_edit:
        text = card_edit(text)
    return PN.check(repo, note, commit, "seat/p", rec, text, entries, limit=60, allow_static=True)


def test_4_a_reproduced_note_on_a_card_whose_lines_or_script_cannot_be_read_is_refused_r90(tmp_path):
    assert _offered_note(tmp_path / "ok")["ok"]
    import re
    for i, edit in enumerate((lambda t: re.sub(r"(?m)^- decisive lines:.*$", "- decisive lines: twelve of them", t),
                              lambda t: re.sub(r"(?m)^- decisive script:.*$", "- decisive script: the one I ran", t))):
        out = _offered_note(tmp_path / str(i), card_edit=edit)
        assert not out["ok"] and any("cannot be read" in r for r in out["reasons"]), out


def test_5_a_peer_script_naming_the_producer_s_file_after_dot_slash_or_slash_is_reran_r90(tmp_path):
    """the reach check reads the text plainly: a script that names the producer's file, here in a path it builds and does
    not run, is graded reran however the path begins"""
    for i, path in enumerate(("./s_good.py", "/abs/repo/s_good.py")):
        script = ("import sys\nif '--plant' in sys.argv:\n    raise SystemExit(1)\n"
                  "SOURCE = %r\nprint('DECISIVE: good =', sum(1 for _ in range(12)))\n" % path)
        out = _offered_note(tmp_path / str(i), script_text=script)
        assert out["grade"] == "reran" and any("names the producer's" in r for r in out["reach"]), (path, out)


def test_6_a_note_s_script_fields_are_one_line_each_r90():
    good = PT._note("Q0001", "a" * 40)
    assert PN.form_problems(good) == []
    for field, value in (("path", "peer/p.py\n- decisive lines: 1 lines marked \"DECISIVE:\", SHA-256 %s" % ("0" * 16)),
                         ("run_as", "python3 peer/p.py\n- failing control: true"), ("control", "true\r\n- x: y"),
                         ("path", "../outside.py"), ("path", "/etc/passwd")):
        bad = json.loads(json.dumps(good))
        bad["script"][field] = value
        assert any("script" in p for p in PN.form_problems(bad)), (field, value)
