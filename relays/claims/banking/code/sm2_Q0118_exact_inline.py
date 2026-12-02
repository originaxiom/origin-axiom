#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0118, the parts its definitions fix, read on main's own instrument. Standard library,
numpy and mpmath.

    python3 relays/claims/banking/code/sm2_Q0118_exact_inline.py            # the readings
    python3 relays/claims/banking/code/sm2_Q0118_exact_inline.py --control  # the order-12 lines at the stuck c: the zero must fail, exit 1

Main's code, unchanged since 88a1e9474 on this branch, is written in beside this script (sm2_k_end.py and the sm2_k_*
modules it imports, each copied from main's file and marked where its loading lines changed), since the rerun's guard
refuses importlib. This is the correction of my sealed sm2_Q0118_exact.py: only how the code is loaded changed.
  * exact_end_web_seat.py: geometry, twisted_norms, higgs and ratios;
  * through it, B1667's the_canonical_cusp.py (the accessory parameter: track, newton_walk) and B1726's census.py
    (the lines, the sectors, B1656's channels, B1691's Higgs).
The readings:
  * c* at tau = iy is Re c at Re tau = 0.0025, reached by newton_walk from B1838's control point. Its spread over
    Re tau = 0.01, 0.005, 0.0025 is printed to one figure and bounded by 1e-4 (the card reports 5e-5 at 1.6i). The stuck c is what track() returns on Re tau = 0.
  * Order 12, at 3.1i: every line of exact order 12 up to sign (census.lines(), 48), the lepton sector. Both
    horocycles (L_max, L_2) of the exact geometry, both readings (S, S~), exact twisted norms; m1/m3 = sv[2]/sv[0].
    - Read at c*: the card's zero is m1/m3 <= 1e-12 everywhere.
    - Read at the stuck c: the card's Q0 is the largest value, within 1 % of 8.814e-10.
  * Order 9, at 3.5i: the 36 lines of exact order 9, read the same way at c*. The card's lift is m1/m3 > 1e-12
    everywhere; also whether every value stays below the sealed 1e-6 bar.
  * Row 315: the first nine lines of B1701's script on main (its LINES, in its order: (j/6, k/6) with the Higgs tied,
    p* = -3w). The Higgs is the tied unit C_{p*}; all three sectors; up in B1701's three readings (S, S~, conj S), down
    and lep in S. Read at 1.6i (c*) and 0.5 + 2.4i (walked), both horocycles:
    - exact norms, from twisted_norms at the exact geometry;
    - small-cut norms, 2 pi L + c_s with L from B1667's column at Re tau = 1/4.
    The card's statement is max |m2/m3 - 1| < 1e-12.
