#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0090. The five operator-computed invariants I(s) of a switch vector s in {0,1}^5, exactly as the card
defines them, and the response matrix R_{a,b} = 1[I_b(e_a) != I_b(0)]. mpmath and the standard library.

    python3 relays/claims/banking/code/sm2_Q0090_switches.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0090_switches.py --control  # switch 1 also exchanges the Szego poles: R must leave I_5
"""
import itertools, sys
import mpmath as mp
CONTROL = "--control" in sys.argv
mp.mp.dps = 30
z3 = mp.exp(2j * mp.pi / 3)
def I1(s):
    r = 1 if s[0] == 0 else 2
    G = mp.fsum(z3 ** (-2 * r * b * b) for b in range(3))
    L = mp.diag([z3 ** (2 * r * j * j) for j in range(3)])
    S = mp.matrix([[z3 ** (r * a * c) for c in range(3)] for a in range(3)]) / G
    C3 = S.H * L.H
    Pi = lambda q: (mp.eye(3) + z3 ** (-q) * C3 + z3 ** (-2 * q) * C3 * C3) / 3
    tr = lambda M: sum(M[i, i] for i in range(3))
    return 1 if mp.re(tr(Pi(1) - Pi(2))) > 0 else -1
tau = 2j * mp.sqrt(3)
q = mp.exp(1j * mp.pi * tau)
th1 = lambda z: mp.jtheta(1, mp.pi * z, q)
th1p0 = mp.pi * mp.jtheta(1, 0, q, 1)
Sz = lambda z, p: th1p0 * th1(z + p) / (2 * mp.pi * th1(z) * th1(p))
psi = lambda j, z: mp.fsum(mp.exp(1j * mp.pi * (3 * tau) * (n + mp.mpf(j) / 3) ** 2 + 2j * mp.pi * (3 * n + j) * z) for n in range(-8, 9))
F3 = mp.matrix([[z3 ** (a * b) / mp.sqrt(3) for b in range(3)] for a in range(3)])
def ratios(s):
    p0 = mp.mpf("0.21") + mp.mpf("0.13") * tau
    swap = s[1] == 1 or (CONTROL and s[0] == 1)
    pu, pd = (p0, -p0) if swap else (-p0, p0)
    z = [mp.mpf("0.09") + mp.mpf(k) / 3 + (k + 1) * tau / 6 for k in range(3)]
    out = {}
    for f, p in (("u", pu), ("d", pd)):
        Y = mp.matrix([[psi(j, z[k]) * Sz(z[k] + mp.mpf("0.17") * j, p) for k in range(3)] for j in range(3)])
        H = Y * Y.H
        if s[4] == 1: H = (H + F3 * H * F3.H + F3 * F3 * H * (F3 * F3).H) / 3
        ev = sorted(mp.re(e) for e in mp.eighe((H + H.H) / 2)[0])
        out[f] = mp.sqrt(ev[0] / ev[-1])          # sigma_3/sigma_1 of H^(1/2)
    return out
def I3(s):
    W = [tuple((sg * 2 if k == i else 0) for k in range(5)) for i in range(5) for sg in (1, -1)]
    par = lambda w: -1 if any(w[k] for k in range(3)) else 1
    want = 1 if s[2] == 0 else -1
    kept = [w for w in W if par(w) == want]
    dbl = [w for w in kept if w[0] == w[1] == w[2] == 0 and abs(w[3]) + abs(w[4]) == 2]
    return 1 if len(dbl) == 4 else 0
def I4(s):
    P16, P10 = (-1, -1) if s[3] == 0 else (1, 1)
    sp = [w for w in itertools.product((1, -1), repeat=5) if w.count(-1) % 2 == 0]
    vec = [tuple((sg * 2 if k == i else 0) for k in range(5)) for i in range(5) for sg in (1, -1)]
    cnt = sum(1 for v in vec for a in sp for b in sp if all(v[k] + a[k] + b[k] == 0 for k in range(5))) if P10 * P16 ** 2 == 1 else 0
    return 1 if cnt == 0 else 0
def I(s):
    r = ratios(s)
    return [I1(s), 1 if r["d"] - r["u"] > 0 else -1, I3(s), I4(s), 1 if r["u"] + r["d"] < mp.mpf("0.02") else 0], r
base, rb = I((0, 0, 0, 0, 0))
rows = []
for a in range(5):
    e = tuple(1 if i == a else 0 for i in range(5))
    v, _ = I(e)
    rows.append([1 if v[b] != base[b] else 0 for b in range(5)])
def rank2(M):
    M = [r[:] for r in M]; r = 0
    for c in range(5):
        piv = next((i for i in range(r, 5) if M[i][c]), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(5):
            if i != r and M[i][c]: M[i] = [(x + y) % 2 for x, y in zip(M[i], M[r])]
        r += 1
    return r
from sympy import Matrix
det2 = int(Matrix(rows).det()) % 2
print("DECISIVE: baseline invariants I(0) = %s (r_u = %s, r_d = %s)" % (base, mp.nstr(rb["u"], 6), mp.nstr(rb["d"], 6)))
print("DECISIVE: response matrix R = %s; F_2-rank %d, F_2-determinant %d" % (rows, rank2(rows), det2))
ok = base == [1, 1, 1, 1, 1] and rows == [[1 if i == j else 0 for j in range(5)] for i in range(5)] and rank2(rows) == 5 and det2 == 1
print("RESULT: %s" % ("R = I_5: none of the five switches is implied by the others" if ok else "R is not I_5"))
sys.exit(0 if ok and not CONTROL else 1)
