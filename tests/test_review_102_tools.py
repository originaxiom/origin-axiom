"""Review 102's findings in the tools, R102-1 to R102-7 (main's M197): one test for each, red without its mend."""
import datetime
import importlib.util
import os
import pathlib
import re
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(rel, name):
    p = ROOT / rel
    sys.path.insert(0, str(p.parent))
    spec = importlib.util.spec_from_file_location(name, p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def harvest():
    return load("scripts/checks/harvest_debt.py", "hd_r102")


# ---- R102-1
def test_a_range_is_read_to_its_end_whatever_the_pattern_begins_with():
    m = harvest(); sm = r"(?:sm:B|sB)(\d{4})"
    for t in ("sm:B1302–B1304", "sm:B1302–sm:B1304", "sm:B1302-1304"):
        got = m._nums(t, sm, r"\d{4}")
        assert got == {1302, 1303, 1304}, (t, got)
    assert m._nums("R57–R60", r"\bR(\d{1,2})\b", r"\d{1,2}") == {57, 58, 59, 60} and m._nums("sm:B1302 — B1163, sm:B1305 – B1307", sm, r"\d{4}") == {1302, 1305} and m._nums("memos 74–78", r"\bmemos?\s+(\d{1,3})\b", r"\d{1,3}") == {74, 75, 76, 77, 78}


def test_a_row_that_names_what_the_index_lacks_is_found_stale():
    m = harvest(); key = {s["key"]: s for s in m.SEATS}; row = lambda t: dict(text=t)
    assert "sm:B1999" in m.row_ids(key["sm"], row("sm:B1302 and sm:B1999"), {"sm:B1302": "x"})
    assert "CHAT1_TO_CC_2026-01-01_GONE" in m.row_ids(key["chat1"], row("relays/CHAT1_TO_CC_2026-01-01_GONE.md"), {})
    assert "GONE" in m.row_ids(key["audit"], row(m.AUDIT_DIR + "/GONE.md, " + m.AUDIT_DIR + "/X_DESIGN.md"), {}) and "X_DESIGN" not in m.row_ids(key["audit"], row(m.AUDIT_DIR + "/X_DESIGN.md"), {})
    assert "gone_2026" in m.row_ids(key["auditfork"], row("reports/gone_2026/R.md"), {}) and "LP77" in m.row_ids(key["lp"], row("LP77"), {})
    assert m.row_ids(key["sm"], row("sm:B1551"), {}) == set()                 # the draft that never was an arc
    assert m.reconcile({"sm:B1302"}, [m.row_ids(key["sm"], row("sm:B1999"), {"sm:B1302": "x"})], {})["stale_rows"] == ["sm:B1999"]


def _repo(tmp_path, monkeypatch, m, seat, ref, first, then, day):
    """a main, and a seat's branch that holds `first` at its pin and `then` on `day`"""
    def g(*a, day="2026-12-01"):
        env = dict(os.environ, GIT_AUTHOR_DATE=day + "T12:00:00Z", GIT_COMMITTER_DATE=day + "T12:00:00Z")
        r = subprocess.run(["git", "-C", str(tmp_path), "-c", "user.name=t", "-c", "user.email=t@example.invalid", *a], capture_output=True, text=True, env=env)
        assert r.returncode == 0, r.stderr
        return r.stdout.strip()

    def put(files, day):
        for p, t in files.items():
            (tmp_path / p).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / p).write_text(t)
        g("add", "-A")
        g("commit", "-q", "-m", "x", day=day)
        return g("rev-parse", "HEAD")
    g("init", "-q", "-b", "main")
    put({"docs/a.md": "a"}, "2026-12-01")
    g("checkout", "-q", "-b", "seat")
    pin = put(first, "2026-12-01")
    head = put(then, day)
    (tmp_path / "L.md").write_text("## Pins\n\n| seat | branch | pin | read |\n|---|---|---|---|\n| %s | b | `%s` | x |\n" % (seat, pin[:9]))
    for k, v in (("ROOT", tmp_path), ("LEDGER", tmp_path / "L.md"), ("RELAY_LEDGER", tmp_path / "none.md"), ("SEATS", [s for s in m.SEATS if s["key"] == seat])):
        monkeypatch.setattr(m, k, v)
    g("remote", "add", "origin", str(tmp_path))
    g("update-ref", "refs/remotes/origin/main", "main")
    g("update-ref", "refs/remotes/origin/" + ref, head)

    def look(today):
        monkeypatch.setattr(m, "_today", lambda: datetime.date.fromisoformat(today))
        r = m.run()
        assert r["integrity"] == [], r["integrity"]
        return r["seats"][seat]
    return look


