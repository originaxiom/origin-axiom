"""P-516, 2026-12-26: an arc that makes an identification says so in its verdict file.

Two rules, each from one side.  (1) A row of docs/IDENTIFICATION_LEDGER.md from I-31 on names its arcs in its source cell; each of them that has the field declares the row.
The rows before are of the days when the rule was made, and name where a thing was found or refuted as often as where it was made.  (2) An arc whose own table has a line
`identification` graded UNEARNED declares one.  A rule on the bare word was tried on the whole record and left: it named some 35 pages that only speak of one."""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
WHY_NOT = {"B1647": "a review", "B1648": "it mends the sentences of other arcs", "B1650": "it verifies a seat's notes", "B1652": "it compiles a verdict on the frames of others",
           "B1655": "main's audit of its negatives, which found that the rows were missing"}
NONE_MADE = {"B1815": "the law of a walk", "B1816": "a volume"}                             # of P-516's fifteen, read for it


def declared(root=ROOT):
    out = {}
    for f in (root / "frontier").glob("B*/arc_verdict.json"):
        d = json.loads(f.read_text(encoding="utf-8"))
        if "identifications" in d: out[f.parent.name.split("_")[0]] = {i["row"] if isinstance(i, dict) else i for i in d["identifications"]}
    return out


def named_by_the_ledger(text, first=31):
    """{row: the arcs in its source cell}, a range B1644-B1658 or B1615-B1618 written out"""
    out = {}
    for line in text.splitlines():
        m = re.match(r"\| I-(\d+) \|", line)
        if not m or int(m.group(1)) < first: continue
        c = [x.strip() for x in re.split(r"(?<!\\)\|", line)][1:-1]; k = next(i for i, x in enumerate(c) if x.replace("*", "") in ("EARNED", "REFUTED", "UNEARNED"))
        out["I-" + m.group(1)] = {"B%d" % n for a, b in re.findall(r"\bB(\d+)(?:[\u2013-]B(\d+))?\b", c[k + 1]) for n in range(int(a), int(b or a) + 1)}
    return out


def silent(rows, has):
    return sorted((a, r) for r, arcs in rows.items() for a in arcs if a in has and r not in has[a] and a not in WHY_NOT)


def test_each_arc_that_a_row_names_declares_the_row():
    text = (ROOT / "docs" / "IDENTIFICATION_LEDGER.md").read_text(encoding="utf-8"); rows, has = named_by_the_ledger(text), declared()
    assert len(rows) >= 7 and {"B1616", "B1617"} <= rows["I-31"] and "B1657" in rows["I-33"]
    assert silent(rows, has) == []
    assert all(has[a] == set() for a in WHY_NOT), "an arc on the list of exceptions declares one: take it off the list"
    bare = dict(has, B1656=set()); assert ("B1656", "I-32") in silent(rows, bare)                       # planted


def test_the_fifteen_of_p516():
    has = declared()
    for n in list(range(1806, 1818)) + [1821, 1822, 1823]: assert bool(has["B%d" % n]) != ("B%d" % n in NONE_MADE), n
    assert has["B1812"] == {"I-13"}


CARD = re.compile(r"^\|\s*\**identifications?\**\s*\|.*\|[^|]*\bUNEARNED\b[^|]*\|\s*$", re.I | re.M)


def test_an_arc_whose_own_table_grades_an_identification_unearned_declares_one():
    assert CARD.search("| identification | the word as a monodromy | CHOSEN; UNEARNED (the ledger's sense) |")
    assert not CARD.search("| identification | 7 | none |") and not CARD.search("| the frame | an UNEARNED identification is named | CHOSEN |")
    has = declared(); seen = []
    for f in (ROOT / "frontier").glob("B*/arc_verdict.json"):
        a = f.parent.name.split("_")[0]
        for page in f.parent.glob("*.md"):
            for m in CARD.finditer(page.read_text(encoding="utf-8", errors="replace")):
                if re.search(r"\b(none|no)\s+unearned", m.group(0), re.I): continue
                seen.append(a); assert has.get(a), (a, page.name, m.group(0)[:120])
    assert "B1812" in seen
