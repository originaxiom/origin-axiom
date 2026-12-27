"""2026-12-25 (register row P-885): `seal-immutable` reads the seals of today (CARD.md, EXPECTATIONS*, verification/sealed/*), and
`seal-published` asks that the SHA-256 of a sealed text stands on main before the text does."""
import hashlib
import importlib.util
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("gates_for_seals_of_today", ROOT / "scripts/gates/gates.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
ARC = "frontier/B9001_a_planted_arc/"
TEXT = "The answer is five.\n"
HASH = hashlib.sha256(TEXT.encode()).hexdigest()


@pytest.fixture
def repo(tmp_path):
    def commit(files):
        for rel, text in files.items():
            (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / rel).write_text(text) if text is not None else (tmp_path / rel).unlink()
        git = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=tmp_path, check=True, capture_output=True, text=True).stdout.strip()
        git("add", "-A")
        git("commit", "-qm", "x")
        return git("rev-parse", "HEAD")
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=tmp_path, check=True)
    commit.root = commit({"docs/POINT_REGISTER.md": "| P-1 | a question |\n", ARC + "CARD.md": "will count: five\n", ARC + "EXPECTATIONS_HASHED.md": "h\n",
                          ARC + "verification/EXPECTATIONS.md": "e\n", ARC + "verification/sealed/OLD.md": "old\n", ARC + "FINDINGS.md": "f\n"})
    commit.path = tmp_path
    return commit


@pytest.mark.parametrize("name", ["CARD.md", "EXPECTATIONS_HASHED.md", "verification/EXPECTATIONS.md", "verification/sealed/OLD.md"])
def test_a_seal_of_today_that_changes_is_refused(repo, name, monkeypatch):
    monkeypatch.setattr(G, "ROOT", str(repo.path))
    monkeypatch.setattr(G, "SEAL_IMMUTABLE_FROM", repo.root)
    repo({ARC + "FINDINGS.md": "f, longer\n", ARC + "verification/sealed/NEW.md": "new\n"})                  # a page may change, a seal may be added
    assert G.gate_seal_immutable()[0] is True
    c = repo({ARC + name: "something else\n"})
    ok, said = G.gate_seal_immutable()
    assert ok is False and said == "%s edits the sealed file %s" % (c[:9], ARC + name)
    repo({ARC + name: None})
    assert "deletes the sealed file" in G.gate_seal_immutable()[1]


def test_a_hash_that_comes_with_its_text_is_refused(repo, monkeypatch):
    monkeypatch.setattr(G, "ROOT", str(repo.path))
    monkeypatch.setattr(G, "SEAL_PUBLISHED_FROM", repo.root)
    repo({ARC + "verification/sealed/ANSWER.md": TEXT, "docs/POINT_REGISTER.md": "| P-1 | under seal (SHA-256 %s) |\n" % HASH})
    ok, said = G.gate_seal_published()
    assert ok is False and "stood nowhere on main before it" in said and HASH[:16] in said


def test_a_hash_that_was_there_before_passes(repo):
    repo({"docs/POINT_REGISTER.md": "| P-1 | under seal (SHA-256 %s) |\n" % HASH})
    repo({ARC + "verification/sealed/ANSWER.md": TEXT})
    assert G.seal_published_problems(repo.path, repo.root) == ([], 1)
    bad, _ = G.seal_published_problems(repo.path, "0" * 40)
    assert bad and "cannot verify" in bad[0]


def test_the_changes_made_unseen_are_all_named_and_no_more():
    """with none of them named the gate finds these six and nothing else: the history of the seven weeks, read again"""
    if subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", G.SEAL_IMMUTABLE_FROM], capture_output=True).returncode != 0:
        pytest.skip("a shallow clone")
    upto = {(c, p) for c, p in G.SEAL_CHANGED_UNSEEN}
    bad, _ = G.seal_immutable_problems(ROOT, G.SEAL_IMMUTABLE_FROM, G.SEAL_IMMUTABLE_WAIVED, limit=99)
    assert {(b.split()[0], b.rsplit(" ", 1)[1]) for b in bad} == {(c[:9], p) for c, p in upto} and len(upto) == 6      # 5 until 2026-12-27, when the note before a run was taken in (P-772)


def test_an_old_seal_gate_says_which_arc_it_last_read():
    assert G._newest_seal(["frontier/B12_x/PREREG.md", "frontier/B1841_y/DESIGN.md"]) == "the newest in B1841"
    assert "reads nothing" in G._newest_seal([])
    assert "the newest in B" in G.gate_seal_ledger_current()[1] and "the newest in B" in G.gate_seal_provenance()[1]
