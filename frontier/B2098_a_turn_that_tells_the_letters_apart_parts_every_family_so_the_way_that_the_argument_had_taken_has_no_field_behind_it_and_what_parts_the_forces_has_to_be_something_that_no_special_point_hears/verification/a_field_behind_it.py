"""Which ways of the turn have a field behind them?  (Review 101: found by a cold reader of the whole argument, proved and run again by main.)
Matter is a field on a closed odd history with a direction beside: forms of every degree, for each product of letters in some multiplets of the letters' force SU(N).  The law on it is d + d*: it changes the degree by one and leaves the letters.
At a special point the turn takes a form of degree p with a direction to (-1)^(p + 1) times itself and m of the letters to their opposites; the hand goes by the degree.  What is left, three times each: degree one, hand +, if the product has an even number of turned letters; degree two, hand -, if an odd one.
1. All products of five letters: what stands, by the parity of degree + letters; and are the even ones the mirror images of the odd ones?   2. The even half alone: the sum of the cubes.
3. Any multiplets at all, any numbers of each, either sign of the turn on each: can they leave a whole family, net?  By ranks, exact, over all multiplets with up to `most` boxes; the theorem says that they can just if none or all of the letters are turned.
   The same if the turn does different things at its two special points, which a field whose values commute cannot bring about on a closed odd history (B2087).
4. With an axis of order n: a state whose letters turn by a (in 1/2n) is left with the hand + up(a) times and with the hand - down(a) times.  Which of B2094's ways have no mirror images, and the same hand for as many letters?
5. All letters turned, and a field its own opposite: that asks for an odd number of letters and for further dimensions that four divides (B2091, B2097).  What is left is every even product, of one hand.  In how many such numbers of dimensions has it no anomaly?   python3 a_field_behind_it.py"""
import itertools, random
from collections import Counter
from fractions import Fraction as F
sub = lambda N, k: list(itertools.combinations(range(N), k))
def charge(s, N, sign=1): e = [sign*(i in s) for i in range(N)]; return tuple(x - e[-1] for x in e[:-1])            # a weight of SU(N)
def waves(m, N=5, products=None):
    """[(charge, hand, parity of degree + letters)], each three times; the last m letters are turned"""
    out = []
    for s in products if products is not None else [s for k in range(N + 1) for s in sub(N, k)]:
        odd = sum(i >= N - m for i in s) % 2; p = 2 if odd else 1; out.append((s, 1 if p == 1 else -1, (p + len(s)) % 2))
    return out
def left(ws, N=5):
    """as fields of one hand: what has the other is written as its opposite"""
    return Counter(charge(s, N, h) for s, h, _ in ws)
def mirror(c): return Counter({tuple(-x for x in w): n for w, n in c.items()})
def family(N=5): return Counter(charge(s, N) for k in range(0, N + 1, 2) for s in sub(N, k))
def hyper(s): return sum(-2 if i < 3 else 3 for i in s)                                                               # six times the charge Y, five letters
def net(c): d = Counter(c); d.subtract(mirror(c)); return {w: n for w, n in d.items() if n}
# ---- multiplets of SU(N) by their weights: semistandard fillings of a shape
def shapes(boxes, rows):
    def go(n, most, r):
        if n == 0: yield ()
        elif r:
            for a in range(min(n, most), 0, -1):
                for t in go(n - a, a, r - 1): yield (a,) + t
    return go(boxes, boxes, rows)
def weights(shape, N):
    """the weights of the multiplet of this shape, by branching from N letters to N - 1 (Gelfand and Tsetlin)"""
    shape = tuple(shape) + (0,)*(N - len(shape))
    def go(l):
        if len(l) == 1: return Counter({(l[0],): 1})
        out = Counter()
        for low in itertools.product(*[range(l[i + 1], l[i] + 1) for i in range(len(l) - 1)]):
            for w, n in go(low).items(): out[w + (sum(l) - sum(low),)] += n
        return out
    return go(shape)
def from_multiplet(W, m, ends=None):
    """what one multiplet leaves: every weight once for each state in it, with the hand by the number of its turned letters; ends: (letters turned at the first point, at the second, a sign for each), half of the count from each"""
    c = Counter(); N = len(next(iter(W))); A, B, a, b = ends or (set(range(N - m, N)),)*2 + (1, 1)
    for w, n in W.items():
        for X, x in ((A, a), (B, b)): h = x*(-1)**sum(w[i] for i in X); c[tuple(h*(v - w[-1]) for v in w[:-1])] += F(n, 2)
    return c
