"""A small record of main for the queue's tests (2026-12-25; main's M158 and M161; register row P-885).

A round (scripts/queue/intake.py round_) checks each card against main's record: it sweeps every arc's page, the point
register and the ledgers under its `record_root`, which is this checkout unless another is given. The queue's tests gave
none, so 27 of them read the whole living record to try a card about nothing in it, and every landing could turn them, an
hour's work of tests each time. They ask this record instead: the same sweeps, on four arcs and two register rows.

    SR.record()     the folder, made once for each process that asks

What keeps it honest: tests/test_queue_record_check.py goes on running the record check on the living record, and
tests/test_queue_small_record.py holds that this one has the living one's form and gives a round the same two dates.
"""
import atexit
import json
import os
import pathlib
import shutil
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
# the scripts the record check runs in the record it is given, as they stand here
SWEEPS = ("topic_sweep.py", "already_banked.py", "retraction_sweep.py")
# a round asks main's history when two rules landed; the days are fixed for good, and the files hold the lines looked for
RULES = (("scripts/queue/peer_note.py", "2026-11-29T19:24:03Z"), ("scripts/queue/card_form.py", "2026-12-01T13:10:16Z"))
ARCS = {"B1_a_small_arc": {"id": "B1", "verdict": "PROVED", "claim_one_line": "a small arc, proved"},
        "B2_an_arc_taken_back": {"id": "B2", "verdict": "RETRACTED", "claim_one_line": "a small arc, taken back"},
        "B3_an_arc_replaced": {"id": "B3", "verdict": "PROVED", "claim_one_line": "a small arc", "superseded_by": "B4"},
        "B4_an_open_arc": {"id": "B4", "verdict": "OPEN", "claim_one_line": "a small arc, open"}}
_made = None


def _git(d, *a, day=None):
    env = dict(os.environ, **({"GIT_AUTHOR_DATE": day, "GIT_COMMITTER_DATE": day} if day else {}))
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false", *a], cwd=d, env=env, check=True,
                   capture_output=True)


def record():
    global _made
    if _made is None:
        d = pathlib.Path(tempfile.mkdtemp(prefix="small_record_"))
        atexit.register(shutil.rmtree, d, ignore_errors=True)
        put = lambda rel, text: ((d / rel).parent.mkdir(parents=True, exist_ok=True), (d / rel).write_text(text, encoding="utf-8"))
        for name in SWEEPS:
            put("scripts/checks/" + name, (ROOT / "scripts" / "checks" / name).read_text(encoding="utf-8"))
        for name, v in ARCS.items():
            put("frontier/%s/arc_verdict.json" % name, json.dumps(v))
            put("frontier/%s/FINDINGS.md" % name, "# %s\n\n%s.\n" % (v["id"], v["claim_one_line"]))
        put("docs/POINT_REGISTER.md", "| P-1 | a small row | QUEUED | [DEBT] nothing | 2026-11-01 |\n| P-885 | the queue | QUEUED | [PROCESS] the queue | 2026-11-26 |\n")
        put("docs/RETRACTED_PHRASES.md", "| phrase | row |\n|---|---|\n")
        _git(d, "init", "-q", "-b", "main")
        _git(d, "add", "-A")
        _git(d, "commit", "-q", "-m", "the small record", day="2026-11-01T12:00:00Z")
        for rel, day in RULES:
            put(rel, (ROOT / rel).read_text(encoding="utf-8"))
            _git(d, "add", "-A")
            _git(d, "commit", "-q", "-m", rel, day=day)
        _made = d
    return _made
