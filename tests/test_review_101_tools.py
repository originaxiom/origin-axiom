"""Review 101's faults in the tools (R101-1 to R101-9; main's M184, 2026-12-26; register row P-885): one test for each, red before its mend."""
import datetime
import importlib.util
import json
import pathlib
import re
import subprocess
import sys
import types

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True


def _load(rel):
    spec = importlib.util.spec_from_file_location("r101_" + pathlib.Path(rel).stem, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str((ROOT / rel).parent))
    spec.loader.exec_module(m)
    return m


# ---- R101-1: a lane is asked by its branch
def test_a_branch_grows_old_by_its_commits_whatever_its_items_are():
    H = _load("scripts/checks/harvest_debt.py")
    today = datetime.date(2026, 12, 26)
    at = lambda days: int(datetime.datetime(2026, 12, 26, 12).timestamp()) - days * 86400
    assert H.branch_age([(at(3), ["notes/a.txt"]), (at(25), ["any/where.bin"])], today) == (2, 25)
    assert H.branch_age([], today) == (0, 0)
    assert H.branch_age([(at(40), []), (at(2), ["a.md"])], today) == (1, 2)                  # a clean merge changes no file and does not wait


def test_the_run_ages_a_lane_with_no_index_and_no_bank(monkeypatch):
    H = _load("scripts/checks/harvest_debt.py")
    rep = H.run()
    bare = [k for k, s in rep["seats"].items() if "skipped" not in s and not s["index_size"] and not next(x for x in H.SEATS if x["key"] == k).get("bank")]
    assert len(bare) >= 9 and not [a for k in bare for a in rep["seats"][k]["aged"] if a.startswith("branch:")]
    seat = next(x for x in H.SEATS if x["key"] == "agy")
    ref = H._resolve_branch(seat["remotes"][0], seat["branch"])
    back = H._git("rev-parse", ref + "~3")[1].strip()                       # the pin three commits back: they are of October
    monkeypatch.setenv("OA_HARVEST_PIN_OVERRIDE", "agy=" + back[:9])
    rep = H.run()
    assert any(a.startswith("branch: ") and "past the pin" in a for a in rep["seats"]["agy"]["aged"]) and rep["summary"]["aged"] >= 1


# ---- R101-2: a review entered is one thing in both places, and the mark is a line
def test_a_heading_with_a_dash_is_a_review_entered_and_an_open_one_is_not():
    D, G = _load("scripts/review/documents.py"), _load("scripts/gates/gates.py")
    page = "## Review 7 — 2026-01-02 (a review)\n\nanchor-commit: `aaaaaaa`\n\n## Review 8 (entered 2026-02-02; B8)\n\nanchor-commit: `bbbbbbb`\n\n## Review 9 (opened 2026-03-02)\n\ntext\n"
    assert [(n, day) for n, day, _ in D.entered(page)] == [(7, "2026-01-02"), (8, "2026-02-02")] and len(G.review_anchors(page)) == 2


def test_a_sentence_about_the_frozen_mark_takes_no_page_off_the_list(tmp_path):
    D = _load("scripts/review/documents.py")
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "SPEAKS.md").write_text("# A page\n\nA page is marked `<!-- doc-currency: frozen -->` when it is finished.\n")
    (tmp_path / "docs" / "MARKED.md").write_text("# A page\n\n<!-- doc-currency: frozen -->\n")
    assert D.in_no_room(tmp_path) == ["docs/SPEAKS.md"]


