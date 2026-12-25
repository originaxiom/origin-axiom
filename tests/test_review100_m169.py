"""2026-12-25 (main's M169, Review 100, R100-1 to R100-7; register row P-885): seven small faults of the builder's tools. Each test
here fails on the tool as it stood."""
import contextlib
import copy
import importlib.util
import io
import pathlib
import re
import subprocess
import sys
import types

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


@pytest.fixture
def repo(tmp_path):
    def git(*a):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=tmp_path, check=True, capture_output=True, text=True).stdout
    (tmp_path / "relays").mkdir()
    (tmp_path / "relays" / "die_Größe_λ.md").write_text("a letter\n", encoding="utf-8")
    (tmp_path / "relays" / "plain.md").write_text("another\n", encoding="utf-8")
    git("init", "-q", "-b", "main")
    git("add", "-A")
    git("commit", "-qm", "one")
    return tmp_path


# ------------------------------------------------------------------------------- 1. a name with other letters
def test_the_sweep_and_the_harvest_meet_a_name_with_other_letters(repo, monkeypatch):
    sweep, harvest = _load("absence_sweep_m169", "scripts/checks/absence_sweep.py"), _load("harvest_debt_m169", "scripts/checks/harvest_debt.py")
    monkeypatch.setattr(sweep, "ROOT", repo)
    monkeypatch.setattr(harvest, "ROOT", repo)
    r = sweep.sweep("Größe_λ")
    assert sweep.present(r) and [h["filenames"] and h["filenames"][0].endswith("relays/die_Größe_λ.md") for h in r["heads"]] == [True]
    name = "relays/die_Größe_λ.md"
    assert set(harvest._blobs("HEAD", {name, "relays/plain.md"})) == {name, "relays/plain.md"}
    assert name in harvest._git("ls-tree", "-r", "--name-only", "HEAD")[1].splitlines()


# ------------------------------------------------------------------------------- 2. the control of the search by name
def test_the_control_of_the_search_by_name_turns_when_that_search_is_gone(repo, monkeypatch):
    sweep = _load("absence_sweep_m169b", "scripts/checks/absence_sweep.py")
    (repo / "a_name_that_stands_in_no_text.md").write_text("absence_sweep\n")
    subprocess.run("git add -A && git -c user.name=t -c user.email=t@t commit -qm two && git branch other", shell=True, cwd=repo, check=True, capture_output=True)
    monkeypatch.setattr(sweep, "ROOT", repo)

    def control():
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            sweep.selftest()
        return re.search(r"\[(PASS|FAIL)\] finds a file by its name alone", said.getvalue()).group(1)
    assert control() == "PASS"
    whole = sweep.sweep

    def deaf(term, regex=False):                            # the search by name finds nothing any more
        r = whole(term, regex)
        for h in r["heads"]:
            h["filenames"] = []
        return r
    monkeypatch.setattr(sweep, "sweep", deaf)
    assert control() == "FAIL"


# ------------------------------------------------------------------------------- 3. the unit of the turns
def test_the_turns_are_written_in_the_unit_they_are_counted_in():
    bundles = _load("bundles_m169", "scripts/waves/bundles.py")
    assert [bundles.turn_unit(types.SimpleNamespace(n=n)) for n in (2, 4, 6, 8, 12, 16)] == [6, 12, 6, 24, 12, 48]
    text = (ROOT / "scripts/waves/zero_modes.py").read_text(encoding="utf-8")
    assert '"turns are in units of one over": B.turn_unit(q)' in text
    assert "n = turn_unit(q)" in (ROOT / "scripts/waves/bundles.py").read_text(encoding="utf-8")


# ------------------------------------------------------------------------------- 4 and 7. the scoreboard
def test_a_basis_is_a_row_whole_and_a_twin_is_looked_up_in_every_other_frame():
    sb = _load("scoreboard_m169", "scripts/checks/inputs_scoreboard.py")
    d, reg, lm = sb.load()
    for basis, holds in (("T-FA-NORM", True), ("T-FA-NOR", False), ("T-FRAME-MIRROR (B1836)", True), ("T-FRAME", False), ("LAW_MAP 'THE FRAME-ARC LAWS'", True),
                         ("LAW_MAP 'THE FRAME-ARC LA'", False), ("LAW_MAP 'FRAME-ARC LAWS'", False), ("nothing", False)):
        assert sb._basis_exists(basis, reg, lm) is holds, basis
    p = copy.deepcopy(d)
    p["frames"]["C"]["joints"][0]["same_as"] = "A02"        # frame A has it, and B has not
    assert sb.validate(p, reg, lm) == []
    p["frames"]["C"]["joints"][0]["same_as"] = "C02"        # its own frame is not another
    assert any("same_as C02" in b for b in sb.validate(p, reg, lm))


def test_the_selftest_counts_what_it_plants(monkeypatch):
    sb = _load("scoreboard_m169b", "scripts/checks/inputs_scoreboard.py")
    asked, whole = [], sb.validate
    monkeypatch.setattr(sb, "validate", lambda *a: asked.append(1) or whole(*a))
    said = io.StringIO()
    with contextlib.redirect_stdout(said):
        sb.selftest()
    assert int(re.search(r"selftest: (\d+) planted", said.getvalue()).group(1)) == len(asked) - 2        # less the board as it is, and the made-up one
    assert "one is traded and one is saved" in sb.PAGE.read_text(encoding="utf-8")
    assert "F7 corrected to VERIFIED-BY-MAIN, and since" in sb.DATA.read_text(encoding="utf-8")


# ------------------------------------------------------------------------------- 5. what a card is told
def test_the_refusal_and_the_readme_name_every_frame_that_is_read():
    cf = _load("card_form_m169", "scripts/queue/card_form.py")
    (told,) = cf.touches_problems({"touches": "the weather"})
    assert "(%s)" % cf.joint_ranges() in told and all(re.search(r"\b%s01 to %s\d\d" % (f, f), told) for f in ("A", "C", "E", "S"))
    last = max(j["id"] for j in _load("scoreboard_m169c", "scripts/checks/inputs_scoreboard.py").load()[0]["frames"]["E"]["joints"])
    assert "E01 to %s" % last in told                       # a choice that main adds is named with no edit here
    assert cf.joint_ranges(["Z01", "A01", "A02"]) == "A01 to A02, Z01"
    readme = " ".join((ROOT / "queue" / "README.md").read_text(encoding="utf-8").split())
    assert "frames A, C and E, every code the board holds" in readme


# ------------------------------------------------------------------------------- 6. .github is a folder of the record
def test_the_recorder_keeps_a_look_into_github_and_not_one_into_git(tmp_path):
    lt = _load("landing_tests_m169", "scripts/landing_tests.py")
    root, d = tmp_path / "r", tmp_path / "d"
    d.mkdir()
    for f in (".github/workflows", ".git/refs", "src", "srcs"):
        (root / f).mkdir(parents=True)
    (d / "1.txt").write_text("D\t.github/workflows\nD\t.git/refs\nD\t.git\nD\tsrc\nD\tsrcs\n")
    assert lt.record(d, root, "tests/test_x.py")["lists"] == [".github/workflows", "srcs"]
    # and in the record that is kept, the walkers of the tree are down as such
    kept = lt.load()["tests"]
    assert ".github/workflows" in kept["tests/test_no_hardcoded_paths.py"]["lists"]
