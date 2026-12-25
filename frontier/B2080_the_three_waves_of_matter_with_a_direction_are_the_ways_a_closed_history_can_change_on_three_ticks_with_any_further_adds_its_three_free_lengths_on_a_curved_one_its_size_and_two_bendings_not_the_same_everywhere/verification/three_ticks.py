"""B2079, section 1: three ticks and m - 2 further adds, L^(m-2) F F F, closed with no axis (T T = 1).  Whole numbers and fractions only.
The space is a line times a disc whose edge is a mirror, with one half-turn, T, and one m-th turn, x, inside; three lengths of it are free.      python3 three_ticks.py"""
from fractions import Fraction as Q
from itertools import permutations
STEP = {'L': {'x': 'x', 'y': 'yx'}, 'P': {'x': 'y', 'y': 'x'}}
def inv(w): return w[::-1].swapcase().replace('t', 'T')
def red(w):                                        # words in x, y and T, with T T = 1
    o = []
    for c in w.replace('t', 'T'):
        if o and (o[-1] == c.swapcase() if c != 'T' else o[-1] == 'T'): o.pop()
        else: o.append(c)
    return ''.join(o)
def H(run):
    im = {'x': 'x', 'y': 'y'}
    for ch in run.replace('F', 'LP'): im = {g: red(''.join(im[c] if c.islower() else inv(im[c.lower()]) for c in STEP[ch][g])) for g in 'xy'}
    return im
def trace(run): h = H(run); return sum(h[g].count(g) - h[g].count(g.upper()) for g in 'xy')
def odd(n):
    while n % 2 == 0: n //= 2
    return n
def level(run): return odd(trace(run)**2 + 4)
def rank(M):
    M = [list(map(Q, r)) for r in M]; k = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(k, len(M)) if M[i][c]), None)
        if p is None: continue
        M[k], M[p] = M[p], M[k]
        for i in range(k + 1, len(M)):
            if M[i][c]: f = M[i][c]/M[k][c]; M[i] = [a - f*b for a, b in zip(M[i], M[k])]
        k += 1
    return k
def relations(run): h = H(run); return ['TT', 'TxT' + inv(h['x']), 'TyT' + inv(h['y'])]
def h1(rels, sign):
    """in how many ways the group can shift along a line on which each letter acts by a sign, less the change of the zero point"""
    gens, rows = 'xyT', []
    for r in rels:
        row, s = [0]*3, 1
        for c in r:
            i = gens.index(c if c == 'T' else c.lower())
            if c == 'T' or c.islower(): row[i] += s; s *= sign[gens[i]]
            else: s *= sign[gens[i]]; row[i] -= s
        assert s == 1, 'the signs do not respect the relation %s' % r
        rows.append(row)
    return 3 - rank(rows) - (0 if all(v == 1 for v in sign.values()) else 1)
def by_hand(m):
    """T x T = y x^m y x^(m-1) and T y T = x y x^(m-1) say the same as  v v = (y x^m)^2  and  v^-1 y v = y x^m,  with v = T x"""
    h, p = H('L'*(m - 2) + 'FFF'), 'x'*m; assert h == {'x': 'y' + p + 'y' + p[1:], 'y': 'xy' + p[1:]}; v, vi = 'Tx', 'XT'
    assert red('X' + 'TyT' + inv(h['y']) + 'x') == red(vi + 'y' + v + inv('y' + p)); assert red('TxT' + inv(h['x'])) == red(v + v + inv('y' + p + 'y' + p)); return h
def mul(a, b): return tuple(a[i] for i in b)
def homs(rels, n, third):
    """homomorphisms to the permutations of n things; the third letter is y, any, or r, of order two at most"""
    P = list(permutations(range(n))); e = tuple(range(n)); iv = {p: tuple(sorted(range(n), key=p.__getitem__)) for p in P}; T2 = [p for p in P if mul(p, p) == e]; c = 0
    def ev(w, M):
        r = e
        for ch in w: r = mul(r, M[ch] if ch in M else iv[M[ch.lower()]])
        return r
    pw = next(len(w) for w in rels if set(w) == {'x'}); X = [p for p in P if ev('x'*pw, {'x': p}) == e]; rels = [w for w in rels if set(w) not in ({'x'}, {'T'}, {'r'})]
    for t in T2:
        for x in X:
            for z in (T2 if third == 'r' else P): c += all(ev(w, {'T': t, 'x': x, third: z}) == e for w in rels)
    return c
