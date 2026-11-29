"""2026-11-29 (main's M95; the framework's thin path; register row P-885): a heavy rerun's time limit.

`rerun.py --heavy-result` read --limit nowhere: the heavy path always ran under TIME_LIMIT (1800 seconds), and Q0049 ran
past it on the author's machine, so its result could not be written. It now takes --limit as the plain rerun does, and the
result file records the limit it ran under. Here 1800 seconds are scaled to 1 (TIME_LIMIT patched) and the stub takes 2:
with --limit given it runs past TIME_LIMIT and holds; without it, it is cut. A --limit with no value, or not a whole number
of seconds above 0, is refused; the round reads the recorded limit, and a result without one, as those landed before it,
still holds."""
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


RT = _load("rerun_tests_for_heavy_limit", "tests/test_queue_rerun.py")
IN = _load("intake_for_heavy_limit", "scripts/queue/intake.py")
RR = IN.RR
SLOW = ("import sys, time\nif '--plant' in sys.argv:\n    raise SystemExit(1)\ntime.sleep(2)\n"
        "print('DECISIVE: good = 12')\n")


def _slow_card(tmp_path):
    """main's own heavy card, its decisive script taking 2 seconds, and its record in a queue folder"""
    n, d = RR.decisive("DECISIVE: good = 12\n")
    card = RT._card(script="slow.py", h=hashlib.sha256(SLOW.encode()).hexdigest()[:16], n=n, d=d)
    repo = tmp_path / "repo"
    commit = RT._commit(repo, {"slow.py": SLOW, "CLAIM_slow.md": card})
    rec = {"id": "Q0001", "branch": "main", "card_path": "CLAIM_slow.md", "commit": commit, "seat_code": IN.QS.MAIN_CODE}
    q = tmp_path / "q"
    (q / "cards").mkdir(parents=True)
    (q / "cards" / "Q0001.json").write_text(json.dumps(rec))
    return repo, q, rec, card


def _run(repo, q, *extra):
    status = RR.main(["--heavy-result", "Q0001", "--queue-dir", str(q), "--root", str(repo), *extra])
    f = repo / "queue" / "heavy" / "Q0001.json"
    return status, (json.loads(f.read_text()) if f.is_file() else None)


def test_a_heavy_result_with_limit_runs_past_the_default_and_holds_without_it_it_is_cut(tmp_path, monkeypatch):
    repo, q, rec, card = _slow_card(tmp_path)
    monkeypatch.setattr(RR, "TIME_LIMIT", 1)                  # 1800 seconds, scaled to 1; the stub takes 2
    status, got = _run(repo, q, "--limit", "30")
    assert status == 0 and got["status"] == "REPRODUCED" and got["limit"] == 30, got
    assert got["control_exit"] == 1 and IN.heavy_problems(rec, got, card) == []
    status, got = _run(repo, q)
    assert status == 1 and got["status"] == "HEAVY" and got["limit"] == 1, got
    assert any("ran past 1 seconds" in r for r in got["reasons"]), got


def test_a_limit_with_no_value_or_not_a_whole_number_above_0_is_refused(tmp_path, capsys):
    repo, q, _rec, _card = _slow_card(tmp_path)
    for bad in ([], ["0"], ["-5"], ["2.5"], ["ten"], ["١٢"]):     # the last: Arabic-Indic digits
        status, got = _run(repo, q, "--limit", *bad)
        assert status == 2 and got is None and "--limit needs a value" in capsys.readouterr().err, bad
    # the plain rerun refuses it too, before it reads its record
    assert RR.main(["--record", str(q / "cards" / "Q0001.json"), "--root", str(repo), "--limit"]) == 2


def test_the_round_reads_the_recorded_limit_and_a_result_without_one_still_holds(tmp_path):
    repo, q, rec, card = _slow_card(tmp_path)
    good, why = RR.heavy_result(repo, rec, limit=30)
    assert why is None and good["limit"] == 30 and IN.heavy_problems(rec, good, card) == []
    old = {k: v for k, v in good.items() if k != "limit"}      # as queue/heavy/Q0006.json and Q0036.json were landed
    assert IN.heavy_problems(rec, old, card) == []
    for limit in (0, -1, True, 2.5, "30", None):
        assert any("its limit" in b for b in IN.heavy_problems(rec, dict(good, limit=limit), card)), limit
    assert any("holds exactly" in b for b in IN.heavy_problems(rec, dict(good, extra=1), card))
