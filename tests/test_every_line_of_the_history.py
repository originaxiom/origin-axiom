"""P-812, 2026-12-27: what came to main by a branch that was merged is read as well; a list that cannot be read is not passed over; a file tracked packed is held to what it holds; and the
history of authorship is read in all four fields. Each planted, each with a twin that has to pass."""
import gzip
import hashlib
import importlib.util
import os
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
s = importlib.util.spec_from_file_location("gates_for_p812", ROOT / "scripts" / "gates" / "gates.py"); g = importlib.util.module_from_spec(s); s.loader.exec_module(g)
s = importlib.util.spec_from_file_location("commit_day_for_p812", ROOT / "scripts" / "checks" / "commit_day.py"); cd = importlib.util.module_from_spec(s); s.loader.exec_module(cd)
SEAL = "frontier/B9001_x/PREREGISTRATION.md"
US = {"GIT_AUTHOR_NAME": "originaxiom", "GIT_AUTHOR_EMAIL": "us@example.invalid", "GIT_COMMITTER_NAME": "originaxiom", "GIT_COMMITTER_EMAIL": "us@example.invalid"}


class Repo:
    def __init__(self, path): self.path = path; path.mkdir(parents=True, exist_ok=True); self.git("init", "-q", "-b", "main"); self.t = 1_700_000_000; self.root = self.save({"a.txt": "a\n"})
    def git(self, *a, **env): r = subprocess.run(["git", "-C", str(self.path), *a], capture_output=True, text=True, env={**os.environ, **US, **env}); assert r.returncode == 0, r.stderr; return r.stdout.strip()
    def at(self, back=0, zone="+0000"): self.t += 60; d = "%d %s" % (self.t - back, zone); return {"GIT_AUTHOR_DATE": d, "GIT_COMMITTER_DATE": d}
    def save(self, files=(), back=0, zone="+0000", **env):
        for rel, x in dict(files).items():
            p = self.path / rel; p.parent.mkdir(parents=True, exist_ok=True)
            if x is None: p.unlink()
            elif isinstance(x, bytes): p.write_bytes(x)
            else: p.write_text(x, encoding="utf-8")
        self.git("add", "-A"); self.git("commit", "-q", "--allow-empty", "-m", "x", **{**self.at(back, zone), **env}); return self.git("rev-parse", "HEAD")
    def branch(self, name, *saves, at="HEAD"):
        self.git("checkout", "-q", "-b", name, at)
        for f in saves: self.save(**f) if "files" in f else self.save(f)
        self.git("checkout", "-q", "main")
    def merge(self, name, back=0, edit=None):
        self.git("merge", "-q", "--no-ff", "--no-commit", name, **self.at())
        self.save(edit or {}, back=back)


def test_a_sealed_file_that_was_changed_on_a_branch_is_seen(tmp_path):
    r = Repo(tmp_path / "a"); r.save({"b.txt": "b"}); r.branch("side", {SEAL: "the seal\n"}, {SEAL: "another seal\n"}); r.merge("side")
    problems, n = g.seal_immutable_problems(r.path, r.root); assert len(problems) == 1 and "edits the sealed file " + SEAL in problems[0] and n == 2
    r = Repo(tmp_path / "b"); r.save({SEAL: "the seal\n"}); r.branch("side", {"c.txt": "c"}); r.save({"b.txt": "b"}); r.merge("side", edit={SEAL: "rewritten in the merge\n"})
    assert ["edits the sealed file" in p for p in g.seal_immutable_problems(r.path, r.root)[0]] == [True]


def test_an_honest_branch_is_let_be(tmp_path):
    """a branch from before the seal, which lacks it; and one that brings a seal of its own"""
    r = Repo(tmp_path); r.branch("old", {"c.txt": "c"}); r.save({SEAL: "the seal\n"}); r.merge("old"); r.branch("new", {"frontier/B9002_y/PREREGISTRATION.md": "x\n"}); r.save({"d.txt": "d"}); r.merge("new")
    assert g.seal_immutable_problems(r.path, r.root) == ([], 2) and g.commit_day_problems(r.path, r.root) == []


def test_a_merge_that_takes_a_sealed_file_away_is_seen(tmp_path):
    """the other side never had the file, so its state in the merge is the state in a parent, and a reading of what the merge changes itself is silent (main, 2026-12-27)"""
    r = Repo(tmp_path); r.branch("old", {"c.txt": "c"}); r.save({SEAL: "the seal\n"}); r.merge("old", edit={SEAL: None})
    problems, _ = g.seal_immutable_problems(r.path, r.root); assert len(problems) == 1 and SEAL in problems[0]


