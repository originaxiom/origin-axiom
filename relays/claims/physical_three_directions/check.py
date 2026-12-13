"""Exact signed torus twists and the six Listening 37 maps."""
import sys
from itertools import product
from math import gcd


def det(a, b):
    return a[0]*b[1] - a[1]*b[0]


def neg(v):
    return -v[0], -v[1]


def twist(v, u, sign=1):
    amount = sign * det(v, u)
    return u[0] + amount*v[0], u[1] + amount*v[1]


def coordinates(triple):
    u, v, w = triple
    return -det(u,v), -det(v,w), -det(w,u)


def moves(p):
    x, y, z = p
    return ((x,z,x*z-y), (z,y,y*z-x), (x,x*y-z,y),
            (x*y-z,y,x), (y,y*z-x,z), (x*z-y,x,z))


# Pair positions 12, 23, 31 in the cyclic order. Values are zero-based
# indices in the label order of Listening 37, posthoc2.py.
LABELS = ((2,0), (1,3), (5,4))


def exchange(triple, start, backwards=False, omit=False):
    cols = list(triple)
    i, j = start, (start+1) % 3
    a, b = cols[i], cols[j]
    if backwards:
        cols[i], cols[j] = twist(a,b,-1), neg(a)
    else:
        cols[i], cols[j] = neg(b), (a if omit else twist(b,a))
    return tuple(cols)


def product_trace(triple):
    def act(v):
        for axis in triple:
            v = twist(axis,v)
        return v
    return act((1,0))[0] + act((0,1))[1]


def primitive(v):
    return gcd(*v) == 1


def lift_count(x, y, z):
    # Fix u=e1. Residual simultaneous shear sends a to a - k*x.
    if x == y == z == 0:
        return 4
    if x == 0:
        return lift_count(y,z,x)
    count = 0
    for a in range(abs(x)):
        b, rem = divmod(-y-a*z,x)
        if rem == 0 and gcd(a,x) == gcd(b,z) == 1:
            count += 1
    return count


def predicted(p):
    g = gcd(*p)
    if not g:
        return True
    x, y, z = p
    if any(d != g for d in (gcd(x,y),gcd(y,z),gcd(z,x))):
        return False
    return g % 2 == 1 or any((a//g) % 2 == 0 for a in p)


def main():
    omit = "--omit-twist" in sys.argv
    vectors = [v for v in product(range(-3,4), repeat=2) if primitive(v)]
    cases = 0
    for triple in product(vectors, repeat=3):
        p = coordinates(triple)
        x, y, z = p
        if product_trace(triple) != 2-x*x-y*y-z*z+x*y*z:
            return 1
        expected = moves(p)
        for i, labels in enumerate(LABELS):
            for backwards, label in enumerate(labels):
                step = exchange(triple,i,backwards,omit)
                if coordinates(step) != expected[label]:
                    return 1
                if exchange(step,i,not backwards) != triple:
                    return 1
                cases += 1
    print("DECISIVE: exact labelled steps and inverse checks",cases)
    seed = ((1,0),(1,-3),(-2,3))
    if coordinates(seed) != (3,3,3):
        return 1
    seen = {coordinates(seed): seed}
    frontier = [seed]
    for _ in range(4):
        following = []
        for triple in frontier:
            for i in range(3):
                for backwards in (True,False):
                    nxt = exchange(triple,i,backwards)
                    p = coordinates(nxt)
                    if p not in seen:
                        seen[p] = nxt
                        following.append(nxt)
        frontier = following
    if any(lift_count(*p) != 1 for p in seen):
        return 1
    nonzero = [v for v in product(range(3), repeat=2) if v != (0,0)]
    residues = {tuple(x%3 for x in coordinates(t)) for t in product(nonzero, repeat=3)}
    blocked = sum(tuple(x%3 for x in s) not in residues for s in ((0,25,9),(0,16,9)))
    print("DECISIVE: unique lifts through depth four and Q0208 obstructions",len(seen),blocked)
    if blocked != 2:
        return 1
    tests = 0
    for p in product(range(-6,7),repeat=3):
        if predicted(p) != (lift_count(*p) > 0):
            return 1
        tests += 1
    print("DECISIVE: integral lift criterion checks",tests)
    return 0


if __name__ == "__main__":
    sys.exit(main())
