#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0047's Ad(2T) parabolic rigidity, recomputed. sympy and the standard library, exact over Q; the
presentations and peripheral curves are my own SnapPy 3.3.2 extraction (sm2_Q0026_census.json beside this script).

    python3 relays/claims/banking/code/sm2_Q0047_rigidity.py            # the twelve manifolds
    python3 relays/claims/banking/code/sm2_Q0047_rigidity.py --control  # the trivial coefficients R^3 in place of Ad: H^0 must be 3

2T: the 24 Hurwitz unit quaternions; Ad(q) the 3 x 3 matrix of x -> q x q^-1 on (i, j, k) (signed permutations). For every
surjection rho onto 2T: H^0, Z^1 (the relators' Fox map), B^1, H^1, and H^1_par = {u in Z^1 : u restricted to the cusp's two
peripheral curves is a coboundary there} / B^1.
"""
import itertools, json, pathlib, sys
from fractions import Fraction as Fr
import sympy as sp

CONTROL = "--control" in sys.argv
DATA = {m["name"]: m for m in json.loads((pathlib.Path(__file__).resolve().parent / "sm2_Q0026_census.json").read_text())["manifolds"]}
NAMES = ["m004", "m247", "m266", "s070", "s099", "s136", "s447", "s560", "s820", "s850", "m003", "m000"]
def qm(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return (a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 + a2*b3 - a3*b2, a0*b2 - a1*b3 + a2*b0 + a3*b1, a0*b3 + a1*b2 - a2*b1 + a3*b0)
h = Fr(1, 2)
units = [tuple(Fr(s) if k == i else Fr(0) for k in range(4)) for i in range(4) for s in (1, -1)]
units += [tuple(h * s for s in sg) for sg in itertools.product((1, -1), repeat=4)]
assert len(units) == 24
idx = {u: i for i, u in enumerate(units)}
T = [[idx[qm(a, b)] for b in units] for a in units]
e = idx[(1, 0, 0, 0)]
inv = [next(j for j in range(24) if T[i][j] == e) for i in range(24)]
conj = lambda q: (q[0], -q[1], -q[2], -q[3])
def Ad(i):
    if CONTROL: return sp.eye(3)
    q = units[i]; cols = []
    for b in ((0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)):
        r = qm(qm(q, tuple(Fr(x) for x in b)), conj(q)); cols.append([int(r[1]), int(r[2]), int(r[3])])
    return sp.Matrix(cols).T
ADS = [Ad(i) for i in range(24)]
def word(img, w):
    x = e
    for c in w:
        g = img[ord(c.lower()) - 97]; x = T[x][g if c.islower() else inv[g]]
    return x
def gen_size(gens):
    S = {e} | set(gens); fr = list(S)
    while fr:
        nx = []
        for a in fr:
            for g in gens:
                b = T[a][g]
                if b not in S: S.add(b); nx.append(b)
        fr = nx
    return len(S)
def fox(img, w, ng):
    """the 3 x 3ng matrix of u -> u(w) for the cocycle rule u(xy) = u(x) + Ad(x) u(y)"""
    M = sp.zeros(3, 3 * ng); pref = e
    for c in w:
        k = ord(c.lower()) - 97; g = img[k]
        blk = ADS[pref] if c.islower() else -ADS[T[pref][inv[g]]]
        M[:, 3 * k:3 * k + 3] += blk
        pref = T[pref][g if c.islower() else inv[g]]
    return M
results = {}
for name in NAMES:
    m = DATA[name]; ng = len(m["gens"])
    dims = set()
    for img in itertools.product(range(24), repeat=ng):
        if any(word(img, w) != e for w in m["rels"]) or gen_size(list(img)) != 24: continue
        A = [ADS[g] for g in img]
        H0 = 3 - sp.Matrix.vstack(*[a - sp.eye(3) for a in A]).rank()
        d1 = sp.Matrix.vstack(*[fox(img, w, ng) for w in m["rels"]]) if m["rels"] else sp.zeros(1, 3 * ng)
        dZ = 3 * ng - d1.rank(); dB = 3 - H0; H1 = dZ - dB
        pm, pl = m["periph"]
        Am, Al = ADS[word(img, pm)], ADS[word(img, pl)]
        sysM = sp.Matrix.vstack(sp.Matrix.hstack(d1, sp.zeros(d1.shape[0], 3)),
                                sp.Matrix.hstack(fox(img, pm, ng), -(Am - sp.eye(3))),
                                sp.Matrix.hstack(fox(img, pl, ng), -(Al - sp.eye(3))))
        sol = 3 * ng + 3 - sysM.rank()
        vonly = 3 - sp.Matrix.vstack(Am - sp.eye(3), Al - sp.eye(3)).rank()
        H1par = (sol - vonly) - dB
        dims.add((H0, H1, H1par))
    results[name] = sorted(dims)
for n in NAMES: print("   %s: (dim H^0, dim H^1, dim H^1_par) over its 2T surjections: %s" % (n, results[n]))
ori = [n for n in NAMES if n != "m000"]
ok = all(results[n] == [(0, 1, 0)] for n in ori) and results["m000"] == [(0, 0, 0)]
print("DECISIVE: every surjection onto 2T: H^0 = 0 and H^1_par = 0 on all twelve; H^1 = 1 on the eleven orientable, 0 on m000: %s" % ok)
print("NOT COMPUTED: the invariant trace fields and arithmeticity, the gluing certificates, Chern-Simons and mirror symmetry, the F_25 "
      "cusp spectra and their reflection, the 3-generator census closure and s754")
print("RESULT: the Ad(2T) rigidity %s; the card is not decidable as filed" % ("holds" if ok and not CONTROL else "does not come out as stated"))
sys.exit(0 if ok and not CONTROL else 1)
