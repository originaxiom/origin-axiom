"""The list of what is measured (M229, tool 2): names, sources, editions, sizes and schemes, and no value."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
LIST = json.loads((ROOT / "scripts" / "look" / "measured.json").read_text(encoding="utf-8"))
PAGE = (ROOT / "docs" / "look" / "WHAT_IS_MEASURED.md").read_text(encoding="utf-8")
NAMED_DIGITS = re.compile(r"\b(2024|2025|6\.0|6\.1|B1066|2 GeV)\b|\(M2\d\d(, item \d)?\)")   # the only digits an entry may hold
FIELDS = {"key", "words", "kind", "source", "edition_on_record", "at_size", "scheme", "note", "same_as"}


def test_every_entry_has_its_fields_and_no_value():
    keys = [e["key"] for e in LIST["entries"]]
    assert len(keys) == len(set(keys)) >= 30
    for e in LIST["entries"]:
        assert {"key", "words", "kind", "source", "edition_on_record", "at_size", "scheme"} <= set(e) <= FIELDS, e["key"]
        text = json.dumps(e, ensure_ascii=False)
        # CHANGED 2026-12-30 (M237, item 6): a value showed only as a decimal or a power of ten, so that a whole number
        # or a fraction passed as no value. Now no digit may stand but those named: the editions' years and numbers, the
        # size of 2 GeV, and the arc that read an edition (B1066).
        said = json.dumps({f: v for f, v in e.items() if f != "key"}, ensure_ascii=False)    # the key names; it holds no value
        assert not re.search(r"\d", NAMED_DIGITS.sub("", said)), (e["key"], NAMED_DIGITS.sub("", said))
        # CHANGED 2026-12-31 (Review 105, R105-4): a named number was let through in any field, so that "6.1 GeV" in the
        # words passed. Each field may hold only its own: the editions in edition_on_record, a size in at_size, and in
        # no other field any digit at all
        for f, v in e.items():
            if f == "key":
                continue
            own = {"edition_on_record": re.compile(r"\b(2024|2025|6\.0|6\.1|B1066)\b"),
                   "at_size": re.compile(r"\b2 GeV\b|\(M2\d\d(, item \d)?\)")}.get(f)
            rest = own.sub("", str(v)) if own else str(v)
            assert not re.search(r"\d", rest), (e["key"], f, v)
        assert not re.search(r"10\^|e-\d|±|\+-", text), e["key"]


FIRST_CELLS = [l.split("|")[1].strip() for l in PAGE.splitlines() if l.startswith("|") and l.count("|") >= 3]
NAMED = {w for c in FIRST_CELLS for w in re.split(r"[\s,]+", c) if w} | set(FIRST_CELLS)


def test_the_page_names_every_key_and_the_three_rules():
    for e in LIST["entries"]:
        k = e["key"]
        # CHANGED 2026-12-30 (M237, item 6): `k in PAGE` found the key v in any text at all; a key is found where a row of
        # the page's table names it, as a word of its first cell
        assert k in NAMED or (k.startswith("V_") and "V_ud … V_tb (nine)" in NAMED), k
    assert "No value, no error, not even roughly." in PAGE
    for rule in ("The edition is fixed on the form at the seal", "Nothing at the size of a history is measured", "Where a scheme hangs on a number"):
        assert rule in PAGE, rule
    assert "no value" in LIST["holds_no_value"]


def test_the_sheets_first_misreading_is_answered_by_keys():
    keys = {e["key"] for e in LIST["entries"]}
    assert {"V_td", "V_ts", "V_ub", "V_cb"} <= keys
    assert "*The heavy u-kind's row* is V_td and V_ts" in PAGE


def test_m237_a_whole_number_or_a_fraction_is_a_value():
    """M237, item 6: the check read only decimals and powers of ten; planted values in words now fail it"""
    for planted in ("at 91 GeV", "about 1/3", "measured as 246", "0.5"):
        assert re.search(r"\d", NAMED_DIGITS.sub("", planted)), planted
    for named in ("2024, and its 2025 update", "at 2 GeV", "6.0 and 6.1 (B1066 read 6.1)", "(M237, item 5)"):
        assert not re.search(r"\d", NAMED_DIGITS.sub("", named)), named
    assert "v" not in NAMED or any(c.split()[0] == "v" for c in FIRST_CELLS)      # v is named by a row of its own, if at all


def test_r105_4_a_number_in_the_wrong_field_is_a_value():
    for f, v in (("words", "about 6.1 GeV"), ("scheme", "2024"), ("at_size", "6.0")):
        own = {"edition_on_record": re.compile(r"\b(2024|2025|6\.0|6\.1|B1066)\b"),
               "at_size": re.compile(r"\b2 GeV\b|\(M2\d\d(, item \d)?\)")}.get(f)
        rest = own.sub("", v) if own else v
        assert re.search(r"\d", rest), (f, v)
