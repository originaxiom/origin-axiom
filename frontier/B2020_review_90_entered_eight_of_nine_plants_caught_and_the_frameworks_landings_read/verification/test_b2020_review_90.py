"""B2020's lock: Review 90's published plant list is the one sealed before the readers started, and the arc's tally
matches it."""
import hashlib, json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
SEAL = "ffe5493aeb1b619abe21309991222d47fe60974fb1f379f449aea5dfb8fa6317"


def test_the_plant_list_is_the_sealed_one():
    assert hashlib.sha256((HERE / "plants.json").read_bytes()).hexdigest() == SEAL
    assert SEAL in (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")


def test_nine_plants_in_three_folders_eight_caught():
    plants = json.loads((HERE / "plants.json").read_text(encoding="utf-8"))
    assert [p["folder"] for p in plants] == ["A"] * 3 + ["B"] * 2 + ["C"] * 4
    text = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
    rows = [l for l in text.splitlines() if re.match(r"\| [ABC][1-4] \|", l)]
    assert [l.split("|")[1].strip() for l in rows] == ["A1", "A2", "A3", "B1", "B2", "C1", "C2", "C3", "C4"]
    missed = [l.split("|")[1].strip() for l in rows if "**missed**" in l]
    assert missed == ["C2"] and "Eight of nine caught" in text


def test_every_plant_differs_from_its_original():
    for p in json.loads((HERE / "plants.json").read_text(encoding="utf-8")):
        assert p["original"] != p["planted"] and p["original"] and p["planted"]
