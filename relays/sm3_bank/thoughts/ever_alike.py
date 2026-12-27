"""How often in one round are the two records alike, and how often at right angles?

Exact, in fractions; the standard library only.  python3 ever_alike.py [--control]
A point (x, y^2) of the history's own line is carried back into the half triangle
0 < x < 1/2, x^2 + y^2 > 1.  Each reflection takes away one line between the point and
its image, so the reflections used are the edges met in one round, counted by kind.
The two edges where the records are alike are one kind.  How a count falls on the one and
on the other hangs on the order of the reflections (sts = tst), so only their sum is
counted; that each of the three is used at all does not hang on it.
"""
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import product

CONTROL = "--control" in sys.argv[1:]
R, L, P = (1, 1, 0, 1), (1, 0, 1, 1), (0, 1, 1, 0)
RIGHT, ARC, HALF = (-1, 0, 0, 1), (0, 1, 1, 0), (-1, 1, 0, 1)   # z -> -z', 1/z', 1 - z'


def mul(a, b):
    return (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3], a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3])


def inv(a):
    d = a[0]*a[3]-a[1]*a[2]
    return (d*a[3], -d*a[1], -d*a[2], d*a[0])


def act(m, z):
    """Works for determinant +1 and -1 (then with z turned over first)."""
    a, b, c, d = m
    x, q = z
    n = (c*x+d)**2 + c*c*q
    return ((a*x+b)*(c*x+d) + a*c*q)/n, q/(n*n)


def fold(z):
    """Back into the half triangle: (matrix used, count by edge), or None if on an edge."""
    g, count = (1, 0, 0, 1), Counter()
    while True:
        x, q = z
        s = x*x + q
        if x == 0 or x == F(1, 2) or s == 1:
            return None
        if x < 0:
            m, name = RIGHT, "right"
        elif x > F(1, 2):
            m, name = HALF, "half"
        elif s < 1:
            m, name = ARC, "arc"
        else:
            return g, count
        z, g = act(m, z), mul(m, g)
        count[name] += 1


def meets(m):
    a, b, c, d = m
    mid = F(a-d, 2*c)
    rad = F((a+d)**2 - 4*(a*d-b*c), 4*c*c)
    k = 7
    while True:                       # a point of the line that lies on no edge
        t = F(1, k*abs(c))
        k += 6
        if t*t >= rad:
            continue
        z = (mid+t, rad-t*t)
        first = fold(z)
        if first is None:
            continue
        g = first[0]
        w, m1 = act(g, z), mul(mul(g, m), inv(g))
        h, count = fold(act(m1, w))
        one = mul(h, m1)
        assert one in ((1, 0, 0, 1), (-1, 0, 0, -1))   # the reflections make the history itself
        return count


def main():
    bad = missed = 0
    seen = Counter()
    for n in range(1, 13):
        for word in product("LR", repeat=n):
            for odd in (0, 1):
                c = sum(word[i] != word[i+1] for i in range(n-1))
                close = word[-1] != word[0]
                c += (not close) if odd and not CONTROL else close
                m = (1, 0, 0, 1)
                for s in word:
                    m = mul(m, L if s == "L" else R)
                if odd:
                    m = mul(m, P)
                elif abs(m[0]+m[3]) <= 2:
                    continue          # one letter only: it does not stretch
                got = meets(m)
                seen["odd" if odd else "even"] += 1
                bad += (got["right"], got["arc"]+got["half"]) != (n, n+c)
                bad += (c - odd) % 2 != 0
                missed += min(got["right"], got["arc"], got["half"]) < 1
    print("histories:", dict(seen))
    print("not (n at right angles, n + c alike), or c of the wrong kind:", bad)
    print("histories that miss an edge:", missed)
    for name, m in (("one tick, L P", mul(L, P)), ("two ticks, L R", mul(L, R))):
        got = meets(m)
        print(f"{name}: at right angles {got['right']}, alike {got['arc']+got['half']}")
    return 1 if bad or missed else 0


if __name__ == "__main__":
    sys.exit(main())
