"""The faults of the audit of 2026-11-10 that passed when all of them were planted again on 2026-12-27 (P-757, P-772). Each is planted here beside an honest twin."""
import ast
import importlib.util
import json
import os
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


g, vac, landing = _load("gates_for_the_planted", "scripts/gates/gates.py"), _load("vacuity_for_the_planted", "scripts/checks/check_test_vacuity.py"), _load("landing_for_the_planted", "scripts/landing_tests.py")


def _repo(folder, **files):
    folder.mkdir(parents=True); git = lambda *a: subprocess.run(["git", "-C", str(folder), "-c", "user.name=t", "-c", "user.email=t@example.invalid", *a], check=True, capture_output=True, text=True).stdout
    for name, text in files.items(): (folder / (name + ".md")).write_text(text)
    git("init", "-q"); git("add", "-A"); git("commit", "-q", "-m", "a small repository"); return git


def _put(folder, git, said, **files):
    """one more commit: each file with its text, or taken away where the text is None; gives back its hash"""
    for name, text in files.items():
        p = folder / name.replace("__", "/"); p.parent.mkdir(parents=True, exist_ok=True); p.unlink() if text is None else p.write_text(text)
    git("add", "-A"); git("commit", "-q", "-m", said); return git("rev-parse", "HEAD").strip()


# ---- PV29: git made to answer for another place
def test_a_folder_for_which_git_answers_elsewhere_is_refused(tmp_path, monkeypatch):
    _repo(tmp_path / "a", page="one"); _repo(tmp_path / "b", page="two"); copy = tmp_path / "copy"; copy.mkdir(); (copy / "page.md").write_text("one")
    a, b = str(tmp_path / "a"), str(tmp_path / "b" / ".git")
    assert (g.checkout_state(a), g.checkout_state(str(copy))) == ("full", "export")
    monkeypatch.setenv("GIT_DIR", b)
    assert (g.checkout_state(a), g.checkout_state(str(copy))) == ("redirected", "redirected")
    ok, why = g._refusing("tracked-forbidden", lambda: (True, "looked"))()
    assert not ok and "GIT_DIR" in why and "refused" in why
    monkeypatch.setenv("GIT_DIR", os.path.join(a, ".git"))                       # a hook names the folder's own repository
    assert g.checkout_state(a) == "full"
    monkeypatch.delenv("GIT_DIR"); monkeypatch.setenv("GIT_INDEX_FILE", str(tmp_path / "an_empty_index"))
    assert g.checkout_state(a) == "redirected"


# ---- PV23: the old lines by name and not as a count
def test_an_old_line_reworded_does_not_make_room_for_a_new_one(monkeypatch):
    # the table is empty since 2026-12-29 (P-589); the rule it carried is tried on two held names of its own
    monkeypatch.setattr(g, "MEMBER_SCOPE_AS_FOUND", frozenset({"B9001_held", "B9002_held"}))
    line = lambda claim: json.dumps({"verdict": "NEGATIVE", "claim_one_line": claim}); old = sorted(g.MEMBER_SCOPE_AS_FOUND)
    page = {"frontier/%s/arc_verdict.json" % f: line("the object cannot do it") for f in old}
    monkeypatch.setattr(g.glob, "glob", lambda pat: [os.path.join(g.ROOT, k) for k in page]); ask = lambda: g.gate_member_scope(reader=lambda rel: page[rel.replace(os.sep, "/")])
    assert len(old) == 2 and ask()[0]
    page["frontier/%s/arc_verdict.json" % old[0]] = line("m004 cannot do it"); ok, why = ask(); assert ok and "shorten it" in why
    page["frontier/B9003_new/arc_verdict.json"] = line("the object cannot do it"); ok, why = ask(); assert not ok and "B9003_new" in why
    page["frontier/B9003_new/arc_verdict.json"] = line("m004 cannot do it"); assert ask()[0]


# ---- PV32: a lock's paths, however they are put together
_TWO_NAMES = 'import pathlib\nROOT = pathlib.Path(__file__).resolve().parents[1]\nA = ROOT / "frontier" / "B1671_x"\nV = A / "verification"\n\ndef test_it():\n    assert "x" in (V / "%s").read_text()\n'


@pytest.mark.parametrize("name, passes", [("a_planted_run.log", False), ("a_planted_run.txt", True)])
def test_a_lock_that_reads_an_ignored_file_through_a_second_name(name, passes):
    ok, why = g.gate_tracked_deps(_plant=("tests/test_b9005_planted.py", _TWO_NAMES % name))
    assert ok is passes and (passes or name in why and "ignores this path" in why), why


def test_each_ignored_file_that_is_let_be_is_ignored_and_not_committed():
    held = subprocess.run(["git", "ls-files", "--", *g.IGNORED_ON_PURPOSE], cwd=ROOT, capture_output=True, text=True).stdout
    assert not held.strip() and g._git_would_ignore(set(g.IGNORED_ON_PURPOSE)) == set(g.IGNORED_ON_PURPOSE) and all(len(w) > 40 for w in g.IGNORED_ON_PURPOSE.values())


