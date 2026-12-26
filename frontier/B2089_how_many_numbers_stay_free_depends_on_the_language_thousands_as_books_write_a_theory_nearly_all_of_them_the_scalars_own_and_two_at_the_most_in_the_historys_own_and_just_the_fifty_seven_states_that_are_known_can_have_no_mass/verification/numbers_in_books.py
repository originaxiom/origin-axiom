"""How many real numbers are free in a theory in four dimensions with SU(5), if every term up to order four is written that SU(5) allows, each with a number of its own, and like fields may be given new names?
Whole numbers only: each product of fields is taken apart into its irreducible pieces, and the terms are read from the pieces that pair off.
Counted: the force's strength and its angle; masses of matter; couplings of two of matter and a scalar; the scalars' own terms of order one to four; less the names that change something, less the shifts of neutral scalars.   python3 numbers_in_books.py"""
import itertools
from collections import Counter
norm = lambda w: tuple(x - w[4] for x in w[:4])
sub = lambda k: [tuple(int(i in s) for i in range(5)) for s in itertools.combinations(range(5), k)]
ch = lambda ws: Counter(norm(w) for w in ws)
def add(*cs):
    out = Counter()
    for c, n in cs:
        for w, m in c.items(): out[w] += n*m
    return Counter({w: m for w, m in out.items() if m})
def letter_to(k): return add((ch([tuple(x - (i == j) for j, x in enumerate(s)) for s in sub(k) for i in range(5)]), 1), (ch(sub(k - 1)) if k else Counter(), -1))      # a letter goes to k letters, no divergence
opp = lambda c: Counter({tuple(-x for x in w): m for w, m in c.items()})
R = {'1': ch(sub(0)), '5': ch(sub(1)), '10': ch(sub(2)), '10bar': ch(sub(3)), '5bar': ch(sub(4)), '24': letter_to(1), '40bar': letter_to(3), '45': letter_to(2), '15bar': letter_to(4)}
rho = (4, 3, 2, 1, 0); WEYL = Counter()
for p in itertools.permutations(range(5)): WEYL[norm(tuple(rho[p[i]] - rho[i] for i in range(5)))] += (-1)**sum(p[i] > p[j] for i in range(5) for j in range(i + 1, 5))
def times(a, b):
    out = Counter()
    for x, m in a.items():
        for y, n in b.items(): out[(x[0] + y[0], x[1] + y[1], x[2] + y[2], x[3] + y[3])] += m*n
    return out
adams = lambda c, k: Counter({tuple(k*x for x in w): m for w, m in c.items()})
def pieces(c):
    out = {}
    for l in {tuple(w[i] + s[i] for i in range(4)) for w in c for s in WEYL}:
        if l[0] >= l[1] >= l[2] >= l[3] >= 0:
            m = sum(e*c.get(tuple(l[i] - s[i] for i in range(4)), 0) for s, e in WEYL.items())
            if m: out[l] = m
    return out
star = lambda l: (l[0], l[0] - l[3], l[0] - l[2], l[0] - l[1]); pair = lambda A, B: sum(m*B.get(star(l), 0) for l, m in A.items()); Z = (0, 0, 0, 0)
def count(name, matter, real, cplx, unbroken, say=True):
    """matter, real and complex scalars as {kind: copies}; unbroken: names that change no term"""
    F = add(*[(R[r], n) for r, n in matter.items()]); S = add(*[(R[r], n) for r, n in real.items()], *[(R[r], n) for r, n in cplx.items()], *[(opp(R[r]), n) for r, n in cplx.items()])
    FF, F2 = pieces(times(F, F)), pieces(adams(F, 2)); s1, s2, s3, s4 = (pieces(adams(S, k)) for k in (1, 2, 3, 4)); SS = pieces(times(S, S)); g = lambda P: P.get(Z, 0)
    mass = (g(FF) + g(F2))//2; yuk = (pair(FF, s1) + pair(F2, s1))//2
    pot = (g(s1), (g(SS) + g(s2))//2, (pair(SS, s1) + 3*pair(s2, s1) + 2*g(s3))//6, (pair(SS, SS) + 6*pair(SS, s2) + 3*pair(s2, s2) + 8*pair(s3, s1) + 6*g(s4))//24)
    names = sum(n*n for n in matter.values()) + sum(n*(n - 1)//2 for n in real.values()) + sum(n*(2*n - 1) if r == '1' else n*n for r, n in cplx.items()) - unbroken; out = 2 + 2*mass + 2*yuk + sum(pot) - names - pot[0]
    if say: print('%-52s masses %2d, with a scalar %3d (complex); scalars alone %-22s names %2d; free %5d' % (name, mass, yuk, pot, names, out))
    return out
G3 = {'1': 3, '10': 3, '5bar': 3}
def table(say=True):
    return [count('plain: three times 10 and 5-bar, a 24 and a 5', {'10': 3, '5bar': 3}, {'24': 1}, {'5': 1}, 1, say),
            count('the force and the matter of the list alone', G3, {}, {}, 17, say),
            count('the list of B2088, neutral scalars real', G3, {'24': 1, '1': 3}, {'5': 3, '10bar': 3, '40bar': 1}, 0, say), count('   the same, neutral scalars complex', G3, {'24': 1}, {'5': 3, '10bar': 3, '1': 3, '40bar': 1}, 0, say),
            count('its scalars read as changes of the law, real', G3, {'1': 3}, {'5bar': 4, '45': 1, '15bar': 1, '10': 3}, 0, say), count('   the same, neutral scalars complex', G3, {}, {'5bar': 4, '45': 1, '15bar': 1, '1': 3, '10': 3}, 0, say)]
if __name__ == '__main__': print('free numbers:', table())
