"""B2144, sections 1 and 2, counted a second time by another way (main).
The first count writes down words of adds and exchanges.  Here no word is written down to find a run
or to say what it keeps: a closed odd run of trace t is an integer table M with trace t and determinant
minus one, up to a change of the two records and up to reading backwards, and such tables are the
indefinite binary quadratic forms of discriminant t^2+4 (Gauss).  python3 second_count.py TRACE"""
import json, sys
from math import gcd, isqrt
from collections import Counter
T = int(sys.argv[1]) if len(sys.argv) > 1 else 60

def reduced(D):
    r = isqrt(D); out = []
    for b in range(1, r + 1):
        if (D - b*b) % 4: continue
        n = (D - b*b)//4                                   # -ac = n > 0
        for a in range(1, n + 1):
            if n % a == 0 and abs(r - 2*a) < b + (1 if r < 2*a else 0) + 0 or n % a == 0 and (r - b < 2*a <= r + b):
                if r - b < 2*a <= r + b: out += [(a, b, -n//a), (-a, b, n//a)]
    return out

def nxt(f, D):
    a, b, c = f; r = isqrt(D); m = 2*abs(c)
    B = r - (r + b) % m                                    # B = -b mod 2|c|, largest not above sqrt D
    return (c, B, (B*B - D)//(4*c))

class U(dict):
    def top(s, x):
        s.setdefault(x, x)
        while s[x] != x: s[x] = s[s[x]]; x = s[x]
        return x
    def tie(s, x, y): s[s.top(x)] = s.top(y)

def table(f, t): a, b, c = f; return ((t - b)//2, -c, a, (t + b)//2)      # M; det = -1

def unit_power(D0, t, k):                                   # (t + k sqrt D0)/2 = e^n, e the least unit of the order: which n?
    y = 1
    while True:
        for s in (-4, 4):
            q = D0*y*y + s
            if q > 0 and isqrt(q)**2 == q:
                x = isqrt(q); a, b, n = x, y, 1
                while (a, b) != (t, k):
                    a, b, n = (a*x + b*y*D0)//2, (a*y + b*x)//2, n + 1
                    if a > t: return None
                return n
        y += 1

rows = []
for t in range(1, T + 1):
    D = t*t + 4; R = reduced(D); con, both = U(), U()
    for f in R:
        assert f[1]**2 - 4*f[0]*f[2] == D
        for u in (con, both): u.tie(f, nxt(f, D))
    # a change of records that turns them over (determinant minus one) takes f to minus f of it
    red = set(R)
    def into(g):                                            # reduce g by proper steps
        n = 0
        while g not in red: g = nxt(g, D); n += 1; assert n < 200
        return g
    for f in R:
        a, b, c = f
        for u in (con, both): u.tie(f, into((-a, b, -c)))   # minus f with y turned over
        both.tie(f, into((-a, -b, -c)))                      # reading backwards: minus f
    classes = {}
    for f in R: classes.setdefault(both.top(f), []).append(f)
    for top, fs in classes.items():
        f = fs[0]; p, q, r_, s = table(f, t); assert p*s - q*r_ == -1 and p + s == t
        fix = lambda n: [(x, y) for x in range(n) for y in range(n) if (x, y) != (0, 0) and ((p*x + q*y - x) % n, (r_*x + s*y - y) % n) == (0, 0)]
        two, three = len(fix(2)), len(fix(3)); g = gcd(gcd(f[0], f[1]), f[2])
        rows.append((t, {0: 'ring', 1: 'one kept', 3: 'each kept'}[two], three > 0,
                     len({con.top(x) for x in fs}) == 1, unit_power(D//g**2, t, g)))
first = [(d['trace'], d['signs'] if d['signs'] in ('ring', 'each kept') else 'one kept', d['cube'], d['back'], d['times'])
         for d in json.load(open('table_60.json')) if d['trace'] <= T]
A, B = Counter(rows), Counter(first)
print('trace up to', T, ': by forms', len(rows), 'runs; in the table', len(first))
print('the same list of (trace, signs, cube root, backwards, repeated), with multiplicity:', A == B)
if A != B: print('only by forms', list((A - B).items())[:8]); print('only in the table', list((B - A).items())[:8])
c = lambda k: sum(1 for x in rows if k(x))
print('ring', c(lambda x: x[1] == 'ring'), ' each kept', c(lambda x: x[1] == 'each kept'), ' sign', c(lambda x: x[1] != 'ring'), ' cube root', c(lambda x: x[2]),
      ' each and cube', c(lambda x: x[1] == 'each kept' and x[2]), ' back', c(lambda x: x[3]), ' back and cube', c(lambda x: x[3] and x[2]), ' repeated', c(lambda x: x[4] > 1))
