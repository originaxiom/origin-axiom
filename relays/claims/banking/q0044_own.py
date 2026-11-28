#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0044: a check of the card's record against B1977's table, not a recomputation.
Frame C, which decides the card, is not rebuilt here (the verdict says why). This script reads B1977's
rates30_run.json (main's own output, a premise the card names) and checks that the 16 points the card's decisive output
names are B1977's: every eighth of its 96 rows and its five slow points (marked * in the card's output), and that the
least diagonals the card records equal the table's to the six decimals printed.
    python3 relays/claims/banking/q0044_own.py                  the decisive run
    python3 relays/claims/banking/q0044_own.py --plant-shift    the failing control: every eighth row counted from row 1,
                                                                which must not give the card's points
Exit 0 when the record agrees with the table; 1 otherwise."""
import json
import pathlib
import sys

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-shift"]):
    print("usage: no argument, or --plant-shift"); sys.exit(2)
START = 1 if ARGS == ["--plant-shift"] else 0
ROOT = pathlib.Path(__file__).resolve().parents[3]
table = json.loads((ROOT / "frontier/B1977_order_30_rates_masses_and_mixing_on_one_grid/verification/rates30_run.json")
                   .read_text(encoding="utf-8"))
# the card's recorded decisive output (card_b1977_out.txt at 957ed2cb7): point, slow mark, least diagonal
RECORD = [("1/30", "1/15", False, 1.000000), ("1/15", "29/30", False, 1.000000), ("1/5", "7/30", False, 1.000000),
          ("4/15", "1/30", True, 0.999836), ("4/15", "11/30", True, 0.999836), ("4/15", "7/10", True, 0.999836),
          ("11/30", "7/30", False, 1.000000), ("13/30", "1/5", False, 1.000000), ("8/15", "7/30", False, 1.000000),
          ("17/30", "29/30", False, 1.000000), ("19/30", "14/15", False, 1.000000), ("11/15", "3/10", True, 0.999836),
          ("11/15", "19/30", True, 0.999836), ("23/30", "1/30", False, 0.999959), ("13/15", "7/30", False, 1.000000),
          ("14/15", "11/30", False, 1.000000)]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False

rows = {(r["a"], r["b"]): r for r in table}
eighth = {(table[i]["a"], table[i]["b"]) for i in range(START, len(table), 8)}
named = {(a, b) for a, b, _, _ in RECORD}
slow = {(a, b) for a, b, s, _ in RECORD if s}
slowest = {(r["a"], r["b"]) for r in sorted(table, key=lambda r: r["V23"])[:5]}
show("B1977's table: rows; the card's 16 points all in it; the every-eighth rows (12) and the five marked slow make them "
     "up exactly; the five marked slow are the table's five rows of least V23 rate",
     (len(table), named <= set(rows), len(eighth), named == eighth | slow, len(slow), slow == slowest),
     len(table) == 96 and named <= set(rows) and named == eighth | slow and len(slow) == 5 and slow == slowest)
diffs = [abs(round(rows[(a, b)]["diag"], 6) - d) for a, b, _, d in RECORD if (a, b) in rows]
show("the recorded least diagonals against the table's 'diag', rounded to six decimals: largest difference",
     "%.1e" % max(diffs), len(diffs) == 16 and max(diffs) < 5e-7)
sys.exit(0 if ok else 1)
