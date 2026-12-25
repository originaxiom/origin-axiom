"""B2077's lock: Review 100's published plant list is the one whose hash the page and the review's block give; the tally matches it; no planted text is in the record; the corrections are in place."""
import hashlib, json, pathlib
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
SEAL = "277e4374cd73a5a502f9aaafe68518f43b41d5fd6cd384741306cba98d637b49"
def arc(b): return next((ROOT / "frontier").glob(b + "_*"))
def text(p): return pathlib.Path(p).read_text(encoding="utf-8")


def test_the_plant_list_is_the_sealed_one():
    assert hashlib.sha256((HERE / "plants.json").read_bytes()).hexdigest() == SEAL
    assert SEAL in text(HERE.parent / "FINDINGS.md") and text(ROOT / "docs/progress/REVIEWS.md").count(SEAL) == 2      # opened and entered


def test_the_tally():
    P = json.loads(text(HERE / "plants.json")); f = text(HERE.parent / "FINDINGS.md"); had = {"A": 3, "B": 4, "C": 3, "D": 3}
    assert {x: sum(p["folder"] == x for p in P) for x in "ABCD"} == had
    rows = {x + str(k): next(l for l in f.splitlines() if l.startswith("| %s%d |" % (x, k))) for x in "ABCD" for k in range(1, had[x] + 1)}
    assert [k for k, r in rows.items() if "no fault" in r] == ["B3"] and [k for k, r in rows.items() if "missed" in r] == ["C1", "C3"] and len(rows) == 13


def test_the_planted_bound_was_no_fault():
    """D a multiple of four and N odd: at most 2 N - 4 and at most 2 N - 6 say the same"""
    assert all((D <= 2 * N - 4) == (D <= 2 * N - 6) for N in range(3, 60, 2) for D in range(4, 200, 4)) and any((D <= 2 * N - 4) != (D <= 2 * N - 6) for N in range(4, 60, 2) for D in range(4, 200, 4))


def test_the_planted_texts_are_not_in_the_record():
    for p in json.loads(text(HERE / "plants.json")):
        if (ROOT / p["file"]).is_file(): assert p["new"] not in text(ROOT / p["file"]), p["file"]


def test_the_corrections_are_in_place():
    claim = lambda b: json.loads(text(arc(b) / "arc_verdict.json"))["claim_one_line"]; lm = text(ROOT / "docs/LAW_MAP.md")
    assert "with the same number under the half-turn" in claim("B2074") and "if matter is the forms" in claim("B2067") and "for B and C to rank 7" in claim("B2059")
    assert not any("hostile reading asked, M%d" % m in lm for m in (121, 122, 131, 132)) and "1/5, for every shape" not in lm
    assert "two opposite ones" in text(arc("B2074") / "FINDINGS.md") and "on six solved waves" in text(arc("B2064") / "FINDINGS.md") and "1/72 for a third" in text(arc("B2063") / "FINDINGS.md")
    assert text(arc("B2062") / "verification/four_orders_again/compare_out.txt").count("the same as the builder's: True") == 4