# ---- R101-3: the sweep reads the tags and says what it does not read
def test_the_sweep_reads_a_branch_that_lives_on_as_a_tag_alone(tmp_path, monkeypatch, capsys):
    A = _load("scripts/checks/absence_sweep.py")
    git = lambda *a: subprocess.run(["git", "-C", str(tmp_path), "-c", "user.name=t", "-c", "user.email=t@t", *a], check=True, capture_output=True, text=True).stdout
    git("init", "-q", "-b", "main"); (tmp_path / "a.txt").write_text("one\n"); git("add", "-A"); git("commit", "-qm", "a")
    git("checkout", "-qb", "seat"); (tmp_path / "b.txt").write_text("the weary heron\n"); git("add", "-A"); git("commit", "-qm", "b")
    git("tag", "-a", "archive/seat", "-m", "kept"); git("checkout", "-q", "main"); git("branch", "-qD", "seat")
    monkeypatch.setattr(A, "ROOT", tmp_path)
    r = A.sweep("weary heron")
    assert [h["head"] for h in r["heads"] if h["content"]] == ["archive/seat"] and A.present(r)
    A.render(A.sweep("no such words"))
    said = capsys.readouterr().out
    assert "and tag" in said and "the text of a deleted file is not read" in said


# ---- R101-4: more than six zero modes are counted
def test_more_zero_modes_than_were_asked_for_are_asked_for_again(monkeypatch):
    np = pytest.importorskip("numpy")
    Z = _load("scripts/waves/zero_modes.py")
    h = np.diag([1e-12] * 9 + [1.0] * 31).astype(complex)
    monkeypatch.setattr(Z, "Problem", lambda *a: types.SimpleNamespace(gram=lambda: h, terms=lambda x: x))
    monkeypatch.setattr(Z, "setting", lambda *a: (0, None))
    assert int((Z.singular({"a": [[1]]}) < Z.FLOOR).sum()) == 9
    w, found = Z.waves({"a": [[1]]})
    assert len(found) == 9 and w[-1] >= Z.FLOOR
    allzero = np.zeros((5, 5), complex)
    monkeypatch.setattr(Z, "Problem", lambda *a: types.SimpleNamespace(gram=lambda: allzero, terms=lambda x: x))
    assert len(Z.singular({"a": [[1]]}, count=2)) == 5                       # and it stops where there is no more


# ---- R101-5: a basis is looked up wherever a joint is called earned, and two for one is marked
def test_a_shared_joint_and_one_at_one_point_need_a_basis_that_exists():
    S = _load("scripts/checks/inputs_scoreboard.py")
    d, reg, lm = S.load()
    assert S.validate(d, reg, lm) == []
    kind = sorted(S.EARNED_TYPES)[0]
    for place in ("shared", "point"):
        c = json.loads(json.dumps(d))
        j = c["shared_block"][0] if place == "shared" else c["frames"]["C"]["at_one_point"]["joints"][0]
        j["type"], j["basis"] = kind, "nowhere"
        assert any(j["id"] in b and "names no existing" in b for b in S.validate(c, reg, lm)), place


def test_two_out_and_one_in_is_marked():
    S = _load("scripts/checks/inputs_scoreboard.py")
    fr = {"counts": [{"choices": 3, "numbers": 0}, {"choices": 2, "numbers": 0, "out": ["E01", "E02"], "in": {"E09": "x"}}, {"choices": 1, "numbers": 0, "out": ["E09"]}]}
    assert S._course(fr) == "3 and 0, then 2 and 0 (2 out, 1 in), now 1 and 0"


# ---- R101-6: the register goes on after P-999
def test_a_row_past_nine_hundred_and_ninety_nine_is_read():
    P = _load("scripts/checks/point_debt.py")
    line = "| P-1000 | 2027-01-01 | MA | a point | QUEUED | [LEAD] Q1: x | 2027-01-01 |"
    assert [r[0] for r in P.parse(line)[0]] == ["P-1000"]


