#!/usr/bin/env python3
"""M47: B2089. Exact. python3 check.py
A. the invariants of the scalars by characters (weights, power sums, Weyl's formula).  B. the laws beside d that keep colour and charge."""
import itertools, sympy as sp
from sympy.combinatorics import Permutation
from collections import Counter
from fractions import Fraction
N = 5
def nz(w): m = min(w); return tuple(x - m for x in w)                       # weights of SU(5): up to (1,1,1,1,1)
def mul(a, b):
    o = Counter()
    for p, m in a.items():
        for q, n in b.items(): o[nz([x + y for x, y in zip(p, q)])] += m * n
    return o
def add(*L):
    o = Counter()
    for c, a in L:
        for p, m in a.items(): o[p] += c * m
    return o
pw = lambda a, k: Counter({nz([k * x for x in p]): m for p, m in a.items()}); conj = lambda a: Counter({nz([-x for x in p]): m for p, m in a.items()})
ext = lambda k: Counter(nz([int(i in s) for i in range(N)]) for s in itertools.combinations(range(N), k)); one = Counter({(0,) * N: 1})
r5, r10 = ext(1), ext(2); b5, b10 = conj(r5), conj(r10); r24 = add((1, mul(r5, b5)), (-1, one)); r40b = add((1, mul(ext(3), b5)), (-1, r10)); r45 = add((1, mul(r10, b5)), (-1, r5)); r15b = add((1, mul(ext(4), b5)), (-1, ext(3)))
rho = tuple(N - 1 - i for i in range(N)); W = [(Permutation(list(s)).signature(), nz([rho[i] - r for i, r in zip(s, rho)])) for s in itertools.permutations(range(N))]
inv = lambda a: sum(sg * a.get(nz([-x for x in w]), 0) for sg, w in W)      # how often the trivial one is in it
def sym(a):
    p1, p2, p3, p4 = a, pw(a, 2), pw(a, 3), pw(a, 4); q2 = mul(p1, p1); h2 = add((1, q2), (1, p2)); h3 = [(1, mul(q2, p1)), (3, mul(p1, p2)), (2, p3)]; out = [inv(p1), Fraction(inv(h2), 2), Fraction(sum(c * inv(x) for c, x in h3), 6)]
    out.append(Fraction(inv(mul(q2, q2)) + 6 * inv(mul(q2, p2)) + 3 * inv(mul(p2, p2)) + 8 * inv(mul(p1, p3)) + 6 * inv(p4), 24)); return [int(x) for x in out]
cx = lambda a: add((1, a), (1, conj(a))); L = add((1, r24), (1, cx(r40b)), (3, cx(r5)), (3, cx(r10)))
print("A. plain, a 24 and a 5:", sym(add((1, r24), (1, cx(r5)))))
a = sym(add((1, L), (3, one))); print("   the list of B2088, neutral ones real:", a, " free:", 2 * (6 + 126) + sum(a) + 2 - 49 - 3)
b = sym(add((1, L), (1, r24), (3, one))); print("   the same with the 24 complex, that is twice:", b, " more by", sum(b) - sum(a), "before names")
# B. brackets [e5, .] and all others: which are left alone by SU(3) on e1..e3 and the charge (letters: colour -1/3, e4 +1, e5 0)
idx = [(p, q, r) for p, q in itertools.combinations(range(5), 2) for r in range(5)]; ix = {t: i for i, t in enumerate(idx)}
def E(i, j): M = sp.zeros(5); M[i, j] = 1; return M
def coef(f, p, q, r): return 0 if p == q else f[ix[p, q, r]] if p < q else -f[ix[q, p, r]]
def act(M, f): return [sum(M[r, s] * coef(f, p, q, s) for s in range(5)) - sum(M[s, p] * coef(f, s, q, r) + M[s, q] * coef(f, p, s, r) for s in range(5)) for p, q, r in idx]
f = sp.symbols("f0:50"); col = [E(i, j) for i in range(3) for j in range(3) if i != j] + [E(0, 0) - E(1, 1), E(1, 1) - E(2, 2)]; Q = sp.diag(*[sp.Rational(-1, 3)] * 3, 1, 0)
eqs = [e for M in col + [Q] for e in act(M, f)]; tr = [sum(coef(f, p, q, q) for q in range(5)) for p in range(5)]
lin = lambda es: sp.Matrix([[sp.diff(e, x) for x in f] for e in es if e != 0]).nullspace()
show = lambda v: {("e%d" % (p + 1), "e%d" % (q + 1), "e%d" % (r + 1)): v[ix[p, q, r]] for p, q, r in idx if v[ix[p, q, r]] != 0}
al = lin(eqs); un = lin(eqs + tr); print("B. brackets that keep colour and charge: %d in all; with the measure kept: %d: %s" % (len(al), len(un), [show(v / v[ix[3, 4, 3]]) for v in un]))
v = list(un[0]); jac = all(sp.simplify(sum(coef(v, a_, b_, s) * coef(v, s, c_, t) + coef(v, b_, c_, s) * coef(v, s, a_, t) + coef(v, c_, a_, s) * coef(v, s, b_, t) for s in range(5))) == 0 for a_, b_, c_ in itertools.combinations(range(5), 3) for t in range(5)); print("   Jacobi's rule:", jac)
B = [E(i, j) for i in range(5) for j in range(5) if i != j] + [E(i, i) - E(i + 1, i + 1) for i in range(4)]; H = [E(i, j) - E(j, i) for i, j in itertools.combinations(range(5), 2)] + [sp.I * (E(i, j) + E(j, i)) for i, j in itertools.combinations(range(5), 2)] + [sp.I * (E(i, i) - E(i + 1, i + 1)) for i in range(4)]
real = sp.Matrix([[*(sp.re(x) for x in act(M, v)), *(sp.im(x) for x in act(M, v))] for M in H]); print("   of the 24 forces it leaves", 24 - real.rank(), "(8 of colour and 1 of charge)")
S3 = [E(i, j) for i, j in ((3, 4), (4, 3))]; print("   the 24's own split, colour x weak x U(1), leaves of all brackets with the measure kept:", len(lin([e for M in col + S3 + [sp.diag(2, 2, 2, -3, -3)] for e in act(M, f)] + tr)))
