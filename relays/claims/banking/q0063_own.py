#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0063: an own recomputation of the card's integer Markoff part, sharing nothing
with the producer's code, with one reading of its tangent weave reported (not banked).
  I the integer solutions of x^2 + y^2 + z^2 = xyz with |x|, |y|, |z| <= B; the equivariance |g v| = g |v| for g in
    {L, R, L^-1, R^-1}; the sign classes; each mixed-sign solution's descent (repeatedly the move that lowers the sum of
    absolute values) to one of (3, -3, -3), (-3, 3, -3), (-3, -3, 3); R^-1 L on those three.
  T (a reading) the six moves' Jacobians at (3, 3, 3): W_+ = J_L + J_X + J_R^-1, W_- = J_R + J_L^-1 + J_X^-1; the spectrum
    of W_+ + W_- and its C-basis diagonal over 3.
  Q the real roots of 3t^5 + t^4 - 13t^3 - 15t^2 - 4t + 1.
    python3 relays/claims/banking/q0063_own.py                 the decisive run
    python3 relays/claims/banking/q0063_own.py --plant-sign    the failing control: the equation x^2 + y^2 + z^2 = -xyz,
                                                               whose mixed-sign classes must differ
Exit 0 when every recomputed value comes out as the card states; 1 otherwise."""
import sys
import numpy as np
import sympy as sp

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-sign"]):
    print("usage: no argument, or --plant-sign"); sys.exit(2)
SG = -1 if ARGS == ["--plant-sign"] else 1
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False

L = lambda v: (v[0], v[2], v[0] * v[2] - v[1])
R = lambda v: (v[2], v[1], v[1] * v[2] - v[0])
Li = lambda v: (v[0], v[0] * v[1] - v[2], v[1])
Ri = lambda v: (v[0] * v[1] - v[2], v[1], v[0])
ab = lambda v: tuple(abs(c) for c in v)
B = 400
sols = [(x, y, z) for x in range(-B, B + 1) for y in range(-B, B + 1)
        for z in ([] if x * y == 0 and SG > 0 and x * x + y * y != 0 else
                  [c for c in range(-B, B + 1) if x * x + y * y + c * c == SG * x * y * c])] if False else None
# solve for z exactly: z^2 - SG xy z + (x^2 + y^2) = 0
sols = []
for x in range(-B, B + 1):
    for y in range(-B, B + 1):
        disc = (x * y) ** 2 - 4 * (x * x + y * y)
        if disc < 0:
            continue
        r = int(round(disc ** 0.5))
        for rr in (r - 1, r, r + 1):
            if rr >= 0 and rr * rr == disc:
                for z2 in (SG * x * y + rr, SG * x * y - rr):
                    if z2 % 2 == 0 and abs(z2 // 2) <= B:
                        sols.append((x, y, z2 // 2))
                break
sols = sorted(set(sols))
negs = {}
for v in sols:
    negs.setdefault(sum(c < 0 for c in v), 0)
    negs[sum(c < 0 for c in v)] += 1
equiv = all(ab(g(v)) == g(ab(v)) for v in sols for g in (L, R, Li, Ri))
def descend(v):
    while True:
        cands = [g(v) for g in (L, R, Li, Ri)]
        best = min(cands, key=lambda u: sum(abs(c) for c in u))
        if sum(abs(c) for c in best) >= sum(abs(c) for c in v):
            return v
        v = best
ends = {}
for v in sols:
    if v != (0, 0, 0) and any(c < 0 for c in v):
        e = descend(v)
        ends[e] = ends.get(e, 0) + 1
three = [(3, -3, -3), (-3, 3, -3), (-3, -3, 3)]
RiL = lambda v: Ri(L(v))
cyc = [three[0], RiL(three[0]), RiL(RiL(three[0])), RiL(RiL(RiL(three[0])))]
show("I solutions with |coordinates| <= %d; by number of negative entries; |g v| = g |v| for L, R, L^-1, R^-1 on all; "
     "the ends of the mixed-sign solutions' descent; R^-1 L on (3, -3, -3), three times" % B,
     (len(sols), dict(sorted(negs.items())), equiv, dict(sorted(ends.items())), cyc),
     set(negs) == {0, 2} and equiv and set(ends) == set(three) and set(cyc[:3]) == set(three) and cyc[3] == cyc[0])

x, y, z = sp.symbols("x y z")
mv = {"L": (x, z, x * z - y), "R": (z, y, y * z - x), "X": (y, y * z - x, z), "Li": (x, x * y - z, y),
      "Ri": (x * y - z, y, x), "Xi": (x * z - y, x, z)}
J = {k: sp.Matrix(v).jacobian([x, y, z]).subs({x: 3, y: 3, z: 3}) for k, v in mv.items()}
Wsum = J["L"] + J["X"] + J["Ri"] + J["R"] + J["Li"] + J["Xi"]
w = sp.exp(2 * sp.pi * sp.I / 3)
Fm = sp.Matrix(3, 3, lambda a, b: w ** (a * b)) / sp.sqrt(3)
diag = [sp.nsimplify(sp.simplify((Fm.H * Wsum * Fm)[i, i] / 3)) for i in range(3)]
print("DECISIVE: T (a reading, not banked) the six moves' Jacobians at (3, 3, 3): spectrum of W_+ + W_-; its C-basis "
      "diagonal over 3 %s" % ((sorted(Wsum.eigenvals().items()), [str(d) for d in diag]),))

t = sp.symbols("t")
roots = sorted(float(r) for r in sp.Poly(3 * t ** 5 + t ** 4 - 13 * t ** 3 - 15 * t ** 2 - 4 * t + 1, t).real_roots())
print("DECISIVE: Q the quintic's real roots %s; any within 1e-6 of 1.537985: %s"
      % (["%.6f" % r for r in roots], any(abs(r - 1.537985) < 1e-6 for r in roots)))
sys.exit(0 if ok else 1)
