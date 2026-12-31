"""Review 103's findings in the tools, R103-1 to R103-7, and main's wish of M213: each test is red on the code as it stood before."""
import datetime
import importlib.util
import json
import os
import pathlib
import subprocess
import sys
import time

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(rel, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def test_the_vacuity_check_by_hand_refuses_what_the_gate_refuses(monkeypatch, capsys):
    """R103-1: run by hand it printed nothing of what is switched off, and ended with 0 on it"""
    ctv = _load("scripts/checks/check_test_vacuity.py", "ctv_r103")
    empty = {k: [] for k in ("NO-ASSERT", "TAUTOLOGY", "BOTH-LITERAL", "CANNOT-FAIL", "READS-NOTHING", "WORKS-OUT", "SWITCHED-OFF")}
    empty["total"] = {"tests": 1, "elsewhere": 0}
    monkeypatch.setattr(ctv, "read_locks", lambda: dict(empty, **{"SWITCHED-OFF": ["tests/test_x.py::test_off"]}))
    assert ctv.main() == 1 and "tests/test_x.py::test_off" in capsys.readouterr().out
    monkeypatch.setattr(ctv, "read_locks", lambda: dict(empty, **{"READS-NOTHING": ["tests/test_x.py::test_idle"]}))
    assert ctv.main() == 1                                                                # not held by name, so the gate refuses it
    monkeypatch.setattr(ctv, "read_locks", lambda: empty); assert ctv.main() == 0         # and nothing is refused where nothing is found


def test_two_leads_of_one_number_and_one_date_collide():
    """R103-2: the collision was keyed on the registered date alone"""
    ld = _load("scripts/checks/lead_debt.py", "ld_r103")
    text = "## L999 — the first question (registered 2026-01-01)\n\nbody\n\n## L999 — another question (registered 2026-01-01)\n\nbody\n"
    assert ld.parse_leads(text)["L999"]["collision"]
    one = "## L998 — a question (registered 2026-01-01)\n\nbody\n\n### L998a — a part of it\n\nbody\n"
    assert not ld.parse_leads(one)["L998"]["collision"]


def test_the_context_view_reads_its_counts(monkeypatch):
    """R103-3: a typed 0 under 'nothing here is hand-kept', the closures of B799 typed as 2, 5 and 5, and a blank inside the bold"""
    gen = _load("scripts/views/generate.py", "gen_r103")
    monkeypatch.setattr(gen, "earned_count", lambda: 3)
    arcs = gen.load_arcs() if hasattr(gen, "load_arcs") else gen.collect()[0]
    out = gen.view_context_recovery(arcs, [])
    assert "| the Standard Model's 19 derived | 3 |" in out and "- ** P-" not in out
    patch = json.load(open(ROOT / "frontier" / "B799_uncomputed_doors" / "kill_graph_patch.json"))
    note = gen.b799_note([{"id": patch[0]["id"], "fact_computed": False}, {"id": "B0 \u2014 a closure of nobody's", "fact_computed": False}, {"id": "B1", "fact_computed": None}])
    assert "resolved %d" % len(patch) in note and "1 of the 2 recorded here as not computed" in note and "B0 - a closure of nobody's" in note
    assert "Of the 3 counted above, 1 has no record either way" in note and "`B1`" not in note
    assert "All 1 recorded here" in gen.b799_note([{"id": patch[0]["id"].replace(" - ", " \u2014 "), "fact_computed": False}])     # a dash is a dash
    # M237, item 6: the counts that were typed (2, 5 and 5) are asserted as the file counts them
    from collections import Counter
    words = {"COMPUTED": "computed in exact arithmetic", "IN-REPO-CITED": "shown to rest on locks", "HONEST-DOWNGRADE": "relabelled honestly"}
    for k, n in Counter(r["disposition"] for r in patch).items():
        assert "%d %s" % (n, words[k]) in note, k


def test_the_provenance_self_test_fails_on_a_fault_of_the_live_map(monkeypatch, capsys):
    """R103-4: --selftest listed the faults of the live map and ended green"""
    pp = _load("scripts/checks/paper_provenance.py", "pp_r103")
    monkeypatch.setattr(pp, "CLAIMS", pp.CLAIMS + [("9", "a planted claim on an arc that is open", ["B841"], "settled")])
    assert pp.selftest() == 1
    assert "DEFECT" in capsys.readouterr().out


def test_the_appendix_counts_claims_and_says_what_its_table_holds():
    """R103-4: it counted claim--record pairs as claims, and said that the table names the record and how to check it"""
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "checks" / "paper_provenance.py"), "--tex"], capture_output=True, text=True, cwd=str(ROOT))
    assert r.returncode == 0, r.stderr
    rows = [l for l in r.stdout.splitlines() if l.endswith(r"\\") and " & " in l and not l.startswith(r"\textbf")]
    with_script = sum(1 for l in rows if l.rstrip(" \\").endswith("script + lock"))
    assert ("ship a standalone re-running script" in r.stdout) and ("; %d additionally" % with_script) in r.stdout.replace("\n", " ")
    assert "listed here against the record" not in r.stdout and "manifest of the verification package" in r.stdout
    # M237, item 6: the appendix's own count, of claims and of their pairs with the record
    pp = _load("scripts/checks/paper_provenance.py", "pp_m237")
    claims, pairs = len(pp.CLAIMS), sum(len(c[2]) for c in pp.CLAIMS)
    assert ("All %d claims below (over %d claim--record pairs)" % (claims, pairs)) in r.stdout.replace("\n", " ")


