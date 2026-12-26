"""Two of five letters turned: all that stands, sorted by the Standard Model's force.  Letters 0, 1, 2 are coloured, 3 and 4 weak (turned).
Changes of letters: a letter goes to k letters, no divergence; on the constant (T leaves it) or the volume (T takes it over).  Changes of places: k letters on a form of degree one (T leaves it) or two (T takes it over), three times.
Ordinary (a scalar, or the force) if the degree and the letters moved add up to an even number, else odd.  Written (colour, weak)_six times the hypercharge.   python3 whole_list_two.py"""
import itertools
from collections import Counter
sub = lambda k: list(itertools.combinations(range(5), k)); odd = lambda s: sum(i > 2 for i in s) % 2
def weight(s, a=None):
    e = [0]*5
    for i in s: e[i] += 1
    if a is not None: e[a] -= 1
    return (e[0] - e[1], e[1] - e[2], e[3] - e[4], -2*sum(e[:3]) + 3*sum(e[3:]))
def colour(p, q):
    """the weights of a kind of SU(3), by Gelfand and Tsetlin's patterns"""
    l = (p + q, q, 0); out = Counter()
    for a in range(l[1], l[0] + 1):
        for b in range(l[2], l[1] + 1):
            for c in range(b, a + 1): w = (c, a + b - c, sum(l) - a - b); out[(w[0] - w[1], w[1] - w[2])] += 1
    return out
def kinds(W):
    """highest weights taken off one after the other: {(size of the colour part, its name, weak size, six times the charge): number}"""
    W = +Counter(W); out = Counter()
    while W:
        p, q, t, y = max(W, key=lambda w: (w[0] + w[1], w[2], w[0])); n = W[p, q, t, y]
        for (a, b), m in colour(p, q).items():
            for j in range(-t, t + 1, 2): W[a, b, j, y] -= n*m
        assert min(W.values()) >= 0; W = +W; d = (p + 1)*(q + 1)*(p + q + 2)//2; out[d, '%d%s' % (d, 'bar' if q > p else ''), t + 1, y] += n
    return out
def letters(k, sign):
    W = Counter(weight(s, a) for s in sub(k) for a in range(5) if (odd(s) + (a > 2)) % 2 == sign)
    if k: W.subtract(Counter(weight(s) for s in sub(k - 1) if odd(s) == sign))
    return +W
def places(k, sign): return Counter(weight(s) for s in sub(k) if odd(s) == sign)
def the_list(ordinary=True):
    """[(what, how often, weights)]"""
    out = [('letters, one to %d, on the %s' % (k, what), 1, letters(k, sign)) for what, deg, sign in (('constant', 0, 0), ('volume', 3, 1)) for k in range(5) if ((deg + k + 1) % 2 == 0) == ordinary]
    return [x for x in out + [('places, %d letters, on degree %d' % (k, deg), 3, places(k, sign)) for deg, sign in ((1, 0), (2, 1)) for k in range(6) if ((deg + k) % 2 == 0) == ordinary] if x[2]]
write = lambda r: ', '.join('%s(%s,%d)_%d' % ('%d ' % n if n > 1 else '', name, t, y) for (d, name, t, y), n in sorted(r.items(), key=lambda z: (-z[0][0]*z[0][2], z[0][3])))
if __name__ == '__main__':
    tot = Counter(); dbl = Counter(); tri = Counter()
    for what, times, W in the_list():
        r = kinds(W); print('%-34s %2d%s  %s' % (what, sum(W.values()), ' x 3' if times == 3 else '    ', write(r))); part = what.split(',')[0]; tot[part] += times*sum(W.values())
        for (d, name, t, y), n in r.items(): dbl[part] += times*n*(d == 1 and t == 2 and abs(y) == 3); tri[part] += times*n*(d == 3 and t == 1 and abs(y) == 2)
    print('ordinary changes: %d of letters and %d of places, %d in all' % (tot['letters'], tot['places'], sum(tot.values()))); print('doublets with the charge that gives mass: %d of letters and %d of places' % (dbl['letters'], dbl['places'])); print('coloured triples with the charge that a doublet\'s partner would have: %d of letters and %d of places' % (tri['letters'], tri['places']))
    print('matter, the odd changes of places:'); [print('   %-31s %2d x 3  %s' % (what, sum(W.values()), write(kinds(W)))) for what, times, W in the_list(False) if times == 3]
