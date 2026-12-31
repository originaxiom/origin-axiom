"""M237: what the cold readers of Review 104 found in the tools, items 2 to 5; each test is red on the code as it stood."""
import importlib.util
import json
import os
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(rel, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


KILLS = [{"id": "B1 - one", "claim_killed": "a", "kill_form": "a-form", "fact_computed": False},
         {"id": "B2 - two", "claim_killed": "b", "kill_form": "a-form", "fact_computed": None},
         {"id": "B3 - three", "claim_killed": "c", "kill_form": "a-form", "fact_computed": True},
         {"id": "B4 - four", "claim_killed": "d", "kill_form": "unrouted-unclassified", "fact_computed": None}]


def test_m237_2_an_unset_field_is_no_record_and_not_a_not_computed():
    gen = _load("scripts/views/generate.py", "gen_m237")
    assert [r["id"] for r in gen.not_computed(KILLS)] == ["B1 - one"]
    assert [r["id"] for r in gen.not_recorded(KILLS)] == ["B2 - two", "B4 - four"]
    doors = gen.view_closed_doors([], KILLS)
    assert "recorded as not computed (1)" in doors and "**2 more closures carry no record either way**" in doors
    assert "| `“a-form”` | 3 | 1 | 1 |" in doors


def test_m237_2_the_pages_say_what_they_hold():
    gen = _load("scripts/views/generate.py", "gen_m237b")
    arcs = [{"id": "B1", "n": 1, "dir": "B1_a", "findings_doc": "FINDINGS.md", "title": "a", "words": 1, "tests": [], "has_verdict_block": False, "verdict_record": None},
            {"id": "B2", "n": 2, "dir": "B2_b", "findings_doc": "VERDICT.md", "title": "b", "words": 1, "tests": [], "has_verdict_block": True,
             "verdict_record": {"verdict": "NEGATIVE", "claim_one_line": "b"}}]
    cov = gen.view_coverage(arcs, KILLS)
    assert "| arcs with `FINDINGS.md` | **1** | 2 |" in cov and "| arcs with only a `VERDICT.md` | **1** | 2 |" in cov
    assert "classified in `kill_graph`" not in cov and "(3 classified, 1 routed only)" in cov
    rev = gen.view_reviewer(arcs, KILLS)
    assert "projects only classified closures" not in rev and "every recorded closure, classified" in rev
    assert "**1 closures** are recorded" in rev and "**2 more** carry no record" in rev
    assert "`B2_b/VERDICT.md`" in rev and "B2_b/FINDINGS.md" not in rev


def test_m237_3_a_helper_under_tests_is_no_lock(tmp_path):
    sp = _load("scripts/views/spine.py", "sp_m237")
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@x", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@x")
    g = lambda *a: subprocess.run(["git", "-C", str(tmp_path), *a], capture_output=True, text=True, check=True, env=env)
    g("init", "-q"); (tmp_path / "tests" / "sub").mkdir(parents=True)
    for name in ("test_a.py", "conftest.py", "_prose.py", "helpers_e6.py", "sub/conftest.py", "sub/test_b.py"):
        (tmp_path / "tests" / name).write_text("x = 1\n")
    g("add", "-A"); g("commit", "-q", "-m", "add")
    assert sorted(sp.births(tmp_path)) == ["tests/sub/test_b.py", "tests/test_a.py"]


def test_m237_4_a_view_generator_that_crashes_is_heard(tmp_path, monkeypatch):
    land = _load("scripts/queue/land.py", "land_m237")
    (tmp_path / "boom.py").write_text("raise SystemExit('the view broke')\n")
    monkeypatch.setattr(land, "REGENERATE", ("boom.py",))
    with pytest.raises(land.Refused, match="the views were not made: boom.py ended with exit 1: the view broke"):
        land.regenerate(tmp_path)


def test_m237_4_the_four_written_by_every_landing_are_named_apart():
    land = _load("scripts/queue/land.py", "land_m237b")
    assert land.suite_not_rerun(["docs/a.md"]) == "no file that it writes moved"
    said = land.suite_not_rerun(["docs/a.md", "CHANGELOG.md", "docs/HARVEST_LEDGER.md"])
    assert "main moved CHANGELOG.md, docs/HARVEST_LEDGER.md" in said and "outside" not in said


def test_m237_4_a_failed_clone_or_a_slow_count_ends_in_words(tmp_path, monkeypatch, capsys):
    land = _load("scripts/queue/land.py", "land_m237c")
    monkeypatch.setattr(land, "land", lambda *a, **k: (1, ["REFUSED: git clone: no such place"], tmp_path / "nowhere" / "clone"))
    assert land.main(["--landing", "x"]) == 1
    assert "landings since the last review's anchor:" in capsys.readouterr().out

    def slow(*a, **k):
        raise subprocess.TimeoutExpired(a[0], 120)
    monkeypatch.setattr(land.subprocess, "run", slow)
    assert "not counted here (the count took more than 120 seconds)" in land.landings_since_anchor(ROOT)


def test_m237_5_v_tb_is_not_measured_at_low_energy():
    lst = json.loads((ROOT / "scripts" / "look" / "measured.json").read_text(encoding="utf-8"))
    vtb = next(e for e in lst["entries"] if e["key"] == "V_tb")
    assert not vtb["at_size"].startswith("measured at low energy") and "own mass" in vtb["at_size"]