# ---- PV31: a test that is switched off
_T = "\ndef test_it():\n    assert f() == 1\n"
OFF = ["@pytest.mark.skip" + _T, "@_p.mark.skip(reason='later')" + _T, "@pytest.mark.xfail" + _T, "@pytest.mark.skipif(True, reason='x')" + _T, "pytestmark = [pytest.mark.skip]" + _T,
       "pytest.skip('x', allow_module_level=True)" + _T, "__test__ = False" + _T, "def test_it():\n    pytest.skip('x')\n    assert f() == 1", "def test_it(self):\n    raise unittest.SkipTest",
       "@pytest.mark.skip\nclass TestA:\n    def test_it(self): assert f()", "class TestA:\n    pytestmark = pytest.mark.skip\n    def test_it(self): assert f()"]
ON = ["@pytest.mark.skipif(not SLOW, reason='an hour')" + _T, "@pytest.mark.xfail(strict=True)" + _T, "@pytest.mark.xfail(sys.platform == 'win32', reason='x')" + _T, "@pytest.mark.slow" + _T,
      "np = pytest.importorskip('numpy')" + _T, "def test_it():\n    if not SAGE: pytest.skip('no sage here')\n    assert f() == 1", "try:\n    import x\nexcept ImportError:\n    pytest.skip('x', allow_module_level=True)" + _T,
      "@pytest.mark.skip\ndef helper(): pass" + _T]


@pytest.mark.parametrize("src", OFF)
def test_a_test_that_is_switched_off_is_found(src):
    assert [n.split(".")[-1] for n in vac.switched_off(ast.parse(src))] == ["test_it"]


@pytest.mark.parametrize("src", ON)
def test_a_test_that_says_when_it_is_skipped_is_let_be(src):
    assert vac.switched_off(ast.parse(src)) == []


def test_the_gate_refuses_it(monkeypatch):
    monkeypatch.setattr(vac, "_lock_files", lambda: []); found = vac.read_locks(); found["SWITCHED-OFF"].append("tests/test_x.py::test_it")
    monkeypatch.setitem(sys.modules, "check_test_vacuity", vac); monkeypatch.setattr(vac, "read_locks", lambda: found); ok, why = g.gate_test_vacuity()
    assert not ok and "tests/test_x.py::test_it" in why and "never run" in why


# ---- PV28: the ledger's stand-in is for a test
def test_the_stand_in_for_the_ledger_is_refused_outside_a_test():
    env = {k: v for k, v in os.environ.items() if k != "PYTEST_CURRENT_TEST"}; run = lambda **more: subprocess.run([sys.executable, "scripts/checks/retraction_debt.py"], cwd=ROOT, env={**env, **more}, capture_output=True, text=True)
    page = str(ROOT / "docs" / "RETRACTIONS.md"); there = run(OA_RETRACTIONS_LEDGER=page)
    assert there.returncode == 1 and "outside a test" in there.stdout
    assert run().returncode == 0 and run(OA_RETRACTIONS_LEDGER=page, PYTEST_CURRENT_TEST="this one").returncode == 0


# ---- PV27: a run that leaves a tracked file changed
def test_a_run_says_which_tracked_files_changed_under_it(tmp_path):
    _repo(tmp_path / "r", page="one", other="two", third="three"); r = tmp_path / "r"; (r / "other.md").write_text("in hand before the run")
    before = landing.tracked_state(r); (r / "new.md").write_text("not tracked"); assert landing.moved_under_the_run(before, landing.tracked_state(r)) == ""
    (r / "page.md").write_text("written by a test"); (r / "third.md").unlink(); (r / "other.md").write_text("changed further"); said = landing.moved_under_the_run(before, landing.tracked_state(r))
    assert said.startswith("3 TRACKED FILE(S)") and all(n in said for n in ("page.md", "third.md", "other.md"))
    (r / "page.md").write_text("one"); (r / "third.md").write_text("three"); (r / "other.md").write_text("in hand before the run"); assert landing.moved_under_the_run(before, landing.tracked_state(r)) == ""


@pytest.mark.parametrize("writes, code", [(True, 1), (False, 0)])
def test_a_landing_run_is_red_for_it(tmp_path, monkeypatch, capsys, writes, code):
    _repo(tmp_path / "r", page="one"); monkeypatch.setattr(landing, "ROOT", tmp_path / "r"); monkeypatch.setattr(landing, "tracked_state", lambda root=tmp_path / "r", of=landing.tracked_state: of(root))
    monkeypatch.setattr(landing, "_run_one", lambda test: (writes and (tmp_path / "r" / "page.md").write_text("two"), (test, 0, 0.1, ""))[1])
    assert landing.run(["tests/test_x.py"], {}, 1) == code and ("page.md" in capsys.readouterr().out) is writes


