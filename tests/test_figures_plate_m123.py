"""2026-12-02 (main's M123, patch 1; WORKING_RULES "A RESULT THAT VARIES CARRIES A FIGURE"; register row P-887): the
figures' shared style and the plate.

A plate is one figure from one committed output file, by a small spec beside it. It is stamped with its owner, the file,
the file's SHA-256 and the commit, and "Nothing compared with data"; it draws only reference lines the record names; it
regenerates byte for byte; and the module writes the plate, its data and the manifest, nothing else. On a repository
built here, with made-up data."""
import hashlib
import importlib.util
import io
import json
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("plate_for_m123", ROOT / "scripts" / "figures" / "plate.py")
PL = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(PL)
ST = PL.STYLE

DATA = {"levels": [{"n": 2, "a": [[0.88, 0]], "b": [[0.67, 0]]}, {"n": 3, "a": [[0.99, 0]], "b": [[0.96, 0]]},
                   {"n": 4, "a": [[0.95, 0]], "b": [[0.84, 0]]}], "bound": 0.9428}


def _g(repo):
    return lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=repo, check=True,
                                     capture_output=True, text=True).stdout


def _spec(**kw):
    s = {"plate": "two-sectors", "title": "Two sectors", "caption": "The leading value of two sectors, level by level.",
         "line": "the tower", "data": "out.json", "kind": "line", "x": {"label": "level n"}, "y": {"label": "value"},
         "series": [{"name": "A", "list": "levels", "x": "n", "y": "a.0.0"},
                    {"name": "B", "list": "levels", "x": "n", "y": "b.0.0"}],
         "reference_lines": [{"axis": "y", "value": "bound", "name": "the bound", "named_in": "B7"}]}
    s.update(kw)
    return s


def _repo(tmp_path, spec=None, data=None, commit=True):
    repo = tmp_path / "repo"
    g = _g(repo)
    arc = repo / "frontier" / "B7_an_arc" / "verification"
    arc.mkdir(parents=True)
    (repo / "frontier" / "B7_an_arc" / "FINDINGS.md").write_text("# B7 — an arc\n\nThe bound is 0.9428.\n")   # names the line (R96-3)
    (arc / "out.json").write_text(json.dumps(data or DATA))
    (arc / "run.txt").write_text("level 2: 0.88\nlevel 3: 0.99\nlevel 4: 0.95\nnoise 9: 9\n")
    (arc / "two.plate.json").write_text(json.dumps(spec or _spec()))
    g("init", "-q", "-b", "main")
    if commit:
        g("add", "-A")
        g("commit", "-q", "-m", "an arc")
    return repo, arc / "two.plate.json", g


def _run(repo, *paths, check=False):
    buf = io.StringIO()
    code = PL.run([str(p) for p in paths] or None, root=repo, check=check, out=buf)
    return code, buf.getvalue()


def test_a_plate_is_written_stamped_and_regenerates_byte_for_byte(tmp_path):
    repo, sp, g = _repo(tmp_path)
    code, text = _run(repo)
    assert code == 0, text
    svg = repo / "frontier" / "B7_an_arc" / "figures" / "two-sectors.svg"
    data = json.loads((svg.parent / "two-sectors.data.json").read_text())
    body = svg.read_text()
    raw = (repo / "frontier" / "B7_an_arc" / "verification" / "out.json").read_bytes()
    commit = g("log", "-1", "--format=%H").strip()
    assert data["source"] == {"file": "frontier/B7_an_arc/verification/out.json", "sha256": hashlib.sha256(raw).hexdigest(),
                              "commit": commit}
    assert data["series"] == [{"name": "A", "points": [[2.0, 0.88], [3.0, 0.99], [4.0, 0.95]]},
                              {"name": "B", "points": [[2.0, 0.67], [3.0, 0.96], [4.0, 0.84]]}]
    for words in ("B7; frontier/B7_an_arc/verification/out.json", hashlib.sha256(raw).hexdigest(), commit[:12],
                  "Nothing compared with data.", "the bound", "prefers-color-scheme: dark"):
        assert words in body, words
    manifest = json.loads((repo / PL.MANIFEST).read_text())["plates"]
    assert [m["plate"] for m in manifest] == ["two-sectors"] and manifest[0]["svg"] == "frontier/B7_an_arc/figures/two-sectors.svg"
    assert _run(repo, check=True)[0] == 0
    assert PL.build(sp, repo)[0] == body                                  # the same bytes again
    svg.write_text(body.replace("the bound", "a bound"))
    code, text = _run(repo, check=True)
    assert code == 1 and "not current: frontier/B7_an_arc/figures/two-sectors.svg" in text


def test_only_lines_the_record_names(tmp_path):
    repo, sp, g = _repo(tmp_path, spec=_spec(reference_lines=[{"axis": "y", "value": 1.0, "name": "a physical line",
                                                               "named_in": "B999"}]))
    code, text = _run(repo)
    assert code == 2 and "cites B999, which the record does not hold" in text
    assert not (repo / "frontier" / "B7_an_arc" / "figures").exists()
    (repo / "docs").mkdir()
    (repo / "docs" / "POINT_REGISTER.md").write_text("| P-719 | 2026-11-06 | the scale |\n")
    (repo / "docs" / "HEARD_LEDGER.md").write_text("| H3 | V1 | a bound | — || silent |\n")
    for where, ok in (("P-719", True), ("P-720", False), ("H3", True), ("H4", False), ("B7", True),
                      ("docs/POINT_REGISTER.md", True), ("docs/nothing.md", False)):
        assert PL.named_in_record(where, repo) is ok, where


