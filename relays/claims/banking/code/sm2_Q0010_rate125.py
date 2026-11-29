#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): an independent recomputation for card Q0010 (the six-move slow rate at mod 125 and its minimal
polynomial). numpy, sympy, python-flint and the standard library; the orbit with my own code (as in my Q0005 verdict).

    python3 relays/claims/banking/code/sm2_Q0010_rate125.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0010_rate125.py --control  # P with 497 in place of 496: it must not divide charpoly(W)
"""
import sys
import numpy as np
import sympy as sp
import flint

CONTROL = "--control" in sys.argv
N, p = 125, 5
def maps(N):
    return [lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
            lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]),
            lambda v: (v[1], (v[1] * v[2] - v[0]) % N, v[2]), lambda v: ((v[0] * v[2] - v[1]) % N, v[0], v[2])]
a = np.arange(0, N, p)
pts = {(int(x), int(y), int(z)) for x in a for y in a for z in a if (x * x + y * y + z * z - x * y * z) % N == 0}
best, rest = None, set(pts)
while rest:
    s = rest.pop(); O = {s}; st = [s]
    while st:
        v = st.pop()
        for m in maps(N)[:4]:
            u = m(v)
            if u not in O: O.add(u); st.append(u)
    rest -= O
    if best is None or len(O) > len(best): best = O
O = sorted(best); idx = {v: i for i, v in enumerate(O)}; n = len(O)
rows = [[0] * n for _ in range(n)]
for v in O:
    for m in maps(N): rows[idx[m(v)]][idx[v]] += 1
ev = np.linalg.eigvalsh(np.array(rows, dtype=float)); r = max(e for e in ev if e < 6 - 1e-9)
X = sp.symbols("x")
P = X**4 - 48 * X**2 + (497 if CONTROL else 496)
irr = sp.Poly(P, X).is_irreducible
closed = 2 * sp.sqrt(6 + sp.sqrt(5))
same = sp.simplify(closed - 2 * sp.sqrt(5 + 4 * sp.cos(sp.pi / 5))) == 0
Pf = flint.fmpz_poly([int(c) for c in reversed(sp.Poly(P, X).all_coeffs())])
cp = flint.fmpz_mat(rows).charpoly()
divides = (cp % Pf) == 0
print("   mod 125: largest orbit over the common point %d readings; the rate %.15f; 2 sqrt(6 + sqrt 5) = %.15f" % (n, r, float(closed)))
print("DECISIVE: |P(rate)| = %.2e; P irreducible over Q: %s; 2 sqrt(6 + sqrt 5) = 2 sqrt(5 + 4 cos(pi/5)): %s" % (abs(float(P.subs(X, r))), irr, same))
print("DECISIVE: P divides charpoly(W) exactly over Z: %s" % divides)
ok = abs(float(P.subs(X, r))) < 1e-9 and irr and same and divides and n == 120
print("RESULT: the card's claim %s" % ("holds" if ok else "does not come out"))
sys.exit(0 if ok else 1)
