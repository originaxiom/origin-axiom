"""2026-11-29 (the framework's thin path; register row P-885; main's M88, R90-1): a seat withdraws its own card.

WITHDRAWN is the card's own seat's move alone, and the queue's branch is the runner's, so no seat could make it. The
seat now writes relays/claims/WITHDRAW_<id>.json on the card's own branch (main's own card: on main); the round reads it
and makes the move, the entry's mover being the card's own seat. What could fail: a seat withdrawing another's card; a
withdrawal that names another card or gives no reason; a final card moved; the record not holding the schema."""
import importlib.util
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("intake_for_the_withdrawals", ROOT / "scripts" / "queue" / "intake.py")
IN = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(IN)

SEAT, OTHER = "fam2-v5-high-01", "fam3-v1-high-01"
PATH = "relays/claims/CLAIM_w.md"


def _card(cid, status="OFFERED", branch="seat/a", code=SEAT):
    moves = ["FILED", "REPRODUCED", "OFFERED", "PEERED", "AT_BANKING", "VERIFIED"]
    moves = moves[:moves.index(status) + 1]
    hist = [{"at": "2026-11-28T1%d:00:00Z" % i, "status": s, "by": "runner", "note": "n"} for i, s in enumerate(moves)]
    return {"id": cid, "seat_code": code, "branch": branch, "commit": "a" * 40, "card_path": PATH, "title": "t",
            "status": status, "deciding": True, "heavy": False, "refiles": [], "history": hist}


def _setup(tmp_path, cards, files):
    """a repository with the seats' branches, each holding the given files ({branch: {path: text}}), and a queue folder"""
    repo = tmp_path / "repo"
    repo.mkdir(parents=True)
    g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=repo, capture_output=True,
                                  text=True, check=True).stdout
    g("init", "-q", "-b", "base")
    g("commit", "-q", "--allow-empty", "-m", "base")
    for branch, fs in files.items():
        g("checkout", "-q", "-B", branch.replace("/", "_"), "base")
        for rel, text in fs.items():
            (repo / rel).parent.mkdir(parents=True, exist_ok=True)
            (repo / rel).write_text(text if isinstance(text, str) else json.dumps(text), encoding="utf-8")
        g("add", "-A")
        g("commit", "-q", "-m", "files of %s" % branch)
        g("update-ref", "refs/remotes/origin/%s" % branch, "HEAD")
    q = tmp_path / "q"
    (q / "cards").mkdir(parents=True)
    for cid, rec in cards.items():
        (q / "cards" / ("%s.json" % cid)).write_text(json.dumps(rec), encoding="utf-8")
    return repo, q, g


def _round(repo, q):
    return IN.round_(q, root=repo, record_root=repo, refs=[], codes={"seat/a": SEAT, "seat/p": OTHER},
                     at="2026-11-29T05:00:00Z", limit=60, allow_static=True, offers_file=repo / "none.json",
                     settlements_file=repo / "none.json")


def _w(cid="Q0001", **kw):
    return dict({"card": cid, "path": PATH, "why": "its script asserts less than the card claims; refiled"}, **kw)


def test_a_seat_withdraws_its_own_card_on_its_own_branch_m88(tmp_path):
    repo, q, g = _setup(tmp_path, {"Q0001": _card("Q0001")}, {"seat/a": {IN.withdraw_path("Q0001"): _w()}})
    cards, _, _, report, status = _round(repo, q)
    rec = cards["Q0001"]
    assert status == 0 and rec["status"] == "WITHDRAWN", report
    commit = g("log", "-1", "--format=%h", "origin/seat/a").strip()
    assert rec["history"][-1]["by"] == SEAT
    assert rec["history"][-1]["note"] == "withdrawn by its own seat in %s on seat/a at %s: %s" % (
        IN.withdraw_path("Q0001"), commit, _w()["why"])
    assert IN.QS.queue_problems({k: json.dumps(v) for k, v in cards.items()}) == []


def test_another_seat_cannot_withdraw_a_card_and_main_withdraws_its_own_on_main_m88(tmp_path):
    repo, q, _ = _setup(tmp_path / "other", {"Q0001": _card("Q0001")}, {"seat/p": {IN.withdraw_path("Q0001"): _w()}})
    cards, _, _, report, _ = _round(repo, q)
    assert cards["Q0001"]["status"] == "OFFERED"                        # a file on another seat's branch is not read
    own = {"Q0002": _card("Q0002", branch="main", code=IN.QS.MAIN_CODE)}
    repo, q, _ = _setup(tmp_path / "main", own, {"main": {IN.withdraw_path("Q0002"): _w("Q0002")}})
    cards, _, _, report, _ = _round(repo, q)
    assert cards["Q0002"]["status"] == "WITHDRAWN" and cards["Q0002"]["history"][-1]["by"] == IN.QS.MAIN_CODE, report
    assert IN.QS.queue_problems({k: json.dumps(v) for k, v in cards.items()}) == []


def test_a_withdrawal_that_names_another_card_or_gives_no_reason_or_meets_a_final_card_moves_nothing_m88(tmp_path):
    for i, (w, words) in enumerate(((_w(path="relays/claims/CLAIM_other.md"), "but Q0001 is"), (_w(card="Q0009"), "but Q0001 is"),
                                    (_w(why="no"), "it says no reason"), (dict(_w(), extra=1), "holds exactly"),
                                    ("{not json", "is not JSON"))):
        repo, q, _ = _setup(tmp_path / str(i), {"Q0001": _card("Q0001")}, {"seat/a": {IN.withdraw_path("Q0001"): w}})
        cards, _, _, report, _ = _round(repo, q)
        assert cards["Q0001"]["status"] == "OFFERED" and any("its withdrawal is refused" in r and words in r
                                                             for r in report), (words, report)
    repo, q, _ = _setup(tmp_path / "final", {"Q0001": _card("Q0001", status="VERIFIED")},
                        {"seat/a": {IN.withdraw_path("Q0001"): _w()}})
    cards, _, _, report, _ = _round(repo, q)
    assert cards["Q0001"]["status"] == "VERIFIED"
