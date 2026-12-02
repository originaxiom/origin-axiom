#!/usr/bin/env python3
"""The figures' advisory (main's M123 point 4; WORKING_RULES "A RESULT THAT VARIES CARRIES A FIGURE"): the arcs and the
heard ledger's lines whose outputs vary and carry no plate. Said in a gate's passing sentence (views-generated), never
a refusal.

WHAT "VARIES" IS READ AS, by its form, since no tool reads meaning:
  - an arc numbered FROM or above (B2025, Listening 32, is the first the rule's cases name): one of its committed output
    files is a JSON file holding a list of three numbers or more, or a list of three tables or more sharing a numeric
    field; or a text run (*_run.txt, *.out, *.log) with three lines or more of one form "<words> <n>: ... <number>" whose n
    differ, its text runs read together (B2025 writes one level to a file);
  - a heard line: its words hold a run of three numbers or more ("8, 72, 648", "1/2 -> 1 -> 4/3").
WHAT "CARRIES A PLATE" IS: docs/figures/MANIFEST.json names a plate whose owner is the arc (a spec in its folder), or
whose `heard` list holds the line."""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
FROM = 2025
TEXT_OUT = ("*_run.txt", "*.out", "*.log")
RUN_LINE = re.compile(r"^\s*([A-Za-z][A-Za-z _'()-]*?)\s+(\d+)\s*[:=][^\n]*?(?<![\w.])(-?\d[\d.eE+-]*)")
NUM = r"-?\d+(?:[./]\d+)?"
RUN_OF_NUMBERS = re.compile(r"%s(?:\s*(?:,|->|→)\s*%s){2,}" % (NUM, NUM))


def _json_series(o):
    if isinstance(o, list):
        if sum(isinstance(v, (int, float)) and not isinstance(v, bool) for v in o) >= 3:
            return True
        tables = [v for v in o if isinstance(v, dict)]
        if len(tables) >= 3:
            shared = set.intersection(*[{k for k, v in t.items() if isinstance(v, (int, float)) and not isinstance(v, bool)}
                                        for t in tables])
            if shared:
                return True
        return any(_json_series(v) for v in o)
    if isinstance(o, dict):
        return any(_json_series(v) for v in o.values())
    return False


def _text_series(text):
    seen = {}
    for line in text.splitlines():
        m = RUN_LINE.match(line)
        if m:
            seen.setdefault(m.group(1).strip().lower(), set()).add(m.group(2))
    return any(len(ns) >= 3 for ns in seen.values())


def varies(arc_dir):
    """true when one of the arc's output files holds a series, as read above"""
    arc_dir = pathlib.Path(arc_dir)
    for f in sorted(arc_dir.rglob("*.json")):
        if f.name in ("arc_verdict.json",) or f.name.endswith((".plate.json", ".data.json")) or "figures" in f.parts:
            continue
        try:
            if _json_series(json.loads(f.read_text(encoding="utf-8"))):
                return True
        except (OSError, ValueError):
            continue
    runs = []
    for pat in TEXT_OUT:
        for f in sorted(arc_dir.rglob(pat)):
            try:
                runs.append(f.read_text(encoding="utf-8", errors="replace"))
            except OSError:
                continue
    return _text_series("\n".join(runs))           # an arc's runs read together: one level to a file is still a series


def plated(root=ROOT):
    """(the owners the manifest's plates name, the heard lines they draw)"""
    f = pathlib.Path(root) / "docs" / "figures" / "MANIFEST.json"
    try:
        plates = json.loads(f.read_text(encoding="utf-8")).get("plates") or []
    except (OSError, ValueError):
        plates = []
    return {p.get("owner") for p in plates}, {h for p in plates for h in p.get("heard") or []}


def unplated(root=ROOT):
    """(the arcs, the heard lines) whose outputs vary and that carry no plate"""
    root = pathlib.Path(root)
    owners, heard = plated(root)
    arcs = []
    for d in sorted(root.glob("frontier/B*_*")):
        m = re.match(r"B(\d+)_", d.name)
        if m and int(m.group(1)) >= FROM and d.is_dir() and "B%s" % m.group(1) not in owners and varies(d):
            arcs.append("B%s" % m.group(1))
    lines = []
    led = root / "docs" / "HEARD_LEDGER.md"
    if led.is_file():
        for line in led.read_text(encoding="utf-8", errors="replace").splitlines():
            m = re.match(r"^\| (H\d+) \|", line)
            if m and m.group(1) not in heard:
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) > 2 and RUN_OF_NUMBERS.search(cells[2]):
                    lines.append(m.group(1))
    return sorted(arcs, key=lambda a: int(a[1:])), lines


def clauses(root=ROOT):
    arcs, lines = unplated(root)
    out = []
    if arcs:
        out.append("%d arc(s) whose outputs vary carry no plate: %s" % (len(arcs), ", ".join(arcs)))
    if lines:
        out.append("%d heard line(s) whose numbers vary carry no plate: %s" % (len(lines), ", ".join(lines)))
    return out
