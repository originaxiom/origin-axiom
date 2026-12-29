#!/usr/bin/env python3
"""How much of the record rests on each NEGATIVE arc (main's M217, P-986): the arcs whose verdict file names it in
`depends_on`, directly, and through chains of them. Run from the root of a checkout of main:
    python3 relays/advisor_2026-12-29_the_negatives_read/rests_on.py [N]
prints the count of NEGATIVE arcs, of those something rests on, and the first N (10) by direct dependents."""
import glob, json, re, sys
A = {}
for f in glob.glob("frontier/*/arc_verdict.json"):
    m = re.match(r"frontier/(B\d+)_", f)
    try:
        A[m.group(1)] = json.load(open(f, encoding="utf-8"))
    except Exception:
        pass
ids = lambda x: re.findall(r"B\d+", json.dumps(x))
dep = {}
for b, d in A.items():
    for t in set(ids(d.get("depends_on", []))) - {b}:
        dep.setdefault(t, set()).add(b)
def chain(b):
    seen, todo = set(), [b]
    while todo:
        for y in dep.get(todo.pop(), ()):
            if y not in seen: seen.add(y); todo.append(y)
    return len(seen)
neg = [b for b, d in A.items() if d.get("verdict") == "NEGATIVE"]
print("NEGATIVE arcs: %d; something rests on %d" % (len(neg), sum(1 for b in neg if dep.get(b))))
for b in sorted(neg, key=lambda b: (-len(dep.get(b, ())), -chain(b)))[: int(sys.argv[1]) if len(sys.argv) > 1 else 10]:
    print("%-6s direct %3d  through chains %4d  | %s" % (b, len(dep.get(b, ())), chain(b), A[b]["claim_one_line"][:90]))
