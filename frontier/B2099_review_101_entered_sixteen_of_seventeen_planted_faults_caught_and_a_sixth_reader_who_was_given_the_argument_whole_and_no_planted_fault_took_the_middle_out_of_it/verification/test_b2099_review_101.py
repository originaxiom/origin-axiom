"""B2099's lock: Review 101's published plant list is the one whose hash the page and the review's block give; the tally matches it; no planted text is in the record; the corrections are in place."""
import hashlib, json, pathlib
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
SEAL = "dff08d9ad0f70ad80af24c5ada37a930075602d70f70628a3fecb1754b52f20f"
def arc(b): return next((ROOT / "frontier").glob(b + "_*"))
def text(p): return pathlib.Path(p).read_text(encoding="utf-8")
PLANTS = json.loads(text(HERE / "plants.json"))["plants"]


def test_the_plant_list_is_the_sealed_one():
    assert hashlib.sha256((HERE / "plants.json").read_bytes()).hexdigest() == SEAL
    assert SEAL in text(HERE.parent / "FINDINGS.md") and text(ROOT / "docs/progress/REVIEWS.md").count(SEAL) == 2      # opened and entered


def test_the_tally():
    f = text(HERE.parent / "FINDINGS.md"); had = {"A": 3, "B": 4, "C": 3, "D": 3, "E": 4}
    assert {x: sum(p["file"].startswith(x + "/") for p in PLANTS) for x in had} == had
    rows = {x + str(k): next(l for l in f.splitlines() if l.startswith("| %s%d |" % (x, k))) for x in had for k in range(1, had[x] + 1)}
    assert [k for k, r in rows.items() if "missed" in r] == ["A2"] and len(rows) == 17 and "**Sixteen of seventeen by the five readers.**" in f


def test_the_planted_texts_are_not_in_the_record():
    for p in PLANTS:
        live = ROOT / p["file"].split("/", 1)[1]
        if live.is_file(): assert p["new"] not in text(live), p["file"]


def test_the_corrections_are_in_place():
    page = lambda b: text(arc(b) / "FINDINGS.md"); title = lambda b: page(b).splitlines()[0]; claim = lambda b: json.loads(text(arc(b) / "arc_verdict.json"))["claim_one_line"]
    assert "at each special point" in title("B2078") and "at one place" in title("B2080") and "strictly for one choice more" in title("B2087") and "one and the same threefold part" in title("B2094") and "does something to the letters" in title("B2095")
    assert "FIFTEEN SINCE THE SAME EVENING" in claim("B2082") and "with a field of forms at each special point" in claim("B2078") and "up to five programs" in claim("B2084")
    assert "row 2317" in page("B2093") and "as long as no scalar has a value" in page("B2086") and "the phases i, -1 and -i" in page("B2092") and "1,546 without those" in page("B2089")
    assert (arc("B2094") / "verification/numbers_of_the_list_out.txt").is_file() and "FFF LLLLFFF" in text(arc("B2079") / "verification/parity_rule_out.txt")
    assert "sixteen choices and one number" not in text(ROOT / "docs/THE_PATH.md")


def test_the_phases_of_the_history_with_trace_four():
    """L L L L P: the labels that a wave can carry are of order dividing four, one constant and i, -1, -i; three signs need two of them that differ, and there is one"""
    import itertools
    H = [[1, 0], [0, 1]]
    for x in "LLLLP": g = {"L": [[1, 1], [0, 1]], "P": [[0, 1], [1, 0]]}[x]; H = [[sum(H[i][k]*g[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    n = 4; keep = [(a, b) for a, b in itertools.product(range(n), repeat=2) if ((a*H[0][0] + b*H[1][0] - a) % n, (a*H[0][1] + b*H[1][1] - b) % n) == (0, 0)]
    assert H[0][0] + H[1][1] == 4 and len(keep) == 4 and sum((2*a) % n == 0 and (2*b) % n == 0 for a, b in keep) == 2
