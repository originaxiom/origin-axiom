"""A218: the cold reader's proof of the first-order rule, its steps tried by my own hand against the span. Exact."""
import random, itertools, os
here = os.path.dirname(os.path.abspath(__file__)); f = {'__name__': 'x'}
exec(compile(open(os.path.join(here, 'first_order.py')).read().split("tab = {}")[0], 'first_order', 'exec'), f); ask, v2, inside = f['ask'], f['v2'], f['inside']
r = random.Random(9); bad = [0, 0, 0]; N = 15000; done = 0
while done < N:
    x, y, z = [(2*r.randrange(4000)+1)*r.choice((1, -1)) << r.choice((0, 0, 0, 1, 1, 2, 3, 4)) for _ in range(3)]
    X, Y, Z = x*x, y*y, z*z; a, b, c = Y+Z-X, X+Z-Y, X+Y-Z
    if 0 in (a, b, c): continue
    done += 1; rows = [tuple(s*t for s, t in zip(sg, row)) for row in ((b+c, c, b), (c, a+c, a), (b, a, a+b)) for sg in itertools.product((1, -1), repeat=3)]
    lat = not inside((b+c, a+c, a+b), rows); s = sorted(map(v2, (a, b, c))); crit = s[0] < s[1] == s[2]
    p, q, w = sorted((x, y, z), key=v2); rule = v2(p) == v2(q) < v2(w) and v2(p*p-q*q) != 2*v2(w)
    t = ask(x, y, z)[0]; bad[0] += lat != t; bad[1] += crit != t; bad[2] += rule != t
print(N, "draws; lattice, criterion on a, b, c, and rule, each differing from the span:", bad)
