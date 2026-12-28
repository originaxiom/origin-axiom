"""B2127's lock: Review 103's published plant list is the one whose hash the page and the review's block give; the tally matches it; no planted text is in the record; the corrections are in place; the terms counted again by spins alone."""
import hashlib, json, pathlib
from collections import Counter
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
SEAL = "8b3cb4c0c41a354a2bc84a18d68e0f4539e3d05f07e8b38a28fdf2bf4a7b5633"
def arc(b): return next((ROOT / "frontier").glob(b + "_*"))
def text(p): return pathlib.Path(p).read_text(encoding="utf-8")
PLANTS = json.loads(text(HERE / "plants.json"))


def test_the_plant_list_is_the_sealed_one():
    assert hashlib.sha256((HERE / "plants.json").read_bytes()).hexdigest() == SEAL
    assert SEAL in text(HERE.parent / "FINDINGS.md") and text(ROOT / "docs/progress/REVIEWS.md").count(SEAL) == 2      # opened and entered


def test_the_tally():
    f = text(HERE.parent / "FINDINGS.md"); had = {"A": 5, "B": 4, "C": 4, "D": 3, "E": 4}; assert Counter(p["folder"] for p in PLANTS) == had
    rows = {x + str(k): next(l for l in f.splitlines() if l.startswith("| %s%d |" % (x, k))) for x in had for k in range(1, had[x] + 1)}
    assert [k for k, r in rows.items() if "missed" in r] == ["A4", "E4"] and len(rows) == 20 and "**Eighteen of twenty.**" in f


def test_the_planted_texts_are_not_in_the_record():
    for p in PLANTS:
        live = ROOT / p["file"]
        if live.is_file(): assert p["new"] not in text(live), p["file"]


def test_the_corrections_are_in_place():
    page = lambda b: text(arc(b) / "FINDINGS.md")
    assert "by 180 degrees from the length 0.80 to 1.71" in page("B2113") and "4.05 x 10^4" in page("B2122") and "10 and 18, 12 and 16, or 13 and 15" in page("B2121") and "a matter of writing" in text(arc("B2121") / "figures/one-number-asked-of-two.svg")
    assert "It costs two lines and takes three numbers away" in page("B2126") and "for a sign that the reversal keeps" in text(arc("B2118") / "arc_verdict.json") and "nobody has attacked it" not in page("B2124")


def test_the_terms_by_spins_alone():
    """one term if the law turns space and label each by itself, five if only both together: by characters, and not by matrices as in B2126"""
    def mul(a, b): return sum((Counter({z: m * n}) for x, m in a.items() for y, n in b.items() for z in range(abs(x - y), x + y + 1, 2)), Counter())
    sym = lambda j: Counter(range(2 * j, -1, -4)); alt = lambda j: Counter(range(2 * j - 2, -1, -4)); h, t = 1, 3                        # twice the spin
    S, A = sym(h) + sym(t) + mul({h: 1}, {t: 1}), alt(h) + alt(t) + mul({h: 1}, {t: 1}); each = A[2]; both = A[2] + mul(mul({2: 1}, S), {2: 1})[0]
    assert (each, both) == (1, 5) and sym(h)[2] + sym(t)[2] == 2 and alt(h)[2] + alt(t)[2] == 0
    kept = text(arc("B2126") / "verification/change_of_places_out.txt").splitlines(); assert "not count): 1 term(s)" in kept[0] and "not count): 5 term(s)" in kept[2]