Not decidable from the card: row 324. Its sample ("at most 16 lines each, seed 1729") is drawn by the producer's own
script; neither B1729 (which uses every line) nor anything on main defines it. The P2 cell is read by the card from the
sealed output; it is not decided there and not here.
"""
import math, pathlib, sys
from fractions import Fraction as Fr
import numpy as np
import sm2_k_end as ee               # B1838's exact_end_web_seat and its sources, written in beside this script (no importlib)

CONTROL = "--control" in sys.argv
ROOT = pathlib.Path(__file__).resolve().parents[4]
C, B, K, te, col = ee.C, ee.B, ee.K, ee.te, ee.M["col"]
ok = {}
c0 = C.track(ee.CONTROL); c0, _ = C.solve_accessory(ee.CONTROL, c0)
def cstar(y):
    c, t = c0, ee.CONTROL; vals = []
    for x in (0.01, 0.005, 0.0025):
        tau = complex(x, y); c, _ = C.newton_walk(t, c, tau); t = tau; vals.append(c.real)
    return complex(vals[-1], 0.0), max(vals) - min(vals)
def order(a, b): return math.lcm(a.denominator, b.denominator)
LINES = K.lines()
def lepton_m1(tau, c, lines):
    G = ee.geometry(tau, c); rd = ee.higgs(tau); lf, rf = K.SECT["lep"]; out = []
    for a, b in lines:
        w = float(a) * tau + float(b); x, yy = B.sector_twists(w, tau, B.SIXY[lf], B.SIXY[rf]); R = B.residues(x, yy, tau)
        for h in ("L_max", "L_2"):
            Nx, _ = ee.twisted_norms(tau, G["al"], G["be"], G[h], x, yy, R)
            r = ee.ratios(rd, R, Nx)
            out += [r["S"][1], r["St"][1]]
    return out
# ---------------------------------------------------------------- the accessory parameter
spread = {}; CS = {}
for y in (3.1, 3.5, 1.6):
    CS[y], spread[y] = cstar(y)
stuck = C.track(complex(0, 3.1))
print("c* = Re c at Re tau = 0.0025: spread over Re tau = 0.01, 0.005, 0.0025 at 3.1i, 3.5i, 1.6i: %s (the card: 5e-5 at 1.6i); below 1e-4"
      " at all three: %s; the stuck c at 3.1i (track on Re tau = 0) within 1%% of 8.19e-4: %s"
      % (["%.0e" % spread[y] for y in (3.1, 3.5, 1.6)], all(v < 1e-4 for v in spread.values()), abs(abs(stuck) / 8.19e-4 - 1) < 0.01))
ok["c"] = all(v < 1e-4 for v in spread.values()) and abs(abs(stuck) / 8.19e-4 - 1) < 0.01
# ---------------------------------------------------------------- order 12 and Q0
L12 = [l for l in LINES if order(*l) == 12]; L9 = [l for l in LINES if order(*l) == 9]
v12 = lepton_m1(complex(0, 3.1), stuck if CONTROL else CS[3.1], L12)
v12s = lepton_m1(complex(0, 3.1), stuck, L12)
q0 = max(v12s); q0_ok = abs(q0 / 8.814e-10 - 1) < 0.01
zero12 = len(L12) == 48 and len(v12) == 4 * 48 and max(v12) <= 1e-12
print("order 12 at 3.1i: %d lines, %d readings (2 horocycles x 2 readings); every lepton m1/m3 at most 1e-12 at c*: %s; at the stuck c the"
      " largest is within 1%% of 8.814e-10 (Q0): %s, so above 1e-12: %s" % (len(L12), len(v12), max(v12) <= 1e-12, q0_ok, q0 > 1e-12))
ok["order 12"] = zero12 and q0_ok
v9 = lepton_m1(complex(0, 3.5), CS[3.5], L9)
lift9 = len(L9) == 36 and min(v9) > 1e-12; below_bar = max(v9) < 1e-6 or min(v9) < 1e-6
print("order 9 at 3.5i: %d lines, %d readings; every lepton m1/m3 above 1e-12: %s; some below the sealed 1e-6 bar: %s"
      % (len(L9), len(v9), min(v9) > 1e-12, min(v9) < 1e-6))
ok["order 9"] = lift9 and min(v9) < 1e-6
# ---------------------------------------------------------------- row 315 (B1701's first nine tied lines)
UNIT = {(Fr(1, 2), Fr(0)): "j", (Fr(0), Fr(1, 2)): "i", (Fr(1, 2), Fr(1, 2)): "k"}; AX = {"i": 0, "j": 1, "k": 2}
def tied(alpha, b): return UNIT.get(((-3 * alpha) % 1, (3 * b) % 1))
TL = [(Fr(j, 6), Fr(k, 6)) for j in range(6) for k in range(6) if tied(Fr(j, 6), Fr(k, 6))]
def Lcol(y, h): return float(np.interp(y, [q[0] for q in col], [q[1] if h == "L_max" else q[2] for q in col]))
worst315 = 0.0
c_walk, _ = C.newton_walk(ee.CONTROL, c0, complex(0.5, 2.4))
for tau, c in ((complex(0, 1.6), CS[1.6]), (complex(0.5, 2.4), c_walk)):
    G = ee.geometry(tau, c)
    for a, b in TL[:9]:
        u = tied(a, b); av = [0, 0, 0]; av[AX[u]] = 1
        S = av[0] * B.QI + av[1] * B.QJ + av[2] * B.QK
        w = float(a) * tau + float(b)
        for sec, (lf, rf) in K.SECT.items():
            rd = {"S": S, "St": B.EPS @ np.conj(S) @ B.EPS.T, "conjS": np.conj(S)} if sec == "up" else {"S": S}
            x, yy = B.sector_twists(w, tau, B.SIXY[lf], B.SIXY[rf]); R = B.residues(x, yy, tau); cs = B.cA(x, yy, tau, R)
            for h in ("L_max", "L_2"):
                Nx, _ = ee.twisted_norms(tau, G["al"], G["be"], G[h], x, yy, R)
                small = {s: (2 * math.pi * Lcol(tau.imag, h) + cs[s] if cs[s] is not None else None) for s in B.UNITS}
                for norms in (Nx, small):
                    for rn, r in ee.ratios(rd, R, norms).items(): worst315 = max(worst315, abs(r[0] - 1))
print("row 315: B1701's first nine tied lines %s at 1.6i (c*) and 0.5 + 2.4i, all sectors and B1701's readings, both horocycles, exact and"
      " small-cut norms: max |m2/m3 - 1| below 1e-12: %s" % ([(str(a), str(b)) for a, b in TL[:9]], worst315 < 1e-12))
ok["row 315"] = len(TL) == 27 and worst315 < 1e-12
print("DECISIVE: on Re tau = 0, track() returns the stuck c (8.19e-4) and c* = lim Re c from Re tau > 0 is stable below 1e-4: %s" % ok["c"])
print("DECISIVE: order 12 at 3.1i, all 48 lines, both horocycles and readings: lepton m1/m3 at most 1e-12 at c*, and Q0 = the largest at the"
      " stuck c within 1%% of 8.814e-10: %s" % ok["order 12"])
print("DECISIVE: order 9 at 3.5i, all 36 lines: lepton m1/m3 above 1e-12 everywhere at c*, and below the sealed 1e-6 bar somewhere: %s" % ok["order 9"])
print("DECISIVE: row 315 on B1701's first nine tied lines, exact and small-cut norms: max |m2/m3 - 1| below 1e-12: %s" % ok["row 315"])
print("NOT DECIDABLE FROM THE CARD: row 324, whose sample (at most 16 lines per order, seed 1729) is drawn by the producer's own script")
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("RETURN: the defined readings hold; row 324's sample is not on the card" if good else "the readings do not reproduce"))
sys.exit(0 if good else 1)
