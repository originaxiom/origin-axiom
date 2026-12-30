"""The list of what is measured (M229, tool 2): names, sources, editions, sizes and schemes, and no value."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
LIST = json.loads((ROOT / "scripts" / "look" / "measured.json").read_text(encoding="utf-8"))
PAGE = (ROOT / "docs" / "look" / "WHAT_IS_MEASURED.md").read_text(encoding="utf-8")
FIELDS = {"key", "words", "kind", "source", "edition_on_record", "at_size", "scheme", "note"}


def test_every_entry_has_its_fields_and_no_value():
    keys = [e["key"] for e in LIST["entries"]]
    assert len(keys) == len(set(keys)) >= 30
    for e in LIST["entries"]:
        assert {"key", "words", "kind", "source", "edition_on_record", "at_size", "scheme"} <= set(e) <= FIELDS, e["key"]
        text = json.dumps(e, ensure_ascii=False)
        # a value would show as a decimal number or a power of ten; the only decimals allowed are NuFIT's editions
        assert not re.search(r"\d\.\d", text.replace("6.0", "").replace("6.1", "")), e["key"]
        assert not re.search(r"10\^|e-\d|±|\+-", text), e["key"]


def test_the_page_names_every_key_and_the_three_rules():
    for e in LIST["entries"]:
        k = e["key"]
        assert k in PAGE or (k.startswith("V_") and "V_ud … V_tb (nine)" in PAGE), k
    assert "No value, no error, not even roughly." in PAGE
    for rule in ("The edition is fixed on the form at the seal", "Nothing at the size of a history is measured", "Where a scheme hangs on a number"):
        assert rule in PAGE, rule
    assert "no value" in LIST["holds_no_value"]


def test_the_sheets_first_misreading_is_answered_by_keys():
    keys = {e["key"] for e in LIST["entries"]}
    assert {"V_td", "V_ts", "V_ub", "V_cb"} <= keys
    assert "*The heavy u-kind's row* is V_td and V_ts" in PAGE
