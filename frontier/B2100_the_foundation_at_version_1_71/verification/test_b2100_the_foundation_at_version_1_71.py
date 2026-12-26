"""B2100's lock: the foundation at version 1.71 (main's M182), what the record has answered since and where the work stands.

What could fail: a changed place gone or changed again without a version; a status cell changed, which this version says it does not do; the script not
giving the version again; the page of 1.70 not coming back to the letter, on which every older lock rests."""
import importlib.util
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); sys.dont_write_bytecode = True; spec.loader.exec_module(m)
    return m


W = _load("write_version_1_71", HERE / "write_version_1_71.py")
V = _load("foundation_versions_for_b2100", ROOT / "scripts" / "checks" / "foundation_versions.py")


def _taken_back(text):
    """the page with version 1.71 taken back, to the letter (asked by scripts/checks/foundation_versions.py)"""
    return W.taken_back(text)


def _status_words(page):
    """{item: the status word its row carries}, for every item of the page's tables"""
    living = page[:page.index(W.LOG_HEAD)]
    return {m.group(1): tuple(re.findall(r"\b(DERIVED|CONDITIONAL|POSTULATED|CHOSEN|OPEN|ADOPTED|ANSWERED|CONFIRMED)\b", " | ".join(c for c in m.group(0).split(" | ")[2:4] if len(c) < 400)))
            for m in re.finditer(r"(?m)^\| ((?:PF|GM|SE|FK)\d+[a-d]?)\b.*$", living)}


def test_the_page_is_at_1_71_and_the_script_gives_it_again():
    page = V.page_at((1, 71))
    assert W.problems(page) == [] and len(W.CHANGES) == 18
    assert page.index("- **v1.71 ") < page.index("- **v1.70 ")
    assert W.version_1_71(_taken_back(page)) == page


def test_the_version_taken_back_is_the_page_of_1_70_as_git_holds_it():
    r = subprocess.run(["git", "-C", str(ROOT), "show", "12339a4ec:GENESIS.md"], capture_output=True, text=True)
    if r.returncode == 0:                               # a shallow clone or an export does not hold the commit; the script's test stands without it
        assert "**Version 1.70 " in r.stdout and _taken_back(W.version_1_71(r.stdout)) == r.stdout


def test_no_status_changes_and_no_item_is_added():
    page = V.page_at((1, 71))
    now, was = _status_words(page), _status_words(_taken_back(page))
    assert len(now) > 25 and now == was
    assert "No item is added and no status changes." in W.ENTRY
    planted = page.replace("| GM5c | The record swap P is a legal move | OPEN |", "| GM5c | The record swap P is a legal move | DERIVED |")
    assert planted != page and _status_words(planted) != was


def test_what_waits_for_the_author_is_as_it_was():
    row = next(l for l in V.page_at((1, 71)).split("\n") if l.startswith("| GM5b |"))
    assert "**ADOPTED [v1.48]**" in row and "[v1.71]" not in row


def test_the_sources_say_it():
    v = lambda n: json.loads(next(ROOT.glob("frontier/B%d_*/arc_verdict.json" % n)).read_text(encoding="utf-8"))["verdict"]
    assert [v(n) for n in (1248, 1910, 1988, 2053, 2055, 2064)] == ["PROVED"] * 6
    reg = {l.split(" | ")[0].strip("| "): l for l in (ROOT / "docs" / "POINT_REGISTER.md").read_text(encoding="utf-8").split("\n") if l.startswith("| P-")}
    assert all(" | DONE | " in reg[p] and "B2100" in reg[p] for p in ("P-138", "P-605", "P-610", "P-730", "P-839"))


def test_the_lock_refuses_planted_changes():
    page = V.page_at((1, 71))
    for place, _was, now in W.CHANGES:
        assert W.problems(page.replace(now, now.replace("**[v1.71]**", "**[v1.70]**"))) == [place], place
    assert W.problems(page.replace(W.SECTION, "")) == ["section 0a"]
    assert W.problems(page.replace(W.ENTRY, W.ENTRY + W.ENTRY)) == ["the entry"]
    assert "the pointers to row 189" in W.problems(page.replace(W.ROW_189_IS, W.ROW_189_WAS, 1))
