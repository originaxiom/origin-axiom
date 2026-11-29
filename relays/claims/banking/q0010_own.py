#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0010: an own recomputation from W itself, sharing nothing with the producer's code.
The largest orbit (under L, R and their inverses) of the points over the common point mod 125 (coordinates 0 mod 5, on the
cusp's leaf); W the six-move sum as an integer matrix; its largest eigenvalue below 6 against 2 sqrt(6 + sqrt 5);
P(x) = x^4 - 48 x^2 + 496 evaluated at W as an integer matrix and its rank taken exactly over Z (python-flint); P's
irreducibility over Q and its roots in closed form (sympy).
    python3 relays/claims/banking/q0010_own.py                 the decisive run
    python3 relays/claims/banking/q0010_own.py --plant-poly    the failing control: x^4 - 48 x^2 + 495, which must not
                                                               vanish on W's spectrum
Exit 0 when every value comes out as the card states; 1 otherwise."""
import sys
from collections import deque
import numpy as np
import sympy
import flint

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-poly"]):
    print("usage: no argument, or --plant-poly"); sys.exit(2)
C0 = 495 if ARGS == ["--plant-poly"] else 496
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False

n = 125
mv = [lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n),
      lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0])]
six = mv + [lambda v: (v[1], (v[1] * v[2] - v[0]) % n, v[2]), lambda v: ((v[0] * v[2] - v[1]) % n, v[0], v[2])]
pts = {(x, y, z) for x in range(0, n, 5) for y in range(0, n, 5) for z in range(0, n, 5)
       if (x * x + y * y + z * z - x * y * z) % n == 0}
best = set()
while pts:
    start = min(pts); seen = {start}; q = deque([start])
    while q:
        v = q.popleft()
        for f in mv:
            u = f(v)
            if u not in seen:
                seen.add(u); q.append(u)
    pts -= seen
    if len(seen) > len(best):
        best = seen
orb = sorted(best); ix = {v: i for i, v in enumerate(orb)}
W = np.zeros((len(orb), len(orb)), dtype=np.int64)
for v in orb:
    for f in six:
        W[ix[f(v)], ix[v]] += 1
ev = np.linalg.eigvalsh(W.astype(float))
below = float(ev[ev < 6 - 1e-9].max())
val = 2 * np.sqrt(6 + np.sqrt(5))
show("mod 125: largest orbit over the common point, W symmetric; largest eigenvalue below 6 against 2 sqrt(6 + sqrt 5)",
     (len(orb), bool((W == W.T).all()), "%.15f" % below, "%.15f" % val, "%.1e" % abs(below - val)),
     len(orb) == 120 and abs(below - val) < 1e-12)
Wf = flint.fmpz_mat(W.tolist())
I = flint.fmpz_mat(len(orb), len(orb))
for i in range(len(orb)):
    I[i, i] = 1
W2 = Wf * Wf
PW = W2 * W2 - 48 * W2 + C0 * I
nul = len(orb) - PW.rank()
x = sympy.symbols("x")
P = sympy.Poly(x ** 4 - 48 * x ** 2 + C0, x)
roots = sorted(sympy.nsimplify(r) for r in sympy.solve(P.as_expr(), x)) if C0 == 496 else []
show("P(x) = x^4 - 48 x^2 + %d: dim ker P(W) over Z (4 roots x multiplicity); P irreducible over Q; P(2 sqrt(6 + sqrt 5)) "
     "= 0 exactly" % C0, (nul, P.is_irreducible, sympy.simplify(P.as_expr().subs(x, 2 * sympy.sqrt(6 + sympy.sqrt(5)))) == 0),
     nul > 0 and nul % 4 == 0 and P.is_irreducible and
     sympy.simplify(P.as_expr().subs(x, 2 * sympy.sqrt(6 + sympy.sqrt(5)))) == 0)
sys.exit(0 if ok else 1)