def test_a_lock_added_twice_or_moved_keeps_its_first_day(tmp_path):
    """R103-5: the newest addition was kept, and a move was no addition"""
    sp = _load("scripts/views/spine.py", "sp_r103")
    g = lambda *a, day=None: subprocess.run(["git", "-C", str(tmp_path), *a], capture_output=True, text=True, check=True,
                                           env=dict(os.environ, GIT_AUTHOR_DATE=day or "2026-01-01T12:00:00Z", GIT_COMMITTER_DATE=day or "2026-01-01T12:00:00Z",
                                                    GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@x", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@x"))
    g("init", "-q"); (tmp_path / "tests").mkdir()
    for day, step in (("2026-01-01", "add"), ("2026-02-01", "drop"), ("2026-03-01", "again"), ("2026-04-01", "move")):
        f, h = tmp_path / "tests" / "test_a.py", tmp_path / "tests" / "test_b.py"
        if step == "add": f.write_text("def test_a():\n    assert 1\n" * 3); (tmp_path / "tests" / "test_m.py").write_text("x = 1\n" * 40)
        if step == "drop": f.unlink()
        if step == "again": f.write_text("def test_a():\n    assert 2\n" * 3)
        if step == "move": (tmp_path / "tests" / "test_m.py").rename(tmp_path / "tests" / "test_moved.py")
        g("add", "-A"); g("commit", "-q", "-m", step, day=day + "T12:00:00Z")
    born = sp.births(tmp_path)
    assert born["tests/test_a.py"] == "2026-01-01" and born["tests/test_moved.py"] == "2026-01-01"


def test_the_age_of_a_commit_is_counted_in_utc(monkeypatch):
    """R103-6: datetime.date.fromtimestamp, the machine's own zone, at four places"""
    hd = _load("scripts/checks/harvest_debt.py", "hd_r103")
    seconds = int(datetime.datetime(2026, 1, 1, 12, tzinfo=datetime.timezone.utc).timestamp())
    monkeypatch.setenv("TZ", "Pacific/Kiritimati"); time.tzset()
    try:
        assert hd._utc_day(seconds) == datetime.date(2026, 1, 1) != datetime.date.fromtimestamp(seconds)
    finally:
        monkeypatch.delenv("TZ"); time.tzset()
    assert "datetime.date.fromtimestamp(" not in (ROOT / "scripts" / "checks" / "harvest_debt.py").read_text(encoding="utf-8")


def test_the_landing_prints_the_landings_since_the_anchor(monkeypatch, capsys):
    """main's wish of M213: the count, printed by the tool that lands, as the review gates count it"""
    land = _load("scripts/queue/land.py", "land_r103")
    monkeypatch.setattr(land, "land", lambda *a, **k: (0, ["landed"], None))
    assert land.main(["--landing", "x"]) == 0
    out = capsys.readouterr().out
    sys.path.insert(0, str(ROOT / "scripts" / "gates"))
    try:
        import gates as G
        n, _ = G.review_status()
    finally:
        sys.path.pop(0)
    assert "landings since the last review's anchor: %s (a review is opened by %d, and fires at %d)" % (n, G.REVIEW_OPEN, G.REVIEW_HARD) in out


def test_the_landings_are_counted_in_the_tree_landed_in(tmp_path, monkeypatch, capsys):
    """M237, item 6: the tree in which the landings are counted was not asserted: it is the clone the landing returns"""
    (tmp_path / "scripts" / "gates").mkdir(parents=True)
    (tmp_path / "scripts" / "gates" / "gates.py").write_text("REVIEW_OPEN, REVIEW_HARD = 71, 93\ndef review_status():\n    return 47, None\n")
    land = _load("scripts/queue/land.py", "land_m237_tree")
    monkeypatch.setattr(land, "land", lambda *a, **k: (0, ["landed"], tmp_path))
    assert land.main(["--landing", "x"]) == 0
    assert "landings since the last review's anchor: 47 (a review is opened by 71, and fires at 93)" in capsys.readouterr().out
