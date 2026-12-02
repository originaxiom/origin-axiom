"""2026-12-02 (Review 95's R95-1 and R95-2; main's M120; register row P-885).

R95-1: under --as-pinned, view_banked_by_joint built from origin/queue as fetched when the pinned commit could not be
read (a shallow clone, a pruned ref), so the gate's answer for a commit moved with the queue, which is what the pin was
for. It now keeps the view as it stands, and views-generated's sentence says so.
R95-2: the schema admitted any runner-made RETURNED on a seat's split, whenever it came; the rule's six hours rested on
the runner alone. The schema now holds it: the move comes SPLIT_HOURS or more after the split's entry."""
import importlib.util
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


BQ = _load("banked_for_m120", "scripts/queue/banked.py")
QS = _load("schema_for_m120", "scripts/queue/queue_schema.py")
MISSING = "f" * 40


def test_a_pin_naming_a_missing_commit_keeps_the_view_as_it_stands(monkeypatch):
    V = _load("generate_for_m120", "scripts/views/generate.py")
    asked = []

    class Fake:
        VIEW = BQ.VIEW
        pinned = staticmethod(lambda text: MISSING)

        @staticmethod
        def build(root, ref=BQ.REF):
            asked.append(ref)
            return (None, None) if ref == MISSING else ("built from %s" % ref, [])
    monkeypatch.setattr(V, "_banked", lambda: Fake)
    assert V.view_banked_by_joint(as_pinned=True) is None and asked == [MISSING]       # not rebuilt from origin/queue
    assert V.view_banked_by_joint() == "built from origin/queue"                         # a deliberate run still builds


def _repo(tmp_path, with_queue=True):
    repo = tmp_path / "r"
    repo.mkdir(parents=True)
    g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=repo, check=True,
                                  capture_output=True, text=True).stdout
    g("init", "-q", "-b", "queue")
    (repo / "queue" / "cards").mkdir(parents=True)
    (repo / "queue" / "cards" / "Q0001.json").write_text(json.dumps({"id": "Q0001", "status": "OFFERED", "refiles": []}))
    g("add", "-A")
    g("commit", "-q", "-m", "q")
    if with_queue:
        g("update-ref", "refs/remotes/origin/queue", "HEAD")
    (repo / "docs" / "views").mkdir(parents=True)
    (repo / "docs" / "views" / BQ.VIEW).write_text(BQ.render(MISSING, []))
    return repo


def test_the_gate_says_the_view_was_not_rebuilt(tmp_path):
    G = _load("gates_for_m120", "scripts/gates/gates.py")
    want = ("docs/views/BANKED_BY_JOINT.md was not rebuilt: the queue's commit it names, fffffffff, cannot be read here "
            "(a shallow clone or a pruned ref), so the view stands as it is")
    assert G.banked_advisory(_repo(tmp_path / "a")) == [want]
    assert G.banked_advisory(_repo(tmp_path / "b", with_queue=False)) == [want]    # with no queue branch fetched either
    repo = _repo(tmp_path / "c")
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=repo, capture_output=True, text=True).stdout.strip()
    (repo / "docs" / "views" / BQ.VIEW).write_text(BQ.render(head, []))
    assert G.banked_advisory(repo) == []                                           # a pin that is here says nothing


def _split_then(at, by="runner", status="RETURNED", code="fam2-v5-high-01"):
    moves = [("FILED", "2026-11-28T10:00:00Z"), ("REPRODUCED", "2026-11-28T11:00:00Z"), ("OFFERED", "2026-11-28T12:00:00Z"),
             ("AT_BANKING", "2026-11-28T13:00:00Z"), ("SPLIT", "2026-11-28T15:00:00Z"), (status, at)]
    hist = [{"at": t, "status": s, "by": by if s == status and t == at else "runner", "note": "n"} for s, t in moves]
    card = {"id": "Q0001", "seat_code": code, "branch": "seat/a", "commit": "a" * 40, "card_path": "relays/claims/CLAIM_x.md",
            "title": "t", "status": status, "deciding": True, "heavy": False, "refiles": [], "history": hist}
    return QS.queue_problems({"Q0001": json.dumps(card)})


def test_the_schema_holds_the_six_hours():
    early = _split_then("2026-11-28T20:59:00Z")
    assert any("the runner returns a split by the author's rule 6 hours after the split (2026-11-28T15:00:00Z), not at "
               "2026-11-28T20:59:00Z" in b for b in early), early
    assert _split_then("2026-11-28T21:00:00Z") == []                       # exactly six hours
    assert _split_then("2026-11-29T09:00:00Z") == []
    assert _split_then("2026-11-28T15:01:00Z", by="main") == []            # main's settlement keeps no clock
    assert QS.SPLIT_HOURS == 6
    IN = _load("intake_for_m120", "scripts/queue/intake.py")
    assert IN.SPLIT_HOURS == QS.SPLIT_HOURS                                 # one number
