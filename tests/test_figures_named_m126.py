"""2026-12-02 (main's M126; register row P-887): naming specs redraws only those plates, and the manifest keeps every
other plate as it stands.

Main drew two plates by name and the manifest was rewritten with those two alone; the other five were dropped until a run
with no arguments restored them. On a repository built here, with made-up data."""
import importlib.util
import io
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("plate_for_m126", ROOT / "scripts" / "figures" / "plate.py")
PL = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(PL)


def _spec(plate, data, line="the tower"):
    return {"plate": plate, "title": plate, "caption": "A value level by level, made up here.", "line": line,
            "data": data, "kind": "line", "x": {"label": "n"}, "y": {"label": "value"},
            "series": [{"name": "A", "list": "levels", "x": "n", "y": "v"}]}


def _repo(tmp_path):
    repo = tmp_path / "repo"
    figs = repo / "docs" / "figures"
    figs.mkdir(parents=True)
    g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=repo, check=True,
                                  capture_output=True, text=True).stdout
    for name in ("one", "two", "three"):
        (figs / (name + ".json")).write_text(json.dumps({"levels": [{"n": i, "v": i * len(name)} for i in range(1, 4)]}))
        (figs / (name + ".plate.json")).write_text(json.dumps(_spec("plate-" + name, name + ".json",
                                                                    line="line " + name)))
    g("init", "-q", "-b", "main")
    g("add", "-A")
    g("commit", "-q", "-m", "three plates")
    return repo, figs, g


def _run(repo, *paths, check=False):
    buf = io.StringIO()
    return PL.run([str(p) for p in paths] or None, root=repo, check=check, out=buf), buf.getvalue()


def _plates(repo):
    return [e["plate"] for e in json.loads((repo / PL.MANIFEST).read_text())["plates"]]


def test_one_plate_drawn_by_name_leaves_the_others_in_the_manifest(tmp_path):
    repo, figs, g = _repo(tmp_path)
    assert _run(repo)[0] == 0 and _plates(repo) == ["plate-one", "plate-three", "plate-two"]
    whole = (repo / PL.MANIFEST).read_text()
    code, text = _run(repo, figs / "two.plate.json")
    assert code == 0 and "1 plate(s) written" in text, text
    assert (repo / PL.MANIFEST).read_text() == whole                    # the same manifest, all three
    assert _run(repo, figs / "two.plate.json", check=True)[0] == 0       # and current, checked by name
    # a named plate whose data moved: its own entry is redrawn, the others stand as they were
    (figs / "two.json").write_text(json.dumps({"levels": [{"n": 1, "v": 9}, {"n": 2, "v": 8}]}))
    g("commit", "-q", "-am", "two moved")
    before = {e["plate"]: e for e in json.loads(whole)["plates"]}
    assert _run(repo, figs / "two.plate.json")[0] == 0
    after = {e["plate"]: e for e in json.loads((repo / PL.MANIFEST).read_text())["plates"]}
    assert set(after) == set(before) and after["plate-one"] == before["plate-one"]
    assert after["plate-three"] == before["plate-three"] and after["plate-two"] != before["plate-two"]


def test_a_named_plate_refused_or_clashing_leaves_the_manifest_as_it_was(tmp_path):
    repo, figs, g = _repo(tmp_path)
    _run(repo)
    whole = (repo / PL.MANIFEST).read_text()
    (figs / "three.plate.json").write_text(json.dumps(_spec("plate-three", "missing.json", line="line three")))
    code, text = _run(repo, figs / "three.plate.json")
    assert code == 2 and "missing.json" in text
    assert (repo / PL.MANIFEST).read_text() == whole                    # nothing dropped by a refusal
    (figs / "four.plate.json").write_text(json.dumps(_spec("plate-one", "one.json")))
    code, text = _run(repo, figs / "four.plate.json")
    assert code == 2 and "its plate id plate-one is the manifest's plate from docs/figures/one.plate.json too" in text
    assert (repo / PL.MANIFEST).read_text() == whole
    # with no names, the manifest is every spec on disk: a spec removed drops out
    (figs / "four.plate.json").unlink()
    (figs / "three.plate.json").unlink()
    assert _run(repo)[0] == 0 and _plates(repo) == ["plate-one", "plate-two"]
