"""The stale OPEN verdicts, third part (P-334, 2026-12-27): the long pages of August, labelled by what they established; and three whose sealed word leaves them open."""
import json
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
HEAD = "## The label of this arc, 2026-12-27 (P-334; the rule for mixed arcs in docs/PRACTICES.md)"
# arc: (the page with the sentence on which the label rests, the sentence)
TABLE = {
    'B1158': ('B1158', 'SCOPED (mandatory)'),
    'B1159': ('B1159', 'is NO, and the reasons are themselves'),
    'B1162': ('B1162', 'verified on our bench'),
    'B1164': ('B1164', 'is not among them.'),
    'B1166': ('B1182', 'THEOREM'),
    'B1167': ('B1180', 'separator retracted; orientation-blindness untouched'),
    'B1170': ('B1170', "The arena as the object's contribution"),
    'B1175': ('B1182', 'THEOREM'),
    'B1206': ('B1208', 'does not close'),
    'B1211': ('B1211', 'A GATE THAT READS A SELF-DECLARED FIELD IS ONLY AS GOOD AS THE DECLARATION.'),
    'B1212': ('B1212', 'This is a real result, not a non-answer.'),
    'B1214': ('B1214', '13 of 116'),
    'B1215': ('B1215', 'reproduces nothing is worse than no reproducer'),
    'B1216': ('B1216', 'Zero rows deleted.'),
    'B1217': ('B1217', 'evidence-contract gap'),
    'B1241': ('B1241', 'It does not earn anything.'),
    'B1243': ('B1243', 'The first design was wrong'),
}
FLOOR = {'B1155': 'INDETERMINATE', 'B1156': 'FLOOR', 'B1163': 'PARTIAL'}                         # the word that the arc's own grammar gave
arc = lambda a: next((ROOT / "frontier").glob(a + "_*"))
verdict = lambda a: json.loads((arc(a) / "arc_verdict.json").read_text(encoding="utf-8"))
page = lambda a: (arc(a) / "FINDINGS.md").read_text(encoding="utf-8")


def test_each_label_carries_both_halves_and_rests_on_a_sentence():
    for a, (by, q) in TABLE.items():
        assert q in page(by).split(HEAD)[0], (a, by)
        d, mine = verdict(a), page(a).split(HEAD); assert d["verdict"] == "PROVED" and len(mine) == 2, a
        tail = d["claim_one_line"].split("[LABELLED ANEW 2026-12-27")[1]
        for s in (tail, mine[1]): assert s.count("ESTABLISHED:") == 1 and s.count("UNSETTLED:") == 1, a


def test_three_stay_open_by_their_own_word():
    for a, w in FLOOR.items(): assert verdict(a)["verdict"] == "OPEN" and w in page(a) and "OPEN-BY-DESIGN(" in page(a), a


def test_the_reading_on_awareness_is_not_labelled_proved():
    assert verdict("B1169")["verdict"] == "OPEN" and "Its headline is a reading." in page("B1169")
    for a, s in (("B1183", "THE ONE-CLASS THEOREM"), ("B1184", "SPLIT-ANSWERED")): assert verdict(a)["verdict"] == "PROVED" and s.lower() in page(a).lower(), a


def test_the_sums_on_which_the_labels_rest():
    family = [(16, 1), (10, -2), (1, 4)]                                                                # B1158: 27 = 16 + 10 + 1
    assert sum(n * q for n, q in family) == 0 == sum(n * q ** 3 for n, q in family) == 2 * 1 + 1 * -2 and 16 * 1 ** 3 != 0
    assert (6 + 11 + 7) % 12 == 0 and (0 + 2 + 6 + 8 + 9 + 10) % 12 == 11 and (6 + 11 + 8) % 12       # B1217: the characters of the determinant frame, and one that fails
    pairs = lambda a: [(r, s) for r in range(0, 9, 2) for s in range(r, 9, 2) if (r + s - (3 - a)) % 12 == 0]
    assert pairs(7) == [(0, 8), (2, 6), (4, 4)] and pairs(11) == [(0, 4), (2, 2), (8, 8)]               # B1215 with its addendum: two and one are left when a pair of equals falls away
    assert {k for k in range(12) if k % 2 and k % 3} == {1, 5, 7, 11} and all(k * k % 12 == 1 for k in (1, 5, 7, 11))   # B1164: a group of four, and no root of 5 among its fields (12 ramifies at 2 and 3)
    assert 26 * 25 // 2 + 1 == 326 != 78                                                                # B1159: the commutant in the other string group


def test_the_carrier_admits_no_supercharge():
    """the paper's table names a script of B1162 for it; there was none until 2026-12-27"""
    import importlib.util
    np = pytest.importorskip("numpy"); p = arc("B1162") / "verification" / "no_supercharge.py"
    spec = importlib.util.spec_from_file_location("no_supercharge", p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    out, ok = m.main(say=lambda *_: None); assert ok and out["odd maps"] == (0, 0) and out["even maps"] == (6 * 6 + 6 * 6, 15 * 15)
    assert "python3 no_supercharge.py" in (p.parent / "reproduce.sh").read_text(encoding="utf-8")
    one = [np.array([[1]])]; assert m.commuting(one, one) == 1 and m.commuting(one, [np.array([[2]])]) == 0        # the solver finds a map where there is one, and none where there is none
