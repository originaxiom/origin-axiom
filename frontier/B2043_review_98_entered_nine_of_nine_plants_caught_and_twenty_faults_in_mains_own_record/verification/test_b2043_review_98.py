"""B2043's lock: Review 98's published plant list is the one sealed before the readers started; the arc's tally matches it; the corrections are in place."""
import glob, hashlib, json, pathlib
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
SEAL = "3b1da7f3082a6c211cf6d098bf88bd5b839da0bb592cf26b5e4921914f6f9e3f"


def test_the_plant_list_is_the_sealed_one():
    assert hashlib.sha256((HERE / "plants.json").read_bytes()).hexdigest() == SEAL
    assert SEAL in (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8") and SEAL in (ROOT / "docs" / "progress" / "REVIEWS.md").read_text(encoding="utf-8")


def test_nine_of_nine_in_the_tally():
    P = json.loads((HERE / "plants.json").read_text()); f = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
    assert len(P) == 9 and sorted(p["folder"] for p in P) == ["A"]*3+["B"]*3+["C"]*3 and "Nine of nine were caught" in f
    for x in "ABC":
        for k in (1, 2, 3): assert ("| %s%d |" % (x, k)) in f, (x, k)                # each plant has its row in the tally


def test_the_planted_texts_are_not_in_the_record():
    """every plant's new text is absent from the live file it was planted in: the plants lived only in the readers' copies"""
    for p in json.loads((HERE / "plants.json").read_text()):
        assert p["new"] not in (ROOT / p["file"]).read_text(encoding="utf-8"), p["file"]


def test_the_lock_main_broke_runs_again():
    s = (ROOT / "tests" / "test_b1462_seats_harvested.py").read_text()
    line = next(l for l in s.splitlines() if "standard-model-derivation-0qt6ao" in l)
    assert line.index('all(("| sm:B152%d |"') < line.index("#")