def test_a_relay_on_a_banking_branch_grows_old_and_is_named(tmp_path, monkeypatch, capsys):
    m = harvest(); relay = "SM3_TO_CC_2026-12-02_A_THING_TO_SAY.md"
    look = _repo(tmp_path, monkeypatch, m, "sm3", "sm3/banking", {"relays/STATUS_SM3.md": "1"}, {"relays/" + relay: "to main", "relays/STATUS_SM3.md": "2"}, "2026-12-02")
    s = look("2026-12-03")
    assert s["bank_items"] == ["relays/" + relay] and s["relays_unrowed"] == [relay] and s["aged"] == []
    assert look("2026-12-24")["aged"] == ["relay:relays/" + relay]
    m.print_report(m.run(), verbose=False)
    assert "BANKING FILES ONLY" not in capsys.readouterr().out


def test_a_branch_whose_cards_the_queue_has_filed_does_not_grow_old(tmp_path, monkeypatch):
    m = harvest(); card = "relays/claims/CLAIM_2026-12-02_a_card.md"
    then = {card: "decisive script: relays/own/run.py", "relays/own/run.py": "1", "relays/own/run.json": "{}"}
    look = _repo(tmp_path, monkeypatch, m, "smcards", "sm/cards", {"relays/x.md": "x"}, then, "2026-12-02")
    monkeypatch.setattr(m.relay_debt, "queue_places", lambda: set())
    assert any(a.startswith("branch: 1 commit") for a in look("2026-12-24")["aged"])
    monkeypatch.setattr(m.relay_debt, "queue_places", lambda: {("sm/cards", card)})
    s = look("2026-12-24")
    assert s["aged"] == [] and s["commits_waiting"] == 0
    assert m.with_the_cards({card, "relays/note.md", "relays/own/run.py"}, [card], lambda p: "relays/own/run.py") == {card, "relays/own/run.py"}


# ---- R102-2
def test_the_working_tree_is_swept_by_name_and_with_what_git_ignores(tmp_path, monkeypatch, capsys):
    m = load("scripts/checks/absence_sweep.py", "as_r102")
    g = lambda *a: subprocess.run(["git", "-C", str(tmp_path), "-c", "user.name=t", "-c", "user.email=t@example.invalid", *a], check=True, capture_output=True)
    g("init", "-q"); (tmp_path / ".gitignore").write_text("audit/\n.venv/\n"); g("add", "-A"); g("commit", "-q", "-m", "x")
    (tmp_path / "ONLY_ITS_NAME.txt").write_text("nothing"); (tmp_path / "audit").mkdir(); (tmp_path / "audit" / "draft.md").write_text("the hidden word"); (tmp_path / ".venv").mkdir(); (tmp_path / ".venv" / "x.py").write_text("made by a machine")
    monkeypatch.setattr(m, "ROOT", tmp_path)
    assert m.present(m.sweep("only_its_name")) and m.present(m.sweep("hidden word")) and m.present(m.sweep("hidden +word", regex=True)) and m.present(m.sweep("draft.md"))
    r = m.sweep("made by a machine"); assert not m.present(r)
    m.render(r); out = capsys.readouterr().out
    assert "ABSENT" in out and "by name and by text, ignored files with it" in out and "not looked at: .venv" in out


# ---- R102-3
def test_the_papers_table_is_not_printed_over_a_defect_and_every_run_says_so(tmp_path):
    text = (ROOT / "scripts/checks/paper_provenance.py").read_text(encoding="utf-8")
    (tmp_path / "scripts" / "checks").mkdir(parents=True); p = tmp_path / "scripts" / "checks" / "paper_provenance.py"
    p.write_text(text.replace("ROOT = pathlib.Path(__file__).resolve().parents[2]", "ROOT = pathlib.Path(%r)" % str(ROOT)).replace("CLAIMS = [", 'CLAIMS = [("X", "an unsupported sentence", ["B99991"], "settled"),', 1))
    for args in ((), ("--tex",)):
        r = subprocess.run([sys.executable, "-B", str(p), *args], capture_output=True, text=True)
        assert r.returncode == 1 and "B99991" in r.stdout + r.stderr and "carry a test lock" not in r.stdout, args
    assert "a claim that rides on a settled verdict may lack one" in text