def pair(m, n): return homs(relations('L'*(m - 2) + 'FFF') + ['x'*m], n, 'y'), homs(['TT', 'x'*m, 'rr', 'TxrXTr'], n, 'r')
SIGNS = {'x': [1, -1, -1], 'y': [-1, 1, -1], 'T': [-1, -1, -1]}       # the crystal's turns on F F F: half-turns about its edges, and x to -x
def kept():
    """of the 24 numbers of a field that is the forms with a direction: those the crystal's turns keep, by degree"""
    F = [[()], [(0,), (1,), (2,)], [(0, 1), (0, 2), (1, 2)], [(0, 1, 2)]]
    return [sum(all((-1)**(sum(SIGNS[g][j] < 0 for j in f) + (SIGNS[g][i] < 0)) == 1 for g in 'xyT') for f in fs for i in range(3)) for fs in F]
def two_places(a, b, n=4):
    """Theorem 1b (agy-exp's): on L^a P L^b P L P the two-sided closed space has the group < x, w | (x V)^(a+1) = U, (w^-1 U)^(b+1) = V^-1 >, U = x^(a+1), V = w^(b+1), w = y x^a.
    The images of x and y as words, and the numbers of homomorphisms to the permutations of n things of the group as it comes and of the group as told"""
    h = H('L'*a + 'P' + 'L'*b + 'PLP'); w = 'y' + 'x'*a; assert h == {'x': red(w + 'x' + w*b), 'y': red('x' + w*b)}
    twice = {g: red(''.join(h[c] if c.islower() else inv(h[c.lower()]) for c in h[g])) for g in 'xy'}; P = list(permutations(range(n))); e = tuple(range(n)); iv = {p: tuple(sorted(range(n), key=p.__getitem__)) for p in P}
    def pw(p, k):
        r = e
        for _ in range(k): r = mul(r, p)
        return r
    def ev(word, M):
        r = e
        for ch in word: r = mul(r, M[ch] if ch in M else iv[M[ch.lower()]])
        return r
    def told(x, w): U, V = pw(x, a + 1), pw(w, b + 1); return pw(mul(x, V), a + 1) == U and pw(mul(iv[w], U), b + 1) == iv[V]
    return sum(ev(twice['x'], M) == M['x'] and ev(twice['y'], M) == M['y'] for M in ({'x': x, 'y': y} for x in P for y in P)), sum(told(x, w) for x in P for w in P)
def built(m, s):
    """the surface built for m > 2: T a half-turn about i, x an m-th turn about the point at distance s above it, r the mirror in the line of T x; how far each relation is from
    holding, and the trace of T x, which tells the length of the mirror edge.  Matrices up to a factor; in floating numbers"""
    from math import cos, sin, pi, exp, sqrt
    def mul2(a, b): return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    def off(a, b):
        d = lambda u: sqrt(sum(v*v for r in u for v in r)); return min(max(abs(a[i][j]/d(a) - e*b[i][j]/d(b)) for i in range(2) for j in range(2)) for e in (1, -1))
    turn = lambda f, h: [[cos(f), h*sin(f)], [-sin(f)/h, cos(f)]]; I = [[1, 0], [0, 1]]; T, x = turn(pi/2, 1), turn(pi/m, exp(s)); v = mul2(T, x); tr = v[0][0] + v[1][1]
    r = [[2*v[0][0] - tr, 2*v[0][1]], [2*v[1][0], 2*v[1][1] - tr]]; p = x                                # v less half its trace: it goes with v, its square is a number, its determinant is negative
    for _ in range(m - 1): p = mul2(p, x)
    return max(off(mul2(T, T), I), off(p, I), off(mul2(r, r), I), off(mul2(v, r), mul2(r, v))), abs(tr), r[0][0]*r[1][1] - r[0][1]*r[1][0]
if __name__ == '__main__':
    for run in ('F', 'LLLF', 'FFF', 'LLLLLF', 'LFFF'): print('level five: %-7s trace %d, level %d' % (run, trace(run), level(run)))
    print('m^2 + 1 is five times a power of two, m to 100000, for m =', [m for m in range(2, 100001) if odd(m*m + 1) == 5])
    for m in range(2, 11):
        h = by_hand(m); run = 'L'*(m - 2) + 'FFF'; assert level(run) == odd(m*m + 1)
        print('m = %2d  %-11s trace %2d, level %3d; the line: x^%d, %d free length; the disc: %s for its size (0: flat), -3 + 2 + 2 = 1 shape' % (m, run, trace(run), level(run), m, h1(relations(run), {'x': 1, 'y': -1, 'T': -1}), Q(1, m) - Q(1, 2)))
    for m, n in ((2, 3), (2, 4), (3, 3), (3, 4), (4, 4), (5, 5), (3, 5)): a, b = pair(m, n); print('m = %d, homomorphisms to the permutations of %d: the group without the line %d, the disc %d' % (m, n, a, b), flush=True); assert a == b
    print('F F F: free lengths along the three edges:', [h1(relations('FFF'), {g: SIGNS[g][k] for g in 'xyT'}) for k in range(3)], ' numbers of a field with a direction that the turns keep, by degree:', kept())