def rank(rows):
    rows, r = [list(map(F, x)) for x in rows], 0
    for c in range(len(rows[0]) if rows else 0):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]; v = rows[r][c]; rows[r] = [x/v for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]: f = rows[i][c]; rows[i] = [a - f*b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r
def can(m, N=5, most=5, two=None):
    """can any numbers of multiplets with up to `most` boxes leave, net, a whole family?  two: (letters turned at the first point, at the second), and then each multiplet with either sign at the second"""
    target = net(family(N)); W = [weights(s, N) for b in range(most + 1) for s in shapes(b, N - 1)]; rows = [net(from_multiplet(w, m)) for w in W] if two is None else [net(from_multiplet(w, m, tuple(two) + (1, b))) for w in W for b in (1, -1)]
    keys = sorted({w for r in rows + [target] for w in r}); keys = [w for w in keys if w > tuple(-x for x in w)]; M = [[r.get(w, 0) for w in keys] for r in rows if r]; return len(W), rank(M) == rank(M + [[target.get(w, 0) for w in keys]])
def axis(angles, n):
    """an axis of order n: for each product (up, down): with the hand + and with the hand -, over the three directions"""
    out = {}
    for k in range(6):
        for s in sub(5, k): a = sum(angles[i] for i in s); out[s] = (sum((n + 2*j + a) % (2*n) == 0 for j in (0, 1, -1)), sum((2*j + a) % (2*n) == 0 for j in (0, 1, -1)))
    return out
def dimensions(N, most):
    """further dimensions D, four dividing D, in which the sums of the powers D/2 + 1, D/2 - 1, ... of the charges of the even products vanish; charges at random, twice, adding up to nothing"""
    rng = random.Random(N); out = []
    xs = []
    for _ in range(2): x = [rng.randrange(-20, 21) for _ in range(N - 1)]; xs.append(x + [-sum(x)])
    for D in range(4, most + 1, 4):
        if all(sum(sum(x[i] for i in s)**d for k in range(0, N + 1, 2) for s in sub(N, k)) == 0 for x in xs for d in range(D//2 + 1, 0, -2)): out.append(D)
    return out
if __name__ == '__main__':
    fam = family()
    for m in range(6):
        ws = waves(m); odd, even = [w for w in ws if w[2]], [w for w in ws if not w[2]]
        print('%d of five letters turned: odd %2d, even %2d; the odd ones are a whole family: %s; the even ones its mirror image: %s; net over all: %s' % (m, len(odd), len(even), left(odd) == fam or (left(odd) == fam + fam and 'twice'), bool(even) and left(even) == mirror(left(odd)), sum(abs(x) for x in net(left(ws)).values())//2))
    half = [s for k in (0, 2, 4) for s in sub(5, k)]
    for m in (0, 2, 4): ws = waves(m, products=half); print('the even half alone, %d turned: hands' % m, dict(Counter(h for _, h, _ in ws)), '; whole family of one hand:', left(ws) == fam, '; the cubes of 6Y add up to', sum(h*hyper(s)**3 for s, h, _ in ws))
    for N, most in ((3, 6), (5, 6), (7, 6)): r = [can(m, N, most) for m in range(N + 1)]; print('any multiplets of %d letters, %d kinds with up to %d boxes; a whole family can be left, net, if so many letters are turned:' % (N, r[0][0], most), [m for m, x in enumerate(r) if x[1]])
    print('if the turn does different things at its two points, two of five letters and none; two of them and two others:', [can(0, 5, 5, two)[1] for two in (({3, 4}, set()), ({3, 4}, {1, 2}))])
    for n, a in ((1, (1, 1, 1, 1, 1)), (1, (0, 0, 0, 1, 1)), (3, (1, 1, 1, 3, 3)), (3, (3, 3, 3, 3, 3)), (3, (1, 1, 1, 1, 5)), (4, (4, 4, 4, 4, 4)), (4, (2, 4, 4, 4, 6)), (5, (3, 5, 5, 5, 7))):
        r = axis(a, n); mir = sum(d if len(s) % 2 else u for s, (u, d) in r.items()); both = {k: {u - d for s, (u, d) in r.items() if len(s) == k} for k in range(6)}
        print('axis of order %d, angles %s of %d: mirror images %d; the same hand for all products of as many letters: %s' % (n, a, 2*n, mir, all(len(v) == 1 for v in both.values())))
    print('all letters turned, a field its own opposite, dimensions that four divides without an anomaly:', {N: dimensions(N, 24) for N in (3, 5, 7, 9)})
