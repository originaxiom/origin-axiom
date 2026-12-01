#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0163 (fam3-v1-high-01; roadmap step 2, frame C's second computation): a
second computation in this seat's own code (frame_c_peer.py, step2_core.py beside this script). It imports nothing of
main's or of the producer's code and reads no file of the producer's; main's files are read as data only (main_inputs/,
pinned). No value of the frame is printed: only ratios to tolerances, relative differences and counts. Nothing is
compared with any measured value.

    python3 relays/chat1_2026-12-02_peer_step2/q0163_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_step2/q0163_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-12-02_peer_step2/q0163_check.py --plant G2   # one plant alone; exits 1 if caught

THE CARD, as this seat's masked copy shows it: frame C's four declared options (W- and W+, by move count (a) and by area
(b)), 28 committed values in B1940's BIG_RUN_VALUES_v2.json, each within B1937's tolerance of a clean-room computation;
B1932's uncorrected BIG_RUN_VALUES.json passing on the move-count options and exceeding the tolerance on the area
options; its control's premise that the double-precision frame breaks down at Im tau = 20 by more than 1/50.

WHAT THIS SEAT KNEW BEFORE. Frame C's definitions from main's code (B1940's frame_mp.py, B1932's area_measure.py and
ergodic_both_worlds.py, B1937's tolerance), read directly; never the committed values' numbers. In writing
frame_c_peer.py this seat compared it with main's committed frame at 7 points of B1932's grid (max |d ln| 2.8e-10, at
Im tau = 6) and at heights 6 and 13 of B1940's table (0 in double precision): so G1's outcome was foreseeable. The
options' values, and every comparison with BIG_RUN_VALUES_v2.json or BIG_RUN_VALUES.json, are first computed by this
script's run. The seat's earlier work on main's frame (P-596, FR-FIB's rank; the census) did not use frame C's whole-
surface options. Not blind to the mass ratios (W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it if and only if G0 to G4
all hold:
  G0. Main's six input files match their SHA-256s (step2_core.PINS).
  G1. This seat's double-precision frame equals B1932's committed frame (fiber_grid_t90.json, key canon, the canonical
      end) at 60 seeded grid points within |d ln| < 1e-8, and its extended-precision frame equals B1940's
      (area_measure_mp.json, five columns, the end held at its height-6 value) at heights 6, 10, 22 and 45 within
      |d ln| < 1e-12.
  G2. Every one of the 28 values: |ln(v_seat / v_main)| <= B1937's tolerance against BIG_RUN_VALUES_v2.json (the largest
      ratio to the tolerance at most 1).
  G3. Against B1932's uncorrected BIG_RUN_VALUES.json: the move-count options within the tolerance (ratio <= 1 on all
      14) and the area options not (ratio > 1 on at least one of their 14).
  G4. At Im tau = 20 (x = 0, the end held), the double-precision frame differs from the extended-precision one by more
      than 1/50 in |d ln| on some output (or is not finite).
  A failure is a fault in the card as this seat reads it, or in this seat's computation; the note says which.
Information lines: the per-option largest ratios; the seat's error parts; the deviation from the cusp limits (5/12,
7/12) at Im tau = 45; the x-dependence above 6; the counts of nodes.

PRIOR, by hand, before the run: G0, G1 hold; G2 likely, the definitions being main's and the quadratures independent but
standard, with the move-count values the least certain (another sample of words, another grid); G3 holds if B1940's
correction moved the area values by more than the tolerance, which B1940's own record suggests; G4 holds (main reports
the double frame losing the first generation above about 11).

PLANTS (--control: all at once; --plant G#: one alone; exit 1 if caught):
  G0 a byte of BIG_RUN_VALUES_v2.json changed in memory;  G1 the Higgs direction's third component 1 % off;
  G2 the worlds swapped in the comparison (W- against W+'s committed values);  G3 BIG_RUN_VALUES_v2.json read in place
  of the uncorrected file;  G4 the extended frame compared with itself.

NOT CHECKED: B1659's determinant and adjugate, B1656's E7 vector, B1940's V1 and V2, the card's six planted faults and
its 12-trial scrambling, its countercheck's quadratures; the canonical end L_2 is the record's table here, as in main's
own frame, not recomputed.
"""
import sys

import numpy as np

import step2_core as S2

PARTS = ["G0", "G1", "G2", "G3", "G4"]
if "--control" in sys.argv:
    PLANT = set(PARTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
else:
    PLANT = set()


def say(text):
    print("DECISIVE: " + text, flush=True)


def main():
    res = {}
    res["G0"] = S2.pins(plant="G0" in PLANT)
    say("G0 main's six input files match their SHA-256s: %s" % res["G0"])
    wn, wm, n = S2.pointwise(plant="dr" if "G1" in PLANT else None)
    res["G1"] = bool(wn < 1e-8 and wm < 1e-12)
    say("G1 the frame against main's committed frame: %d grid points, max |d ln| %.1e; heights 6, 10, 22, 45, max "
        "|d ln| %.1e: %s" % (n, wn, wm, res["G1"]))
    mine, ia, pb = S2.options()
    print("  (information) move count: %s" % ia, flush=True)
    print("  (information) area, the seat's error parts (max relative): %s" % {k: "%.1e" % v for k, v in pb.items()},
          flush=True)
    v2 = S2.committed("BIG_RUN_VALUES_v2.json")
    r2 = S2.compare(mine, v2, swap_worlds="G2" in PLANT)
    worst2 = max(max(v) for v in r2.values())
    for opt, v in r2.items():
        print("  (information) %s against v2: |d ln| / tolerance per position %s" % (opt, ["%.2f" % x for x in v]),
              flush=True)
    res["G2"] = bool(worst2 <= 1)
    say("G2 the 28 values against BIG_RUN_VALUES_v2.json within B1937's tolerance: largest ratio %.2f: %s"
        % (worst2, res["G2"]))
    v1 = S2.committed("BIG_RUN_VALUES_v2.json" if "G3" in PLANT else "BIG_RUN_VALUES.json")
    r1 = S2.compare(mine, v1)
    wa = max(max(r1[o]) for o in S2.OPTS if "|a" in o)
    wb = max(max(r1[o]) for o in S2.OPTS if "|b" in o)
    res["G3"] = bool(wa <= 1 and wb > 1)
    say("G3 against B1932's uncorrected file: move count largest ratio %.2f (within), area largest ratio %.2f "
        "(beyond): %s" % (wa, wb, res["G3"]))
    if "G4" in PLANT:
        d = {20.0: 0.0}
    else:
        d = S2.underflow((20.0,))
    res["G4"] = bool(d[20.0] > 1 / 50)
    say("G4 the double-precision frame at Im tau = 20 against the extended one: max |d ln| %s: %s"
        % ("inf" if d[20.0] == float("inf") else "%.2e" % d[20.0], res["G4"]))
    c45 = S2.cusp(45.0)
    print("  (information) at Im tau = 45, the largest deviation from the cusp limits: W- %.1e, W+ %.1e"
          % (float(c45["W-"]), float(c45["W+"])), flush=True)
    if PLANT:
        caught = {p: not res[p] for p in sorted(PLANT)}
        print("CONTROL: plants caught %s" % caught)
        return 1 if all(caught.values()) else 0
    say("VERDICT: the card holds where this seat checks it (G0-G4): %s; %s" % (all(res.values()), res))
    return 0


if __name__ == "__main__":
    np.seterr(all="ignore")
    sys.exit(main())
