"""2026-12-02 (main's M123, patch 3; register row P-887): the seats' data form. A seat attaches its numbers to a listening
report as one JSON file in the form plate-data/1, and the generator draws it; no seat styles its own plate."""
import importlib.util
import io
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("plate_for_m123_seat", ROOT / "scripts" / "figures" / "plate.py")
PL = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(PL)

GOOD = {"format": "plate-data/1", "x": {"label": "level n"}, "y": {"label": "eccentricity"},
        "series": [{"name": "from (1,1,1)", "points": [[3, 24], [4, 24], [5, 25], [6, 27], [7, 28]]}],
        "source": {"seat": "fam3-v1-high-03", "script": "relays/x/a.py", "report": "relays/x/REPORT.md"},
        "note": "the climb of H40"}


def test_the_form():
    assert PL.seat_data_problems(GOOD) == []
    for change, words in (({"format": "plate-data/2"}, "not in the form"), ({"color": "#f00"}, "does not style its own"),
                          ({"title": "mine"}, "does not style its own"), ({"x": {"label": "n", "scale": "log"}}, "label and nothing else"),
                          ({"series": []}, "one to 6 series"), ({"series": [{"name": "a", "points": [[1, "2"]]}]}, "of numbers"),
                          ({"series": [{"name": "a", "points": [[1, 2]], "colour": "red"}]}, "and nothing else"),
                          ({"source": {"script": "a.py"}}, "names the seat")):
        assert any(words in b for b in PL.seat_data_problems(dict(GOOD, **change))), change
    assert any("fields missing: source" in b for b in PL.seat_data_problems({k: v for k, v in GOOD.items() if k != "source"}))


def _repo(tmp_path, data):
    repo = tmp_path / "repo"
    g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=repo, check=True,
                                  capture_output=True, text=True).stdout
    figs = repo / "docs" / "figures"
    figs.mkdir(parents=True)
    (figs / "seat_data.json").write_text(json.dumps(data))
    (figs / "climb.plate.json").write_text(json.dumps({
        "plate": "eccentricity-climb", "title": "The eccentricity climbs", "caption": "The eccentricity from (1,1,1), level by level.",
        "line": "the Markoff tower", "data": "seat_data.json", "kind": "line", "x": {"label": "level n"},
        "y": {"label": "eccentricity"}, "series": "all", "heard": ["H40"]}))
    g("init", "-q", "-b", "main")
    g("add", "-A")
    g("commit", "-q", "-m", "a seat's data")
    return repo, figs


def test_a_seats_file_is_drawn_by_the_generator(tmp_path):
    repo, figs = _repo(tmp_path, GOOD)
    buf = io.StringIO()
    assert PL.run(None, root=repo, out=buf) == 0, buf.getvalue()
    data = json.loads((figs / "eccentricity-climb.data.json").read_text())
    assert data["series"] == [{"name": "from (1,1,1)", "points": [[3.0, 24.0], [4.0, 24.0], [5.0, 25.0], [6.0, 27.0], [7.0, 28.0]]}]
    assert json.loads((figs / "MANIFEST.json").read_text())["plates"][0]["heard"] == ["H40"]


def test_a_seats_file_out_of_form_is_refused(tmp_path):
    repo, figs = _repo(tmp_path, dict(GOOD, color="#ff0000"))
    buf = io.StringIO()
    assert PL.run(None, root=repo, out=buf) == 2
    assert "the seat's data: fields not in the form (a seat does not style its own plate): color" in buf.getvalue()
    assert not (figs / "eccentricity-climb.svg").exists()
