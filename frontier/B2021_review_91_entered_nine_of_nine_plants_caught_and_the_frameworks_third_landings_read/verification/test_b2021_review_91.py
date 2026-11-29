"""B2021's lock: Review 91's published plant list is the one sealed before the readers started, and the arc's tally
matches it."""
import hashlib, json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
SEAL = "ae11e92713855ccb245bf945d2ff0c0fe8fe0127d4c8fbd8daceb3924588eef9"


def test_the_plant_list_is_the_sealed_one():
    assert hashlib.sha256((HERE / "plants.json").read_bytes()).hexdigest() == SEAL
    assert SEAL in (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")


def test_nine_plants_nine_caught():
    plants = json.loads((HERE / "plants.json").read_text(encoding="utf-8"))
    assert [p["key"] for p in plants] == ["A1", "A2", "A3", "B1", "B2", "C1", "C2", "C3", "C4"]
    text = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
    rows = [l for l in text.splitlines() if re.match(r"\| [ABC][1-4] \|", l)]
    assert [l.split("|")[1].strip() for l in rows] == [p["key"] for p in plants]
    assert not any("**missed**" in l for l in rows) and "Nine of nine caught" in text


def test_every_plant_differs_from_its_original():
    for p in json.loads((HERE / "plants.json").read_text(encoding="utf-8")):
        assert p["original"] != p["planted"] and p["original"] and p["planted"]
