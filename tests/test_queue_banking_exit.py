"""2026-11-29 (main's M99; the framework's thin path; register row P-885): a banking seat's own script exits 0 when it ran.

The round reruns a banking seat's own script and requires exit 0, but no rule said so. sm's script for Q0006 exits 3 by
design, to encode its RETURN, so its verdict was refused every round, and three cards waited from 2026-11-28. The rule is
now written (queue/README.md, the verdict's form in banking.py, docs/roles/BANKING.md): a verdict's own script exits 0
when it ran and printed its decisive lines, whatever the verdict; non-zero only when it could not compute. The refusal
says the rule, and its notice is written each round it holds, not once."""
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


BT = _load("banking_tests_for_m99", "tests/test_queue_banking.py")
IN, BK = BT.IN, BT.IN.BK
LS = _load("listen_for_m99", "scripts/seats/listen.py")
EXITS_3 = ("import sys\nif '--plant' in sys.argv:\n    raise SystemExit(1)\n"
           "n = len([k for k in range(12)])\nprint('DECISIVE: good =', n)\nraise SystemExit(3)      # 'RETURN', by design\n")


def test_a_return_verdict_whose_script_exits_0_is_accepted(tmp_path):
    rec, att, report = BT._bank(tmp_path, {"V1": "RETURN", "V2": "ACCEPT"})
    assert att["banking"]["V1"]["ok"] is True and att["banking"]["V1"]["verdict"] == "RETURN", report
    assert rec["status"] == "SPLIT", report


def test_a_return_verdict_whose_script_exits_3_is_refused_with_the_rule(tmp_path):
    rec, att, report = BT._bank(tmp_path, {"V1": "RETURN", "V2": "ACCEPT"}, scripts={"V1": EXITS_3})
    g = att["banking"]["V1"]
    assert g["ok"] is False and rec["status"] == "AT_BANKING", report
    why = "; ".join(g["reasons"])
    assert "exited 3" in why and BK.EXIT_RULE in why, why
    assert any(BK.EXIT_RULE in r for r in report), report


def test_the_rules_notice_is_written_each_round_it_holds_and_heard_each_time():
    line = "Q0006 at banking: V1: the seat's own run exited 3: %s" % BK.EXIT_RULE
    once = IN.notices_after("", [line], "2026-11-29T10:00:00Z")
    twice = IN.notices_after(once, [line], "2026-11-29T13:00:00Z")
    rows = [json.loads(l) for l in twice.splitlines()]
    assert [r["at"] for r in rows] == ["2026-11-29T10:00:00Z", "2026-11-29T13:00:00Z"] and all(r["repeat"] for r in rows)
    other = "Q0007 PEERED (reproduced, re-derived)"                # any other line is still written once
    assert IN.notices_after(IN.notices_after("", [other], "a"), [other], "b").count(other) == 1
    cards = {"Q0006": {"seat_code": "fam2-v1-high-01", "history": [{"status": "AT_BANKING", "note": "x"}]}}
    banking = {"V1": {"code": "fam1-v1-unset-04", "branch": "sm/banking"}}
    heard = LS.notices_for(rows, cards, "fam1-v1-unset-04", banking, set())
    assert len(heard) == 2 and all("exits 0 when it ran" in t for t in heard.values()), heard


def test_the_rule_is_written_where_the_seats_read_it():
    for rel in ("queue/README.md", "scripts/queue/banking.py", "docs/roles/BANKING.md"):
        text = (ROOT / rel).read_text(encoding="utf-8")
        assert "exits 0 when it ran and printed its decisive lines" in text, rel
