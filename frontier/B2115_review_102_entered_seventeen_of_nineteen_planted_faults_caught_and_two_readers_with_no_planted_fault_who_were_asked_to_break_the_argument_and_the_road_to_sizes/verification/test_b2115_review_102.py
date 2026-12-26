"""B2115's lock: Review 102's published plant list is the one whose hash the page and the review's block give; the tally matches it; no planted text is in the record; the corrections are in place."""
import hashlib, json, pathlib
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
SEAL = "30653ea31855fed0710ba1414620a13a01976cdf21d65d5dfc6ea36aec03cf48"
def arc(b): return next((ROOT / "frontier").glob(b + "_*"))
def text(p): return pathlib.Path(p).read_text(encoding="utf-8")
PLANTS = json.loads(text(HERE / "plants.json"))["plants"]


def test_the_plant_list_is_the_sealed_one():
    assert hashlib.sha256((HERE / "plants.json").read_bytes()).hexdigest() == SEAL
    assert SEAL in text(HERE.parent / "FINDINGS.md") and text(ROOT / "docs/progress/REVIEWS.md").count(SEAL) == 2      # opened and entered


def test_the_tally():
    f = text(HERE.parent / "FINDINGS.md"); had = {"A": 3, "B": 4, "C": 4, "D": 4, "E": 4}
    assert {x: sum(p["file"].startswith(x + "/") for p in PLANTS) for x in had} == had
    rows = {x + str(k): next(l for l in f.splitlines() if l.startswith("| %s%d |" % (x, k))) for x in had for k in range(1, had[x] + 1)}
    assert [k for k, r in rows.items() if "missed" in r] == ["B1", "E1"] and len(rows) == 19 and "**Seventeen of nineteen.**" in f


def test_the_planted_texts_are_not_in_the_record():
    for p in PLANTS:
        live = ROOT / p["file"].split("/", 1)[1]
        if live.is_file(): assert p["new"] not in text(live), p["file"]


def test_the_corrections_are_in_place():
    page = lambda b: text(arc(b) / "FINDINGS.md")
    assert "aaaabb; aaabbb" in page("B2102") and "with loops of thirteen steps it is (3, 2)" in page("B2103") and "made of bells" in page("B2104") and "7 : 2 : 2 has a patch by two" in page("B2105")
    assert "five of them different" in page("B2106") and "that was tried, and the sizes hang on it" in page("B2107") and "it is no kind to have" in page("B2108") and "up to six in a hundred" in page("B2109")
    assert "two in a hundred thousand" in page("B2110") and "each way counted in both directions" in page("B2111") and "there are forms with k = 1" in page("B2112") and (arc("B2112") / "verification/tilt_out.txt").is_file()
    assert "mostly at 2 : 1 : 1" not in text(ROOT / "docs/LAW_MAP.md") and "fourteen lines, with no scalar" not in text(ROOT / "docs/THE_PATH.md") and "through B2114" in text(ROOT / "docs/OPEN_LEADS.md")


def test_what_the_last_two_readers_found_is_in_place():
    page = lambda b: text(arc(b) / "FINDINGS.md"); arg = text(ROOT / "docs/THE_ARGUMENT.md")
    assert "holds the products of an even number of letters" in arg and "The only answer is five letters" not in arg and "**There are five letters.**" in arg and "| 11 | **A field of matter is its own opposite.** |" not in arg and "with lengths that stand still" in arg
    assert "no other set of sizes at all" in page("B2107") and "all are needed.**" not in page("B2107") and "## 3a. A third way" in page("B2109") and (arc("B2109") / "verification/closed_surface.py").is_file()
    assert "**0.02,** 595, 598" in page("B2111") and "and has no handles" in page("B2112") and "none matters by itself" in text(ROOT / "docs/THE_PATH.md")
