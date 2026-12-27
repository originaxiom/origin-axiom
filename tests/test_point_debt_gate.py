"""The point-debt gate (2026-10-13, the owner: "we clarify the picture, but fail to address all the points we made").
Pins: FLOOR equals the register's row count (adding points raises it in the same commit); STALE_DAYS = 21; the real
register passes today; and the failure paths -- a deleted point, a row without a disposition, a DONE row naming nothing
that exists, an undefined slot, a stale QUEUED row, and its escalation -- each fire on a planted copy."""
import datetime
import importlib.util
import os
import pathlib
import re
import subprocess
import sys
from gate_carries import WORD, carries

ROOT = pathlib.Path(__file__).resolve().parents[1]
CHECKER = ROOT / "scripts" / "checks" / "point_debt.py"
REGISTER = ROOT / "docs" / "POINT_REGISTER.md"


def _mod():
    spec = importlib.util.spec_from_file_location("point_debt", CHECKER)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _run(text, tmp_path, today=None):
    f = tmp_path / "POINT_REGISTER.md"
    f.write_text(text, encoding="utf-8")
    env = dict(os.environ, OA_POINT_REGISTER=str(f))
    if today:
        env["OA_POINT_TODAY"] = today
    return subprocess.run([sys.executable, str(CHECKER)], capture_output=True, text=True, env=env)


def test_floor_and_stale_days():
    m = _mod()
    rows, _ = m.parse(REGISTER.read_text(encoding="utf-8"))
    assert m.FLOOR == len(rows), "a point was added or removed: set FLOOR to the register's row count"
    assert m.STALE_DAYS == 21


