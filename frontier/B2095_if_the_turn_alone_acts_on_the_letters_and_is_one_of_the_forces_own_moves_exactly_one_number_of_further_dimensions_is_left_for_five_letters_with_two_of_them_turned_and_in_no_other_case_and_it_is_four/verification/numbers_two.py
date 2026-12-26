"""How many real numbers are free in a theory in four dimensions with the Standard Model's force, if every term up to order four is written that the force allows, each with a number of its own, and like fields may be given new names?  For the list with two of five letters turned.
The method is B2089's, with SU(3), SU(2) and a charge in the place of SU(5): each product of fields is taken apart into its irreducible pieces, and the terms are read from the pieces that pair off.  Whole numbers only.
Counted: three strengths and two angles; masses of matter; two of matter and a scalar; the scalars' own terms of order one to four; less the names that change something, less the shifts of neutral scalars.   python3 numbers_two.py"""
import itertools
from collections import Counter
from whole_list_two import colour, kinds, the_list
def rep(p, q, t, y):
    """a kind by its colour part (p, q), t = weak size less one, y = six times the charge"""
    return Counter({(a, b, j, y): m for (a, b), m in colour(p, q).items() for j in range(-t, t + 1, 2)})
opp = lambda c: Counter({tuple(-x for x in w): m for w, m in c.items()})
def add(*cs):
    out = Counter()
    for c, n in cs:
        for w, m in c.items(): out[w] += n*m
    return out
def times(A, B):
    out = Counter()
    for (a, b, c, d), m in A.items():
        for (e, f, g, h), n in B.items(): out[a + e, b + f, c + g, d + h] += m*n
    return out
adams = lambda c, k: Counter({tuple(k*x for x in w): m for w, m in c.items()})
# Weyl's denominator: SU(3) in the same coordinates (differences of e), and SU(2)
W3 = Counter(); rho = (2, 1, 0)
for s in itertools.permutations(range(3)): d = [rho[s[i]] - rho[i] for i in range(3)]; W3[d[0] - d[1], d[1] - d[2]] += (-1)**sum(s[i] > s[j] for i in range(3) for j in range(i + 1, 3))
WEYL = [((a, b, c), e*f) for (a, b), e in W3.items() for c, f in ((0, 1), (-2, -1))]
def pieces(c):
    out = {}
    for l in {(w[0] + s[0], w[1] + s[1], w[2] + s[2], w[3]) for w in c for s, _ in WEYL}:
        if min(l[:3]) >= 0:
            m = sum(e*c.get((l[0] - s[0], l[1] - s[1], l[2] - s[2], l[3]), 0) for s, e in WEYL)
            if m: out[l] = m
    return out
star = lambda l: (l[1], l[0], l[2], -l[3]); pair = lambda A, B: sum(m*B.get(star(l), 0) for l, m in A.items()); Z = (0, 0, 0, 0)
def count(name, matter, real, cplx, unbroken=1, say=True):
    """matter, real and complex scalars as {(p, q, t, y): copies}; unbroken: names that change nothing, here the charge itself"""
    F = add(*[(rep(*r), n) for r, n in matter.items()]); S = add(*[(rep(*r), n) for r, n in real.items()], *[(rep(*r), n) for r, n in cplx.items()], *[(opp(rep(*r)), n) for r, n in cplx.items()])
    FF, F2 = pieces(times(F, F)), pieces(adams(F, 2)); s1, s2, s3, s4 = (pieces(adams(S, k)) for k in (1, 2, 3, 4)); S2 = times(S, S); SS = pieces(S2); g = lambda P: P.get(Z, 0)
    mass = (g(FF) + g(F2))//2; yuk = (pair(FF, s1) + pair(F2, s1))//2
    pot = (g(s1), (g(SS) + g(s2))//2, (pair(SS, s1) + 3*pair(s2, s1) + 2*g(s3))//6, (pair(SS, SS) + 6*pair(SS, s2) + 3*pair(s2, s2) + 8*pair(s3, s1) + 6*g(s4))//24)
    names = sum(n*n for n in matter.values()) + sum(n*(n - 1)//2 for n in real.values()) + sum(n*n for r, n in cplx.items()) - unbroken; out = 5 + 2*mass + 2*yuk + sum(pot) - names - pot[0]
    if say: print('%-58s masses %2d, with a scalar %4d (complex); scalars alone %-24s names %3d; free %6d' % (name, mass, yuk, pot, names, out))
    return out
def normal(r): return min(r, (r[1], r[0], r[2], -r[3]))
def gather(rows, real_neutral):
    """the scalars of a list as real and complex kinds; a kind and its opposite are one"""
    real, cplx = Counter(), Counter()
    for what, n, W in rows:
        for (d, name, t, y), m in kinds(W).items():
            p, q = next((p, q) for p in range(5) for q in range(5) if (p + 1)*(q + 1)*(p + q + 2)//2 == d and (q > p) == name.endswith('bar')); r = (p, q, t - 1, y)
            if what.startswith('letters, one to 1,') and y == 0: real[r] += n*m                                # the force's own kind, taken once, as a length
            elif r == Z: real[Z] += n*m*(1 if real_neutral else 2)
            else: cplx[normal(r)] += n*m
    return real, cplx
SM = {(1, 0, 1, 1): 3, (0, 1, 0, -4): 3, (0, 1, 0, 2): 3, (0, 0, 1, -3): 3, (0, 0, 0, 6): 3}; SMN = dict(SM); SMN[Z] = 3
if __name__ == '__main__':
    assert count('test: the Standard Model as it is in books', SM, {}, {(0, 0, 1, 3): 1}, 4) == 19
    assert count('test: with three neutral ones that have masses', SMN, {}, {(0, 0, 1, 3): 1}, 1) == 37
    rows, odd = the_list(True), the_list(False); mirror = {(q, p, t, -y): n for (p, q, t, y), n in SMN.items()}
    for name, rs, mat in (('ordinary changes as scalars', rows, SMN), ('changes of the law as scalars', odd, mirror)):
        real, cplx = gather(rs, True); dims = sum(n*sum(rep(*r).values()) for r, n in real.items()) + 2*sum(n*sum(rep(*r).values()) for r, n in cplx.items()); print('%s, %d real numbers, %d kinds' % (name, dims, len(real) + len(cplx))); count('   neutral ones real', mat, real, cplx)
        if rs is rows: count('   those of places complex', mat, gather(rs, False)[0], cplx); both = dict(real); both[Z] = 2*real[Z]; count('   all of them complex', mat, both, cplx)
        else: count('   all of them complex', mat, gather(rs, False)[0], cplx)
