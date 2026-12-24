"""2026-12-01 (main's M105; the framework's thin path; register row P-885): the banking seats stood idle on a backlog.

1. Each banking seat's whole worklist at every wake, and the round's count of the cards at banking by what each waits on.
   The listener reported new events only, so a card that went quiet (both seals in and no verdict opened; a verdict or a
   correction the round refused) was never shown again. banking.owed says what a seat owes on a card now, from the
   sighting log and the round's last check; the round counts by it, and every report of the listener carries the seat's
   whole worklist by it. A change in what the seat owes wakes it, and so does a worklist still owing REMIND_HOURS later.
2. A residual-bound correction (sm2's eleven verdicts whose decisive lines print rounding residuals, whose digits depend
   on the machine): the new script prints each residual as the bound the sealed script tested, and is compared line for
   line with the sealed script's own output on the runner; every token the same, except numbers below the bound printed at
   that place. Two guards of the builder's: a bound is below 1, and it is a number the sealed script writes."""
import hashlib
import importlib.util
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


M100 = _load("m100_tests_for_m105", "tests/test_queue_m100.py")
BT, IN, BK = M100.BT, M100.IN, M100.BK
LQ = _load("listener_queue_tests_for_m105", "tests/test_seat_listener_queue.py")
L = LQ.L

# ---- 2. the residual-bound correction

# CHANGED 2026-12-01 (main's M107): a bound is one the script tests, so eps is now compared; it was only assigned
RESID = ("import sys\nif '--plant' in sys.argv:\n    raise SystemExit(1)\neps = 1e-17\nworst = 2.2e-16\n"
         "ok = worst < 1e-10 and eps > 0\n"
         "n = len([k for k in range(12)])\nprint('DECISIVE: good =', n, 'worst', worst)\n")


def _bounded(bound="1e-10", count="n"):
    return RESID.replace("print('DECISIVE: good =', n, 'worst', worst)",
                         "print('DECISIVE: good =', %s, 'worst', %s)" % (count, bound))


def _sealed_with_residual(tmp_path):
    """V1 sealed ACCEPT on a script that prints a residual: the runner's digits differ from the sealed ones, so refused"""
    rec, att, report = BT._bank(tmp_path, {"V1": "ACCEPT", "V2": "ACCEPT"}, scripts={"V1": RESID})
    assert att["banking"]["V1"]["ok"] is False and "the decisive lines are" in att["banking"]["V1"]["reasons"][0]
    return rec


def test_a_residual_printed_as_its_tested_bound_validates_the_sealed_verdict(tmp_path):
    _sealed_with_residual(tmp_path)
    rec, att, report = M100._correct(tmp_path, script=_bounded())
    v1 = att["banking"]["V1"]
    assert v1["ok"] is True and v1["verdict"] == "ACCEPT", v1["reasons"]
    assert v1["corrected"]["residual_bounds"] == ["line 1: 2.2e-16 below 1e-10"]
    assert rec["status"] == "VERIFIED", report                   # the sealed words, ACCEPT and ACCEPT


def test_a_residual_bound_correction_is_refused_unless_each_rule_holds(tmp_path):
    for i, (script, words) in enumerate((
            # CHANGED 2026-12-01 (main's M107): the words of the refusal; it read "is not a number the sealed script writes"
            (_bounded("1e-12"), "the bound 1e-12 is not one the sealed script tests, nor one the new script tests"),
            (_bounded("1e-17"), "2.2e-16 is not below the bound 1e-17"),          # 1e-17 is written, and too small
            (_bounded("1e-10", "13"), "12 is printed as 13: not below it as a bound"),  # a count may not move (M107's words)
            (_bounded("1e-10", "'twelve'"), "does not keep the sealed line's words and numbers in place"),
            (RESID, "no residual is printed as its bound"))):
        _sealed_with_residual(tmp_path / str(i))
        rec, att, report = M100._correct(tmp_path / str(i), script=script)
        why = "; ".join(att["banking"]["V1"]["reasons"])
        assert att["banking"]["V1"]["ok"] is False and words in why and rec["status"] == "AT_BANKING", (i, why)
        assert why.startswith("the seat's own run: ") and "residual-bound correction" in why, why


