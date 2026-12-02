"""B2023's lock: Review 93's published plant list is the one sealed before the readers started, and the arc's tally
matches it: eight of nine caught, A2 missed."""
import hashlib, json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
SEAL = "ad0b9a07c26a4a9548b1d8c95720617d3e19a68ca6e9dbadc312d6a52b4b994c"


def test_the_plant_list_is_the_sealed_one():
    assert hashlib.sha256((HERE / "plants.json").read_bytes()).hexdigest() == SEAL
    assert SEAL in (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")


def test_eight_of_nine_caught_a2_missed():
    plants = json.loads((HERE / "plants.json").read_text(encoding="utf-8"))["plants"]
    keys = [p["plant"] for p in plants]
    assert keys == ["A1", "A2", "A3", "B1", "B2", "B3", "C1", "C2", "C3"]
    text = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
    rows = [l for l in text.splitlines() if re.match(r"\| [ABC][1-3] \|", l)]
    assert [l.split("|")[1].strip() for l in rows] == keys
    missed = [l.split("|")[1].strip() for l in rows if "**missed**" in l]
    assert missed == ["A2"] and "Eight of nine were caught" in text


def test_every_plant_differs_from_its_original():
    for p in json.loads((HERE / "plants.json").read_text(encoding="utf-8"))["plants"]:
        assert p["old"] != p["new"] and p["old"] and p["new"]
