#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0032: an own recomputation, sharing nothing with the producer's code (the orbit and
the six-move sum are this seat's own from Q0005).
  R the slow rate r, the largest eigenvalue below 6 of W = L + R + L^-1 + R^-1 + X + X^-1, on the largest orbit over the
    common point mod 27, 81, 125, 343, 625 (M = 3, 9, 5, 7, 25).
  F least-squares fits of degree 1, 2, 3 in c = cos(pi/M): the largest residuals; the fit of r^2 linear in c; the law
    r = 2 sqrt(5 + 4c).
    python3 relays/claims/banking/q0032_own.py               the decisive run
    python3 relays/claims/banking/q0032_own.py --control     the failing control: the five values replaced by a cubic in c,
                                                             which the degree-3 fit must match
Exit 0 when the run computed (its findings are in the decisive lines); 1 when the control's cubic is not recovered."""
import sys
from collections import deque
import numpy as np

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
def show(label, got):
    print("DECISIVE: %s %s" % (label, got), flush=True)

def orbit(start, n):
    mv = (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n),
          lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0]))
    seen = {start}; q = deque([start])
    while q:
        v = q.popleft()
        for f in mv:
            u = f(v)
            if u not in seen:
                seen.add(u); q.append(u)
    return seen
def largest_over_common(p, k):
    n = p ** k
    r = range(0, n, p)
    pts = {(x, y, z) for x in r for y in r for z in r if (x * x + y * y + z * z - x * y * z) % n == 0}
    best = set()
    while pts:
        o = orbit(min(pts), n); pts -= o
        if len(o) > len(best):
            best = o
    return sorted(best), n
def six_sum(pts, n):
    ix = {v: i for i, v in enumerate(pts)}
    moves = (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n),
             lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0]),
             lambda v: (v[1], (v[1] * v[2] - v[0]) % n, v[2]), lambda v: ((v[0] * v[2] - v[1]) % n, v[0], v[2]))
    W = np.zeros((len(pts), len(pts)))
    for v in pts:
        for f in moves:
            W[ix[f(v)], ix[v]] += 1
    return W

LEVELS = [(3, 3, 3), (3, 4, 9), (5, 3, 5), (7, 3, 7), (5, 4, 25)]
c, r, sizes = [], [], []
for p, k, M in LEVELS:
    pts, n = largest_over_common(p, k)
    ev = np.linalg.eigvalsh(six_sum(pts, n))
    r.append(float(ev[ev < 6 - 1e-9].max())); c.append(np.cos(np.pi / M)); sizes.append((n, M, len(pts)))
c, r = np.array(c), np.array(r)
if CONTROL:
    r = 1 + 2 * c - 3 * c ** 2 + 0.5 * c ** 3
show("R (modulus, M, orbit size) and the slow rate r", (sizes, ["%.9f" % x for x in r]))
res = {}
for d in (1, 2, 3):
    co = np.polyfit(c, r, d)
    res[d] = float(np.abs(np.polyval(co, c) - r).max())
law = float(np.abs(2 * np.sqrt(5 + 4 * c) - r).max())
co2 = np.polyfit(c, r ** 2, 1)
lin2 = float(np.abs(np.polyval(co2, c) - r ** 2).max())
tiny = lambda x: "below 1e-10" if x < 1e-10 else "%.3e" % x
show("F the largest residual of the degree-1, 2, 3 fits in c; each above 1e-10", ([tiny(res[d]) for d in (1, 2, 3)],
     all(res[d] > 1e-10 for d in (1, 2, 3))))
show("F r^2 against a linear function of c: coefficients and largest residual; r against 2 sqrt(5 + 4c): largest residual",
     (["%.9f" % x for x in co2], tiny(lin2), tiny(law)))
sys.exit(1 if CONTROL and res[3] > 1e-10 else (0 if not CONTROL else 1))
