"""B2060's lock: Review 99's published plant list is the one sealed before the readers reported; the tally matches it; no planted text is in the record; the corrections are in place."""
import hashlib, json, pathlib
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
SEAL = "76f019885c72c9432c9dc4506ac4333cced187343b110dbc185818def6b71eaf"
def arc(b): return next((ROOT / "frontier").glob(b + "_*"))
def text(p): return pathlib.Path(p).read_text(encoding="utf-8")


def test_the_plant_list_is_the_sealed_one():
    assert hashlib.sha256((HERE / "plants.json").read_bytes()).hexdigest() == SEAL
    assert SEAL in text(HERE.parent / "FINDINGS.md") and text(ROOT / "docs/progress/REVIEWS.md").count(SEAL) == 2      # opened and entered


def test_eight_of_nine_in_the_tally():
    P = json.loads(text(HERE / "plants.json")); f = text(HERE.parent / "FINDINGS.md")
    assert len(P) == 9 and sorted(p["folder"] for p in P) == ["A"] * 3 + ["B"] * 3 + ["C"] * 3
    rows = [next(l for l in f.splitlines() if l.startswith("| %s%d |" % (x, k))) for x in "ABC" for k in (1, 2, 3)]
    assert sum("**missed**" in r for r in rows) == 1 and "**missed**" in rows[5] and "Eight of nine were caught" in f


def test_the_planted_texts_are_not_in_the_record():
    for p in json.loads(text(HERE / "plants.json")):
        f = text(ROOT / p["file"]); assert p["old"] in f and f.count(p["new"]) == (f.count(p["old"]) if p["new"] in p["old"] else 0), p["file"]      # a planted line may be the beginning of the true one


def test_the_corrections_are_in_place():
    claim = lambda b: json.loads(text(arc(b) / "arc_verdict.json"))
    assert "every weight" not in claim("B2057")["claim_one_line"] and "six shapes" in claim("B2057")["claim_one_line"]
    assert all("the swap is a legal move (GM5c, open)" not in claim(b)["scope"]["hypotheses"] for b in ("B2053", "B2054", "B2055"))
    assert "0.71 to 0.77" in text(arc("B2048") / "FINDINGS.md") and "A139" in text(arc("B2044") / "FINDINGS.md")
    assert "at levels divisible by 3" in text(arc("B2049") / "FINDINGS.md")
    t16 = json.loads(text(arc("B2048") / "verification" / "turn16.json")); s = [r["s"][1] for r in t16]
    assert len(s) == 50 and 0.705 < min(s) < 0.715 and 0.765 < max(s) < 0.775                                     # the numbers the page now gives
    assert "15 runs, 1 fail" in text(arc("B2053") / "verification" / "builder_check_run_again_by_main.txt")
