"""2026-12-03 (main's M128; Review 96, B2027; register rows P-885, P-887): the real faults Review 96's readers found in
the figures module and in the count's draft, each with a test that fails on main's head before this patch.

R96-1 a refusal leaves the manifest as it stands, with no names as with names; R96-2 a path not in the file, a value that
is not a number, a heard id that is not a list, NaN and Infinity end in "refused" and exit 2, never a traceback; R96-3 a
reference line's file is inside the repository, and an arc B<n> names the line in its own text; R96-4 the style's
numbers; R96-5 a plate on main may go undrawn only for a seat's branch not fetched here; R96-6 the count's draft holds
the Higgs reading's global bit once, as C04. On repositories built here, with made-up data, except R96-5 and R96-6."""
import importlib.util
import inspect
import io
import json
import pathlib
import re
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("plate_for_m128", ROOT / "scripts" / "figures" / "plate.py")
PL = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(PL)
ST = PL.STYLE
COUNT = ROOT / "relays" / "THE_COUNT_2026-11-30_DRAFT.md"

DATA = {"levels": [{"n": 2, "a": 0.88}, {"n": 3, "a": 0.99}, {"n": 4, "a": 0.95}], "bound": 0.9428, "word": "high"}


def _g(repo):
    return lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=repo, check=True,
                                     capture_output=True, text=True).stdout


def _spec(**kw):
    s = {"plate": "the-tower", "title": "The tower", "caption": "The leading value, level by level, of one sector.",
         "line": "the tower", "data": "out.json", "kind": "line", "x": {"label": "level n"}, "y": {"label": "value"},
         "series": [{"name": "A", "list": "levels", "x": "n", "y": "a"}]}
    s.update(kw)
    return s


def _repo(tmp_path, specs, data=None, findings="# B7 — an arc\n\nThe bound is 0.9428.\n"):
    """an arc B7 with one output and the specs given ({file name: spec})"""
    repo = tmp_path / "repo"
    arc = repo / "frontier" / "B7_an_arc"
    (arc / "verification").mkdir(parents=True)
    (arc / "FINDINGS.md").write_text(findings)
    (arc / "verification" / "out.json").write_text(data if isinstance(data, str) else json.dumps(data or DATA))
    for name, s in specs.items():
        (arc / "verification" / name).write_text(json.dumps(s))
    g = _g(repo)
    g("init", "-q", "-b", "main")
    g("add", "-A")
    g("commit", "-q", "-m", "an arc")
    return repo, arc / "verification"


def _run(repo, *paths):
    buf = io.StringIO()
    code = PL.run([str(p) for p in paths] or None, root=repo, out=buf)
    return code, buf.getvalue()


def test_r96_1_a_refusal_with_no_names_leaves_the_manifest_as_it_stands(tmp_path):
    repo, v = _repo(tmp_path, {"a.plate.json": _spec(), "b.plate.json": _spec(plate="the-other")})
    assert _run(repo)[0] == 0
    mf = repo / PL.MANIFEST
    before = mf.read_bytes()
    assert [e["plate"] for e in json.loads(before)["plates"]] == ["the-other", "the-tower"]
    (v / "b.plate.json").write_text(json.dumps(_spec(plate="the-other", kind="pie")))      # b now refused
    code, text = _run(repo)
    assert code == 2 and "refused: b.plate.json" in text
    assert mf.read_bytes() == before                  # the refused plate is not dropped from the manifest


