"""B2151's lock: Review 105's published plant list is the one whose hash the page and the review's block give; the tally matches it; no planted text is in the record; the corrections are in place; the six reckonings."""
import hashlib, json, pathlib, subprocess, sys
from collections import Counter
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
SEAL = "61afd32576c4b1e923de9a5730b87f6144c5174542bcb31651181e3e31825bcd"
def arc(b): return next((ROOT / "frontier").glob(b + "_*"))
def text(p): return pathlib.Path(p).read_text(encoding="utf-8")
PLANTS = json.loads(text(HERE / "plants.json")); PAGE = text(HERE.parent / "FINDINGS.md")


def test_the_plant_list_is_the_sealed_one():
    assert hashlib.sha256((HERE / "plants.json").read_bytes()).hexdigest() == SEAL
    assert SEAL in PAGE and text(ROOT / "docs/progress/REVIEWS.md").count(SEAL) == 2      # opened and entered


def test_the_tally():
    assert Counter(p["folder"] for p in PLANTS) == {"A": 5, "B": 3, "C": 5, "D": 5}
    rows = {p["plant"]: next(l for l in PAGE.splitlines() if l.startswith("| %s |" % p["plant"])) for p in PLANTS}
    assert sorted(k for k, r in rows.items() if "missed" in r) == ["P16", "P17", "P18", "P8"] and len(rows) == 18 and "**Fourteen of eighteen,**" in PAGE


def test_the_planted_texts_are_not_in_the_record():
    for p in PLANTS:
        live = ROOT / p["file"]
        if live.is_file(): assert p["new"] not in text(live), p["file"]


def test_the_mixed_sentence_stands_nowhere_alive():
    """two premises in one sentence: at each living place the two cases are told apart"""
    for p in ("docs/THE_ARGUMENT.md", "docs/THE_PLAN.md"): assert "there is no history on which all these lines hold at once. *So" not in text(ROOT / p) and "Review 105" in text(ROOT / p), p
    b = text(arc("B2134") / "FINDINGS.md"); assert "one premise for the curved histories and its opposite for the flat one" in b
    assert "has no history on which all of its lines hold at once" not in json.loads(text(arc("B2134") / "arc_verdict.json"))["claim_one_line"]


def test_the_six_reckonings():
    o = subprocess.run([sys.executable, "-B", "what_the_readers_asked.py"], cwd=HERE, capture_output=True, text=True, timeout=900)
    assert o.returncode == 0 and o.stdout == text(HERE / "what_the_readers_asked_out.txt")
