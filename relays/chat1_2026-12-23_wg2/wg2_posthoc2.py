#!/usr/bin/env python3
"""W-G2, post hoc 2 (after the referee of A140; committed before it runs). The referee's exact statements, in this seat's code, both lifts:
1. For an element whose permutation is a non-trivial rotation, the class vanishes on its cyclic group exactly if the exponent sum in a and b is
   divisible by 4. (The exponent sum is defined modulo 4 on the image: its abelian quotient is Z/4.)
2. The number of elements that move no line, act as rotations, act as reflections, and on how many of each it vanishes.
3. The cyclic groups of order 5 on which it vanishes: their number, whether they are one conjugacy class, whether one is normal. So the
   largest normal subgroup of the knot's group on which it vanishes is the kernel of the image, index 5120 (the card's open item).
4. The meridian's ratios five by five.
5. The control and the plant of wg2_class.py on the whole group, not on the meridian only.
    python3 relays/chat1_2026-12-23_wg2/wg2_posthoc2.py
"""
import contextlib
import io
import sys

import numpy as np

sys.dont_write_bytecode = True
import wg2_class as W

with contextlib.redirect_stdout(io.StringIO()):
    import wg2_posthoc as P

odd = set(W.G1["odd"])
flip = lambda g: (g[0], tuple((k + (0 if i in odd else 4)) % 8 for i, k in enumerate(g[1])))
for name, X, Y in (("the lift that keeps the wave", P.A, P.B), ("the other lift", flip(P.A), flip(P.B))):
    gens = ((X, P.FA), (Y, P.FB))
    deg, todo = {P.e: 0}, [P.e]
    well = True
    for g in todo:
        for h in gens:
            x = P.pair(g, h)
            if x not in deg:
                deg[x] = (deg[g] + 1) % 4
                todo.append(x)
            well &= deg[x] == (deg[g] + 1) % 4
    cnt, rule = {}, True
    good5 = set()
    for g, d in deg.items():
        o = P.order(g[0][0])
        v = bool(W.trivial(W.ratio(*g)))
        a, b = cnt.get(o, (0, 0))
        cnt[o] = (a + 1, b + v)
        if o == 5:
            rule &= v == (d == 0)
            if v:
                good5.add(g)
    groups = set()
    for g in good5:
        c, x = [], P.e
        for _ in range(5):
            x = P.pair(x, g)
            c.append(x)
        assert x == P.e
        groups.add(frozenset(c))
    H = next(iter(groups))
    orb, todo = {H}, [H]
    iv = lambda g: (W.inv(g[0]), W.inv(g[1]))
    for K in todo:
        for h in gens:
            L = frozenset(P.pair(P.pair(h, k), iv(h)) for k in K)
            if L not in orb:
                orb.add(L)
                todo.append(L)
    print("%s: image %d, exponent sum modulo 4 well defined %s" % (name, len(deg), well))
    print("   by the order of the permutation (elements, of which it vanishes): %s ; the rule for rotations holds: %s" % (dict(sorted(cnt.items())), rule))
    print("   groups of order 5: %d, one conjugacy class: %s, a normal one: %s" % (len(groups), orb == groups, len(orb) == 1))
    r = W.ratio(X, P.FA)
    left = [o for o in W.G1["odd"] if o != W.G1["wave"]]
    fives = []
    seen = {W.G1["wave"]}
    for i in range(16):
        if i not in seen:
            o, todo = set(), [i]
            while todo:
                x = todo.pop()
                if x not in o:
                    o.add(x)
                    todo += [X[0][x], Y[0][x]]
            seen |= o
            fives.append(o)
    print("   meridian, five by five:", [("odd" if o <= odd else "even", {"fixed": [x for c, x in r if c[0] in o and len(c) == 1], "swaps": [x for c, x in r if c[0] in o and len(c) == 2]}) for o in fives])
rng = np.random.default_rng(5)
d = [int(x) for x in rng.integers(0, 8, 16)]
gauge = lambda f: (f[0], tuple((k + d[f[0][i]] - d[i] + 3) % 8 for i, k in enumerate(f[1])))
un = lambda g: (g[0], tuple((k - 3) % 8 for k in g[1]))
CA, CB = gauge(P.FA), gauge(P.FB)
PB = (CB[0], tuple((k + (2 if i == 3 else 0)) % 8 for i, k in enumerate(CB[1])))
print("control on the whole group vanishes: %s ; plant: %s" % (P.vanishes(None, [(un(CA), P.FA), (un(CB), P.FB)]), P.vanishes(None, [(un(CA), P.FA), (un(PB), P.FB)])))