@pytest.mark.parametrize("change, words", [
    ({"series": [{"name": "A", "list": "rungs", "x": "n", "y": "a"}]}, "its list rungs is not in its file"),
    ({"reference_lines": [{"axis": "y", "value": "ceiling", "name": "the bound", "named_in": "B7"}]},
     "ceiling is not in its file"),
    ({"reference_lines": [{"axis": "y", "value": "word", "name": "the bound", "named_in": "B7"}]}, "is not a number"),
    ({"reference_lines": [{"axis": "y", "value": "levels", "name": "the bound", "named_in": "B7"}]}, "is not a number"),
])
def test_r96_2_a_path_not_in_the_file_or_a_value_not_a_number_is_refused(tmp_path, change, words):
    repo, v = _repo(tmp_path, {"a.plate.json": _spec(**change)})
    code, text = _run(repo)                           # on main's head: a KeyError or ValueError traceback
    assert code == 2 and "refused: a.plate.json" in text and words in text, text
    assert not (repo / PL.MANIFEST).exists()


def test_r96_2_heard_is_a_list_of_ids_and_nan_or_infinity_is_refused(tmp_path):
    for heard in ("H38", "", ["H38", "38"], [38], {"H38": 1}):
        assert any("heard lines are a list" in b for b in PL.spec_problems(_spec(heard=heard))), heard
    assert PL.spec_problems(_spec(heard=["H38", "H5"])) == [] and PL.spec_problems(_spec()) == []
    # a seat's file in the form plate-data/1
    good = {"format": "plate-data/1", "x": {"label": "x"}, "y": {"label": "y"}, "source": {"seat": "agy-002"},
            "series": [{"name": "a", "points": [[1, 2.0], [2, 3.0]]}]}
    assert PL.seat_data_problems(good) == []
    for bad in (float("nan"), float("inf"), float("-inf")):
        seat = json.loads(json.dumps(good))
        seat["series"][0]["points"][1][1] = bad
        assert any("each finite" in b for b in PL.seat_data_problems(seat)), bad
    # the same in any JSON output: Python's reader takes NaN and Infinity, so the plate refuses them
    repo, v = _repo(tmp_path, {"a.plate.json": _spec()}, data=json.dumps(DATA).replace("0.99", "NaN"))
    code, text = _run(repo)
    assert code == 2 and "not a finite number" in text, text
    # a series' pattern is read for its groups x and y, not at drawing time
    assert any("groups x and y" in b for b in PL.spec_problems(_spec(series=[{"name": "A", "pattern": r"(?P<y>\d)"}])))
    assert any("groups x and y" in b for b in PL.spec_problems(_spec(series=[{"name": "A", "pattern": "("}])))


def test_r96_3_a_cited_file_is_inside_the_repository_and_an_arc_names_the_line(tmp_path):
    repo, v = _repo(tmp_path, {"a.plate.json": _spec()}, findings="# B7 — an arc\n\nThe   Bound is 0.9428.\n")
    outside = tmp_path / "outside.md"
    outside.write_text("anything\n")
    (repo / "docs").mkdir()
    (repo / "docs" / "note.md").write_text("a note\n")
    (repo / "docs" / "link.md").symlink_to(outside)                        # a link inside that leads out
    for where, ok in (("docs/note.md", True), (str(outside), False), ("../outside.md", False),
                      ("docs/../../outside.md", False), ("docs/link.md", False), ("docs/nothing.md", False),
                      ("", False)):
        assert PL.named_in_record(where, repo) is ok, where
    # an arc: its own Markdown holds the line's name, case and spacing aside
    assert PL.named_in_record("B7", repo, "the bound") is True
    assert PL.named_in_record("B7", repo, "the ceiling") is False
    assert PL.named_in_record("B8", repo, "the bound") is False
    s = _spec(reference_lines=[{"axis": "y", "value": "bound", "name": "the ceiling", "named_in": "B7"}])
    (v / "a.plate.json").write_text(json.dumps(s))
    code, text = _run(repo)
    assert code == 2 and "cites B7, which the record does not hold" in text
    s["reference_lines"][0].update(name="the outside", named_in=str(outside))
    (v / "a.plate.json").write_text(json.dumps(s))
    code, text = _run(repo)
    assert code == 2 and "which the record does not hold" in text


