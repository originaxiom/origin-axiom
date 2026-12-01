#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0149 (fam3-v1-high-02, refiling Q0145; roadmap step 2, frame C's second
computation): a second computation in this seat's own code (frame_c_peer.py, step2_core.py beside this script). It
imports nothing of main's or of the producer's code and reads no file of the producer's; main's files are read as data
only (main_inputs/, pinned). No value of the frame is printed: only ratios to tolerances, deviations and counts.
Nothing is compared with any measured value.

    python3 relays/chat1_2026-12-02_peer_step2/q0149_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_step2/q0149_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-12-02_peer_step2/q0149_check.py --plant H2   # one plant alone; exits 1 if caught

THE CARD, as this seat's masked copy shows it (its digits are masked, so several of its numbers are read here): frame
C's four declared options agreeing with BIG_RUN_VALUES_v2.json (28 of 28 within "A15's 1.0 bar", read here as B1937's
tolerance, ratio at most 1); the exact rational deep-cusp limits (0, 0, 0, 0, 5/12, 5/12, 7/12) for W- and
(0, 0, 0, 0, 7/12, 7/12, 5/12) for W+, deviation below 1e-9 at y = 80 (its failure clause); the double-precision frame
breaking down high in the cusp ("IEEE float64 SVD cusp underflow > # across Im tau in {#, #, #}", read here as a
deviation above 1/50 from the extended frame at Im tau = 20, 30 and 45); B1932's float64 area file exceeding the
tolerance by more than 1.5 times (its failure clause: "B1932's float64 area file failing to exceed 1.5x bar").

WHAT THIS SEAT KNEW BEFORE: as in q0163_check.py beside this script (the frame's definitions from main's code; its own
frame compared with main's committed frame at 7 grid points and 2 heights while it was written; no option value and no
comparison with either BIG_RUN_VALUES file computed before this run; the cusp limits and the double frame's breakdown
not computed before). Not blind to the mass ratios (W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it if and only if H0 to H5
all hold:
  H0. Main's six input files match their SHA-256s.
  H1. The frame against main's committed frame, as G1 of q0163_check.py: 60 grid points within |d ln| < 1e-8, heights
      6, 10, 22 and 45 within |d ln| < 1e-12.
  H2. The 28 values against BIG_RUN_VALUES_v2.json within B1937's tolerance (the largest ratio at most 1).
  H3. At Im tau = 80 (x = 0, the end held at its height-6 value) every output of W- and of W+ is within 1e-9 of its
      limit above.
  H4. At Im tau = 20, 30 and 45 the double-precision frame differs from the extended one by more than 1/50 in |d ln| on
      some output (or is not finite).
  H5. Against B1932's uncorrected BIG_RUN_VALUES.json, the area options' largest ratio to the tolerance exceeds 1.5.
  A failure is a fault in the card as this seat reads it, in this seat's reading of a masked number, or in this seat's
  computation; the note says which.

PRIOR, by hand, before the run: H0, H1 hold; H2 as in q0163_check.py; H3 likely (the limits are the card's and the
companion card's, and the ratios fall like exp(-2 pi y / 5) or faster); H4 likely at 30 and 45, less sure at 20; H5
uncertain (B1940's correction is known to be beyond the tolerance, not by how much).

PLANTS (--control: all at once; --plant H#: one alone; exit 1 if caught):
  H0 a byte of BIG_RUN_VALUES_v2.json changed in memory;  H1 the Higgs direction's third component 1 % off;  H2 the
  worlds swapped in the comparison;  H3 the W- limits taken for W+ and the W+ limits for W-;  H4 the extended frame
  compared with itself;  H5 BIG_RUN_VALUES_v2.json read in place of the uncorrected file.

NOT CHECKED: the L_2 ODE checkpoint (the canonical end is the record's table here), B1934's transpose equality between
two charge pairs (masked), the Lyndon C01 measure bifurcation (masked), the Poincare-area and move-count options as the
card itself splits them beyond the four, its control and its cold-room referee's quadratures.
"""
import sys

import mpmath as mp
import numpy as np

import step2_core as S2

PARTS = ["H0", "H1", "H2", "H3", "H4", "H5"]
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
    res["H0"] = S2.pins(plant="H0" in PLANT)
    say("H0 main's six input files match their SHA-256s: %s" % res["H0"])
    wn, wm, n = S2.pointwise(plant="dr" if "H1" in PLANT else None)
    res["H1"] = bool(wn < 1e-8 and wm < 1e-12)
    say("H1 the frame against main's committed frame: %d grid points, max |d ln| %.1e; heights 6, 10, 22, 45, max "
        "|d ln| %.1e: %s" % (n, wn, wm, res["H1"]))
    mine, ia, pb = S2.options()
    r2 = S2.compare(mine, S2.committed("BIG_RUN_VALUES_v2.json"), swap_worlds="H2" in PLANT)
    worst2 = max(max(v) for v in r2.values())
    for opt, v in r2.items():
        print("  (information) %s against v2: |d ln| / tolerance per position %s" % (opt, ["%.2f" % x for x in v]),
              flush=True)
    res["H2"] = bool(worst2 <= 1)
    say("H2 the 28 values against BIG_RUN_VALUES_v2.json within B1937's tolerance: largest ratio %.2f: %s"
        % (worst2, res["H2"]))
    if "H3" in PLANT:
        S2.LIMITS["W-"], S2.LIMITS["W+"] = S2.LIMITS["W+"], S2.LIMITS["W-"]
    c80 = S2.cusp(80.0)
    res["H3"] = bool(c80["W-"] < mp.mpf("1e-9") and c80["W+"] < mp.mpf("1e-9"))
    say("H3 at Im tau = 80, the largest deviation from the rational cusp limits: W- %.1e, W+ %.1e: %s"
        % (float(c80["W-"]), float(c80["W+"]), res["H3"]))
    d = {y: 0.0 for y in (20.0, 30.0, 45.0)} if "H4" in PLANT else S2.underflow((20.0, 30.0, 45.0))
    res["H4"] = bool(all(v > 1 / 50 for v in d.values()))
    say("H4 the double-precision frame against the extended one at Im tau = 20, 30, 45: max |d ln| %s: %s"
        % (", ".join("inf" if v == float("inf") else "%.2e" % v for v in d.values()), res["H4"]))
    r1 = S2.compare(mine, S2.committed("BIG_RUN_VALUES_v2.json" if "H5" in PLANT else "BIG_RUN_VALUES.json"))
    wb = max(max(r1[o]) for o in S2.OPTS if "|b" in o)
    res["H5"] = bool(wb > 1.5)
    say("H5 B1932's uncorrected area options against this computation: largest ratio to the tolerance %.2f: %s"
        % (wb, res["H5"]))
    if PLANT:
        caught = {p: not res[p] for p in sorted(PLANT)}
        print("CONTROL: plants caught %s" % caught)
        return 1 if all(caught.values()) else 0
    say("VERDICT: the card holds where this seat checks it (H0-H5): %s; %s" % (all(res.values()), res))
    return 0


if __name__ == "__main__":
    np.seterr(all="ignore")
    sys.exit(main())
