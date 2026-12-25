"""The two halves of a generation on the space read up to the half-turn: what is even (u, d, e, the neutral one) and what is odd (Q, L), each with its anomalies; what the odd forces couple;
and in which version a scalar five has to be if it is to couple the one half to the other, and what of it is then light. All fields left-handed. Exact. No data."""
import itertools
from fractions import Fraction as Q
S = [1, 1, 1, -1, -1]; Y5 = [-2, -2, -2, 3, 3]                                         # the half-turn on the five; the charge, times six, on the five
sub = [c for k in (0, 2, 4) for c in itertools.combinations(range(5), k)]              # the even forms on the five: 1 + 10 + 5bar
sign = lambda c: (-1)**sum(1 for i in c if S[i] < 0)
def name(c):
    n3, n2 = sum(1 for i in c if i < 3), sum(1 for i in c if i > 2); return {(0, 0): 'n', (0, 2): 'e', (1, 1): 'Q', (2, 0): 'u', (2, 2): 'd', (3, 1): 'L'}[n3, n2]
def anomalies(half):
    y = [sum(Y5[i] for i in c) for c in half]; tri = 0; triY = Q(0); dblY = Q(0); d2 = 0
    for c, q in zip(half, y):
        n3, n2 = sum(1 for i in c if i < 3), sum(1 for i in c if i > 2)
        if n3 == 1: tri += Q(1, 3)*1; triY += Q(q, 1)/3
        if n3 == 2: tri -= Q(1, 3)*1; triY += Q(q, 1)/3
        if n2 == 1: dblY += Q(q, 1)/2; d2 += Q(1, 2)
    return {'states': len(half), 'SU(3)^3': tri, 'SU(3)^2 Y': triY, 'SU(2)^2 Y': dblY, 'Y^3': sum(q**3 for q in y), 'Y': sum(y), 'weak doublets': d2}
for s, n in ((1, 'even'), (-1, 'odd'), (0, 'both')):
    half = [c for c in sub if s in (0, sign(c))]; print('%-5s %-16s %s' % (n, sorted(set(map(name, half))), {k: str(v) for k, v in anomalies(half).items()}))
a, b = (anomalies([c for c in sub if sign(c) == s]) for s in (1, -1)); keys = [k for k in a if k not in ('states', 'weak doublets')]
ok = [(p, q) for p, q in itertools.product(range(7), repeat=2) if all(p*a[k] + q*b[k] == 0 for k in keys)]; print('numbers of copies of the two halves, up to six, that leave no anomaly:', ok); assert ok == [(k, k) for k in range(7)]
cross = {tuple(sorted((name(c), name(tuple(sorted(set(c) - {i} | {j})))))) for c in sub for i in c for j in range(5) if j not in c and S[i] != S[j]}; print('what the twelve odd forces (one of the three to one of the two) couple:', sorted(cross), '; always the one half to the other:', all((sign(c) != sign(tuple(sorted(set(c) - {i} | {j})))) for c in sub for i in c for j in range(5) if j not in c and S[i] != S[j]))
# a scalar H in the five: ten ten H and ten fivebar H* ; the versions multiply to 1; the half-turn's S is in SU(5) and drops out
masses = {('Q', 'u'): 1, ('Q', 'd'): 1, ('L', 'e'): 1}; version = lambda x: 1 if x in 'uden' else -1
need = {version(x)*version(y) for x, y in masses}; print('version a scalar must have to give u, d and e a mass with Q, Q and L:', need)
v = need.pop(); print('in that version the parts of the scalar five with S x version = 1, which can be light:', ['triplet' if i < 3 else 'doublet' for i in range(5) if S[i]*v == 1], '; the others cannot:', ['triplet' if i < 3 else 'doublet' for i in range(5) if S[i]*v == -1])
