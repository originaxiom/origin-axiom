"""P-506: the context-recovery card (docs/views/CONTEXT_RECOVERY.md) is generated from tracked files, names the newest arc,
and its counts equal a recount of the files. A planted control shows the newest-arc check can fail."""
import json, os, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[1]
CARD = ROOT / "docs" / "views" / "CONTEXT_RECOVERY.md"


def _newest(folders):
    return max(folders, key=lambda d: int(re.match(r"B(\d+)", d).group(1)))


def test_the_card_names_the_newest_arc_and_its_verdict():
    text = CARD.read_text(encoding="utf-8")
    folders = [d for d in os.listdir(ROOT / "frontier") if re.match(r"B\d+[a-zA-Z]?_", d) and (ROOT / "frontier" / d / "FINDINGS.md").is_file()]
    top = _newest(folders); v = json.loads((ROOT / "frontier" / top / "arc_verdict.json").read_text(encoding="utf-8"))["verdict"]
    assert "| %s | %s |" % (re.match(r"(B\d+)", top).group(1), v) in text


def test_the_register_count_equals_a_recount():
    text = CARD.read_text(encoding="utf-8")
    n = sum(1 for l in (ROOT / "docs" / "POINT_REGISTER.md").read_text(encoding="utf-8").splitlines() if l.startswith("| P-"))
    assert "| register points | %d |" % n in text


def test_the_newest_check_can_fail():
    assert _newest(["B9_a", "B10_b", "B1817_c"]) == "B1817_c" and _newest(["B99_a", "B100_b"]) != "B99_a"


def _slot_one():
    """the register's QUEUED rows in slot Q1, the slot read after its tag ("[LEAD] Q1"), counted apart from the generator"""
    rows = [l.strip().strip("|").split(" | ") for l in (ROOT / "docs" / "POINT_REGISTER.md").read_text(encoding="utf-8").splitlines() if l.startswith("| P-")]
    return [c[0].strip() for c in rows if len(c) == 7 and c[4].startswith("QUEUED") and re.sub(r"^\[[A-Z]+\]\s*", "", c[5]).startswith("Q1")]


def _shown(text):
    body = text.split("## The queue's head", 1)[1].split("\n## ", 1)[0]
    return re.findall(r"^- \*\*(P-\d+)\*\*", body, re.M), re.search(r"(\d+) shown of (\d+)", body)


def test_the_queues_head_is_not_empty_while_the_register_holds_first_slot_rows():
    """2026-12-22: the list stood empty from the tags' adoption on, with 116 rows behind it, and no check looked"""
    want = _slot_one(); shown, said = _shown(CARD.read_text(encoding="utf-8"))
    assert (int(said.group(1)), int(said.group(2))) == (len(shown), len(want))
    assert len(shown) == min(40, len(want)) and set(shown) <= set(want)


def test_the_empty_head_would_be_caught():
    empty = "## The queue's head (QUEUED in slot Q1, leads first, newest first: 0 shown of 0)\n\n\n## The last landings\n"
    shown, said = _shown(empty)
    assert shown == [] and len(_slot_one()) > 0 and int(said.group(2)) != len(_slot_one())


def test_the_card_opens_with_the_path():
    text = CARD.read_text(encoding="utf-8"); page = (ROOT / "docs" / "THE_PATH.md").read_text(encoding="utf-8")
    block = re.search(r"<!-- PATH:BEGIN -->\n(.*?)\n<!-- PATH:END -->", page, re.S).group(1).strip()
    assert block in text and text.index(block) < text.index("## The record's counts")
