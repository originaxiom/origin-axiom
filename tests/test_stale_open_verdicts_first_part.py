"""The stale OPEN verdicts, first part (P-334, 2026-12-27): an arc is closed by a sentence that stands on the page of the arc which answered it."""
import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
HEAD = "## The question of this arc is answered, 2026-12-27 (P-334; main's reading of October, checked by the builder)"
# arc: (the verdict from this day, the arc that answered it, the sentence there)
TABLE = {
    'B78': ('NEGATIVE', 'B153', 'is not realized on any irreducible representation at n=5'),
    'B456': ('PROVED', 'B457', 'H0a, EARNED'),
    'B615': ('NEGATIVE', 'B633', 'the AMBIGUOUS dissolves'),
    'B616': ('NEGATIVE', 'B633', 'the AMBIGUOUS dissolves'),
    'B800': ('PROVED', 'B839', 'absorbs the entire non-3 denominator at every computed order'),
    'B845': ('PROVED', 'B878', 'described-but-not-found'),
    'B972': ('NEGATIVE', 'B978', 'CLOSED, REFUTED.'),
    'B1074': ('NEGATIVE', 'B1076', 'NO coset-invariant, value-bearing, mass-ratio-shaped residue exists.'),
    'B1130': ('NEGATIVE', 'B1133', 'SINGLE-END'),
    'B25': ('NEGATIVE', 'B47', 'S1 is conditional, not derived.'),
    'B38': ('NEGATIVE', 'B47', 'S1 is conditional, not derived.'),
    'B43': ('NEGATIVE', 'B47', 'S1 is conditional, not derived.'),
    'B44': ('NEGATIVE', 'B47', 'S1 is conditional, not derived.'),
    'B45': ('NEGATIVE', 'B47', 'S1 is conditional, not derived.'),
    'B171': ('PROVED', 'B172', 'gap is a genuine combination gap (interaction-born)'),
    'B1180': ('PROVED', 'B1186', 'is superseded by the definitional close'),
    'B1198': ('NEGATIVE', 'B1209', 'the bridge is closed.'),
}
arc = lambda a: next((ROOT / "frontier").glob(a + "_*"))
verdict = lambda a: json.loads((arc(a) / "arc_verdict.json").read_text(encoding="utf-8"))
page = lambda a: (arc(a) / "FINDINGS.md").read_text(encoding="utf-8")


def _stands(sentence, a):
    return sentence in page(a).replace("**", "")


def test_each_closing_rests_on_a_sentence_of_the_arc_that_answered():
    for a, (v, by, q) in TABLE.items():
        assert _stands(q, by), (a, by)
        assert page(a).count(HEAD) == 1 and q in page(a).split(HEAD)[1] and "*Not claimed:*" in page(a).split(HEAD)[1], a
        d = verdict(a); assert d["verdict"] == v and "[CLOSED 2026-12-27 (P-334): OPEN until this day, %s from it, by %s:" % (v, by) in d["claim_one_line"], a
    assert not _stands("H0a, REFUTED", "B457")                 # planted: another sentence is not found


def test_the_arc_that_answers_is_not_open_itself():
    for a, (_, by, _) in TABLE.items(): assert verdict(by)["verdict"] in ("PROVED", "NEGATIVE"), (a, by)


def test_what_was_sealed_open_stays_open():
    """a failed sealed gate is no stale verdict: B1666 asked again, and these two keep what their seals gave"""
    for a in ("B1664", "B1665"): assert verdict(a)["verdict"] == "OPEN" and "OPEN-BY-DESIGN(" in page(a) + json.dumps(verdict(a))


def test_the_frozen_catalogue_of_b456_is_the_one_that_was_frozen():
    d = json.loads((arc("B456") / "catalog_frozen.json").read_text(encoding="utf-8")); given = d.pop("sha256")
    h = lambda x: hashlib.sha256(json.dumps(x, sort_keys=True).encode()).hexdigest()
    assert h(d) == given and given in page("B456"); d["planted"] = 1; assert h(d) != given
