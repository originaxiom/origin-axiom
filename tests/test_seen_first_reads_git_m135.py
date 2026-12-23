"""2026-12-23 (main's M135; register row P-885): the gate seen-first reads the history, and is refused where it cannot.

Since main's M122 the gate's passing sentence names the heard ledger's lines left unread more than a day after entry, each
line dated by the first commit that holds it. The gate was not listed in READS_GIT: with no git it passed and left those
lines out, and on a shallow clone every line dates from the cut, so none was a day old. It is now in READS_HISTORY, as
views-generated is for its own advisory, and says it cannot look."""
import os
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "gates"))
import gates as G  # noqa: E402

LEDGER = "# Heard\n\n| line | voice | heard | followed || wall reading |\n|---|---|---|---|---|---|\n| H1 | V1 | a | — || — |\n"


def _git(repo, *a, at=None):
    env = dict(os.environ, **({"GIT_AUTHOR_DATE": "%d +0000" % at, "GIT_COMMITTER_DATE": "%d +0000" % at} if at else {}))
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=repo, check=True, capture_output=True, env=env)


def test_a_shallow_clone_hides_an_unread_line_which_is_why_the_gate_must_not_answer_there(tmp_path):
    repo = tmp_path / "repo"
    (repo / "docs").mkdir(parents=True)
    _git(repo, "init", "-q", "-b", "main")
    (repo / "docs" / "HEARD_LEDGER.md").write_text(LEDGER, encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "H1 heard", at=1700000000)
    (repo / "other").write_text("x")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "three days on", at=1700000000 + 3 * 86400)
    subprocess.run(["git", "clone", "-q", "--depth", "1", repo.as_uri(), str(tmp_path / "shallow")], check=True, capture_output=True)
    unread = "the heard ledger has 1 line(s) with no wall reading more than a day after entry: H1"
    assert unread in G.heard_ledger_advisory(repo)
    assert unread not in G.heard_ledger_advisory(tmp_path / "shallow")


def test_seen_first_is_listed_and_refused_without_the_history(tmp_path, monkeypatch):
    assert "seen-first" in G.READS_HISTORY                                # on main's head: in neither table
    assert G.GATES["seen-first"] is G.gate_seen_first
    monkeypatch.setattr(G, "checkout_state", lambda repo=None: "shallow")
    ok, detail = G.GATES["seen-first"]()
    assert ok is False and "refused" in detail and "shallow" in detail
    monkeypatch.undo()
    monkeypatch.setenv("GIT_DIR", str(tmp_path / "no_repository_here"))
    ok, detail = G.GATES["seen-first"]()
    assert ok is False and "refused" in detail and "no git repository" in detail