def test_the_real_register_passes_and_the_gate_is_registered():
    sys.path.insert(0, str(ROOT / "scripts" / "gates"))
    import gates
    assert "point-debt" in gates.GATES
    r = subprocess.run([sys.executable, str(CHECKER)], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout


def test_the_gate_fails_on_a_deleted_point(tmp_path):
    text = REGISTER.read_text(encoding="utf-8")
    lines = [l for l in text.splitlines() if not l.startswith("| P-002 |")]
    r = _run("\n".join(lines) + "\n", tmp_path)
    assert r.returncode == 1 and "deleted" in r.stdout
    carries("point-debt", "_debt_checker", (1, WORD))                 # and the gate itself says so (P-808)


def test_planted_defects_each_fire(tmp_path):
    text = REGISTER.read_text(encoding="utf-8")
    first_done = next(l for l in text.splitlines() if l.startswith("| P-001 |"))
    first_q = next(l for l in text.splitlines() if l.startswith("| P-") and "| QUEUED |" in l)
    cases = {
        "disposition": text.replace(first_done, first_done.replace("| DONE |", "| MAYBE |")),
        "does not exist": text.replace(first_done, first_done.replace("| DONE |", "| DONE |").replace("B1640 cell A;", "docs/NO_SUCH_FILE.md;")),
        "not defined": text.replace(first_q, first_q.replace("| QUEUED | ", "| QUEUED | Q99 ", 1)),
    }
    for needle, planted in cases.items():
        r = _run(planted, tmp_path)
        assert r.returncode == 1 and needle in r.stdout, (needle, r.stdout)


def test_a_stale_queued_point_fails_and_escalation_clears_it(tmp_path):
    text = REGISTER.read_text(encoding="utf-8")
    # CHANGED 2026-11-27 (S306p, Review 89): the date was fixed, 2026-10-13 + 60 days, and the test needed some row to be
    # stale then; once the register's escalations reached past it, no row was, and the test failed for the register being
    # kept, not for the gate. It is now 60 days after the register's latest date, when some row is always stale.
    # The line as it stood: far = (datetime.date(2026, 10, 13) + datetime.timedelta(days=60)).isoformat()
    latest = max(datetime.date.fromisoformat(d) for d in re.findall(r"\b(20\d\d-\d\d-\d\d)\b", text))
    far = (latest + datetime.timedelta(days=60)).isoformat()
    r = _run(text, tmp_path, today=far)
    assert r.returncode == 1 and "without ESCALATED" in r.stdout
    # CHANGED 2026-11-27 (S306p): the row is one the run above names as stale. It was the first queued debt of the
    # register, which fails at `far` only while it has no fresh escalation: P-057 was escalated on 2026-11-27, and the
    # test failed on main for its choice of row, not for the gate
    stale = set(re.findall(r"(P-\d+): QUEUED DEBT unmoved \S+ days \(> \d+\) without ESCALATED", r.stdout))
    q = next(l for l in text.splitlines() if l.startswith("| P-") and "| QUEUED |" in l and "[DEBT]" in l
             and l.split("|")[1].strip() in stale)
    pid = q.split("|")[1].strip()
    escalated = text.replace(q, q.replace("| QUEUED | ", f"| QUEUED | ESCALATED({far}: next action named) "))
    r2 = _run(escalated, tmp_path, today=far)
    assert pid + ":" not in r2.stdout and pid + ":" in r.stdout


def test_typing_rule_6(tmp_path):
    """the owner, 2026-11-03 (P-587): every open row typed; only debts age; every open debt ranked, the ranking only debts"""
    text = REGISTER.read_text(encoding="utf-8")
    lines = text.splitlines()
    lead = next(l for l in lines if l.startswith("| P-") and "| QUEUED |" in l and "[LEAD]" in l)
    debt = next(l for l in lines if l.startswith("| P-") and "| QUEUED |" in l and "[DEBT]" in l)
    lead_id, debt_id = lead.split("|")[1].strip(), debt.split("|")[1].strip()
    # an untyped open row fails
    r = _run(text.replace(lead, lead.replace("[LEAD]", "")), tmp_path)
    assert r.returncode == 1 and "untyped" in r.stdout
    # a lead does not age: sixty days on, no lead row is reported stale
    far = (datetime.date(2026, 11, 3) + datetime.timedelta(days=60)).isoformat()
    r = _run(text, tmp_path, today=far)
    assert lead_id + ": QUEUED DEBT unmoved" not in r.stdout and lead_id + ":" not in r.stdout
    # a debt missing from the ranked list fails, and a ranked id that is not an open debt fails
    rank_line = next(l for l in lines if l.lstrip().split(" ")[0].rstrip(".").isdigit() and debt_id in l.split("—")[0])
    r = _run(text.replace(rank_line + "\n", ""), tmp_path)
    assert r.returncode == 1 and debt_id + ": an open DEBT missing from the ranked list" in r.stdout
    r = _run(text.replace(rank_line, rank_line.replace(debt_id, lead_id, 1)), tmp_path)
    assert r.returncode == 1 and "which is not an open DEBT row" in r.stdout



def test_the_brainstorm_rules_fire_on_planted_copies(tmp_path):
    """P-659 (the owner's ruling, 2026-11-04): rule 7 (direction leads age after the phase-in), rule 8 (a host cannot
    close over an open child), rule 9 (audit-room drafts land or are declined); and the owner line is printed"""
    text = REGISTER.read_text(encoding="utf-8")
    # until 2026-12-26 today="2026-11-05" here and below: on the living register, seen from a day before its stamps, rule 10 fires (R102-5)
    r = _run(text, tmp_path)
    assert r.returncode == 0 and "owner calls open" in r.stdout, r.stdout
    # mended 2026-11-24 (the register wall's batch): this read the LIVE register at 2026-11-26, the day the brainstorm rows aged out;
    # clearing them (declined, escalated, paid) made that date quiet.  A date far ahead keeps the test about the rules, not the day.
    late = _run(text, tmp_path, today="2027-06-01")
    assert "rule 7, M1" in late.stdout, late.stdout[:600]
    umb = next(l for l in text.splitlines() if l.startswith("| P-629 |"))
    planted = text.replace(umb, umb.replace("| QUEUED |", "| DONE |", 1))
    r8 = _run(planted, tmp_path)
    assert r8.returncode == 1 and "rule 8" in r8.stdout, r8.stdout[:600]
    # CHANGED 2026-11-27 (S306p, Review 89): rule 9 was tested on the live register's open rows that cite an audit/ draft
    # without a DRAFT-DECLINED; once every such row was landed or declined (P-326 and P-589 on 2026-11-27) none was left,
    # and the test failed for the register being kept. The row is now planted: an open row given an audit/ citation.
    # The lines as they stood: `one = next(l for l in ... if ... "audit/" in l and "| QUEUED |" in l and "DRAFT-DECLINED"
    # not in l)`, and "rule 9, M6" asserted in the live register's late run.
    base = next(l for l in text.splitlines() if l.startswith("| P-") and "| QUEUED |" in l and "audit/" not in l)
    bc = base.split(" | ")
    bc[5] = bc[5] + " (audit/drafts/planted_by_the_test/)"
    one = " | ".join(bc)
    text = text.replace(base, one)
    late = _run(text, tmp_path, today="2027-06-01")
    assert "rule 9, M6" in late.stdout, late.stdout[:600]
    pid = one.split(" | ")[0].strip("| ").strip()
    cells = one.split(" | ")
    cells[5] = cells[5] + " DRAFT-DECLINED(2026-11-20: planted)"
    marked = text.replace(one, " | ".join(cells))
    before = [x for x in late.stdout.splitlines() if x.strip().startswith("FAIL " + pid + ":") and "rule 9" in x]
    after = _run(marked, tmp_path, today="2027-06-01")
    assert before, "the planted row did not fail rule 9 to begin with"
    assert not [x for x in after.stdout.splitlines() if x.strip().startswith("FAIL " + pid + ":") and "rule 9" in x], \
        "a DRAFT-DECLINED row still fails rule 9"


def test_an_arc_on_a_seats_branch_is_not_asked_for_on_main(tmp_path):
    """2026-12-26 (P-384): a DONE row may name agy:B1761, an arc of the agy lane's branch; B1761 alone has to be here"""
    text = REGISTER.read_text(encoding="utf-8")
    done = next(l for l in text.splitlines() if l.startswith("| P-") and "| DONE |" in l)
    r = _run(text.replace(done, done.replace("| DONE | ", "| DONE | (agy:B9997) ", 1)), tmp_path)
    assert "B9997" not in r.stdout
    r = _run(text.replace(done, done.replace("| DONE | ", "| DONE | (B9997) ", 1)), tmp_path)
    assert r.returncode == 1 and "DONE names B9997, no frontier directory" in r.stdout