def test_r96_4_the_styles_numbers():
    assert ST.fmt(1234567) == "1.23457e6" and ST.fmt(-2.5e7) == "-2.5e7" and ST.fmt(1e6) == "1e6"
    assert ST.fmt(1.5e-5) == "1.5e-5" and ST.fmt(1e-15) == "1e-15" and ST.fmt(0.123456789) == "0.123457"
    assert ST.fmt(12) == "12" and ST.fmt(0) == "0"
    ticks = ST.nice_ticks(1e-15, 3e-15)
    assert ticks == [1e-15, 1.5e-15, 2e-15, 2.5e-15, 3e-15] and len(set(ticks)) == 5     # none collapses to 0
    assert ST.nice_ticks(0.66, 0.99) == [0.6, 0.7, 0.8, 0.9, 1.0] and ST.nice_ticks(5, 5)[0] == 2.0
    assert "1, 2, 2.5 or 5" in ST.nice_ticks.__doc__
    bar = {"title": "t", "caption": "c", "stamp": [], "kind": "bar", "x": {"label": "x", "scale": "log"},
           "y": {"label": "y"}, "series": [{"name": "A", "points": [[1, 1.0], [10, 2.0], [100, 3.0]]}]}
    body = ST.svg(bar)                                # on main's head: math domain error, log10(0)
    assert body.count("<rect x=") == 3 and ST.svg(dict(bar, series=[{"name": "A", "points": [[10, 1.0]]}]))


def test_r96_5_a_plate_on_main_goes_undrawn_only_for_a_branch_not_fetched(tmp_path):
    repo, v = _repo(tmp_path, {"a.plate.json": _spec(), "b.plate.json": _spec(plate="b", data="seat/x:relays/out.json")})
    assert PL.unfetched(v / "a.plate.json", repo) == []                    # on main: it must draw
    assert PL.unfetched(v / "b.plate.json", repo) == ["seat/x"]
    g = _g(repo)
    g("update-ref", "refs/remotes/origin/seat/x", "HEAD")
    assert PL.unfetched(v / "b.plate.json", repo) == []
    # the two drawing tests skip on that alone, not on any ValueError
    for path, name in (("tests/test_figures_plate_m123.py", "test_the_tower_plate_on_main_is_what_its_data_gives"),
                       ("tests/test_figures_kinds_m124.py", "test_main_s_hand_drawn_plates_are_drawn_by_the_module")):
        src = (ROOT / path).read_text(encoding="utf-8")
        body = src[src.index("def %s(" % name):]
        body = body[:body.find("\ndef ", 1) if "\ndef " in body[1:] else len(body)]
        assert "except ValueError" not in body and body.count("pytest.skip(") == 1, name
        assert "PL.unfetched(" in body, name


def _row(head):
    rows = [ln for ln in COUNT.read_text(encoding="utf-8").splitlines() if ln.startswith("| %s |" % head)]
    assert len(rows) == 1, head
    return [c.strip() for c in rows[0].strip("|").split(" | ")]


def test_r96_6_the_count_holds_the_higgs_reading_s_global_bit_once_as_c04():
    apart = _row("tracked apart from C01 to C09")
    assert apart[1].startswith("the hand. ") and apart[2].startswith("1, ")
    assert "is C04 itself" in apart[1] and "Q0088" in apart[1]
    until = _row("tracked apart until a dependency proof merges them")
    listed = until[1].split("[2026-12-03")[0]
    assert "Higgs" not in listed and until[2].startswith("6, ")
    assert "is merged" in until[1]
    indep = _row("independence, on one joint ledger")
    assert "Q0148's 5 bits are consistent with this row" in indep[3] and "share two switches" in indep[3]
    # the scoreboard's C04 is the bit itself
    board = (ROOT / "docs" / "TOTAL_INPUTS_SCOREBOARD.md").read_text(encoding="utf-8")
    assert re.search(r"^\| C04 \| the Higgs reading \(S~, S, S\): its global bit \|", board, re.M)
