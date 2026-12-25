"""main's M158 (2026-12-25): the list a landing runs is made from what each test was seen to read, and not chosen.

What could fail: a test that reads a changed page left out; a new arc that no walking test hears of; a test trusted on an old
record; the recorder missing a file read by a child process or by a path built at run time."""
import importlib.util
import json
import os
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("landing_tests_under_test", ROOT / "scripts" / "landing_tests.py")
L = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(L)

REC = {"tests/test_page.py": dict(reads=["docs/A.md"], lists=[], git=[], sha="s", seconds=1),
       "tests/test_arcs.py": dict(reads=["frontier/B*/FINDINGS.md"], lists=["frontier"], git=[], sha="s", seconds=1),
       "tests/test_one_arc.py": dict(reads=["frontier/B7_x/out.json"], lists=["frontier/B7_x"], git=[], sha="s", seconds=1),
       "tests/test_log.py": dict(reads=[], lists=[], git=["git log -1"], sha="s", seconds=1),
       "tests/test_pure.py": dict(reads=[], lists=[], git=[], sha="s", seconds=1)}
HAD = ["docs", "frontier", "frontier/B7_x"]


def _pick(changed, digest=lambda t: "s", tests=None, **k):
    return L.pick(changed, {"tests": REC}, tests or sorted(REC), digest, had=HAD, **k)


def test_a_changed_page_picks_its_readers_and_not_the_others():
    assert set(_pick({"docs/A.md": "M"})) == {"tests/test_page.py", "tests/test_log.py"}
    assert set(_pick({"docs/B.md": "M"})) == {"tests/test_log.py"}
    assert set(_pick({"frontier/B7_x/out.json": "M"})) == {"tests/test_one_arc.py", "tests/test_log.py"}


def test_a_new_arc_is_heard_by_what_walks_the_arcs_and_a_changed_page_of_an_arc_too():
    new = {"frontier/B9_new/FINDINGS.md": "A", "frontier/B9_new/verification/run.txt": "A"}
    assert set(_pick(new)) == {"tests/test_arcs.py", "tests/test_log.py"}
    # a new file in no pattern still shows to a test that lists the folder it came under, and to no other
    assert set(_pick({"frontier/B9_new/verification/run.txt": "A"})) == {"tests/test_arcs.py", "tests/test_log.py"}
    assert set(_pick({"frontier/B7_x/more.txt": "A"})) == {"tests/test_one_arc.py", "tests/test_log.py"}
    assert set(_pick({"frontier/B7_x/more.txt": "M"})) == {"tests/test_log.py"}                # it was there, and nobody read it


def test_a_test_is_not_trusted_on_an_old_record_or_on_none():
    got = _pick({"docs/B.md": "M"}, digest=lambda t: "other" if t == "tests/test_pure.py" else "s", tests=sorted(REC) + ["tests/test_new.py"])
    assert got["tests/test_pure.py"] == "changed since it was recorded" and got["tests/test_new.py"] == "never recorded"
    assert _pick({"tests/test_pure.py": "M"})["tests/test_pure.py"] == "the test itself changed"


def test_changed_code_picks_what_reads_it_or_names_it():
    text = {"tests/test_pure.py": "from scripts import widget", "tests/test_page.py": "widgets"}
    got = _pick({"scripts/widget.py": "M"}, text_of=lambda t: text.get(t, ""))
    assert set(got) == {"tests/test_pure.py", "tests/test_log.py"}


def test_git_asked_about_now_and_git_asked_about_a_fixed_commit():
    for c in ("git log -1", "git -C /x ls-files", "git show HEAD:README.md", "git diff --name-only 0123abc HEAD", "git for-each-ref refs/remotes/origin"):
        assert L.turns_with_git(c), c
    for c in ("git log -S x HEAD -- *.md", "git ls-files -- .", "git diff HEAD~1"):
        assert L.turns_with_git(c), c
    assert not L.turns_with_git("git log --first-parent -S x HEAD -- scripts/queue/a.py") and L.git_paths("git log HEAD -- a.py b.py") == ["a.py", "b.py"]
    for c in ("git show 6b116ecff:GENESIS.md", "git show 6b116ecff~1:GENESIS.md", "git cat-file -p f7730d1d7", "python3 x.py", "git rev-parse --show-toplevel"):
        assert not L.turns_with_git(c), c


