"""If a meeting counts for very little, a crowd is the likelier on a shape the greater C is: the sum of e^-size over all closed ways, as far as it hangs on the shape.
The surface with one handle and one hole: two triangles glued along three edges, with a shift on each (their sum is nought: the hole is a point); and the end, where one of its ways has shrunk to a point.   python3 which_shape.py T"""
import math, sys
import numpy as np
CUT = (6., 7., 8., 9., 10.); SHAPES = ((0., 0., 0.), (.4, -.4, 0.), (1., -.5, -.5), (2., -2., 0.), (3., -3., 0.), (4., -4., 0.))
def rings(T):
    """all rings of l and r with a trace up to T, once each, as runs l^a r^b l^c ..., with the trace"""
    out = []
    def least(p):
        k = len(p)
        for i in range(1, k):
            q = p[i:] + p[:i]
            if q < p or q == p: return False
        return True
    def go(p, a, b, c, d):
        if p and a + d <= T and least(p): out.append((tuple(p), a + d))
        x = 1
        while a + a*x + b + c*x + d <= T:
            b1, d1, y = a*x + b, c*x + d, 1
            while a + b1*y + d1 <= T:
                if not p or (x, y) >= p[0]: go(p + [(x, y)], a + b1*y, b1, c + d1*y, d1)
                y += 1
            x += 1
    go([], 1, 0, 0, 1); return out
def way(p, S, e, o):
    """the trace of the closed way over the ring that begins at the edge e and closes after o rounds; a run goes three edges at a time, and three edges make a shift of nought"""
    h = [math.exp(s/2) for s in S]; a, b, c, d = 1., 0., 0., 1.
    def left(n, e, a, b, c, d):
        m = [1., 0., 0., 1.]
        for i in range(3): g = h[(e + i) % 3]; m = [m[0]*g, m[0]*g + m[1]/g, m[2]*g, m[2]*g + m[3]/g]
        q, r = divmod(n, 3); C = m[1]*q; a, b, c, d = a, a*C + b, c, c*C + d
        for i in range(r): g = h[(e + i) % 3]; a, b, c, d = a*g, a*g + b/g, c*g, c*g + d/g
        return (e + n) % 3, a, b, c, d
    def right(n, e, a, b, c, d):
        m = [1., 0., 0., 1.]
        for i in range(3): g = h[(e - i) % 3]; m = [m[0]*g + m[1]/g, m[1]/g, m[2]*g + m[3]/g, m[3]/g]
        q, r = divmod(n, 3); C = m[2]*q; a, b, c, d = a + b*C, b, c + d*C, d
        for i in range(r): g = h[(e - i) % 3]; a, b, c, d = a*g + b/g, b/g, c*g + d/g, d/g
        return (e - n) % 3, a, b, c, d
    for _ in range(o):
        for x, y in p: e, a, b, c, d = left(x, e, a, b, c, d); e, a, b, c, d = right(y, e, a, b, c, d)
    return abs(a + d)
def rounds(p):
    n, k, o = sum(x - y for x, y in p), sum(x + y for x, y in p), 1
    while (o*n) % 3 or (o*k) % 2: o += 1
    return o
def on_the_ball(p):
    """how many rounds close the ring on the ball with three holes: the order of its act on one and one, even and odd"""
    a, b, c, d = 1, 0, 0, 1
    for x, y in p:
        if x % 2: b ^= a; d ^= c
        if y % 2: a ^= b; c ^= d
    return 3 if a ^ d else (2 if b or c else 1)
size = lambda t: 2*math.acosh(max(t, 2.)/2); soft = lambda l: np.array([math.exp(-l - (l/L)**6) for L in CUT])
def table(R): return [sum(2/o*soft(size(way(p, S, e, o))) for p, t in R for o in [rounds(p)] for e in range(3)) for S in SHAPES]
def the_end(R): return 2 + sum(6/q*soft(q*size(t)) for p, t in R for q in [on_the_ball(p)])
if __name__ == '__main__':
    T = int(sys.argv[1]); R = rings(T); t = table(R); e = the_end(R); print('rings of l and r with a trace up to %d: %d ; ways cut softly at a size of %s' % (T, len(R), ' '.join('%g' % c for c in CUT)))
    print('%-42s %s' % ('three simplest alike, C', ' '.join('%8.4f' % v for v in t[0])))
    for S, v in zip(SHAPES[1:], t[1:]): print('%-42s %s' % ('shifts %4.1f %4.1f %4.1f, more by' % S, ' '.join('%8.4f' % x for x in v - t[0])))
    print('%-42s %s' % ('one way shrunk to a point, more by', ' '.join('%8.4f' % x for x in e - t[0])))
