"""2026-12-02 (main's M119; register row P-885): the mechanical half of opening a review, all plants or none.

Review 94's plant script wrote three plants before failing on a fourth whose old text stood twice. scripts/review/
open_review.py builds the reviewers' folders from the held commit and checks every plant before it writes any: a plant
whose old text stands twice, or not at all, or that names a file outside its folder, stops the run with every failure
named and nothing written. It prints counts, folders and the plant list's SHA-256, never a plant's text. The plants and
the tree here are made up."""
import hashlib
import importlib.util
import io
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("open_review_for_m119", ROOT / "scripts" / "review" / "open_review.py")
OR = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(OR)

OLD_A, NEW_A = "LIMIT = 3\n", "LIMIT = 4\n"
OLD_B, NEW_B = "return x + 1", "return x + 2"


def _repo(tmp_path):
    repo = tmp_path / "repo"
    g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=repo, check=True,
                                  capture_output=True, text=True).stdout
    (repo / "pkg").mkdir(parents=True)
    (repo / "docs").mkdir()
    (repo / "pkg" / "core.py").write_text("LIMIT = 3\n\ndef f(x):\n    return x + 1\n")
    (repo / "pkg" / "twice.py").write_text("TWICE = 1\nTWICE = 1\n")
    (repo / "docs" / "notes.md").write_text("# notes\n\nthe rule holds.\n")
    g("init", "-q", "-b", "main")
    g("add", "-A")
    g("commit", "-q", "-m", "held")
    held = g("rev-parse", "HEAD").strip()
    (repo / "pkg" / "core.py").write_text("LIMIT = 99\n")                   # the working tree is not what is read
    return repo, held


def _run(tmp_path, repo, held, plants, raw=None, out_dir=None, folders=("A=pkg", "B=docs")):
    pf = tmp_path / "plants.json"
    pf.write_bytes(raw if raw is not None else json.dumps(plants, indent=1).encode())
    out_dir = out_dir or tmp_path / "out"
    buf = io.StringIO()
    code = OR.main(["--held", held, "--folders", *folders, "--plants", str(pf), "--out", str(out_dir)], repo=repo, out=buf)
    return code, buf.getvalue(), out_dir, pf


def test_every_plant_applied_from_the_held_tree_and_only_counts_and_the_hash_printed(tmp_path):
    repo, held = _repo(tmp_path)
    plants = [{"folder": "A", "file": "pkg/core.py", "old": OLD_A, "new": NEW_A},
              {"folder": "A", "file": "pkg/core.py", "old": OLD_B, "new": NEW_B},
              {"folder": "B", "file": "docs/notes.md", "old": "the rule holds", "new": "the rule fails"}]
    code, text, out, pf = _run(tmp_path, repo, held, plants)
    assert code == 0, text
    assert (out / "A" / "pkg" / "core.py").read_text() == "LIMIT = 4\n\ndef f(x):\n    return x + 2\n"
    assert (out / "B" / "docs" / "notes.md").read_text() == "# notes\n\nthe rule fails.\n"
    assert (out / "A" / "pkg" / "twice.py").is_file() and not (out / "A" / "docs").exists()
    assert "the plant list's SHA-256: %s" % hashlib.sha256(pf.read_bytes()).hexdigest() in text
    assert "plants applied: 3 (A 2, B 1)" in text and "A 2 file(s), B 1 file(s)" in text
    for words in (OLD_A.strip(), NEW_A.strip(), OLD_B, NEW_B, "rule", "core.py", "notes.md"):
        assert words not in text, words


def test_the_form_of_reviews_93_and_94_is_read():
    raw = (ROOT / "frontier").glob("B2024_*/verification/plants.json")
    raw = next(raw).read_bytes()
    plants, bad = OR.read_plants(raw)
    assert bad == [] and len(plants) == 9 and {p[2] for p in plants} <= {"A", "B", "C"}
    assert all(not p[3].startswith(("A/", "B/", "C/")) for p in plants) and plants[0][1] == "plant 1 (A1)"


def test_a_plant_whose_old_text_stands_twice_stops_the_run_with_nothing_written(tmp_path):
    repo, held = _repo(tmp_path)
    plants = [{"folder": "A", "file": "pkg/core.py", "old": OLD_A, "new": NEW_A},
              {"folder": "A", "file": "pkg/twice.py", "old": "TWICE = 1", "new": "TWICE = 2"}]
    code, text, out, _ = _run(tmp_path, repo, held, plants)
    assert code == 1 and not out.exists(), text
    assert "plant 2, folder A: its old text occurs 2 times in its file, not once" in text and "TWICE" not in text


