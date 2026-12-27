#!/usr/bin/env python3
"""Corrections that stand on an arc's page and not in its verdict file (P-821, 2026-12-27).

    python3 scripts/checks/corrections_travel.py          a second; lists what is to be read; always ends with 0

An arc's FINDINGS.md carries a dated mark of correction; does its arc_verdict.json, whose one line the front pages show?  The mark is found by its form, and whether the line needs the
correction is not: that is read. READ holds the arcs of which it was read that the line does not say what was corrected, each with what the correction is about.  This is a list for a reader
and no gate: a correction of a small thing need not go anywhere.  The review's script prints it."""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
WORD = r"(?:CORRECTED|REFUTED|WITHDRAWN|RETRACTED|CORRECTION|SUPERSEDED|SCOPED|NARROWED|REVERSED)"
ON_THE_PAGE = re.compile(r"\[(?:[^\[\]]{0,40}\b)?%s\b[^\[\]]{0,40}?20\d\d-\d\d-\d\d|\*\*[^*\n]{0,30}%s\b[^*\n]{0,60}20\d\d-\d\d-\d\d" % (WORD, WORD))
IN_THE_FILE = re.compile(r"(?:correct|refut|withdr|retract|scope|narrow|supersed|audited|added|review)[^\[\]]{0,80}20\d\d-\d\d-\d\d|20\d\d-\d\d-\d\d[^\[\]]{0,120}(?:correct|refut|withdr|retract|scope|narrow|supersed|carried|review)", re.I)
READ = {
 "B153": "the line is the corrected one", "B157": "what is still open, and by which tool", "B186": "the size of one rate; that there is one stands", "B332": "what the page calls the deck; not in the line",
 "B423": "the line has the right name, the dynamical zeta", "B438": "the word commensurable; not in the line", "B440": "the same word, and a golden reading that the line takes back", "B443": "the same word; not in the line",
 "B471": "which field a scale field is; not in the line", "B491": "the fields of three divisors; not in the line", "B526": "the line says it: only for that metric", "B610": "a name; the line has the right one",
 "B616": "a name; not in the line", "B618": "a name; not in the line", "B619": "a name; not in the line", "B646": "a first look at three cases; not in the line", "B736": "the level of m004; the line says finite",
 "B780": "the line is the retraction", "B794": "the name of a quotient; not in the line", "B1345": "one upper bound of a table",
 "B154": "the line is the corrected one, by order and not by rank", "B192": "the verdict is the retraction", "B480": "one number of the page, an artefact of the solver",
 "B533": "that five matrices are conjugate: four are; the line says neither", "B732": "the level of m004; the line is about its sister", "B733": "the level of m004; the line is on the quotient",
 "B778": "a motif across arcs, which the line does not name", "B1067": "the level of m004, in a list of what is missing", "B1643": "that the freedom is zero; the line does not say it",
 "B1675": "how many threads keep a class on all of H1; the line is on the private states", "B1726": "the last layer of the reach; not in the line", "B1753": "the last layer of the reach; not in the line",
 "B1832": "the convention of P-559's exponents; not in the line", "B1886": "how much the lock compared; it holds for all it compares now", "B1896": "three counts of the page",
 "B1897": "how many tests the lock has", "B1943": "RL, which the line does not name", "B1944": "where to go next; not in the line", "B1953": "the two classes and the up sector's answer; the line says neither",
 "B1957": "one unit of the register", "B2018": "in how many files the plants were",
}
def carried(raw): return bool(IN_THE_FILE.search(raw))
def to_read(root=ROOT, read=READ):
    """[(arc, the line of its page)]: a dated mark on the page, none in the verdict file, and nobody has read it"""
    out = []
    for f in sorted((root / "frontier").glob("B*/FINDINGS.md")):
        v = f.parent / "arc_verdict.json"; a = f.parent.name.split("_")[0]
        if a in read or not v.is_file(): continue
        t = f.read_text(encoding="utf-8", errors="replace"); m = ON_THE_PAGE.search(t)
        if m and not carried(v.read_text(encoding="utf-8")): out.append((a, t.count("\n", 0, m.start()) + 1))
    return out
if __name__ == "__main__":
    L = to_read(); print("corrections on an arc's page and none in its verdict file, not read yet: %d; read and not needed there: %d" % (len(L), len(READ)))
    for a, n in L: print("   %s, FINDINGS.md:%d" % (a, n))
    sys.exit(0)
