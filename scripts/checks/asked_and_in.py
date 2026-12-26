#!/usr/bin/env python3
"""A line that says a reading is asked, when its answer is in (Review 100, R100-8; main's M169; P-885).

    python3 scripts/checks/asked_and_in.py              the lines, each with the harvest row that answers it; exit 1 if there is one
    python3 scripts/checks/asked_and_in.py --waiting    the lines whose card has no row yet: what the record is still waiting for

"Hostile reading asked, M121" is true until the reading is in. Four rows of the law map said so for a day longer, and Review 99 had found
the like: the answer was entered on the arc's page and in the harvest ledger, and the line that asked was elsewhere.

WHERE IT LOOKS: docs/LAW_MAP.md, docs/OPEN_LEADS.md and docs/POINT_REGISTER.md, row by row; every arc's FINDINGS.md, line by line; every
arc_verdict.json, value by value. Not the diaries (docs/CAMPAIGN_STATUS.md, the logs, the seats' pages): what they say was true that day.

WHEN A LINE IS NAMED: (1) it says that something IS asked, or is still out, and gives the card's number close by, after the word or, since R102-6, before it; "was asked", "had been
asked" and "the SM seat asked for" tell what happened, and are left alone; (2) docs/HARVEST_LEDGER.md has a row of that card, and not one that only
holds what the seat expects before it computes. Each seat counts its cards by itself, so
a number alone is not a card: where the line names a seat, the row has to be that seat's; where it names none, the row's title and the
line have to name the same arc or register row; (3) the line does not go on to say that it is in: neither the card's number again, nor the
row's, stands after the asking. So a register row that asks and then, in a later bracket, answers, is as it should be. The
least that mends a line is the row: "asked (M121; in, row 2179)".

WHAT IT CANNOT SEE: a line that gives no card's number ("a hostile reading is asked"); an answer that has no harvest row, or a row whose
title does not name the card; and whether what the line says of the answer is right.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
LEDGER = "docs/HARVEST_LEDGER.md"
PAGES = ("docs/LAW_MAP.md", "docs/OPEN_LEADS.md", "docs/POINT_REGISTER.md")

# the seats as the pages and the ledger write them; the longer name first, so that agy-exp is not read as agy
SEATS = (("agy-exp", r"agy-exp"), ("agy-002", r"agy-002"), ("sm2", r"sm2"), ("sm3", r"sm3"), ("cld-fermat", r"cld-fermat|the closed line"),
         ("cld-advisor", r"cld-advisor|the builder|advisor"), ("chat1", r"chat1|the web seat"), ("physical", r"the physical lane|physical"),
         ("sm", r"the sm seat|sm seat|sm"), ("agy", r"agy|the cusp lane"))
SEAT = re.compile("|".join(r"(?P<s%d>(?<![\w-])(?:%s)(?![\w-]))" % (i, p) for i, (_, p) in enumerate(SEATS)), re.I)
CARD = re.compile(r"(?<![\w-])M(\d{1,3})(?![\w-])")
CODE = re.compile(r"(?<![\w-])(?:B\d{2,4}|P-\d+)(?!\w)")
# what is said to be out: "is asked", "are asked", "reading asked", "asked blind of", "has asked it"; "reading is owed / due / pending / still out"
THING = r"(?:readings?|computations?|check|review|count|answer|proof)"
ASKED = re.compile(r"(?<!was )(?<!were )(?<!been )(?<!had )(?<!be )(?<!on every point )(?<!point )(?<!points )\basked\b(?! for by)"
                   r"|\b%s\s+(?:is|are)\s+(?:still\s+)?(?:owed|due|pending|outstanding|awaited|open|out|to come|not in)\b"
                   r"|\b%s\s+(?:still\s+)?(?:owed|pending|outstanding|awaited)\b" % (THING, THING), re.I)
# a row's title that promises an answer and is none (row 2196): what a seat expects, or keeps back. "AS EXPECTED" is an answer, and so is what was kept back
# and is opened (R101-7; 2026-12-26: any title with the word expected in it was taken for none)
NO_ANSWER = re.compile(r"^(?!.*\bOPENED\b).*(?:\bEXPECTS\b|\bEXPECTATIONS?\b|BEFORE ANY CODE|KEPT BACK)", re.I)
NEAR = 90                          # the card's number stands this close after the asking, with no end of a sentence between
STOP = re.compile(r"[.;|\]\[](?:\s|$)|\|")


IS = re.compile(r"\b(?:is|are)\s+(?:still\s+)?$", re.I)                                        # right before the asking: it says what is, not what was
TELLS = re.compile(r"\b(?:rows?|nothing|no|that|which|who|it|and|but)\b", re.I)               # between the number and the asking: then the number is another sentence's


def seats_in(text):
    return [SEATS[int(m.lastgroup[1:])][0] for m in SEAT.finditer(text)]


def ledger(text):
    """{card number: [(row, seat, title)]}: the rows whose title names a card and that bring its answer"""
    out = {}
    for line in text.split("\n"):
        c = [x.strip() for x in line.split(" | ")]
        m = re.match(r"\| (\d+)$", c[0]) if len(c) > 3 else None
        if m and not NO_ANSWER.search(c[2]):
            who = seats_in(c[1])
            for n in set(CARD.findall(c[2])):
                out.setdefault(int(n), []).append((int(m.group(1)), who[0] if who else c[1], c[2]))
    return out


def asked(unit):
    """[(card number, the seats named with it, where the asking begins, where it ends)]"""
    out = []
    for m in ASKED.finditer(unit):
        before = list(SEAT.finditer(unit, max(0, m.start() - 24), m.start()))
        if m.group(0).lower() == "asked" and before and not unit[before[-1].end():m.start()].strip():
            continue                                       # "the SM seat asked for this table": it asks, and is not asked
        stop = STOP.search(unit, m.end())
        end = min(m.end() + NEAR, stop.start() if stop else len(unit))
        cards = [c for c in CARD.finditer(unit, m.end()) if c.start() < end]      # read whole: cut at `end`, M134 was read as M13 (R101-7)
        if not cards and (m.group(0).lower() != "asked" or IS.search(unit, 0, m.start())) and not unit[m.end():].lstrip().startswith("for"):
            head = max([m.start() - NEAR] + [s.end() for s in STOP.finditer(unit, 0, m.start())])      # the number before the word: "M121, hostile, is asked" (R102-6)
            c = next(iter(list(CARD.finditer(unit, max(head, 0), m.start()))[-1:]), None)
            if c and not TELLS.search(unit, c.end(), m.start()):
                who = seats_in(unit[c.end():m.start()])[:1] or seats_in(unit[max(head, 0):c.start()])[-1:]
                out.append((int(c.group(1)), who[0] if who else None, c.start(), m.end()))
            continue
        for i, c in enumerate(cards):
            # its seat: named between the asking and the number, or right after the number ("M35 to sm2", "M35 (sm2)", "M142 to agy-002")
            after = unit[c.end():min(cards[i + 1].start() if i + 1 < len(cards) else end, c.end() + 24)]
            m2 = re.match(r"\s*(?:,?\s*(?:to|of|by)\s+|\()", after)
            who = seats_in(after)[:1] if m2 else []
            who = who or seats_in(unit[m.end():c.start()])[-1:] or seats_in(unit[max(0, m.start() - 24):m.start()])[-1:]
            out.append((int(c.group(1)), who[0] if who else None, m.start(), c.end()))
    return out


def answered(card, who, unit, led):
    """the rows that answer this card"""
    rows = led.get(card, [])
    if who:
        return [r for r in rows if r[1] == who]
    codes = set(CODE.findall(unit))
    return [r for r in rows if codes & set(CODE.findall(r[2]))]


def says_so(card, rows, unit, end):
    """the line goes on to say that it is in"""
    rest = unit[end:]
    spans = [(a, b) for _, _, a, b in asked(unit)]
    again = any(int(m.group(1)) == card and not any(a <= end + m.start() < b for a, b in spans) for m in CARD.finditer(rest))
    return again or any(re.search(r"\brows?\b[^.;|]{0,40}\b%d\b" % r[0], rest) for r in rows)


def units(root):
    """(file, line, text)"""
    for p in PAGES:
        f = root / p
        if f.is_file():
            for i, line in enumerate(f.read_text(encoding="utf-8").split("\n"), 1):
                yield p, i, line
    for f in sorted(root.glob("frontier/*/FINDINGS.md")):
        text = f.read_text(encoding="utf-8", errors="replace")
        for i, line in enumerate(text.split("\n") if CARD.search(text) else (), 1):
            yield f.relative_to(root).as_posix(), i, line
    for f in sorted(root.glob("frontier/*/arc_verdict.json")):
        text = f.read_text(encoding="utf-8", errors="replace")
        if not CARD.search(text):
            continue
        try:
            d = json.loads(text)
        except ValueError:
            continue                                       # the gate arc-verdicts speaks of a file that is no JSON
        name = f.parent.name.split("_")[0]
        for key, v in _values(d):
            yield f.relative_to(root).as_posix(), key, "%s %s" % (v, name)


def _values(d, at=""):
    if isinstance(d, str):
        yield at, d
    elif isinstance(d, dict):
        for k, v in d.items():
            yield from _values(v, "%s.%s" % (at, k) if at else str(k))
    elif isinstance(d, list):
        for i, v in enumerate(d):
            yield from _values(v, "%s[%d]" % (at, i))


def scan(root=ROOT):
    """(the lines whose answer is in, the lines that wait): each (file, line, card, seat, rows, the words)"""
    f = pathlib.Path(root) / LEDGER
    led = ledger(f.read_text(encoding="utf-8")) if f.is_file() else {}
    late, waiting = [], []
    for where, line, text in units(pathlib.Path(root)):
        if not CARD.search(text):
            continue
        seen = {}
        for card, who, start, end in asked(text):          # the last time it is asked is the one that counts
            seen[card, who] = (start, end)
        name = where.split("/")[1].split("_")[0] if where.startswith("frontier/") else ""
        for (card, who), (start, end) in seen.items():
            rows = answered(card, who, text + " " + name, led)
            words = " ".join(text[max(0, start - 50):end + 12].split())
            if rows and not says_so(card, rows, text, end):
                late.append((where, line, card, who, rows, words))
            elif not rows:
                waiting.append((where, line, card, who, rows, words))
    return late, waiting


def problems(root=ROOT):
    return ['%s:%s says that M%d%s is asked ("%s"), and it is in: row %s of the harvest ledger' % (
        w, n, c, " (%s)" % s if s else "", words, ", ".join(str(r[0]) for r in rows)) for w, n, c, s, rows, words in scan(root)[0]]


def main(argv):
    late, waiting = scan()
    if "--waiting" in argv:
        for w, n, c, s, _, words in waiting:
            print("waiting  M%d%s  %s:%s  %s" % (c, " (%s)" % s if s else "", w[:60], n, words))
        return 0
    for p in problems():
        print(p)
    print("%d line(s) say that a reading is asked whose answer is in; %d still wait" % (len(late), len(waiting)))
    return 1 if late else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