# ---- R102-4
def test_a_denial_that_runs_over_two_quoted_lines_is_read_whole():
    g = load("scripts/gates/gates.py", "gates_r102")
    excused = lambda t: [bool(g.arrival_excuse(b, p, a)) for _, _, _, _, b, p, a in g.arrival_places(t.lower())]
    phrase = "derives the standard model"
    assert excused("> nobody says, and it does not say anywhere, that it\n> %s." % phrase) == excused("nobody says, and it does not say anywhere, that it\n%s." % phrase) == [True]
    assert excused("> it is not said.\n>\n> The program %s." % phrase) == [False] and excused("> it is not so\n> - the program %s." % phrase) == [False]      # a blank line and a list end it, as before
    assert excused("It is not so:\n\n> the program %s." % phrase) == [False]
    t = "a\n> b\n> > c\nd"; assert len(g._arrival_unquoted(t)) == len(t)
    ok, said = g.gate_arrival_phrases(); assert ok and "3 old line(s) frozen by key" in said, said


# ---- R102-5
def _register(m, rows):
    head = "| Q1 | x |\n"; n = m.FLOOR
    body = ["| P-%03d | 2026-12-01 | MA | x | DECLINED | x | 2026-12-01 |" % i for i in range(1, n + 1)]
    for i, r in enumerate(rows): body[i] = "| P-%03d | %s |" % (i + 1, r)
    return head + "\n".join(body)


def test_a_stamp_from_the_future_a_waiting_draft_and_the_later_reviews_leads():
    m = load("scripts/checks/point_debt.py", "pd_r102"); day = datetime.date(2026, 12, 26)
    said = lambda *rows: [f for f in m.check(_register(m, rows), today=day)[0] if f.startswith("P-001")]
    lead = lambda src, moved, where="[LEAD] Q1": "2026-11-05 | %s | x | QUEUED | %s | %s" % (src, where, moved)
    assert any("rule 10" in f for f in said(lead("MA", "2027-01-05"))) and any("rule 10" in f for f in said(lead("MA", "2026-12-20", "[LEAD] Q1 ESCALATED(2027-02-01: x)")))
    assert said(lead("MA", "2026-12-27")) == []                                    # a day of grace
    assert any("rule 9" in f for f in said("2026-11-05 | MA | x | OWNER | audit/draft.md | 2026-11-20")) and said("2026-11-05 | MA | x | OWNER | docs/a.md | 2026-11-20") == []
    for src, old in (("R74", True), ("R80", True), ("R99", True), ("R102", True), ("MA", False), ("R63", False)):
        assert any("rule 7" in f for f in said(lead(src, "2026-11-20"))) == old, src


# ---- R102-6
def test_a_cards_number_before_the_word_of_asking():
    m = load("scripts/checks/asked_and_in.py", "aai_r102"); got = lambda t: [x[:2] for x in m.asked(t)]
    assert got("M121 (sm2), hostile, is asked") == [(121, "sm2")] and got("M121, sm3: a hostile reading is owed") == [(121, "sm3")] and got("M142 is still asked") == [(142, None)]
    assert got("asked M121 of sm2") == [(121, "sm2")]
    for t in ("M121 was asked", "(sm3, M60, row 2343): nothing is asked for", "M60 stands; it is asked", "the seat's M121 asked for a proof", "M54, from the card alone: nothing is asked of the whole"): assert got(t) == [], t
    assert m.scan()[0] == []


# ---- R102-7, and the kit
def test_the_template_the_scoreboard_and_the_kit_say_what_is_so(tmp_path):
    t = (ROOT / "docs/progress/REVIEW_TEMPLATE.md").read_text(encoding="utf-8")
    assert "the gate asks for it at that review's own entry" in t and "the gate asks for it at the next one's entry" not in t and "docs/PRICED_DOORS.md" in t and "views-fresh" in t
    b = load("scripts/checks/inputs_scoreboard.py", "sb_r102")
    assert [b._traded(dict(out=o, **{"in": {k: 1 for k in i}})) for o, i in (("ab", "c"), ("ab", "cd"), ("a", ""), ("", "a"))] == ["**1 traded, 1 saved:** ", "**a trade:** ", "", ""]
    assert re.search(r"\*\*3 traded, 1 saved:\*\* E08", (ROOT / "docs/TOTAL_INPUTS_SCOREBOARD.md").read_text(encoding="utf-8"))
    assert "PRICED_DOORS.md" in (ROOT / "scripts/review/open_review.py").read_text(encoding="utf-8")
