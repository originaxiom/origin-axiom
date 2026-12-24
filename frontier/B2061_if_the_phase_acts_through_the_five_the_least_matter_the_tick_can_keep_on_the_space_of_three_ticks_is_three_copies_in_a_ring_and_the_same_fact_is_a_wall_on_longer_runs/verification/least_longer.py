"""The least number of copies kept by the tick, consistent on all starts of the runs up to a size, with something on the tick's own run; and the net number there. Rings cost 3 copies, single orbits 1. Meet in the middle, exact."""
import runpy, io, contextlib, itertools, collections
with contextlib.redirect_stdout(io.StringIO()): ns = runpy.run_path('longer_lattice.py')
O, net, odd, upto_tick, D = ns['O'], ns['net'], ns['odd'], ns['upto_tick'], ns['D']
items = [(len(o), s, o) for o in O for s in (1, -1)]             # a copy or its mirror
S = set()
for name, new in (('tick three times', (1, 1, 1)), ('and size 7', (1, 1, 3)), ('and size 9', (1, 3, 3)), ('and size 11', (1, 1, 5))):
    S |= odd(new); C = upto_tick(S); vec = [(c, tuple(s * (net(o, d)[0] - net(o, d)[1]) for d in C), s * net(o, D)[0]) for c, s, o in items]
    # best[v] = {net number: least cost} for sums of up to two items
    one = collections.defaultdict(dict)
    for c, v, n in vec: one[v][n] = min(c, one[v].get(n, 99))
    zero = tuple([0] * len(C)); two = collections.defaultdict(dict)
    for v, x in list(one.items()) + [(zero, {0: 0})]:
        for w, y in list(one.items()) + [(zero, {0: 0})]:
            z = tuple(a + b for a, b in zip(v, w))
            for n, c in x.items():
                for m, e in y.items(): two[z][n + m] = min(c + e, two[z].get(n + m, 99))
    found = {}
    for v, x in two.items():                                     # up to four items
        y = two.get(tuple(-a for a in v))
        if y:
            for n, c in x.items():
                for m, e in y.items():
                    if n + m > 0: found[n + m] = min(c + e, found.get(n + m, 99))
    print('%-18s conditions %2d; least copies for each net number on the tick\'s own run (up to four orbits):' % (name, len(C)), dict(sorted(found.items())[:8]))