def test_the_comparison_line_by_line():
    a = ["DECISIVE: worst change 1.3e-15, n = 3", "DECISIVE: to 1.24e-50, -2.228900769e-54j done"]
    tested = BK.tested_bounds("ok = w < 1e-12 and v < 1e-40 and abs(z) < 1e-50 and n == 3")
    assert tested == {1e-12, 1e-40, 1e-50}
    b = ["DECISIVE: worst change 1e-12, n = 3", "DECISIVE: to 1e-40, 1e-50 done"]
    assert BK.bound_problems(a, b, 2, tested) == ([], ["line 1: 1.3e-15 below 1e-12", "line 2: 1.24e-50 below 1e-40",
                                                       "line 2: -2.228900769e-54j below 1e-50"])
    assert BK.bound_problems(a, b, 3, tested)[0] == ["the sealed script prints 2 decisive lines on the runner; the verdict "
                                                     "seals 3"]
    assert BK.bound_problems(a, b[:1], 2, tested)[0] == ["the new script prints 1 decisive lines; the sealed script 2"]
    assert "only a number may be printed as its bound" in BK.bound_problems(  # the comma is gone
        a, ["DECISIVE: worst change 1e-12 n = 3", b[1]], 2, tested)[0][0]
    # CHANGED 2026-12-01 (main's M107): "below" may stand before a bound; it was refused
    assert BK.bound_problems(a, ["DECISIVE: worst change below 1e-12, n = 3", b[1]], 2, tested)[0] == []
    assert "only a number may be printed as its bound" in BK.bound_problems(  # another word added
        a, ["DECISIVE: worst change under 1e-12, n = 3", b[1]], 2, tested)[0][0]
    assert BK.bound_problems(a, ["DECISIVE: worst change 1e-12, n = 4", b[1]], 2, tested)[0] == [
        "line 1: 3 is printed as 4: not below it as a bound, and not its value to a tested tolerance's precision"]
    assert BK.bound_problems(a, ["DECISIVE: worst change -1e-12, n = 3", b[1]], 2, tested)[0] == [
        "line 1: 1.3e-15 is printed as -1e-12: not below it as a bound, and not its value to a tested tolerance's "
        "precision"]


def test_a_plain_correction_is_read_as_before_and_its_reason_kept(tmp_path):
    """a correction giving the sealed lines needs no comparison; one that gives other lines keeps the run's reason first"""
    M100._refused_then(tmp_path / "plain")
    rec, att, _ = M100._correct(tmp_path / "plain")
    assert att["banking"]["V1"]["ok"] is True and "residual_bounds" not in att["banking"]["V1"]["corrected"]
    M100._refused_then(tmp_path / "other")
    rec, att, _ = M100._correct(tmp_path / "other", script=BT.OWN.replace("12", "13"))
    why = att["banking"]["V1"]["reasons"][0]
    assert why.startswith("the seat's own run: the decisive lines are") and "cannot be rerun on the runner" in why, why


# ---- 1. what a seat owes, the round's count, the listener's worklist

SEATS = {"V1": {"code": "fam1-v1-unset-07", "branch": "a/banking"}, "V2": {"code": "fam3-v1-high-07", "branch": "b/banking"}}


def _e(branch, kind, cid="Q0001"):
    return {"at": "2026-12-01T10:00:00Z", "branch": branch, "what": kind, "path": BK.paths(cid)[kind]}


def test_what_a_seat_owes_on_a_card_at_banking():
    a, b = "a/banking", "b/banking"
    assert BK.owed("Q0001", [], SEATS, "V1")[0] == "expectation"
    assert BK.owed("Q0001", [_e(a, "expect")], SEATS, "V1")[0] == "seal"
    log = [_e(a, "expect"), _e(a, "seal")]
    assert BK.owed("Q0001", log, SEATS, "V1") == ("nothing", "nothing now: its seal is in, and fam3-v1-high-07's is not")
    log += [_e(b, "expect"), _e(b, "seal")]
    assert BK.owed("Q0001", log, SEATS, "V1")[0] == "verdict" and BK.owed("Q0001", log, SEATS, "V2")[0] == "verdict"
    assert BK.owed("Q0002", log, SEATS, "V1")[0] == "expectation"                  # another card's files are not its
    log += [_e(a, "verdict")]
    assert BK.owed("Q0001", log, SEATS, "V1", {"V1": {"ok": True, "verdict": "ACCEPT"}}) == (
        "nothing", "nothing now: its verdict holds (ACCEPT)")
    kind, words = BK.owed("Q0001", log, SEATS, "V1", {"V1": {"ok": False, "reasons": ["the correction is refused: x"]}})
    assert kind == "refused" and words.endswith("the correction is refused: x")
    assert BK.owed("Q0001", log, SEATS, "V1", {"V1": {"ok": False, "reasons": ["no verdict opened yet"]}})[0] == "nothing"
    assert BK.owed("Q0001", log, SEATS, "V1")[0] == "nothing"                      # sighted, not yet checked


def test_the_round_counts_the_cards_at_banking_by_what_each_waits_on(tmp_path):
    repo, q, cid, g, seats = BT._at_banking(tmp_path)
    p, (v1, v2) = BK.paths(cid), (BT.SEATS["V1"], BT.SEATS["V2"])
    _, _, _, report, _ = BT._round(repo, q, seats, "2026-11-26T14:00:00Z")
    line = [r for r in report if r.startswith("the banking queue by what each card waits on")]
    assert line == ["the banking queue by what each card waits on (main's M105): 1 card(s) at banking; %s (V1) owes its "
                    "expectation on 1: %s; %s (V2) owes its expectation on 1: %s" % (v1["code"], cid, v2["code"], cid)], report
    BT._put(repo, g, v1["branch"], {p["expect"]: "I expect twelve.\n", p["seal"]: "0" * 64 + "\n"})
    BT._put(repo, g, v2["branch"], {p["expect"]: "I expect twelve.\n"})
    _, _, _, report, _ = BT._round(repo, q, seats, "2026-11-26T15:00:00Z")
    line = [r for r in report if r.startswith("the banking queue by what each card waits on")][0]
    assert "%s (V2) owes its seal on 1: %s" % (v2["code"], cid) in line and "%s (V1) owes nothing now on 1" % v1["code"] in line
    assert "left for the next round" not in line and report[-1].startswith(IN.NEXT_ROUND)


