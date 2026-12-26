"""All five letters turned, a field that is its own opposite, and a sign on the two records that two letters carry: what stands on three ticks, and the numbers.  (exact)
Three ticks: the flat space whose turns are the half turns about three axes; a direction and a step carry the signs r1, r2, r3 of the group of four, and the records can carry one of these as well (its first homology is 4 x 4, B2080).
1. Matter: forms with a direction, for a product of letters without and with the sign.   2. The letters' changes: a letter goes to k letters.
3. Which kinds of the known force stand, on what, and how often: the doublets that can give mass, and the coloured triples.  The kinds are read by B2095's program.   python3 with_the_sign.py"""
import itertools, pathlib, sys
from collections import Counter
HERE = pathlib.Path(__file__).resolve().parent; (NEXT,) = HERE.parents[1].glob('B2095_*/verification'); sys.path.insert(0, str(NEXT))
import whole_list_two as w
SIGNS = {(0, 0): (1, 1, 1, 1), (1, 0): (1, 1, -1, -1), (0, 1): (1, -1, 1, -1), (1, 1): (1, -1, -1, 1)}                       # the group of four, its four signs
DIR = [(1, 0), (0, 1), (1, 1)]; plus = lambda *a: (sum(x[0] for x in a) % 2, sum(x[1] for x in a) % 2)
def constants(sign, direction):
    """{degree: number of constant forms, with a direction or not, for a product that carries this sign}; what is the same everywhere is all that has no difference on a flat space"""
    out = Counter()
    for p in range(4):
        for f in itertools.combinations(DIR, p):
            for d in (DIR if direction else [(0, 0)]): out[p] += plus(sign, d, *f) == (0, 0)
    return +out
def turn(p, direction, letters): return (-1)**(p + direction + letters)                                                       # every place, difference and letter to its opposite
def hand(p): return 1 if p % 2 else -1
def matter(signed=(3, 4), s0=(1, 0)):
    """{(product, degree, hand): number}, for all products; the letters in `signed` carry s0"""
    out = Counter()
    for k in range(6):
        for s in itertools.combinations(range(5), k):
            c = constants(plus(*([s0]*sum(i in signed for i in s) + [(0, 0)])), 1)
            for p, n in c.items():
                if turn(p, 1, k) == 1: out[s, p, hand(p)] += n
    return out
def changes(signed=(3, 4), s0=(1, 0)):
    """the letters' changes, a letter a goes to a product s: [(degree, k, weights with their number)], divergence taken off"""
    out = []
    for k in range(5):
        for sgn in (0, 1):
            inv = lambda s, a=None: (sum(i in signed for i in s) + (a in signed if a is not None else 0)) % 2; W = Counter(w.weight(s, a) for s in w.sub(k) for a in range(5) if inv(s, a) == sgn)
            if k: W.subtract(Counter(w.weight(s) for s in w.sub(k - 1) if inv(s) == sgn))
            for p, n in constants(s0 if sgn else (0, 0), 0).items():
                if turn(p, 0, k + 1) == 1 and +W: out.append((p, k, +Counter({x: n*c for x, c in W.items()})))
    return out
if __name__ == '__main__':
    print('constant forms on three ticks, by degree: no sign', dict(constants((0, 0), 0)), '; a sign', dict(constants((1, 0), 0)), '; with a direction: no sign', dict(constants((0, 0), 1)), '; a sign', dict(constants((1, 0), 1)))
    m = matter(); tot = Counter()
    for (s, p, h), n in sorted(m.items(), key=lambda z: (len(z[0][0]), z[0])): tot[s] += n
    one = {s: {(p, h): n for (t, p, h), n in m.items() if t == s} for s in tot}
    print('matter, for each product of letters: how often it stands', dict(Counter(tot.values())), '; an even number of letters has one hand and an odd number the other:', all(len({h for (p, h) in v}) == 1 and {h for (p, h) in v} == {1 if len(s) % 2 == 0 else -1} for s, v in one.items()))
    print('   without the sign, by degree', {len(s): v for s, v in one.items() if not any(i > 2 for i in s)}, '\n   with the sign, by degree', {len(s): v for s, v in one.items() if sum(i > 2 for i in s) == 1})
    rows = changes(); print('the letters\' changes, %d in all:' % sum(sum(W.values()) for _, _, W in rows))
    for p, k, W in rows: print('   degree %d, a letter goes to %d: %3d  %s' % (p, k, sum(W.values()), w.write(w.kinds(W))))
    dbl = [(p, k) for p, k, W in rows for (d, name, t, y), n in w.kinds(W).items() if d == 1 and t == 2 and abs(y) == 3 for _ in range(n)]; tri = [(p, k) for p, k, W in rows for (d, name, t, y), n in w.kinds(W).items() if d == 3 and t == 1 and abs(y) == 2 for _ in range(n)]
    print('doublets with the charge that gives mass, (degree, letters):', dbl, '; coloured triples with the charge of a doublet\'s partner:', tri)
