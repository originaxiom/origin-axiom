"""2026-12-25 (main's M162; register row P-885): the absence sweep reads each different file once, and answers as it did when it read
the whole tree of every head. Held on a small repository with what could tell the two ways apart: a file many heads share, one of the
same text under two names, a link, a binary file, a name git writes in quotes, capitals, a regular expression. The run of both ways on
all of main's heads is kept with the builder's hand-over of 2026-12-25."""
import importlib.util
import os
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("absence_sweep_under_test", ROOT / "scripts" / "checks" / "absence_sweep.py")
AS = importlib.util.module_from_spec(_spec)
sys.dont_write_bytecode = True
_spec.loader.exec_module(AS)


def _head_by_head(repo, term, regex):
    """the old way: `git grep` over the whole tree of each head [2026-12-25, Review 100, R100-1: with core.quotepath=off. As it was, this
    held the sweep to the fault too: a name with other letters came in quotes, its letters as numbers, and was not found by name]"""
    git = lambda *a: subprocess.run(["git", "-c", "core.quotepath=off", *a], cwd=repo, capture_output=True, text=True).stdout.splitlines()
    return [{"head": name, "sha": sha, "content": git("grep", "-l", "-I", "-i", "-E" if regex else "-F", "-e", term, sha, "--"),
             "filenames": [l for l in git("ls-tree", "-r", "--name-only", sha) if AS._match(term, l, regex)]} for name, sha in AS.heads()]


@pytest.fixture
def repo(tmp_path, monkeypatch):
    def git(*a):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=tmp_path, check=True, capture_output=True)

    def put(rel, data):
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_bytes(data if isinstance(data, bytes) else data.encode())
    git("init", "-q", "-b", "main")
    put("a/shared.md", "the Golden member\n")
    put("a/shared_twin.md", "the Golden member\n")
    put("a/plain.md", "nothing here\n")
    put("golden_by_name.txt", "x\n")
    put("bin.dat", b"golden\0golden\n")
    put("a/m\u00fcnze golden.md", "golden coin\n")
    os.symlink("golden_target", tmp_path / "a" / "link")
    git("add", "-A")
    git("commit", "-q", "-m", "one")
    git("branch", "same")                                  # the same commit under a second name
    git("checkout", "-q", "-b", "other")
    put("b/own.md", "golden 553/64 atoms\n")
    put("a/plain.md", "now GOLDEN too\n")
    git("rm", "-q", "a/shared_twin.md")
    git("add", "-A")
    git("commit", "-q", "-m", "two")
    monkeypatch.setattr(AS, "ROOT", tmp_path)
    monkeypatch.setattr(AS, "_TREES", {})
    monkeypatch.setattr(AS, "_DELETED", None)
    return tmp_path


@pytest.mark.parametrize("term, regex", [("golden", False), ("553/64", False), ("gold(en)? (member|coin)", True), ("m\u00fcnze", False), ("no such word", False), ("golden_target", False)])
@pytest.mark.parametrize("chunk", [1, 6000])
def test_each_file_once_gives_what_head_by_head_gives(repo, monkeypatch, term, regex, chunk):
    monkeypatch.setattr(AS, "CHUNK", chunk)
    assert AS.sweep(term, regex)["heads"] == _head_by_head(repo, term, regex)


def test_what_is_found_is_what_is_there(repo):
    by = {h["head"]: h for h in AS.sweep("golden")["heads"]}
    assert set(by) == {"main", "same", "other"} and by["main"]["content"] == by["same"]["content"]
    names = lambda h: [c.split(":", 1)[1] for c in by[h]["content"]]
    assert names("main")[-2:] == ["a/shared.md", "a/shared_twin.md"] and len(names("main")) == 3 and not any("bin" in n or "link" in n for n in names("main"))
    assert "b/own.md" in names("other") and "a/plain.md" in names("other") and "a/shared_twin.md" not in names("other")
    assert any("golden_by_name" in f for f in by["main"]["filenames"])
    assert not AS.present(AS.sweep("no such word")) and AS.sweep("shared_twin")["deleted"] == ["a/shared_twin.md"]


def test_a_search_that_fails_is_not_an_absence(repo):
    """a term git cannot read as an expression: the old way took git's error for an empty answer and would have written ABSENT"""
    with pytest.raises(RuntimeError, match="git grep failed"):
        AS.sweep("gold(en", True)
