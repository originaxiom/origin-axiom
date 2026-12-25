"""2026-12-25 (main's M162; register row P-885): the gate `tracked-deps` refuses a lock, or a script a lock runs, that reaches into a
folder git ignores, however the path is put together (scripts/checks/ignored_reach.py).

Since 2026-11-18 a lock of B1957 had read a helper from `V.parents[2] / "audit" / "claims"`. The plants are handed over as text; nothing
is written into the repository, and none of the folders named need exist."""
import importlib.util
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


IR = _load("ignored_reach_under_test", "scripts/checks/ignored_reach.py")
LOCK = "frontier/B9999_planted/verification/test_planted.py"
HEAD = "import glob, gzip, json, os, pathlib, sys\nfrom pathlib import Path\nV = pathlib.Path(__file__).resolve().parent\nROOT = V.parents[2]\n"
# the folder's name is spelled here in one place, so that this file names no such path itself
A = "au" + "dit"
REACHES = {
    "as it stood in B1957": 'sys.path.insert(0, str(V.parents[2] / "%s" / "claims")); import rec\n',
    "a name in between": 'D = ROOT / "%s"\nx = json.loads((D / "claims" / "a.json").read_text())\n',
    "an open end": 'def f(name):\n    return (ROOT / "%s" / name).read_text()\n',
    "strings added": 'x = open(str(ROOT) + "/%s/" + sys.argv[1])\n',
    "an f-string": 'x = open(f"{ROOT}/%s/claims/{sys.argv[1]}.json")\n',
    "formatted": 'x = open("{}/%s/claims/a.json".format(ROOT))\n',
    "os.path": 'H = os.path.dirname(os.path.abspath(__file__))\nx = open(os.path.join(H, "..", "..", "..", "%s", "a.json"))\n',
    "joinpath": 'x = ROOT.joinpath("%s", "claims").glob("*.json")\n',
    "a loop": 'for d in ("docs", "%s"):\n    print((ROOT / d / "a.md").read_text())\n',
    "from the root": 'x = gzip.open("%s/drafts/" + sys.argv[1], "rt")\n',
    "a list of files": 'x = sorted(glob.glob("%s/drafts/*.jsonl.gz"))\n',
    "the folder itself": 'x = os.listdir(ROOT / "%s")\n',
    "a function called with it": 'def f(d):\n    return open(ROOT / d / "a.json")\nf("%s")\n',
    "a list, then a loop": 'DS = ["docs", "%s"]\nfor i, d in enumerate(DS):\n    open(ROOT / d / "a.md")\n',
    "added on": 'd = str(ROOT)\nd += "/%s/a.json"\nx = open(d)\n',
    "strings joined": 'x = open(os.sep.join([str(ROOT), "%s", "a.json"]))\n',
    "the folder's name alone": 'os.chdir("%s")\n',
    "a line of shell": 'import subprocess\nsubprocess.run("cat %s/claims/a.json | wc", shell=True)\n',
    "a parent not known": 'n = int(sys.argv[1])\nx = (V.parents[n] / "%s" / "a.json").read_text()\n',
    # ADDED 2026-12-25 (main's M165): the root found by walking up, as four hundred files of the record do
    "a root walked up to": 'R = next(p for p in V.parents if (p / "GENESIS.md").is_file())\nx = open(R / "%s" / "a.json")\n',
    "by two conditions": 'R = next(p for p in Path(__file__).resolve().parents if (p / "frontier").is_dir() and (p / "GENESIS.md").is_file())\nx = open(R / "%s" / "a.json")\n',
    "as a string": 'R = str(next(p for p in __import__("pathlib").Path(__file__).resolve().parents if (p / "GENESIS.md").is_file())) + "/"\nx = open(R + "%s/a.json")\n',
    "from a list with another": 'R = next((q for q in [*V.parents, Path.cwd()] if (q / "GENESIS.md").is_file()))\nx = open(R / "%s" / "a.json")\n',
    "from two lists": 'R = next(q for q in [V] + list(V.parents) if (q / "GENESIS.md").is_file())\nx = open(R / "%s" / "a.json")\n',
    "by the folder's name": 'F = next(p for p in V.parents if p.name == "frontier")\nx = open(F.parent / "%s" / "a.json")\n',
    "in a loop": 'for p in V.parents:\n    if (p / "GENESIS.md").is_file():\n        break\nx = open(p / "%s" / "a.json")\n',
    "by a function": 'def root():\n    for p in V.parents:\n        if (p / "GENESIS.md").is_file():\n            return p\nx = open(root() / "%s" / "a.json")\n',
    "os.pardir": 'x = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, os.pardir, os.pardir, "%s", "a.json"))\n',
    "one deeper": 'x = (V / "%s" / "a.json").read_text()\n',
}
TWINS = {
    "a tracked folder": 'x = (ROOT / "docs" / "a.md").read_text()\n',
    "a word and no path": 'x = {"%s": 1}["%s"]\n' .replace("%s", A),
    "a branch's name": 'BRANCH = "origin/%s/physical"\nprint(BRANCH)\n' % A,
    "a branch handed to git": 'import subprocess\nsubprocess.run(["git", "show", "origin/%s/physical:docs/a.md"])\n' % A,
    "a root walked up to, and a tracked folder": 'R = next(p for p in V.parents if (p / "GENESIS.md").is_file())\nx = (R / "docs" / "a.md").read_text()\n',
    "a function that calls itself": 'def f(p):\n    return p if p.is_dir() else f(p.parent)\nx = open(f(V) / "a.json")\n',
    "a file of that name": 'x = (ROOT / "docs" / "%s.md").read_text()\n' % A,
    "made by itself": 'D = V / "build"\nD.mkdir(exist_ok=True)\n(D / "a.json").write_text("{}")\n',
    "another function's name": 'def f():\n    d = "%s"\n    return d\ndef g(d):\n    return (ROOT / d / "a.md").read_text()\n' % A,
    "Python's own": 'x = (V / "__pycache__").exists()\n',
}


