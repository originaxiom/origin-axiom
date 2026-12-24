"""2026-11-28 (the framework's thin path; register row P-885; main's M87 B): a split settled without main's hand on the
queue's branch.

A SPLIT card had no path to an outcome: the queue's branch is the runner's alone, and nothing on main recorded a
settlement. Main now writes queue/SETTLEMENTS.json on main; each round reads it and makes the move, the entry naming the
settler, the file and its commit. What could fail: a split that waits forever; a settlement that moves another card, or a
card not split; a settler the queue's rule does not allow (main on a seat's card; the author or the auditor on main's
own); a settlement with no reason; the record not holding the schema after the move."""
import importlib.util
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("intake_for_the_settlements", ROOT / "scripts" / "queue" / "intake.py")
IN = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(IN)

SEAT = "fam2-v5-high-01"
PATH = "relays/claims/CLAIM_split.md"


def _card(cid, code=SEAT, status="SPLIT"):
    moves = ["FILED", "REPRODUCED", "OFFERED", "PEERED", "AT_BANKING", "SPLIT"]
    moves = moves[:moves.index(status) + 1] if status in moves else moves
    hist = [{"at": "2026-11-28T1%d:00:00Z" % i, "status": s, "by": "runner", "note": "n"} for i, s in enumerate(moves)]
    return {"id": cid, "seat_code": code, "branch": "seat/a", "commit": "a" * 40, "card_path": PATH, "title": "t",
            "status": hist[-1]["status"], "deciding": True, "heavy": False, "refiles": [], "history": hist}


def _setup(tmp_path, cards, settlements):
    main = tmp_path / "main"
    (main / "queue").mkdir(parents=True)
    g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=main, capture_output=True,
                                  text=True, check=True).stdout
    g("init", "-q", "-b", "main")
    f = main / "queue" / "SETTLEMENTS.json"
    f.write_text(json.dumps({"note": "n", "settlements": settlements}), encoding="utf-8")
    g("add", "-A")
    g("commit", "-q", "-m", "a settlement")
    q = tmp_path / "q"
    (q / "cards").mkdir(parents=True)
    for cid, rec in cards.items():
        (q / "cards" / ("%s.json" % cid)).write_text(json.dumps(rec), encoding="utf-8")
    return main, q, f, g("rev-parse", "--short", "HEAD").strip()


def _round(main, q, f):
    return IN.round_(q, root=main, record_root=main, refs=[], codes={"seat/a": SEAT}, at="2026-11-28T20:00:00Z", limit=60,
                     allow_static=True, settlements_file=f, offers_file=main / "queue" / "OFFERS.json")


def _s(cid="Q0001", **kw):
    return dict({"card": cid, "branch": "seat/a", "path": PATH, "outcome": "RETURNED", "by": "main",
                 "why": "the second seat's return holds: its recomputation differs at the third line"}, **kw)


def test_a_split_waits_saying_so_then_moves_on_main_s_settlement_m87(tmp_path):
    main, q, f, commit = _setup(tmp_path / "none", {"Q0001": _card("Q0001")}, [])
    cards, _, _, report, status = _round(main, q, f)
    assert status == 0 and cards["Q0001"]["status"] == "SPLIT"
    assert "Q0001 SPLIT, waits for its settlement: queue/SETTLEMENTS.json on main settles it not yet" in report
    main, q, f, commit = _setup(tmp_path / "one", {"Q0001": _card("Q0001")}, [_s()])
    cards, _, _, report, status = _round(main, q, f)
    rec = cards["Q0001"]
    assert status == 0 and rec["status"] == "RETURNED", report
    last = rec["history"][-1]
    assert last["by"] == "main" and last["note"].startswith("settled in queue/SETTLEMENTS.json at %s: " % commit)
    assert "Q0001 RETURNED (settled by main in queue/SETTLEMENTS.json at %s)" % commit in report
    assert IN.QS.queue_problems({k: json.dumps(v) for k, v in cards.items()}) == []


def test_main_s_own_card_is_settled_by_the_author_or_the_auditor_and_never_by_main_m87(tmp_path):
    own = {"Q0001": _card("Q0001", code=IN.QS.MAIN_CODE)}
    main, q, f, _ = _setup(tmp_path / "main", own, [_s()])
    cards, _, _, report, _ = _round(main, q, f)
    assert cards["Q0001"]["status"] == "SPLIT"
    assert any("its settlement in queue/SETTLEMENTS.json is refused: a split on main's own card is settled by auditor or "
               "author, not main" in r for r in report), report
    main, q, f, _ = _setup(tmp_path / "author", own, [_s(by="author", outcome="VERIFIED")])
    cards, _, _, report, _ = _round(main, q, f)
    assert cards["Q0001"]["status"] == "VERIFIED" and cards["Q0001"]["history"][-1]["by"] == "author"
    main, q, f, _ = _setup(tmp_path / "seat", {"Q0001": _card("Q0001")}, [_s(by="author")])
    cards, _, _, report, _ = _round(main, q, f)
    assert cards["Q0001"]["status"] == "SPLIT" and any("settled by main, not author" in r for r in report)


def test_a_settlement_that_does_not_match_its_card_or_its_form_moves_nothing_m87(tmp_path):
    for bad, words in ((_s(path="relays/claims/CLAIM_other.md"), "but Q0001 is"),
                       (_s(outcome="WITHDRAWN"), "is not one a split may take"), (_s(outcome="SPLIT"), "is not one a split"),
                       (_s(by="runner"), "is not main, the author or the auditor"), (_s(why="ok"), "it says no reason"),
                       (dict(_s(), extra=1), "holds exactly")):
        main, q, f, _ = _setup(tmp_path / str(abs(hash(words))), {"Q0001": _card("Q0001")}, [bad])
        cards, _, _, report, _ = _round(main, q, f)
        assert cards["Q0001"]["status"] == "SPLIT" and any(words in r for r in report), (words, report)
    # a card that is not split is not moved, however the file names it
    main, q, f, _ = _setup(tmp_path / "banking", {"Q0001": _card("Q0001", status="AT_BANKING")}, [_s()])
    cards, _, _, report, _ = _round(main, q, f)
    assert cards["Q0001"]["status"] == "AT_BANKING"
    # twice in the file: refused
    main, q, f, _ = _setup(tmp_path / "twice", {"Q0001": _card("Q0001")}, [_s(), _s(outcome="REFUSED")])
    got, problems = IN.read_settlements(f)
    # CHANGED 2026-11-29 (Review 90, M88): settled twice, the card moves by neither entry, as queue/README.md says. The
    # line as it stood: assert any("settled twice" in p for p in problems) and got["Q0001"]["outcome"] == "RETURNED"
    assert any("settled twice" in p for p in problems) and "Q0001" not in got


def test_main_s_file_is_on_main_in_its_form():
    d = json.loads((ROOT / "queue" / "SETTLEMENTS.json").read_text(encoding="utf-8"))
    # CHANGED 2026-12-24 (Review 99, R99-5): `A and B or C` never tested the note once the list was not empty
    assert isinstance(d["note"], str)
    assert all(tuple(sorted(s)) == IN.SETTLE_KEYS for s in d["settlements"])
    assert IN.read_settlements(ROOT / "queue" / "SETTLEMENTS.json")[1] == []
