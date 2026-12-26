"""2026-12-25 (the author's ruling; register row P-885): the gate `documents-read` holds step 7 of the review's protocol, all documents read
room by room for Review 100 and every tenth after it, and old debts named at each review from 101 on; and `review-core` reads the review
entries under both forms of their heading."""
import importlib.util
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


D = _load("documents_under_test", "scripts/review/documents.py")
G = _load("gates_for_documents", "scripts/gates/gates.py")
REVIEWS = """# Review 81 (2026-11-13) — two readers

fresh-clone: PASS @ abcdef12
sample seed: abcdef00
gate controls: 40 registered

## Review 99 (opened 2026-12-24)

## Review 99 (entered 2026-12-24; B2060)

text

## Review 100 (opened 2026-12-25)

## Review 100 (entered 2026-12-25; B2077)

text
"""
R101 = "\n## Review 101 (opened 2027-01-02)\n\n## Review 101 (entered 2027-01-03; B3000)\n\ntext%s\n"


def _reading(n, word="current. It says what is.", rooms=None, skip=()):
    out = ["## The documents read for Review %d (2026-12-26)" % n, "", "- **held head:** `abcdef123`", "- **readers:** two who wrote none of it"]
    for room, docs in (rooms or D.ROOMS).items():
        out += ["", "### " + room, ""] + ["- `%s`: %s" % (d, word) for d in docs if d not in skip]
    return "\n".join(out + ["", "### In no room", "", "- 125 documents; listed, not read", ""])


@pytest.fixture
def record(tmp_path):
    for docs in D.ROOMS.values():
        for d in docs:
            p = tmp_path / d
            p.mkdir(parents=True, exist_ok=True) if d.endswith("/") else (p.parent.mkdir(parents=True, exist_ok=True), p.write_text("x\n"))
    (tmp_path / "docs/progress").mkdir(parents=True, exist_ok=True)

    def make(reviews=REVIEWS, readings=None):
        (tmp_path / D.REVIEWS).write_text(reviews, encoding="utf-8")
        if readings is not None:
            (tmp_path / D.READINGS).write_text(readings, encoding="utf-8")
        return tmp_path
    return make


def _all_debts():
    return "\n" + ", ".join(D._debts())


def test_the_gate_refuses_review_101_without_the_reading(record, monkeypatch):
    gate = G.GATES["documents-read"]
    monkeypatch.setattr(G, "ROOT", str(record()))
    ok, said = gate()
    assert ok is True and said.startswith("OWED")                              # it falls due now, and stops nothing until the next review
    monkeypatch.setattr(G, "ROOT", str(record(REVIEWS + R101 % _all_debts())))
    ok, said = gate()
    assert ok is False and "no reading of the documents for Review 100" in said
    monkeypatch.setattr(G, "ROOT", str(record(REVIEWS + R101 % _all_debts(), _reading(100))))
    assert gate()[0] is True
    (record() / "docs/RETRACTED_PHRASES.md").unlink()                                 # a document that is moved takes its room with it
    ok, said = gate()
    assert ok is False and "docs/RETRACTED_PHRASES.md" in said


def test_an_old_debt_is_named_at_each_review_from_101(record):
    debts = {"CLAIMS.md": ("why", "2026-08-09"), "docs/THEOREM_LEDGER.md": ("why", "2026-12-30")}
    root = record(REVIEWS + R101 % "", _reading(100))
    (said,) = D.problems(root, debts)
    assert "does not name the debt of CLAIMS.md, declared 2026-08-09" in said  # the young one is not asked for
    assert D.problems(record(REVIEWS + R101 % "\n- CLAIMS.md: still owed, by cc", _reading(100)), debts) == []
    assert D.problems(record(REVIEWS), debts) == []                            # nothing is asked of Review 100, entered before the rule


def test_the_page_of_the_readings_is_there_and_its_own_words_are_no_reading():
    text = (ROOT / D.READINGS).read_text(encoding="utf-8")
    assert text.startswith("# The documents read") and D.reading_problems(text.split("\n## ")[0], 100)


def test_a_reading_is_due_for_every_tenth_review():
    assert [D.due(n) for n in (57, 100, 101, 109, 110, 119, 120)] == [None, None, 100, 100, 110, 110, 120]


def test_the_tenth_review_brings_its_own_reading(record):
    more = "".join("\n## Review %d (entered 2027-02-%02d; B%d)\n\ntext%s\n" % (n, n - 100, 3000 + n, _all_debts()) for n in range(101, 111))
    assert any("no reading of the documents for Review 110" in p for p in D.problems(record(REVIEWS + more, _reading(100))))
    assert D.problems(record(REVIEWS + more, _reading(100) + "\n" + _reading(110))) == []


@pytest.mark.parametrize("text, says", [
    (_reading(100, skip=("docs/INDEX.md",)), "docs/INDEX.md has no line"),
    (_reading(100, word="fine"), "docs/LAW_MAP.md has no line with one of the words"),
    (_reading(100, word=""), "docs/LAW_MAP.md has no line"),
    (_reading(100).replace("### logs", "### the logs"), "the room logs is missing"),
    (_reading(100).replace("- **readers:** two who wrote none of it", "- **readers:** "), "no line **readers:**"),
    (_reading(100).replace("### In no room", "### Else"), "how many documents stand in no room"),
    (_reading(90), "no reading of the documents for Review 100"),
])
def test_a_reading_with_a_hole_is_refused(text, says):
    assert any(says in p for p in D.reading_problems(text, 100)), D.reading_problems(text, 100)


def test_the_empty_form_is_no_reading_and_the_rooms_are_where_they_say():
    r = subprocess.run([sys.executable, str(ROOT / "scripts/review/documents.py"), "--form", "100"], capture_output=True, text=True, cwd=ROOT)
    assert r.returncode == 0 and len(D.reading_problems(r.stdout, 100)) == sum(map(len, D.ROOMS.values())) + 1       # each document, and the readers
    assert D.missing() == []


# ------------------------------------------------------------------------------------------- the core lines
def test_the_core_lines_are_asked_of_an_entry_under_either_heading():
    assert G.review_core_missing(REVIEWS) == []                                # Reviews 82 to 100 are named as unseen
    entry = R101 % ""
    assert G.review_core_missing(REVIEWS + entry) == list(G.REVIEW_CORE_LINES + G.REVIEW_CORE_LINES_LATER[1])      # it said ok here: it was reading Review 81
    full = R101 % "\nfresh-clone: PASS @ abcdef12\nsample seed: abcdef00\ngate controls: 64 registered\n"
    assert G.review_core_missing(REVIEWS + full) == ["slow-lane:", "looks:"]   # 2026-12-26: from Review 101 on
    full += "slow-lane: OWED, last run 2026-12-04\nlooks: 0 new, 60 in all\n"
    assert G.review_core_missing(REVIEWS + full) == []
    assert G.review_core_missing(REVIEWS + full + "\n## Review 102 (opened 2027-01-09)\n") == []       # one that is open is not entered
