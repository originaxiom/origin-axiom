#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0059. The Spin(10) trilinear 10_H x 16 x 16 in the weight basis and its Kawamura filter; the Z_5
grading of E_8's roots by the node of mark 5 (the centre of SU(5) x SU(5)). sympy and the standard library.

    python3 relays/claims/banking/code/sm2_Q0059_kawamura.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0059_kawamura.py --control  # -P_5 = +1 in place of +P_5 = +1: triplet couplings must survive
"""
import itertools, sys
from fractions import Fraction as Fr
from collections import Counter
import sympy as sp
CONTROL = "--control" in sys.argv
h = Fr(1, 2)
# Spin(10): the 10 has weights +-e_i, the 16 the (+-1/2)^5 with an even number of minus signs
vec = [tuple((s if k == i else 0) for k in range(5)) for i in range(5) for s in (1, -1)]
spin = [w for w in itertools.product((h, -h), repeat=5) if sum(1 for t in w if t < 0) % 2 == 0]
mono = []
for v in vec:
    for a, b in itertools.combinations_with_replacement(range(16), 2):
        if all(v[k] + spin[a][k] + spin[b][k] == 0 for k in range(5)): mono.append((v, a, b))
per = Counter(v for v, a, b in mono)
# P_5 = diag(-1,-1,-1,+1,+1) on the 5 (and on the 5bar): colour indices 0..2 odd, doublet indices 3, 4 even
par = lambda v: -1 if any(v[k] for k in range(3)) else 1
keep = (lambda v: par(v) == -1) if CONTROL else (lambda v: par(v) == 1)
dbl = [v for v in vec if par(v) == 1]; trp = [v for v in vec if par(v) == -1]
kept = [m for m in mono if keep(m[0])]
kept_trip = [m for m in kept if par(m[0]) == -1]
print("DECISIVE: Spin(10): %d invariant monomials H psi psi (%s per vector weight); doublet states %d, triplet states %d; the filter "
      "keeps %d monomials, %d of them with a colour triplet, and drops %d" % (len(mono), sorted(set(per.values())), len(dbl), len(trp),
      len(kept), len(kept_trip), len(mono) - len(kept)))
ok = len(mono) == 40 and len(dbl) == 4 and len(trp) == 6 and len(kept) == 16 and not kept_trip and len(mono) - len(kept) == 24

# E_8: simple roots (Bourbaki), the 240 roots in the simple-root basis, graded by the coefficient of the node of mark 5
alpha = [[h, -h, -h, -h, -h, -h, -h, h], [1, 1, 0, 0, 0, 0, 0, 0], [-1, 1, 0, 0, 0, 0, 0, 0], [0, -1, 1, 0, 0, 0, 0, 0],
         [0, 0, -1, 1, 0, 0, 0, 0], [0, 0, 0, -1, 1, 0, 0, 0], [0, 0, 0, 0, -1, 1, 0, 0], [0, 0, 0, 0, 0, -1, 1, 0]]
roots = [r for r in itertools.product((-1, 0, 1), repeat=8) if sum(t * t for t in r) == 2]
roots += [r for r in itertools.product((h, -h), repeat=8) if sum(1 for t in r if t < 0) % 2 == 0]
A = sp.Matrix(alpha).T
coeff = [list(A.LUsolve(sp.Matrix([sp.Rational(t) for t in r]))) for r in roots]
assert all(all(c.is_integer for c in cs) for cs in coeff) and len(roots) == 240
highest = max(coeff, key=sum)
marks = [int(c) for c in highest]
node = marks.index(5)
grade = [int(cs[node]) % 5 for cs in coeff]
dims = [8 + grade.count(0)] + [grade.count(g) for g in range(1, 5)]
# the two A_4 factors: the grade-0 roots, split by connectedness of their simple roots in the extended diagram minus the node
others = [i for i in range(8) if i != node]
ip = lambda u, v: sum(Fr(x) * Fr(y) for x, y in zip(u, v))
low = [[-Fr(t) for t in sum((sp.Matrix([sp.Rational(x) for x in alpha[i]]) * marks[i] for i in range(8)), sp.zeros(8, 1))]]
nodes = [alpha[i] for i in others] + low
comp = []
for i, u in enumerate(nodes):
    hit = [c for c in comp if any(ip(u, nodes[j]) != 0 for j in c)]
    new = {i}.union(*hit) if hit else {i}
    comp = [c for c in comp if c not in hit] + [new]
fac = [[nodes[i] for i in c] for c in comp]
perp = {}
for g in range(1, 5):
    rs = [r for r, gg in zip(roots, grade) if gg == g]
    wts = Counter(tuple(ip(r, s) for s in fac[0]) for r in rs)
    perp[g] = (len(wts), sorted(set(wts.values())))
five = sorted(m[0] for d, m in perp.values() if d == 5)
print("DECISIVE: E_8: node of mark 5 (marks %s); grade dimensions %s; the grade-0 diagram splits into %s nodes; per grade "
      "(dimension under the first SU(5), multiplicity): %s; perp multiplicities of the 5 and 5bar: %s"
      % (marks, dims, [len(c) for c in comp], perp, five))
ok &= dims == [48, 50, 50, 50, 50] and sorted(len(c) for c in comp) == [4, 4] and five == [10, 10]
print("NOT COMPUTED: B1974's X_0(2) valence proof (adopted by the card, not claimed)")
print("RESULT: %s" % ("+P_5 = +1 filters the 40 trilinears to 16 with no triplet; 248 = 48 + 4 x 50 with perp [10, 10]" if ok
                      else "the filter or the grading does not come out"))
sys.exit(0 if ok and not CONTROL else 1)