def test_the_recorder_hears_files_folders_children_and_paths_made_at_run_time(tmp_path):
    root = tmp_path / "r"
    for rel, text in (("docs/A.md", "a"), ("docs/deep/B.md", "b"), ("data/c.txt", "c"), ("data/never.txt", "n"), ("child.py", "print(open('data/c.txt').read())"),
                      ("tests/test_x.py", "import glob, os, pathlib, subprocess, sys\nR = pathlib.Path(__file__).resolve().parents[1]\n\n\ndef test_x(tmp_path):\n"
                       "    assert (R / ('do' + 'cs') / 'A.md').read_text() == 'a'\n    assert len(glob.glob(str(R / 'docs' / '**' / '*.md'), recursive=True)) == 2\n"
                       "    subprocess.run([sys.executable, 'child.py'], cwd=R, check=True)\n    subprocess.run(['git', 'log', '-1'], cwd=R)\n"
                       "    subprocess.run(['git', 'log', '-1'], cwd=tmp_path)\n    (tmp_path / 'own.txt').write_text('x')\n")):
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text)
    d = tmp_path / "trace"
    d.mkdir()
    env = dict(os.environ, LANDING_TRACE=str(d), LANDING_ROOT=str(root), PYTHONPATH=str(L.TRACE))
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_x.py"], cwd=root, env=env, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout
    got = L.record(d, root, "tests/test_x.py")
    assert {"docs/A.md", "data/c.txt"} <= set(got["reads"]) and "data/never.txt" not in got["reads"] and "docs/deep/B.md" not in got["reads"]
    assert {"docs", "docs/deep"} <= set(got["lists"]) and len(got["git"]) == 1
    data = {"tests": {"tests/test_x.py": dict(got, sha="s", seconds=1)}}
    ask = lambda changed: L.pick(changed, data, ["tests/test_x.py"], lambda t: "s", had=["docs", "docs/deep", "data"])["tests/test_x.py"]
    assert ask({"data/c.txt": "M"}) == "reads data/c.txt" and ask({"docs/deep/C.md": "A"}) == "lists the folder of docs/deep/C.md"


def test_a_time_given_leaves_out_the_longest_and_names_them():
    sec = {"a": 10, "b": 20, "c": 200, "d": 400, "e": 100}
    taken, left = L.within(sec, sec, 5, 2)
    assert taken == ["a", "b", "e", "c"] and left == ["d"]                 # 400 s cannot fit in five minutes on any number
    assert L.within(sec, sec, 5, 1) == (["a", "b", "e"], ["c", "d"])       # on one process 330 s do not fit either
    assert L.within(["x", "a"], sec, 0.5, 1) == (["a"], ["x"])             # never measured: a minute


def test_to_look_one_arc_up_is_not_to_walk_the_arcs_and_git_held_to_a_file_is_that_file(tmp_path):
    root = tmp_path / "r"
    for a in ("B1_x", "B2_y"):
        (root / "frontier" / a).mkdir(parents=True)
        (root / "frontier" / a / "F.md").write_text("f")
    (root / "tests").mkdir()
    (root / "tests" / "test_one.py").write_text("arc = next(ROOT.glob('frontier/B1_*'))")
    (root / "tests" / "test_count.py").write_text("n = len(list(ROOT.glob('frontier/B*')))")
    d = tmp_path / "t"
    d.mkdir()
    (d / "1.txt").write_text("D\tfrontier\nR\tfrontier/B1_x/F.md\nX\t. :: git log HEAD -- frontier/B2_y/F.md\nX\t. :: git -C %s log\nX\t%s :: git log\n" % (tmp_path, tmp_path))
    one, count = L.record(d, root, "tests/test_one.py"), L.record(d, root, "tests/test_count.py")
    assert one["lists"] == [] and count["lists"] == ["frontier"]
    assert one["reads"] == ["frontier/B1_x/F.md", "frontier/B2_y/F.md"] and one["git"] == []
    (d / "1.txt").write_text("X\t. :: git -C %s log -1\n" % root)
    assert L.record(d, root, "tests/test_one.py")["git"] == ["git -C . log -1"]


def test_the_kept_record_covers_the_tests_and_would_have_picked_what_stood_red_unseen():
    """the tests that stood red in the window before M158, each against what the landing that turned it had written"""
    data = L.load()
    assert len(data["tests"]) >= 1800
    same = lambda t: data["tests"][t]["sha"]
    had = subprocess.run(["git", "ls-tree", "-r", "-d", "--name-only", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.splitlines()
    lock = lambda n, v: next(t for t in data["tests"] if t.startswith("frontier/B%s_the_foundation_at_version_1_%s/" % (n, v)))
    for test, wrote in ((lock(1886, 65), "GENESIS.md"), (lock(1930, 68), "GENESIS.md"), (lock(1933, 69), "GENESIS.md"),
                        ("tests/test_b1425_determinism.py", "docs/RETRACTIONS.md")):
        assert test in L.pick({wrote: "M"}, data, [test], same, had=had), (test, wrote)
    assert L.pick({"docs/handoffs/x/README.md": "A"}, data, ["tests/test_b1426_every_lane_is_watched.py"], same, had=had)       # it asks git which branches there are
