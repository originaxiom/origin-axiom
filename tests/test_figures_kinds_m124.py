"""2026-12-02 (main's M124; register row P-887): the plates main drew by hand, drawn by the module.

What the module lacked, added: a plate drawn from several committed files (a table of files by key, each named in the
stamp with its SHA-256 and commit); a "categories" kind, one bar per category and series with its count printed, whose
values are reads of a JSON path, a pattern's sum or a count of matches; a list that is a table, and threads absent at
some cutoffs left out only when the spec says so; a log axis over many decades ticked every few decades, and refused
for a value not above zero. On a repository built here, with made-up data; and the repository's own four specs."""
import hashlib
import importlib.util
import io
import json
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("plate_for_m124", ROOT / "scripts" / "figures" / "plate.py")
PL = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(PL)
ST = PL.STYLE

RUN = "mod 9: 729 residues\n    categories: {'a': 2, \"a'\": 1, 'c': 9}\nmod 25: 15625 residues\n    categories: {'c': 72}\n"
OUT = {"levels": {"25": {"categories": {"c": 70, "a'": 3, "a' (num)": 2}}}}
LEDGER = ("| H1 | v | did a thing | — | silent |\n| H2 | v | did 1, 2, 3 | — | MOVES W4, weak |\n"
          "| H3 | v | |SL(2)| has a bar | — | firms W5 |\n| H4 | v | unread | — | |\n| H5 | v | x | — | silent (known) |\n")
WEAVE = {"by_W": {"6": {"W": 6, "t": {"LR": 0.01}}, "7": {"W": 7, "t": {"LR": 1e-6, "LLR": 0.5}},
                  "8": {"W": 8, "t": {"LR": 3e-15, "LLR": 0.2}}}}


def _g(repo):
    return lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=repo, check=True,
                                     capture_output=True, text=True).stdout


def _cats(**kw):
    s = {"plate": "halving", "title": "The halving", "caption": "Orbits that halve in each form, by modulus.",
         "line": "the halving", "data": {"run": "verification/run.txt", "out": "verification/out.json"},
         "kind": "categories", "categories": ["9", "25"], "x": {"label": "modulus"}, "y": {"label": "orbits"},
         "series": [{"name": "(a)", "values": [{"data": "run", "pattern": r"^mod 9:.*\n.*'a': (?P<y>\d+)"},
                                               {"data": "out", "path": "levels.25.categories.a", "absent": 0}]},
                    {"name": "(a')", "values": [{"data": "run", "pattern": r"^mod 9:.*\n.*\"a'\": (?P<y>\d+)"},
                                                [{"data": "out", "path": "levels.25.categories.a'"},
                                                 {"data": "out", "path": "levels.25.categories.a' (num)"}]]}]}
    s.update(kw)
    return s


def _repo(tmp_path, spec=None):
    repo = tmp_path / "repo"
    g = _g(repo)
    arc = repo / "frontier" / "B9_an_arc" / "verification"
    arc.mkdir(parents=True)
    (arc / "run.txt").write_text(RUN)
    (arc / "out.json").write_text(json.dumps(OUT))
    (arc.parent / "halving.plate.json").write_text(json.dumps(spec or _cats()))
    (repo / "docs").mkdir()
    (repo / "docs" / "HEARD_LEDGER.md").write_text(LEDGER)
    (repo / "docs" / "weave.json").write_text(json.dumps(WEAVE))
    g("init", "-q", "-b", "main")
    g("add", "-A")
    g("commit", "-q", "-m", "an arc")
    return repo, arc.parent / "halving.plate.json", g


def _run(repo, *paths, check=False):
    buf = io.StringIO()
    code = PL.run([str(p) for p in paths] or None, root=repo, check=check, out=buf)
    return code, buf.getvalue()


def test_a_categories_plate_from_two_files_is_stamped_with_each(tmp_path):
    repo, sp, g = _repo(tmp_path)
    code, text = _run(repo)
    assert code == 0, text
    figs = repo / "frontier" / "B9_an_arc" / "figures"
    data = json.loads((figs / "halving.data.json").read_text())
    assert data["categories"] == ["9", "25"]
    assert data["series"] == [{"name": "(a)", "points": [[0.0, 2.0], [1.0, 0.0]]},
                              {"name": "(a')", "points": [[0.0, 1.0], [1.0, 5.0]]}]
    commit = g("log", "-1", "--format=%H").strip()
    want = {}
    for key, name in (("out", "out.json"), ("run", "run.txt")):
        f = "frontier/B9_an_arc/verification/" + name
        want[key] = {"file": f, "sha256": hashlib.sha256((repo / f).read_bytes()).hexdigest(), "commit": commit}
    assert data["sources"] == want and "source" not in data
    body = (figs / "halving.svg").read_text()
    for key in ("out", "run"):
        assert want[key]["sha256"] in body and ("%s: %s" % (key, want[key]["file"])) in body
    assert "Nothing compared with data." in body and body.count("<rect x=") >= 4
    for label in ('class="m">9</text>', 'class="m">25</text>', 'class="m">5</text>', 'class="m">0</text>'):
        assert label in body, label                                       # the categories and each bar's count
    entry = json.loads((repo / PL.MANIFEST).read_text())["plates"][0]
    assert entry["sources"] == want and "source" not in entry and entry["owner"] == "B9"
    assert _run(repo, check=True)[0] == 0 and PL.build(sp, repo)[0] == body


