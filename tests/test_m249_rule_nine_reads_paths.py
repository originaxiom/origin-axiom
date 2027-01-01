"""Main's M249: rule 9 of the point-debt gate takes a row as citing an audit-room draft by a path that begins at the room and goes
into it, not by the five letters audit/ anywhere in the row (the builder's answer of 2027-01-01, relays/advisor_2027-01-01_rule_nine/
THE_ANSWER.md). The false cases and the true ones, the two forms still not caught, the gate end to end on planted rows, and the
measurement on the register as it stood when the rule was narrowed, so that the pattern cannot be widened or narrowed again without
the rows that fall out being seen."""
import importlib.util, os, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
CHECKER = ROOT / "scripts" / "checks" / "point_debt.py"
REGISTER = ROOT / "docs" / "POINT_REGISTER.md"
TODAYS_HEAD = "30436196c"          # main's head when the rule was narrowed (M249); the register there is the measurement's
OPEN = ("QUEUED", "LEAD", "OWNER")


def _mod():
    spec = importlib.util.spec_from_file_location("point_debt_m249", CHECKER)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def _run(text, tmp_path, today):
    f = tmp_path / "POINT_REGISTER.md"; f.write_text(text, encoding="utf-8")
    env = dict(os.environ, OA_POINT_REGISTER=str(f), OA_POINT_TODAY=today)
    return subprocess.run([sys.executable, str(CHECKER)], capture_output=True, text=True, env=env)


NOT_A_DRAFT = {
    "a folder whose name ends in the word": "frontier/B1640_the_frame_audit/FINDINGS.md",
    "the word as a subject": "V3, which of the 249 places in audit/ that the pages name carry something",
    "the builder's own page": "the seat's page relays/advisor_2026-11-10_audit/REAUDIT_8_2026-12-27.md",
}
A_DRAFT = {
    "a folder of drafts": "the drafts in audit/drafts/leads_reeval/ (the seat's)",
    "a file in brackets": "its probe (audit/q.py) and its output",
    "a path in code marks": "`audit/physical_digest/mask_min.py`",
}
STILL_NOT_CAUGHT = {                                       # named, so that nobody takes the rule for wider than it is
    "a path built some other way": "the room's drafts/p555, the design note",
    "a link written from a folder": "see ../audit/drafts/p555/DESIGN_NOTE.md",
}


def test_m249_what_is_a_draft_and_what_is_not():
    m = _mod()
    for name, text in NOT_A_DRAFT.items():
        assert "audit/" in text and not m.cites_a_draft(text), name          # the letters are there, and no draft
    for name, text in A_DRAFT.items():
        assert m.cites_a_draft(text), name
    for name, text in STILL_NOT_CAUGHT.items():
        assert not m.cites_a_draft(text), f"{name}: caught now; move it to A_DRAFT and say so in the rule"


def test_m249_the_gate_end_to_end_on_planted_rows(tmp_path):
    text = REGISTER.read_text(encoding="utf-8")
    base = next(l for l in text.splitlines() if l.startswith("| P-") and "| QUEUED |" in l and "audit/" not in l)
    pid = base.split(" | ")[0].strip("| ").strip()
    def with_where(extra):
        cells = base.split(" | "); cells[5] = cells[5] + " (" + extra + ")"
        return _run(text.replace(base, " | ".join(cells)), tmp_path, "2027-06-01").stdout
    nine = lambda out: [x for x in out.splitlines() if x.strip().startswith("FAIL " + pid + ":") and "rule 9" in x]
    for name, extra in NOT_A_DRAFT.items():
        assert not nine(with_where(extra)), name
    for name, extra in A_DRAFT.items():
        assert nine(with_where(extra)), name


def test_m249_the_measurement_as_it_stood_when_the_rule_was_narrowed():
    """Of the register at main's head of that day: 25 open rows had the letters, 24 a path into the room; only P-757 left, and
    every open row the path catches had the letters too. A change of the pattern changes these, and this test says which rows."""
    m = _mod()
    got = subprocess.run(["git", "-C", str(ROOT), "show", f"{TODAYS_HEAD}:docs/POINT_REGISTER.md"], capture_output=True, text=True)
    assert got.returncode == 0, f"the register at {TODAYS_HEAD} cannot be read (a shallow clone?): {got.stderr[:200]}"
    rows, _ = m.parse(got.stdout)
    opened = [(pid, cells) for pid, cells in rows if len(cells) == 6 and cells[3] in OPEN]
    letters = {pid for pid, c in opened if "audit/" in c[2] + c[4]}
    paths = {pid for pid, c in opened if m.cites_a_draft(c[2] + " " + c[4])}
    assert (len(opened), len(letters), len(paths)) == (304, 25, 24), (len(opened), len(letters), len(paths))
    assert letters - paths == {"P-757"}, sorted(letters - paths)
    assert paths <= letters, sorted(paths - letters)
    for pid, c in opened:
        if pid in paths:
            assert all(p.startswith("audit/") for p in m.AUDIT_DRAFT.findall(c[2] + " " + c[4])), pid