def test_a_list_of_hashed_files_that_was_changed_on_a_branch_is_seen(tmp_path):
    lst = lambda c: "%s  a.txt\n" % (c * 64); r = Repo(tmp_path); r.save({"b.txt": "b"}); r.branch("side", {"x/ARTIFACT_HASHES.txt": lst("a"), "x/SEALS.txt": lst("a")}, {"x/ARTIFACT_HASHES.txt": lst("b"), "x/SEALS.txt": lst("b")}); r.merge("side")
    assert "edits the list of hashed files x/ARTIFACT_HASHES.txt" in g.hash_lists_immutable_problems(r.path, r.root)[0][0] and "edits the list of hashed files x/SEALS.txt" in g.hash_lists_by_content_problems(r.path, r.root)[0][0]
    r.save({"y/SEALS.txt": lst("a").encode() + b"# \xff\xfe\n"}); at = r.git("rev-parse", "HEAD"); r.save({"y/SEALS.txt": lst("c").encode()}); assert "y/SEALS.txt" in g.hash_lists_by_content_problems(r.path, at)[0][0]


def test_a_day_that_runs_backwards_is_seen_on_a_branch_and_in_a_merge(tmp_path):
    r = Repo(tmp_path / "a"); r.save({"b.txt": "b"}); r.branch("side", {"files": {"c.txt": "c"}}, {"files": {"c.txt": "d"}, "back": 90 * 86400}); r.merge("side"); assert len(g.commit_day_problems(r.path, r.root)) == 1
    r = Repo(tmp_path / "b"); r.branch("side", {"c.txt": "c"}); r.save({"b.txt": "b"}, back=600); assert len(g.commit_day_problems(r.path, r.root)) == 1
    r = Repo(tmp_path / "c"); r.branch("side", {"c.txt": "c"}); r.merge("side", back=600); assert g.commit_day_problems(r.path, r.root)


def test_a_zone_does_not_put_the_day_back():
    noon = 1_700_049_600                                                             # 2023-11-15 12:00 UTC
    assert str(cd.later("2023-11-14", noon)) == "2023-11-15" and str(cd.later("2023-11-15", noon)) == "2023-11-15" and str(cd.later("2023-11-16", noon)) == "2023-11-16"


def test_a_list_that_cannot_be_read_is_not_passed_over(tmp_path):
    h = lambda b: hashlib.sha256(b).hexdigest(); r = Repo(tmp_path); r.save({"x/one.txt": "a\n", "x/ARTIFACT_HASHES.txt": "%s  one.txt\n" % h(b"a\n")}); kinds = lambda: [e[3] for e in g.hash_list_state(r.path)]
    assert kinds() == ["VERIFIES"]; (r.path / "x/one.txt").unlink(); (r.path / "x/one.txt").mkdir(); assert kinds() == ["UNREADABLE"]
    (r.path / "x/ARTIFACT_HASHES.txt").unlink(); (r.path / "x/ARTIFACT_HASHES.txt").symlink_to("nowhere"); assert kinds() == ["UNREADABLE"]
    ok, why = g.gate_artifact_hashes(_repo=r.path, _frozen=set(), _root=r.root); assert ok is False and "UNREADABLE" in why


def test_a_packed_file_is_held_to_what_it_holds(tmp_path):
    h = hashlib.sha256(b"rows\n").hexdigest(); r = Repo(tmp_path); r.save({"x/census.jsonl.gz": gzip.compress(b"rows\n"), "x/census.jsonl.sha256": "%s  census.jsonl\n" % h}); kinds = lambda: [e[3] for e in g.hash_list_state(r.path)]
    assert kinds() == ["VERIFIES"]; r.save({"x/census.jsonl.gz": gzip.compress(b"rows\n", 1)}); assert kinds() == ["VERIFIES"]
    r.save({"x/census.jsonl.gz": gzip.compress(b"other rows\n")}); assert kinds() == ["MISMATCH"]; r.save({"x/census.jsonl.gz": b"no gzip"}); assert kinds() == ["UNREADABLE"]
    key = [e for e in g.hash_list_state(ROOT) if "B1786_" in e[1] and e[2] and e[2].endswith("census.jsonl.gz")]; assert [e[3] for e in key] == ["VERIFIES"]


@pytest.mark.parametrize("field, said", [("GIT_AUTHOR_NAME", "authored by"), ("GIT_AUTHOR_EMAIL", "author's address"), ("GIT_COMMITTER_NAME", "its committer is"), ("GIT_COMMITTER_EMAIL", "committer's address")])
def test_the_history_of_authorship_in_all_four_fields(tmp_path, field, said):
    r = Repo(tmp_path); r.save({"b.txt": "b"}); assert g.attribution_history_problems(r.path, r.root) == ([], 1)
    r.save({"b.txt": "c"}, **{field: "someone.else"}); problems, _ = g.attribution_history_problems(r.path, r.root); assert len(problems) == 1 and said in problems[0] and ("example.invalid" not in problems[0])


def test_a_page_that_cannot_be_read_is_not_passed_over(tmp_path):
    r = Repo(tmp_path); r.save({"README.md": "A page.\n"}); ask = lambda: g.gate_arrival_phrases(_root=r.path); assert ask()[0] is True
    (r.path / "README.md").unlink(); assert ask()[0] is True                                       # taken away and not committed yet
    (r.path / "README.md").mkdir(); ok, why = ask(); assert ok is False and "README.md cannot be read" in why
    (r.path / "README.md").rmdir(); (r.path / ".git" / "index").write_bytes(b"no index"); ok, why = ask(); assert ok is False and "cannot verify" in why
