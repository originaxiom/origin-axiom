"""B2024's lock: Review 94's published plant list is the one sealed before the readers started, and the arc's tally
matches it: nine of nine caught."""
import hashlib, json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
SEAL = "ddfb8fe10ff4a855e3fa6c25a0fc99406094f576b77c348cac10ea65de3828e6"


def test_the_plant_list_is_the_sealed_one():
    assert hashlib.sha256((HERE / "plants.json").read_bytes()).hexdigest() == SEAL
    assert SEAL in (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")


def test_nine_of_nine_caught():
    plants = json.loads((HERE / "plants.json").read_text(encoding="utf-8"))["plants"]
    keys = [p["plant"] for p in plants]
    assert keys == ["A1", "A2", "A3", "B1", "B2", "B3", "C1", "C2", "C3"]
    text = (HERE.parent / "FINDINGS.md").read_text(encoding="utf-8")
    rows = [l for l in text.splitlines() if re.match(r"\| [ABC][1-3] \|", l)]
    assert [l.split("|")[1].strip() for l in rows] == keys
    assert not any("**missed**" in l for l in rows) and "Nine of nine were caught" in text


def test_every_plant_differs_from_its_original():
    for p in json.loads((HERE / "plants.json").read_text(encoding="utf-8"))["plants"]:
        assert p["old"] != p["new"] and p["old"] and p["new"]
