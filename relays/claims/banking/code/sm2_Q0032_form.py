#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): an independent recomputation for card Q0032 (whether the six-move slow rate is a polynomial in
cos(pi/M) of degree 1 to 3, and whether it is a function of cos(pi/M) alone). numpy and the standard library; the rates computed
with my own code (my Q0005 computation, written out here), M read off each rate as there.

    python3 relays/claims/banking/code/sm2_Q0032_form.py            # the fits and the closed form
    python3 relays/claims/banking/code/sm2_Q0032_form.py --control  # the rates replaced by 1 + c + c^2 + c^3: a cubic must fit
"""
import math, sys
import numpy as np

CONTROL = "--control" in sys.argv
def maps(N):
    return [lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
            lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]),
            lambda v: (v[1], (v[1] * v[2] - v[0]) % N, v[2]), lambda v: ((v[0] * v[2] - v[1]) % N, v[0], v[2])]
def largest_orbit(p, k):
    N = p ** k
    a = np.arange(0, N, p, dtype=np.int64)
    X, Y, Z = np.meshgrid(a, a, a, indexing="ij")
    on = (X * X + Y * Y + Z * Z - X * Y * Z) % N == 0
    pts = set(zip(X[on].tolist(), Y[on].tolist(), Z[on].tolist()))
    M = maps(N)[:4]; best, rest = None, set(pts)
    while rest:
        s = rest.pop(); O = {s}; st = [s]
        while st:
            v = st.pop()
            for m in M:
                u = m(v)
                if u not in O: O.add(u); st.append(u)
        rest -= O
        if best is None or len(O) > len(best): best = O
    return sorted(best)
rates, Ms = [], []
for p, k in ((3, 3), (3, 4), (5, 3), (7, 3), (5, 4)):
    N = p ** k; O = largest_orbit(p, k); idx = {v: i for i, v in enumerate(O)}; n = len(O)
    A = np.zeros((n, n))
    for v in O:
        for m in maps(N): A[idx[m(v)], idx[v]] += 1
    ev = np.linalg.eigvalsh(A); r = max(e for e in ev if e < 6 - 1e-9)
    theta = math.acos((r * r / 4 - 5) / 4); M = round(math.pi / theta)
    rates.append(r); Ms.append(M)
c = np.array([math.cos(math.pi / M) for M in Ms]); r = np.array(rates)
if CONTROL: r = 1 + c + c ** 2 + c ** 3
fits = {}
for d in (1, 2, 3):
    co = np.polyfit(c, r, d); fits[d] = float(np.max(np.abs(np.polyval(co, c) - r)))
closed = float(np.max(np.abs(2 * np.sqrt(5 + 4 * c) - r)))
print("   levels mod 27, 81, 125, 343, 625: M = %s, c = %s, r = %s" % (Ms, [round(x, 6) for x in c], [round(x, 12) for x in r]))
print("DECISIVE: largest residual of the least-squares polynomial in c of degree 1, 2, 3: %s" % ["%.2e" % fits[d] for d in (1, 2, 3)])
print("DECISIVE: largest residual of r = 2 sqrt(5 + 4c): %.2e (r is a function of c alone)" % closed)
fits_none = all(fits[d] > 1e-10 for d in (1, 2, 3))
print("RESULT: no polynomial of degree <= 3 fits: %s; but r = 2 sqrt(5 + 4 cos(pi/M)) holds to %.1e, so the card's 'not a function "
      "of cos(pi/M) alone' and its refutation of LISTENING 29 do not follow" % (fits_none, closed))
ok = fits_none and closed < 1e-12 and not CONTROL
sys.exit(0 if ok else 1)