# ---- the second audit's: the order of a rule and its record, sealed names in deeper folders, the archives of the log
def test_a_first_rule_that_comes_after_the_record_is_refused_and_a_later_stage_is_not(tmp_path, monkeypatch):
    r = tmp_path / "r"; git = _repo(r, page="one"); monkeypatch.setattr(g, "ROOT", str(r))
    _put(r, git, "in order", **{"frontier__B9001_in_order__PREREG.md": "the rule"}); _put(r, git, "its record", **{"frontier__B9001_in_order__FINDINGS.md": "the result"})
    _put(r, git, "its second stage", **{"frontier__B9001_in_order__PREREG_WAVE2.md": "the rule of the second"}); _put(r, git, "no rule at all", **{"frontier__B9002_none__FINDINGS.md": "a result"})
    assert g.sealed_after_the_record() == []
    was = _put(r, git, "a record", **{"frontier__B9003_late__FINDINGS.md": "the result"}); late = _put(r, git, "and then its rule", **{"frontier__B9003_late__PREREGISTRATION.md": "the rule"})
    _put(r, git, "a record, and then expectations", **{"frontier__B9004_late__FINDINGS.md": "the result"}); _put(r, git, "these", **{"frontier__B9004_late__EXPECTATIONS_HASHED.md": "the hash"})
    assert [x[0] for x in g.sealed_after_the_record()] == ["B9003_late", "B9004_late"] and g.sealed_after_the_record()[0] == ("B9003_late", late, was)


def test_the_three_that_are_held_are_there_and_the_gate_says_a_fourth(monkeypatch):
    held = g.sealed_after_the_record(); assert {a for a, *_ in held} == set(g.RULE_AFTER_RECORD_AS_FOUND)
    assert g.gate_seal_order_unshown()[0]
    monkeypatch.setattr(g, "sealed_after_the_record", lambda rev="HEAD": held + [("B9003_late", "a" * 40, "b" * 40)]); ok, why = g.gate_seal_order_unshown()
    assert not ok and "B9003_late" in why and "later stage" in why


@pytest.mark.parametrize("name, sealed", [("verification__DESIGN.md", True), ("PRE_RUN_NOTE.md", True), ("cells__one__PREREGISTRATION.md", True), ("verification__notes.md", False)])
def test_a_sealed_name_in_any_folder_of_an_arc_does_not_change(tmp_path, name, sealed):
    r = tmp_path / "r"; git = _repo(r, page="one"); root = git("rev-parse", "HEAD").strip(); f = "frontier__B9001_x__" + name
    _put(r, git, "it comes", **{f: "the rule"}); assert g.seal_immutable_problems(r, root)[0] == []
    _put(r, git, "it is changed", **{f: "another rule"}); assert bool(g.seal_immutable_problems(r, root)[0]) is sealed


def test_an_archive_of_the_log_is_only_added_to(tmp_path, monkeypatch):
    r = tmp_path / "r"; log, old = "PROGRESS_LOG.md", "docs__progress__PROGRESS_2026-Q2.md"; git = _repo(r, page="one"); root = _put(r, git, "the log", **{log: "## 2026-05-01\none\n\n## 2026-06-01\ntwo\n", old: "# archive\n"})
    monkeypatch.setattr(g, "ROOT", str(r)); monkeypatch.setattr(g, "APPEND_ONLY_FROM", root); monkeypatch.setattr(g, "APPEND_ONLY_WAIVED", {}); ask = lambda: g.gate_append_only.__wrapped__()
    _put(r, git, "a roll-up", **{log: "## 2026-06-01\ntwo\n", old: "# archive\n## 2026-05-01\none\n\n"}); assert ask()[0], ask()
    _put(r, git, "added to", **{old: "# archive\n## 2026-05-01\none\n\n## more\n"}); assert ask()[0], ask()
    _put(r, git, "rewritten", **{old: "# archive\n## 2026-05-01\nnone\n\n## more\n"}); ok, why = ask(); assert not ok and "PROGRESS_2026-Q2.md" in why


def test_a_roll_up_carries_no_other_change_with_it():
    top, one, two = "# The log\n\nNever edit past entries.\n\n", "## 2026-05-01\none\n\n", "## 2026-06-01\ntwo\n"; ask = lambda new, archive: g._rollup_ok(top + one + two, new, archive)[0]
    assert ask(top + two, one) and ask(top + "*(May moved to docs/progress/)*\n\n" + two, one)
    assert not ask(top + two, "") and not ask("# The log\n\n" + two, one) and not ask(top + "## 2026-05-01\nanother one\n\n" + two, one)
    assert g._LOG_ARCHIVE.search("docs/progress/PROGRESS_2026-Q2.md") and not g._LOG_ARCHIVE.search("docs/progress/REVIEWS.md")


def test_loading_b1690s_script_writes_nothing():
    """found by the landing run's own word on 2026-12-27: the lock loads the script, and the script wrote over its committed output"""
    folder = next((ROOT / "frontier").glob("B1690_*")) / "verification"; kept = folder / "main_w81_w83.json"; before = kept.stat().st_mtime_ns
    r = subprocess.run([sys.executable, "-B", "-c", "import runpy; runpy.run_path(%r, run_name='loaded')" % str(folder / "main_w81_w83.py")], capture_output=True, text=True, cwd=ROOT)
    assert r.returncode == 0 and "commutant_dim" in r.stdout and kept.stat().st_mtime_ns == before
