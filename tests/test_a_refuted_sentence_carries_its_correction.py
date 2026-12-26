"""2026-12-26 (main's M176): where a page still holds a sentence that a later arc refuted, a dated correction that names the arc stands right after it.
The sentences are those that the reading of the documents for Review 100 found false; the list may grow and a line may leave it only with its sentence."""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
R, M, F, V, L = "docs/THEOREM_REGISTRY.md", "docs/LAW_MAP.md", "docs/THE_FRAMEWORK.md", "docs/THE_SM_VERDICT.md", "docs/THE_LADDER.md"
HELD = [
    (R, "which **restricts to c**", "B1248"), (R, "amphichirality (all 14)", "B1235"), (R, "THE SELECTOR SPLITS INTO THREE REGIMES**", "B1248"),
    (R, "no term made at a place parts the forces that such a field leaves", "B2087"),
    (M, "**SCOPE NOW UNCONDITIONAL (B960)", "B1100"), (M, "48 = 2O → E₇", "B997"), (M, "no longer conditional on an inferred definition.**", "B1859"),
    (M, "are ONE number", "E72"), (M, "**B963 proves they COMPETE**", "B1017"), (M, "all five algebraic coupling types induce the SAME abstract module", "B533"),
    (M, "CS = 0 ⟺ amphichiral (B303)", "B1226"), (M, "with a field of forms six and more (B2078)", "B2087"), (M, "children keep golden traces in their abelian towers", "B437"),
    (F, "blindness to k is EQUIVALENT to its\namphichirality** (B1012)", "B1226"), (F, "≈4.3 bits (log₂20)", "B1112"), (F, "**THE LOCATION THEOREM. One theorem, four languages", "B1105"),
    (V, "> **No centralizer construction on this object", "B1100"), (V, "**One resource; using it for either purpose spends it.**", "B1017"),
    (V, "unique metallic grammar whose own-conductor shadow is a McKay group.", "B1859"), (L, "its class-choice priced", "B1112"),
]


def bare(text, phrase, arc):
    """the places where the phrase stands without a dated correction that names the arc right after it"""
    return [m.start() for m in re.finditer(re.escape(phrase), text) if not re.match(r"\s*\*\[\d{4}-\d{2}-\d{2}: [^\]]*\b%s\b" % arc, text[m.end():m.end() + 700])]


def test_each_refuted_sentence_has_its_correction_beside_it():
    texts = {f: (ROOT / f).read_text(encoding="utf-8") for f in {f for f, _, _ in HELD}}
    assert [(f, p) for f, p, a in HELD if bare(texts[f], p, a)] == []
    assert [(f, p) for f, p, _ in HELD if p not in texts[f]] == [], "a sentence that is gone leaves the list"


def test_the_check_can_fail():
    assert bare("one resource. Next", "one resource.", "B1017") == [0]
    assert bare("one resource. *[2026-12-26: retracted by B1018]*", "one resource.", "B1017") == [0]
    assert bare("one resource. *[2026-12-26: retracted by B1017]*", "one resource.", "B1017") == []


def test_the_retracted_section_says_so():
    t = (ROOT / R).read_text(encoding="utf-8")
    assert "> **RETRACTED** (B519" in t.split("## B519 RE-MINING VERDICT")[1][:200]
