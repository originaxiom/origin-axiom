"""2026-12-26 (main's M176; register row P-885): rows held by a stamp for a review that is over (scripts/checks/spent_stamps.py)."""
import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


S, G = _load("spent_stamps_under_test", "scripts/checks/spent_stamps.py"), _load("gates_for_spent_stamps", "scripts/gates/gates.py")
POINT = "| P-%03d | 2026-11-01 | CE | a point | %s | Q5 [DEBT] %s | 2026-11-01 |"


def _root(tmp_path, *points):
    for rel, text in (("docs/POINT_REGISTER.md", "\n".join(points)), ("docs/RELAY_LEDGER.md", ""), ("docs/progress/REVIEWS.md", "# Review 98 (2026-12-22)\n\ntext\n\n# Review 99 (2026-12-24)\n\ntext\n")):
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text(text + "\n")
    return tmp_path


def test_the_gate_refuses_one_more_row_held_for_a_review_that_is_over(tmp_path):
    held = POINT % (1, "QUEUED", "ESCALATED(2026-12-22: next: triaged at Review 98)")
    root = _root(tmp_path, held)
    ok, said = G.gate_spent_stamps(root, {"point": 1, "relay": 0})
    assert ok is True and "on 2027-01-13 1 of them have no stamp left" in said
    _root(tmp_path, held, POINT % (2, "QUEUED", "ESCALATED(2026-12-26: next: Review 99)"))
    ok, said = G.gate_spent_stamps(root, {"point": 1, "relay": 0})
    assert ok is False and "above the ceiling of 1" in said and "P-002" in said


def test_what_is_not_spent():
    rows = [POINT % (1, "QUEUED", "ESCALATED(2026-12-22: next: Review 98) ESCALATED(2026-12-25: next: Review 102)"),    # stamped anew for one to come
            POINT % (2, "DONE", "ESCALATED(2026-12-22: next: Review 98)"), POINT % (3, "QUEUED", "ESCALATED(2026-12-22: next: its first step)"), POINT % (4, "LEAD", "nothing")]
    assert S.spent("\n".join(rows), "point", 100) == []
    assert S.spent(rows[0], "point", 102) == [("P-001", 102, "2026-12-25")]


def test_the_record_stands_at_its_ceiling_or_below():
    bad, said, found = S.report()
    assert bad == [], bad
    for name, n in S.CEILING.items():
        assert len(found[name]) <= n


def test_relay_debt_asks_for_a_stamp_and_not_for_its_day():
    """the fault that this page names; when relay-debt reads the day, this goes and the sentence with it"""
    src = (ROOT / "scripts/checks/relay_debt.py").read_text(encoding="utf-8")
    assert "escalated = bool(ESCALATED_RE.search(note))" in src