def test_the_listener_carries_the_whole_worklist_and_wakes_when_it_changes_or_is_still_owed(tmp_path):
    origin, clone = LQ._setup(tmp_path)                     # seat x's code is V1 of BANKING
    LQ._listen(clone)                                       # the page, read
    card = LQ._card("Q0003", "AT_BANKING", LQ.OTHER, [("FILED", ""), ("PEERED", ""), ("AT_BANKING", "to banking")])
    p = BK.paths("Q0003")
    log = [{"at": "2026-11-28T13:00:00Z", "branch": b, "path": p[k], "what": k}
           for b in ("x/banking", "y/banking") for k in ("expect", "seal")]
    LQ._write_queue(origin, {"Q0003": card}, log)
    r = LQ._listen(clone)
    assert r.returncode == 0 and "YOUR BANKING WORKLIST" in r.stdout, r.stdout
    assert "Q0003 (you are V1): its verdict, to open now: both seals are in (K1)" in r.stdout, r.stdout
    assert LQ._listen(clone).returncode == 3                 # nothing changed, inside the reminder's hours
    # the verdict is opened and the round refuses it: what is owed changes, and the round's reason is shown
    LQ._git(origin, "checkout", "-q", "queue")
    (origin / "queue" / "checks").mkdir(parents=True, exist_ok=True)
    (origin / "queue" / "checks" / "Q0003.json").write_text(json.dumps({"banking": {"V1": {
        "ok": False, "reasons": ["the seat's own run: the decisive lines are 1 with hash x; the card says 1 with y"]}}}))
    LQ._git(origin, "add", "-A")
    LQ._git(origin, "commit", "-q", "-m", "the round's check")
    LQ._git(origin, "checkout", "-q", "main")
    LQ._write_queue(origin, {"Q0003": card}, log + [{"at": "2026-11-28T15:00:00Z", "branch": "x/banking",
                                                     "path": p["verdict"], "what": "verdict"}])
    r = LQ._listen(clone)
    assert r.returncode == 0 and "Q0003 (you are V1): a new correction, or main's word: its verdict is refused by the " \
                                 "round: the seat's own run: the decisive lines are 1" in r.stdout, r.stdout


def test_the_worklist_wakes_again_after_its_hours_and_rides_with_a_page_wake(tmp_path):
    items = [("Q0003", "V1", "verdict", "its verdict, to open now"), ("Q0004", "V1", "nothing", "nothing now")]
    h = L.REMIND_HOURS * 3600
    # CHANGED 2026-12-24 (Review 99, R99-6): the hours run from when the set was last shown, not from fixed marks. As it stood:
    # k1, k2, k3 = the keys at 10 h + 1, 11 h - 1, 11 h + 1; k1 == k2 and k1 != k3
    (key,) = L.worklist_asks(items, 11 * h - 1)
    last = {"key": key, "at": 11 * h - 1}
    assert L.worklist_asks(items, 11 * h + 1, last) == {}        # two seconds later, across a mark: nothing
    assert L.worklist_asks(items, 12 * h - 2, last) == {} and set(L.worklist_asks(items, 12 * h - 1, last)) == {key}
    assert L.worklist_asks([items[1]], 10 * h) == {}            # nothing owed wakes nothing
    text = L.worklist_text(items)
    assert text.splitlines()[0].endswith("(2 card(s); 1 owe something):")
    origin, clone = LQ._setup(tmp_path)
    LQ._listen(clone)
    card = LQ._card("Q0003", "AT_BANKING", LQ.OTHER, [("FILED", ""), ("PEERED", ""), ("AT_BANKING", "to banking")])
    LQ._write_queue(origin, {"Q0003": card})
    assert LQ._listen(clone).returncode == 0 and LQ._listen(clone).returncode == 3
    (origin / "docs" / "seats" / "x.md").write_text("# x\n\n## Messages from main\n\n### M2 — a day — again\n\nmore\n",
                                                    encoding="utf-8")
    LQ._git(origin, "commit", "-q", "-am", "M2")
    r = LQ._listen(clone)                                    # the page alone wakes the seat; the worklist rides with it
    assert r.returncode == 0 and "YOUR PAGE" in r.stdout and "Q0003 (you are V1): its expectation" in r.stdout, r.stdout