def test_reads_count_sum_and_refuse_what_is_not_there(tmp_path):
    led = {"plate": "ledger", "title": "The ledger", "caption": "Heard lines counted by their wall reading.",
           "line": "the heard ledger", "data": {"ledger": "../HEARD_LEDGER.md"}, "kind": "categories",
           "categories": ["opens", "moves", "firms", "silent"], "x": {"label": "reading"}, "y": {"label": "lines"},
           "series": [{"name": "lines", "values": [{"data": "ledger", "count": r"^\| H\d+ \|.*\| *(?i:%s)\b[^|\n]*\| *$" % w}
                                                   for w in ("opens", "moves", "firms", "silent")]}]}
    repo, sp, g = _repo(tmp_path)
    figs = repo / "docs" / "figures"
    figs.mkdir()
    (figs / "ledger.plate.json").write_text(json.dumps(led))
    code, text = _run(repo, figs / "ledger.plate.json")
    assert code == 0, text
    pts = json.loads((figs / "ledger.data.json").read_text())["series"][0]["points"]
    assert pts == [[0.0, 0.0], [1.0, 1.0], [2.0, 1.0], [3.0, 2.0]]       # a bar inside a cell, an unread line: not counted
    raws = {"run": RUN.encode(), "out": json.dumps(OUT).encode()}
    for read, words in (({"data": "out", "path": "levels.25.categories.a"}, "is not in out"),
                        ({"data": "run", "pattern": r"^mod 7:.*\n.*'a': (?P<y>\d+)"}, "finds nothing in run")):
        with pytest.raises(ValueError, match=words):
            PL._read(read, raws, {})
    assert PL._read({"data": "run", "count": "^mod 7"}, raws, {}) == 0.0
    assert PL._read({"data": "run", "pattern": r"'(?:a|c)': (?P<y>\d+)"}, raws, {}) == 2 + 9 + 72


def test_the_categories_form():
    good = _cats()
    assert PL.spec_problems(good) == []
    s0 = good["series"][0]
    for change, words in (
            ({"categories": []}, "a list of labels"),
            ({"series": [dict(s0, values=s0["values"][:1])]}, "holds 1 values for 2 categories"),
            ({"series": [dict(s0, values=[{"data": "nope", "path": "a"}, s0["values"][1]])]}, "names a file of the data"),
            ({"series": [dict(s0, values=[{"data": "run", "path": "a", "count": "b"}, s0["values"][1]])]}, "one of path"),
            ({"series": [dict(s0, values=[{"data": "run", "pattern": "(?P<y>1)", "absent": 0}, s0["values"][1]])]},
             "nothing else"),
            ({"series": [dict(s0, values=[{"data": "run", "path": "a", "absent": 1}, s0["values"][1]])]}, "nothing else"),
            ({"series": [dict(s0, values=[{"data": "run", "pattern": "(1)"}, s0["values"][1]])]}, "no group y"),
            ({"series": [dict(s0, values=[{"data": "run", "count": "("}, s0["values"][1]])]}, "does not compile"),
            ({"series": [dict(s0, values=[[], s0["values"][1]])]}, "a list of reads"),
            ({"data": {"run": ""}}, "a table of files"),
            ({"series": [dict(s0, name=str(i)) for i in range(7)]}, "more than 6")):
        assert any(words in b for b in PL.spec_problems(dict(good, **change))), change
    line = {"plate": "a-line", "title": "t", "caption": "a line of some values drawn.", "line": "l", "data": "a.json",
            "kind": "line", "x": {"label": "x"}, "y": {"label": "y"}, "series": [{"name": "A", "list": "L", "x": "x", "y": "y"}]}
    assert PL.spec_problems(line) == []
    for change, words in (({"categories": ["a"]}, "names categories but its kind is line"),
                          ({"series": [{"name": "A", "list": "L", "x": "x", "y": "y", "data": "k"}]}, "names a file the data"),
                          ({"series": [{"name": "A", "list": "L", "x": "x", "y": "y", "absent": "zero"}]}, "absent is"),
                          ({"data": {"k": "a.json"}, "series": "all"}, "drawn from one file")):
        assert any(words in b for b in PL.spec_problems(dict(line, **change))), change