def test_the_data_must_be_committed(tmp_path):
    repo, sp, g = _repo(tmp_path, commit=False)
    code, text = _run(repo)
    assert code == 2 and "out.json is not committed" in text
    g("add", "-A")
    g("commit", "-q", "-m", "now")
    (repo / "frontier" / "B7_an_arc" / "verification" / "out.json").write_text(json.dumps(dict(DATA, bound=0.5)))
    code, text = _run(repo)
    assert code == 2 and "differs from HEAD's: commit it before its plate" in text


def test_the_specs_form(tmp_path):
    good = _spec()
    assert PL.spec_problems(good) == []
    for change, words in (({"plate": "Two Sectors"}, "plate id"), ({"kind": "pie"}, "kind"), ({"caption": "a plot"}, "plain words"),
                          ({"x": {"scale": "log"}}, "x axis"), ({"series": []}, "no series"),
                          ({"series": [{"name": "A"}]}, "neither a list"), ({"colour": "red"}, "not in the form"),
                          ({"series": [dict(good["series"][0], name=str(i)) for i in range(7)]}, "more than 6"),
                          ({"reference_lines": [{"axis": "y", "value": 1, "name": "x"}]}, "named_in")):
        assert any(words in b for b in PL.spec_problems(dict(good, **change))), change
    assert any("fields missing: data" in b for b in PL.spec_problems({k: v for k, v in good.items() if k != "data"}))


def test_a_text_output_by_pattern_and_a_file_on_a_seats_branch(tmp_path):
    repo, sp, g = _repo(tmp_path, spec=_spec(data="run.txt", reference_lines=[], kind="scatter",
                                              series=[{"name": "A", "pattern": r"^level (?P<x>\d+): (?P<y>[0-9.]+)$"}]))
    code, text = _run(repo)
    assert code == 0, text
    data = json.loads((repo / "frontier" / "B7_an_arc" / "figures" / "two-sectors.data.json").read_text())
    assert data["series"][0]["points"] == [[2.0, 0.88], [3.0, 0.99], [4.0, 0.95]]
    # a file committed on a seat's branch, read as origin/<branch>
    g("checkout", "-q", "-b", "seat/x")
    (repo / "relays").mkdir()
    (repo / "relays" / "out.json").write_text(json.dumps(DATA))
    g("add", "-A")
    g("commit", "-q", "-m", "the seat's output")
    g("update-ref", "refs/remotes/origin/seat/x", "HEAD")
    seat_commit = g("rev-parse", "HEAD").strip()
    g("checkout", "-q", "main")
    figs = repo / "docs" / "figures"
    figs.mkdir(parents=True)
    (figs / "seat.plate.json").write_text(json.dumps(_spec(plate="seat-plate", data="seat/x:relays/out.json")))
    g("add", "-A")
    g("commit", "-q", "-m", "a spec")
    code, text = _run(repo, figs / "seat.plate.json")
    assert code == 0, text
    data = json.loads((figs / "seat-plate.data.json").read_text())
    assert data["owner"] == "relays on seat/x" and data["source"]["branch"] == "seat/x"
    assert data["source"]["commit"] == seat_commit and (figs / "seat-plate.svg").is_file()
    assert not (figs / "figures").exists()                               # beside the spec, in docs/figures


def test_the_style_draws_the_same_bytes_and_holds_its_order():
    plate = {"title": "t", "caption": "c", "stamp": ["s"], "kind": "bar", "x": {"label": "x"}, "y": {"label": "y", "scale": "log"},
             "series": [{"name": "A", "points": [[1, 10], [2, 1000]]}, {"name": "B", "points": [[1, 3], [2, 30]]}]}
    a, b = ST.svg(plate), ST.svg(json.loads(json.dumps(plate)))
    assert a == b and "var(--s0)" in a and "var(--s1)" in a and a.index("var(--s0)") < a.index("var(--s1)")
    assert ST.log_ticks(3, 1000) == [1.0, 10.0, 100.0, 1000.0] and ST.nice_ticks(0.66, 0.99) == [0.6, 0.7, 0.8, 0.9, 1.0]
    with pytest.raises(ValueError):
        ST.svg(dict(plate, series=[{"name": str(i), "points": [[1, 1]]} for i in range(7)]))


def test_the_tower_plate_on_main_is_what_its_data_gives():
    """main's first case, the Markoff tower's two sectors, from agy-002's committed output. It skips only where that
    branch is not fetched here; with the source readable, a plate that does not draw, or draws other bytes, fails
    (Review 96, R96-5)"""
    sp = ROOT / "docs" / "figures" / "markoff-tower-two-sectors.plate.json"
    svg = ROOT / "docs" / "figures" / "markoff-tower-two-sectors.svg"
    assert sp.is_file() and svg.is_file()
    missing = PL.unfetched(sp, ROOT)
    if missing:
        pytest.skip("the seat's branch is not fetched here: %s" % ", ".join(missing))
    assert PL.build(sp, ROOT)[0] == svg.read_text(encoding="utf-8"), "the plate is stale: run plate.py on its spec"
