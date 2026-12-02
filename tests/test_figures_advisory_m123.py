"""2026-12-02 (main's M123, patch 2; WORKING_RULES "A RESULT THAT VARIES CARRIES A FIGURE"; register row P-887): the
figures' advisory. views-generated's passing sentence names the arcs (from B2025) and the heard lines whose outputs vary
and carry no plate; never a refusal. On a tree built here."""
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


FA = _load("figures_advisory_for_m123", "scripts/figures/advisory.py")


def _arc(root, n, files):
    d = root / "frontier" / ("B%d_an_arc" % n) / "verification"
    d.mkdir(parents=True)
    for name, text in files.items():
        (d / name).write_text(text if isinstance(text, str) else json.dumps(text))
    return d.parent


def _tree(tmp_path, manifest=None, ledger=None):
    root = tmp_path
    _arc(root, 2030, {"out.json": {"levels": [1, 2, 3]}})                                  # a JSON list of numbers
    _arc(root, 2031, {"out.json": {"rows": [{"n": 1, "v": 0.5}, {"n": 2, "v": 0.6}, {"n": 3, "v": 0.7}]}})  # tables
    _arc(root, 2032, {"a_run.txt": "mod 27: 3 orbits\n", "b_run.txt": "mod 81: 18 orbits\n", "c_run.txt": "mod 243: 87\n"})
    _arc(root, 2033, {"out.json": {"verdict": "PROVED", "n": 3}, "x_run.txt": "done in 4 s\n"})  # nothing varies
    _arc(root, 2034, {"out.json": {"levels": [1, 2, 3]}})                                  # plated below
    _arc(root, 2024, {"out.json": {"levels": [1, 2, 3]}})                                  # before the rule's first case
    (root / "docs" / "figures").mkdir(parents=True)
    (root / "docs" / "figures" / "MANIFEST.json").write_text(json.dumps(manifest or {"plates": [
        {"plate": "p", "owner": "B2034", "heard": ["H2"]}]}))
    (root / "docs" / "HEARD_LEDGER.md").write_text(ledger or (
        "| id | voice | what | followed | wall |\n|---|---|---|---|---|\n"
        "| H1 | V | The orbit has 8, 72, 648 points. | — || silent |\n"
        "| H2 | V | Its eigenvalue falls 0.98, 0.94, 0.93. | — || firms W5 |\n"
        "| H3 | V | Period doubling goes 1/2 -> 1 -> 4/3. | — || silent |\n"
        "| H4 | V | m004 is alone amphichiral. | — || silent |\n"))
    return root


def test_the_arcs_and_lines_that_vary_and_carry_no_plate_are_named(tmp_path):
    root = _tree(tmp_path)
    assert FA.unplated(root) == (["B2030", "B2031", "B2032"], ["H1", "H3"])
    assert FA.clauses(root) == ["3 arc(s) whose outputs vary carry no plate: B2030, B2031, B2032",
                                "2 heard line(s) whose numbers vary carry no plate: H1, H3"]


def test_a_plate_for_each_quiets_it(tmp_path):
    root = _tree(tmp_path, manifest={"plates": [{"owner": o, "heard": h} for o, h in
                                                (("B2030", []), ("B2031", ["H1"]), ("B2032", ["H3"]), ("B2034", ["H2"]))]})
    assert FA.clauses(root) == []


def test_what_varies_by_its_form():
    assert FA._json_series({"a": {"b": [0.1, 0.2, 0.3]}}) and not FA._json_series({"a": [1, 2], "b": "x"})
    assert not FA._json_series([{"n": 1}, {"m": 2}, {"k": 3}])               # no numeric field shared
    assert FA._text_series("level 2: x 0.88\nlevel 3: 0.99\nlevel 4: 0.95\n")
    assert not FA._text_series("level 2: 0.88\nlevel 2: 0.99\nlevel 2: 0.95\n")    # one n is no series
    assert FA.RUN_OF_NUMBERS.search("climbs 24, 24, 25") and not FA.RUN_OF_NUMBERS.search("at n = 6 and 8")
    assert not FA.RUN_OF_NUMBERS.search("at mod 27, 81 only")                       # two numbers are no run


def test_views_generated_says_it_and_never_refuses(monkeypatch):
    G = _load("gates_for_m123", "scripts/gates/gates.py")
    monkeypatch.setattr(G, "banked_advisory", lambda root=None: [])
    monkeypatch.setattr(G, "figures_advisory", lambda root=None: ["1 arc(s) whose outputs vary carry no plate: B9"])
    ok, detail = G.gate_views_generated()
    assert ok and detail.endswith("; advisory: 1 arc(s) whose outputs vary carry no plate: B9"), detail
    monkeypatch.undo()
    assert G.figures_advisory(pathlib.Path("/nonexistent")) == []


def test_on_main_the_tower_plate_quiets_its_heard_lines():
    arcs, lines = FA.unplated(ROOT)
    assert "H37" not in lines and "H38" not in lines