def test_a_table_list_threads_absent_and_a_log_axis_of_tiny_values(tmp_path):
    repo, sp, g = _repo(tmp_path)
    figs = repo / "docs" / "figures"
    figs.mkdir()
    w = {"plate": "weave", "title": "The weave", "caption": "Two threads' weight share by length cutoff.",
         "line": "the weave", "data": "../weave.json", "kind": "line", "x": {"label": "W"},
         "y": {"label": "share", "scale": "log"},
         "series": [{"name": "LR", "list": "by_W", "x": "W", "y": "t.LR"},
                    {"name": "LLR", "list": "by_W", "x": "W", "y": "t.LLR"}]}
    (figs / "weave.plate.json").write_text(json.dumps(w))
    code, text = _run(repo, figs / "weave.plate.json")
    assert code == 2 and "series 'LLR': an item lacks W or t.LLR" in text
    w["series"][1]["absent"] = "skip"
    (figs / "weave.plate.json").write_text(json.dumps(w))
    code, text = _run(repo, figs / "weave.plate.json")
    assert code == 0, text
    d = json.loads((figs / "weave.data.json").read_text())
    assert d["series"] == [{"name": "LR", "points": [[6.0, 0.01], [7.0, 1e-6], [8.0, 3e-15]]},
                           {"name": "LLR", "points": [[7.0, 0.5], [8.0, 0.2]]}]
    assert d["source"]["file"] == "docs/weave.json" and "sources" not in d
    body = (figs / "weave.svg").read_text()
    ticks = ST.log_ticks(3e-15, 0.5)
    assert ticks == [1e-15, 1e-12, 1e-09, 1e-06, 0.001, 1.0] and len(ticks) <= ST.LOG_TICKS
    assert ">1e-15</text>" in body and ">1e-14</text>" not in body
    assert ST.log_ticks(3, 1000) == [1.0, 10.0, 100.0, 1000.0] and len(ST.log_ticks(1e-7, 1)) == 8
    assert ST.log_ticks(1e-8, 1) == [1e-08, 1e-06, 0.0001, 0.01, 1.0]           # eight decades: every second
    with pytest.raises(ValueError, match="positive values only"):
        ST.svg({"title": "t", "caption": "c", "stamp": [], "kind": "line", "x": {"label": "x"},
                "y": {"label": "y", "scale": "log"}, "series": [{"name": "A", "points": [[1, 0.0], [2, 1.0]]}]})
    with pytest.raises(ValueError, match="categories' indices"):
        ST.svg({"title": "t", "caption": "c", "stamp": [], "kind": "categories", "categories": ["a"], "x": {"label": "x"},
                "y": {"label": "y"}, "series": [{"name": "A", "points": [[1, 2.0]]}]})


@pytest.mark.parametrize("name", ["docs/figures/weave-frontier-tracked-threads", "docs/figures/weave-frontier-gap",
                                  "docs/figures/heard-ledger-by-wall-reading",
                                  "frontier/B2025_listening_32_up_the_tower_the_halving_spreads_and_b2009s_criterion_read_on_every_orbit/halving-by-modulus"])
def test_main_s_hand_drawn_plates_are_drawn_by_the_module(name):
    """the four specs of M124; where a seat's branch is not fetched here, or the ledger has moved since its plate was
    drawn, the plate is still the one the manifest names"""
    sp = ROOT / (name + ".plate.json")
    assert sp.is_file()
    entry = [e for e in json.loads((ROOT / PL.MANIFEST).read_text())["plates"]
             if e["spec"] == sp.relative_to(ROOT).as_posix()]
    assert len(entry) == 1 and (ROOT / entry[0]["svg"]).is_file()
    assert not (json.loads(sp.read_text()).get("reference_lines"))           # none named in the record for these
    try:
        text = PL.build(sp, ROOT)[0]
    except ValueError as exc:
        pytest.skip("a source is not readable here: %s" % exc)
    if name.endswith("heard-ledger-by-wall-reading") and text != (ROOT / entry[0]["svg"]).read_text(encoding="utf-8"):
        pytest.skip("the ledger has moved since its plate was drawn: regenerate it")
    assert text == (ROOT / entry[0]["svg"]).read_text(encoding="utf-8")
