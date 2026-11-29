#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0064: an own recomputation of the parts of the card its definitions fix, sharing
nothing with the producer's code.
  G O_81 = <L, R> (3, 3, 3) by search; G_81 = <L, R> on it as permutations, its order; T = <L^2, R^2>: order, abelian,
    normal, the multiset of element orders (against (Z/18)^2); L^18 (3, 3, 3).
  W (a finding) whether F(x, y, z) = (x, -y, -z) is a symmetry of the moves on O_81; W_+ = L + X + R^-1 (B2014's walk)
    as a push-forward matrix, and how close its eigenvalue moduli come to lambda* = sqrt(mu+), mu+ the larger root of
    mu^2 - (1 + 4 cos(pi/9)) mu + 4.
  Q O_243 and the classes of its points under the normal closure of (LR)^3 in <L, R>; V_3 = (1/2) grad(x^2 + y^2 + z^2) x grad(xyz) over Z on (+-1)^3;
    the limit of (4s + 6)/(s + 6).
    python3 relays/claims/banking/q0064_own.py                  the decisive run
    python3 relays/claims/banking/q0064_own.py --plant-torus    the failing control: the torus <L^3, R^3> in place of
                                                                <L^2, R^2>, which must not be (Z/18)^2 of order 324
Exit 0 when every recomputed value comes out as the card states; 1 otherwise."""
import sys
from collections import deque, Counter
from fractions import Fraction
import numpy as np

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-torus"]):
    print("usage: no argument, or --plant-torus"); sys.exit(2)
PLANT = ARGS == ["--plant-torus"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False


def mv(n):
    return dict(L=lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), R=lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n),
                Li=lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), Ri=lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0]),
                X=lambda v: (v[1], (v[1] * v[2] - v[0]) % n, v[2]), Xi=lambda v: ((v[0] * v[2] - v[1]) % n, v[0], v[2]))


def orbit(n):
    m = mv(n); seen = {(3, 3, 3)}; q = deque([(3, 3, 3)])
    while q:
        v = q.popleft()
        for k in ("L", "R", "Li", "Ri"):
            u = m[k](v)
            if u not in seen:
                seen.add(u); q.append(u)
    return sorted(seen)

n = 81
O = orbit(n); ix = {v: i for i, v in enumerate(O)}; m = mv(n)
pL = tuple(ix[m["L"](v)] for v in O); pR = tuple(ix[m["R"](v)] for v in O)
comp = lambda a, b: tuple(a[b[i]] for i in range(len(a)))
def gen(gens):
    e = tuple(range(len(O))); seen = {e}; q = deque([e])
    while q:
        a = q.popleft()
        for g in gens:
            b = comp(g, a)
            if b not in seen:
                seen.add(b); q.append(b)
    return seen
G = gen([pL, pR])
L2, R2 = (comp(pL, comp(pL, pL)), comp(pR, comp(pR, pR))) if PLANT else (comp(pL, pL), comp(pR, pR))
T = gen([L2, R2])
abelian = comp(L2, R2) == comp(R2, L2)
def inverse(p):
    out = [0] * len(p)
    for i, v in enumerate(p):
        out[v] = i
    return tuple(out)
normal = all(comp(comp(g, t), inverse(g)) in T for g in (pL, pR) for t in (L2, R2))
def order(p):
    e = tuple(range(len(p))); k, q = 1, p
    while q != e:
        q = comp(q, p); k += 1
    return k
orders = Counter(order(t) for t in T)
z18 = Counter()
from math import gcd
for a in range(18):
    for b in range(18):
        o = 1
        while (o * a) % 18 or (o * b) % 18:
            o += 1
        z18[o] += 1
v = (3, 3, 3)
for _ in range(18):
    v = m["L"](v)
show("G O_81 points; |G_81|; |<L^2, R^2>|, abelian, normal, element orders as (Z/18)^2's; L^18 (3, 3, 3) mod 81",
     (len(O), len(G), len(T), abelian, normal, orders == z18, v),
     len(O) == 648 and len(G) == 1944 and len(T) == 324 and abelian and normal and orders == z18 and v == (3, 78, 78))

# W_+ on O_81 and the card's rate (a finding, not a pass condition: the card's operator is not defined)
F = lambda v: (v[0], (-v[1]) % n, (-v[2]) % n)
fcomm = all(F(m[k](u)) == m[k](F(u)) for u in O for k in ("L", "R", "X"))
N = len(O)
Wp = np.zeros((N, N))
for u in O:
    for k in ("L", "X", "Ri"):
        Wp[ix[m[k](u)], ix[u]] += 1
ev = np.linalg.eigvals(Wp)
mu = ((1 + 4 * np.cos(np.pi / 9)) + np.sqrt((1 + 4 * np.cos(np.pi / 9)) ** 2 - 16)) / 2
lam = np.sqrt(mu)
print("DECISIVE: W (x, -y, -z) commutes with L, R and X on O_81 (a symmetry?); lambda* = sqrt(mu+) at pi/9; the closest "
      "eigenvalue modulus of W_+ = L + X + R^-1 on O_81; its largest modulus %s"
      % ((fcomm, "%.9f" % lam, "%.3f" % float(np.min(np.abs(np.abs(ev) - lam))), "%.6f" % float(np.abs(ev).max())),))

# O_243 under (LR)^3, V_3, the Markoff limit
O3 = orbit(243); m3 = mv(243); i3 = {u: i for i, u in enumerate(O3)}
p3 = {k: tuple(i3[m3[k](u)] for u in O3) for k in ("L", "R")}
c3 = lambda a, b: tuple(a[b[i]] for i in range(len(a)))
lr = c3(p3["L"], p3["R"]); lr3 = c3(lr, c3(lr, lr))
inv3 = lambda p_: tuple(sorted(range(len(p_)), key=lambda i: p_[i]))
conj, front = {lr3}, [lr3]
while front:                                          # the normal closure's generators: conjugates of (LR)^3
    nxt = []
    for h in front:
        for g in (p3["L"], p3["R"], inv3(p3["L"]), inv3(p3["R"])):
            k = c3(c3(g, h), inv3(g))
            if k not in conj:
                conj.add(k); nxt.append(k)
    front = nxt
par = list(range(len(O3)))
def fnd(a):
    while par[a] != a:
        par[a] = par[par[a]]; a = par[a]
    return a
for g in conj:
    for i in range(len(O3)):
        a, b = fnd(i), fnd(g[i])
        if a != b:
            par[a] = b
classes = len({fnd(i) for i in range(len(O3))})
cyc, seen = 0, set()
for i in range(len(O3)):
    if i in seen:
        continue
    cyc += 1; w = i
    while w not in seen:
        seen.add(w); w = lr3[w]
V3 = [(x * (y * y - z * z), y * (z * z - x * x), z * (x * x - y * y)) for x in (1, -1) for y in (1, -1) for z in (1, -1)]
lim = [Fraction(4 * s + 6, s + 6) for s in (10 ** 3, 10 ** 6, 10 ** 9)]
gap_exact = all(4 - Fraction(4 * s + 6, s + 6) == Fraction(18, s + 6) for s in (10 ** 3, 10 ** 6, 10 ** 9))   # -> 0
show("Q O_243 points; classes under the normal closure of (LR)^3 (the quotient by (LR)^3 = 1); under (LR)^3 alone; V_3 over Z on (+-1)^3 all zero; (4s + 6)/(s + 6) at s = 1e3, 1e6, 1e9, and 4 minus it equal to 18/(s + 6) exactly",
     (len(O3), classes, cyc, all(c == (0, 0, 0) for c in V3), ["%.9f" % float(x) for x in lim], gap_exact),
     len(O3) == 5832 and classes == 648 and all(c == (0, 0, 0) for c in V3) and gap_exact)
sys.exit(0 if ok else 1)
