"""2026-12-02 (main's M122; register row P-887): an advisory that no heard line goes unread.

docs/HEARD_LEDGER.md gives every behaviour heard in listening a line (H1, H2, ...); a cold reader fills its wall reading,
and its "followed" column says whether anyone listened further. The gate seen-first's passing sentence now names the
lines with no wall reading more than a day after entry (the first commit of the ledger holding the line, against the
HEAD commit's time) and counts the lines not followed. Never a refusal."""
import importlib.util
import os
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("gates_for_m122", ROOT / "scripts" / "gates" / "gates.py")
G = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(G)

HEAD = "| id | voice | what the object did | followed | wall reading |\n|---|---|---|---|---|\n"
T0 = 1764670000                                     # 2025-12-02, any fixed time


def _ledger(rows):
    return "# The ledger of heard behaviour\n\n" + HEAD + "".join(rows) + "\n"


def _commit(repo, text, when):
    (repo / "docs").mkdir(parents=True, exist_ok=True)
    (repo / "docs" / "HEARD_LEDGER.md").write_text(text)
    env = dict(os.environ, GIT_AUTHOR_DATE="@%d +0000" % when, GIT_COMMITTER_DATE="@%d +0000" % when)
    for args in (["add", "-A"], ["commit", "-q", "-m", "ledger"]):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=repo, env=env, check=True,
                       capture_output=True)


def _repo(tmp_path):
    repo = tmp_path / "r"
    repo.mkdir()
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=repo, check=True)
    return repo


def test_a_line_unread_a_day_after_entry_is_named(tmp_path):
    repo = _repo(tmp_path)
    _commit(repo, _ledger(["| H1 | V1 | a | — || silent |\n", "| H2 | V1 | b | A2-V1 || |\n"]), T0)
    # a day and an hour later: H2 still unread; H3 entered now, unread, not yet a day old
    _commit(repo, _ledger(["| H1 | V1 | a | — || silent |\n", "| H2 | V1 | b | A2-V1 || |\n",
                           "| H3 | V2 | c | — || |\n"]), T0 + 25 * 3600)
    assert G.heard_entered(repo) == {"H1": T0, "H2": T0, "H3": T0 + 25 * 3600}
    assert G.heard_ledger_advisory(repo) == [
        "the heard ledger has 1 line(s) with no wall reading more than a day after entry: H2",
        "the heard ledger: 2 of its 3 lines not followed"]
    # under a day: nothing is named yet
    assert G.heard_ledger_advisory(repo, now=T0 + 23 * 3600)[0].startswith("the heard ledger: 2 of its 3")


def test_every_line_read_and_followed_says_nothing(tmp_path):
    repo = _repo(tmp_path)
    _commit(repo, _ledger(["| H1 | V1 | a | A2-V1 || silent |\n", "| H2 | V1 | b | H38 | firms W5 |\n"]), T0)
    _commit(repo, _ledger(["| H1 | V1 | a | A2-V1 || silent |\n", "| H2 | V1 | b | H38 | firms W5 |\n"]) + "\n",
            T0 + 3 * 86400)
    assert G.heard_ledger_advisory(repo) == []
    assert G.heard_rows("| H9 | V | x | — || |\n") == {"H9": ("—", "")}            # the ledger's rows as they stand
    assert G.heard_rows("| H9 | V | x | y | moves W1 |\n") == {"H9": ("y", "moves W1")}   # and as a table would have them


def test_the_gate_says_it_and_never_refuses(monkeypatch):
    monkeypatch.setattr(G, "heard_ledger_advisory", lambda root=None, now=None: ["the heard ledger: 3 of its 9 lines not followed"])
    monkeypatch.setattr(G, "seen_first_line_advisory", lambda root=None: [])
    ok, detail = G.gate_seen_first()
    assert ok and detail == "ok; advisory: the heard ledger: 3 of its 9 lines not followed"

    def boom(root=None, now=None):
        raise RuntimeError("x")
    monkeypatch.setattr(G, "heard_ledger_advisory", boom)
    ok, detail = G.gate_seen_first()
    assert ok and "the check of the heard ledger did not run: x" in detail


def test_no_ledger_says_nothing(tmp_path):
    assert G.heard_ledger_advisory(tmp_path) == []