def test_a_plant_whose_old_text_is_missing_stops_the_run_with_nothing_written(tmp_path):
    repo, held = _repo(tmp_path)
    plants = [{"folder": "B", "file": "docs/notes.md", "old": "the rule holds", "new": "x"},
              {"folder": "A", "file": "pkg/core.py", "old": "LIMIT = 99", "new": "LIMIT = 98"}]     # the working tree's
    code, text, out, _ = _run(tmp_path, repo, held, plants)
    assert code == 1 and not out.exists(), text
    assert "plant 2, folder A: its old text occurs 0 times in its file, not once" in text


def test_a_plant_naming_a_file_outside_its_folder_stops_the_run_with_nothing_written(tmp_path):
    repo, held = _repo(tmp_path)
    plants = [{"folder": "B", "file": "pkg/core.py", "old": OLD_A, "new": NEW_A}]
    code, text, out, _ = _run(tmp_path, repo, held, plants)
    assert code == 1 and not out.exists() and "plant 1, folder B: its file is not in the folder" in text, text
    code, text, out, _ = _run(tmp_path, repo, held, [{"folder": "Z", "file": "pkg/core.py", "old": OLD_A, "new": NEW_A}])
    assert code == 1 and not out.exists() and "plant 1, folder Z: no such folder (A, B)" in text, text


def test_every_failure_is_named_and_a_later_plant_reads_the_file_as_the_earlier_left_it(tmp_path):
    repo, held = _repo(tmp_path)
    plants = [{"plant": "A1", "folder": "A", "file": "pkg/core.py", "old": OLD_A, "new": NEW_A},
              {"plant": "A2", "folder": "A", "file": "pkg/core.py", "old": OLD_A, "new": "LIMIT = 5\n"},
              {"plant": "B1", "folder": "B", "file": "pkg/core.py", "old": OLD_A, "new": NEW_A},
              {"plant": "A3", "folder": "A", "file": "pkg/twice.py", "old": "TWICE", "new": "ONCE"},
              {"plant": "A4", "folder": "A", "file": "pkg/core.py", "old": "x", "new": "x"}]
    code, text, out, _ = _run(tmp_path, repo, held, plants)
    assert code == 1 and not out.exists()
    assert "4 failure(s) in the plant list; nothing written:" in text
    assert "plant 2 (A2), folder A: its old text occurs 0 times" in text          # plant 1 changed it first
    assert "plant 3 (B1), folder B: its file is not in the folder" in text
    assert "plant 4 (A3), folder A: its old text occurs 2 times" in text
    assert "plant 5 (A4), folder A: its new text is its old" in text


def test_the_plants_and_the_folders_stay_outside_the_repository(tmp_path):
    repo, held = _repo(tmp_path)
    plants = [{"folder": "A", "file": "pkg/core.py", "old": OLD_A, "new": NEW_A}]
    code, text, out, _ = _run(tmp_path, repo, held, plants, out_dir=repo / "review_out")
    assert code == 2 and "--out is inside the repository" in text and not (repo / "review_out").exists()
    inside = repo / "plants.json"
    inside.write_text(json.dumps(plants))
    buf = io.StringIO()
    code = OR.main(["--held", held, "--folders", "A=pkg", "--plants", str(inside), "--out", str(tmp_path / "o")], repo=repo,
                   out=buf)
    assert code == 2 and "the plant list is inside the repository" in buf.getvalue() and not (tmp_path / "o").exists()
    (tmp_path / "full").mkdir()
    (tmp_path / "full" / "x").write_text("x")
    code, text, out, _ = _run(tmp_path, repo, held, plants, out_dir=tmp_path / "full")
    assert code == 2 and "--out is not empty" in text
    code, text, out, _ = _run(tmp_path, repo, held, plants, raw=b"{not json")
    assert code == 1 and "the plant list is not JSON" in text and not out.exists()


def test_the_check_leaves_the_folders_it_reads_untouched():
    folders = {"A": {"f.py": b"X = 1\n"}}
    work, bad = OR.check(folders, [(1, "plant 1", "A", "f.py", "X = 1", "X = 2")])
    assert bad == [] and work["A"]["f.py"] == b"X = 2\n" and folders == {"A": {"f.py": b"X = 1\n"}}
