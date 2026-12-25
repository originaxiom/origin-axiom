"""B2070's lock: the foundation at version 1.70, its two open forks FK17 and FK18 (main's M158), made after the version.

What could fail: a fork's row gone, changed or no longer open; the version's entry out of its place; the script not giving
the version again; the page of 1.69 not coming back to the letter, which every older lock now rests on."""
import importlib.util
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); sys.dont_write_bytecode = True; spec.loader.exec_module(m)
    return m


W = _load("write_version_1_70", HERE / "write_version_1_70.py")
V = _load("foundation_versions_for_b2070", ROOT / "scripts" / "checks" / "foundation_versions.py")


def _problems(page):
    bad = [] if W.HEADER_IS in page else ["not at 1.70"]
    return bad + [name for name, line in (("the row FK17", W.FK17), ("the row FK18", W.FK18), ("the entry", W.ENTRY)) if page.count(line) != 1]


def _taken_back(page):
    """the page with version 1.70 taken back: the two rows and the entry out, and the version's line at 1.69"""
    return page.replace(W.FK17, "").replace(W.FK18, "").replace(W.ENTRY, "").replace(W.HEADER_IS, W.HEADER_WAS)


def test_the_page_is_at_1_70_and_the_script_gives_it_again():
    page = V.page_at((1, 70))
    assert _problems(page) == []
    assert page.index("- **v1.70 ") < page.index("- **v1.69 ")
    assert W.version_1_70(_taken_back(page)) == page


def test_the_version_taken_back_is_the_page_of_1_69_as_git_holds_it():
    r = subprocess.run(["git", "-C", str(ROOT), "show", "6b116ecff~1:GENESIS.md"], capture_output=True, text=True)
    if r.returncode == 0:                               # a shallow clone or an export does not hold the commit; the script's test stands without it
        assert "**Version 1.69 " in r.stdout and _taken_back(W.version_1_70(r.stdout)) == r.stdout


def test_both_forks_are_open_and_the_register_says_the_same():
    for row in (W.FK17, W.FK18):
        cells = [c.strip() for c in row.strip().strip("|").split(" | ")]
        assert cells[2] == "OPEN" and "(register row P-890)" in cells[1]
    p890 = [l for l in (ROOT / "docs" / "POINT_REGISTER.md").read_text(encoding="utf-8").split("\n") if l.startswith("| P-890 |")]
    assert len(p890) == 1 and "FK17 and FK18 (v1.70), neither adopted" in p890[0]
    assert "No other item is added and no status changes." in W.ENTRY


def test_the_lock_refuses_planted_changes():
    page = V.page_at((1, 70))
    assert _problems(page.replace(W.FK17, W.FK17.replace("| OPEN |", "| DERIVED |"))) == ["the row FK17"]
    assert _problems(page.replace(W.FK18, "")) == ["the row FK18"]
    assert _problems(page.replace(W.ENTRY, W.ENTRY + W.ENTRY)) == ["the entry"]


def test_every_version_from_1_65_on_has_its_lock_and_the_page_comes_back_to_each_that_can_be_taken_back():
    assert V.problems() == []
    text = V.page_at((1, 67))
    assert "**Version 1.67 " in text and "FK17" not in text.split("## 10. Version log")[0]