def _scan(files):
    """the finding on planted files alone, the lock being LOCK"""
    return IR.problems(files, files.__getitem__, ROOT)


@pytest.mark.parametrize("how", REACHES)
def test_a_reach_into_an_ignored_folder_is_refused(how):
    bad = _scan({LOCK: HEAD + REACHES[how] % A})
    assert bad and all(A + "/ is ignored by git, and " + LOCK in b for b in bad), bad


@pytest.mark.parametrize("how", TWINS)
def test_its_twin_passes(how):
    assert _scan({LOCK: HEAD + TWINS[how]}) == []


RUNS = {
    "by its path": 'import subprocess\nsubprocess.run([sys.executable, str(V / "checks" / "probe.py")])\n',
    "by a name handed on": 'import subprocess\ndef run(name):\n    subprocess.run([sys.executable, str(V / "checks" / (name + ".py"))])\nrun("probe")\n',
    "as a module": 'sys.path.insert(0, str(V / "checks"))\nimport probe\n',
    "by a script between": 'exec((V / "checks" / "between.py").read_text())\n',
}


@pytest.mark.parametrize("how", RUNS)
def test_a_script_the_lock_runs_is_read_too(how):
    d = LOCK.rsplit("/", 1)[0] + "/checks/"
    files = {LOCK: HEAD + RUNS[how], d + "probe.py": 'x = open("%s/drafts/a.json")\n' % A,
             d + "between.py": "import probe\n", d + "alone.py": 'x = open("%s/drafts/b.json")\n' % A}
    bad = _scan(files)
    assert len(bad) == 1 and d + "probe.py reaches into it (run by " + LOCK in bad[0], bad           # and not alone.py, which no lock runs
    # the lock makes the folder in a place of its own, and runs the script there
    own = 'def test(tmp_path):\n    work = tmp_path / "w"\n    (work / "%s" / "drafts").mkdir(parents=True)\n' % A
    assert _scan({**files, LOCK: HEAD + RUNS[how] + own}) == []


def test_the_condition_says_which_folder_above_is_meant():
    """not every folder above: the one where GENESIS.md is, so that a finding names one place"""
    r = IR.Reader(LOCK, IR.ast.parse(HEAD + 'R = next(p for p in V.parents if (p / "GENESIS.md").is_file())\n'))
    assert r.names[None, "R"] == {"/"}
    r = IR.Reader(LOCK, IR.ast.parse(HEAD + 'R = next(p for p in V.parents if (p / "no_such_file").is_file())\n'))
    assert r.names[None, "R"] == {"/", "/frontier", "/frontier/B9999_planted"}                 # it holds for none: any of them


def test_a_folder_that_holds_a_tracked_file_is_there_in_every_clone():
    text = HEAD + 'x = (ROOT / "%s" / "kept" / "a.json").read_text()\n' % A
    assert len(_scan({LOCK: text})) == 1
    assert IR.problems({LOCK, A + "/kept/a.json"}, {LOCK: text}.__getitem__, ROOT) == []


def test_the_gate_refuses_the_instance_and_is_green_on_the_tree():
    g = _load("gates_for_m162", "scripts/gates/gates.py")
    ok, why = g.gate_tracked_deps(_plant=(LOCK, HEAD + REACHES["as it stood in B1957"] % A))
    assert not ok and "reach(es) into an ignored folder" in why and LOCK in why, why
    ok, why = g.gate_tracked_deps()
    assert ok, why


def test_the_lock_as_it_stood_is_found_and_as_it_stands_is_not():
    arc = "frontier/B1957_the_seats_claims_register/verification/test_b1957_checks.py"
    r = subprocess.run(["git", "show", "5314da062:" + arc], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        pytest.skip("the commit 5314da062 is not in this clone")
    assert any(A + "/" in b for b in _scan({arc: r.stdout}))
    assert _scan({arc: (ROOT / arc).read_text(encoding="utf-8")}) == []