# ---- R101-7: a card's number is read whole, and "as expected" is an answer
def test_a_cards_number_is_not_cut_and_expected_is_an_answer():
    A = _load("scripts/checks/asked_and_in.py")
    unit = "asked" + " x" * ((A.NEAR - 3) // 2) + " M134 of agy-exp"
    assert unit[: len("asked") + A.NEAR].endswith(("M1", "M13", "M", "M134"[:2])) and [c for c, *_ in A.asked(unit)] == [134]
    for title, none in (("M157, WHAT IT EXPECTS AND HAS BY HAND, BEFORE ANY CODE", True), ("M94, THREE QUESTIONS, KEPT BACK BY HASHES", True), ("M12, THE EXPECTATIONS COMMITTED", True),
                        ("M134, THE READING OF B2097: AS EXPECTED", False), ("M93, THE DOOR KEPT BACK, OPENED", False)):
        assert bool(A.NO_ANSWER.search(title)) is none, title


# ---- R101-8: the small ones
def test_a_test_that_names_a_changed_page_is_picked():
    L = _load("scripts/landing_tests.py")
    data = {"tests": {"tests/test_a.py": {"sha": "1", "reads": ["x.py"], "lists": [], "git": []}}}
    page = {"docs/A_PAGE.md": "M"}
    assert L.pick(page, data, ["tests/test_a.py"], lambda t: "1", text_of=lambda t: 'read("docs/A_PAGE.md")') == {"tests/test_a.py": "names docs/A_PAGE.md"}
    assert L.pick(page, data, ["tests/test_a.py"], lambda t: "1", text_of=lambda t: "nothing") == {}


def test_an_effect_that_names_no_code_is_refused():
    F = _load("tests/test_card_form.py")
    good = next(v for v in vars(F).values() if isinstance(v, str) and "- effect: " in v and "- touches: " in v)
    line = re.search(r"(?m)^- effect: .*$", good).group(0)
    said = F.CF.form_problems(good.replace(line, line.split(" — ")[0] + " — it makes things clearer")) if " — " in line else None
    row = F.CF.form_problems(good.replace(line, line.split(" — ")[0] + " — THE_CHAIN_STATUS row 1, among thirteen orders"))
    assert not any("names no code, arc or row" in s for s in row)                      # Q0110's way of naming it
    assert said and any("names no code, arc or row" in s for s in said) and not any("names no code, arc or row" in s for s in F.CF.form_problems(good))
    assert not any("names no code, arc or row" in s for s in F.CF.form_problems(good.replace(line, line.split(" — ")[0] + " — it makes things clearer"), rule4=False))   # one filed before


def test_the_gate_shows_a_declared_debt_when_it_is_green(monkeypatch):
    G, D = _load("scripts/gates/gates.py"), _load("scripts/checks/doc_currency.py")
    said = "  doc-currency: 1 DECLARED DEBTS (visible, never silent) --\n    docs/A.md: B10 vs B2000 (lag 5 existing arcs) -- why\n  doc-currency: ok\n"
    monkeypatch.setattr(subprocess, "run", lambda *a, **k: types.SimpleNamespace(returncode=0, stdout=said, stderr=""))
    assert G.gate_doc_currency() == (True, "ok; 1 declared debt(s): docs/A.md")
    # what the two loops of test_doc_currency_gate.py ask, on a table that is not empty: the page is living, and the day is a day
    ok = lambda table: all(rel in D.LIVING and re.fullmatch(r"\d{4}-\d\d-\d\d", when) and why.strip() for rel, (why, when) in table.items())
    page = sorted(D.LIVING)[0]
    assert ok({page: ("owed", "2026-12-26")}) and not ok({page: ("owed", "soon")}) and not ok({"docs/NOT_LIVING.md": ("owed", "2026-12-26")})


# ---- R101-9: the template
def test_the_template_has_the_reader_who_is_asked_to_break_it():
    t = " ".join((ROOT / "docs" / "progress" / "REVIEW_TEMPLATE.md").read_text(encoding="utf-8").split())
    assert "*break it.*" in t and "read by two who do not know of each other" in t
    assert all(x in t for x in ("`fresh-clone:`", "`sample seed:`", "`gate controls:`")) and "both remotes" not in t
