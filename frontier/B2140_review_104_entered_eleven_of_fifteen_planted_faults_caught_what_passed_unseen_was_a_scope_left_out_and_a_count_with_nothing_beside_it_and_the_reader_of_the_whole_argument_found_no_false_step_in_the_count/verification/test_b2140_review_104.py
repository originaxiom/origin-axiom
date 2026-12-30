"""B2140's lock: Review 104's published plant list is the one whose hash the page and the review's block give; the tally matches it; no planted text is in the record; the corrections are in place."""
import hashlib, json, pathlib, sys
from collections import Counter
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
SEAL = "614b4bcdfd4e0d74c63ef3a57dc395942e26eacc1e8ee1826133e7eb02d0382f"
def arc(b): return next((ROOT / "frontier").glob(b + "_*"))
def text(p): return pathlib.Path(p).read_text(encoding="utf-8")
PLANTS = json.loads(text(HERE / "plants.json"))["plants"]


def test_the_plant_list_is_the_sealed_one():
    assert hashlib.sha256((HERE / "plants.json").read_bytes()).hexdigest() == SEAL
    assert SEAL in text(HERE.parent / "FINDINGS.md") and text(ROOT / "docs/progress/REVIEWS.md").count(SEAL) == 2      # opened and entered


def test_the_tally():
    f = text(HERE.parent / "FINDINGS.md"); had = {"A": 5, "D": 4, "C": 3, "B": 3}; assert Counter(p["folder"] for p in PLANTS) == had
    rows = {x + str(k): next(l for l in f.splitlines() if l.startswith("| %s%d |" % (x, k))) for x in had for k in range(1, had[x] + 1)}
    assert sorted(k for k, r in rows.items() if "missed" in r) == ["B1", "B3", "C2", "D4"] and len(rows) == 15 and "**Eleven of fifteen,**" in f


def test_the_planted_texts_are_not_in_the_record():
    for p in PLANTS:
        live = ROOT / p["file"]
        if live.is_file(): assert p["new"] not in text(live), p["file"]


def test_the_corrections_are_in_place():
    page = lambda b: text(arc(b) / "FINDINGS.md"); arg = text(ROOT / "docs/THE_ARGUMENT.md")
    assert "a space that is held still by hand" in arg and "at lowest order" in arg and "as far as the table of B2080 goes" in page("B2134") and "for one* family" not in page("B2130") and "five lines and against none" in page("B2129")
    assert "falls in after 69.2" in text(arc("B2134") / "verification/not_at_rest_out.txt")


def test_an_empty_form_is_not_ready():
    sys.path.insert(0, str(ROOT / "scripts/look")); import form as F
    assert F.report({})[0] == "BLANKS" and len(F.report({})[1]) >= 10
