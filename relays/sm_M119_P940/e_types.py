"""M119, question 3: if matter over a turned history were part of the force itself, as in the literature's seven-dimensional theories, how many whole families of SU(5) could there be?
The force is E6, E7, E8 (or SO(2N)); its partner with a spin has the spin in all seven and the own spin, no direction beside, and is its own opposite. The turn acts as i.hand.g with g in the
force, trivial on SU(5); what is left has g.g = -1. Net number = half the sum over the two special points (forms, one net wave each). Exact, by roots. No data. python3 e_types.py"""
import itertools
from collections import Counter
def cartan(edges, n): C = [[2 if i == j else 0 for j in range(n)] for i in range(n)]; [(C[a].__setitem__(b, -1), C[b].__setitem__(a, -1)) for a, b in edges]; return C
def roots(C):
    """all positive roots as tuples of coefficients in the simple roots (simply laced), by reflections"""
    n = len(C); pos = {tuple(int(i == j) for j in range(n)) for i in range(n)}; new = set(pos)
    while new:
        nxt = set()
        for r in new:
            for i in range(n):
                k = sum(r[j] * C[j][i] for j in range(n)); q = tuple(r[j] - (k if j == i else 0) for j in range(n))
                if all(x >= 0 for x in q) and any(q) and q not in pos: nxt.add(q)
        pos |= nxt; new = nxt
    return pos
E = lambda n: cartan([(0, 1), (1, 2), (2, 3), (3, 4)] + [(i, i + 1) for i in range(4, n - 2)] + [(2, n - 1)], n)                                        # a chain of n - 1 with a branch at its third
D = lambda n: cartan([(i, i + 1) for i in range(n - 2)] + [(n - 3, n - 1)], n)
def study(name, C, five):
    n = len(C); pos = roots(C); allr = pos | {tuple(-x for x in r) for r in pos}; lab = lambda r: tuple(sum(r[j] * C[j][i] for j in range(n)) for i in five); rest = [i for i in range(n) if i not in five]
    ten = [r for r in allr if lab(r) == (0, 1, 0, 0)]; fbar = [r for r in allr if lab(r) == (0, 0, 0, 1)]; tbar = [r for r in allr if lab(r) == (0, 0, 1, 0)]; own = [r for r in allr if lab(r) == (0, 0, 0, 0)]
    assert len(ten) == len(tbar) and len(allr) + n == 24 + (n - 4) + len(own) + 20 * len(ten) + 10 * len(fbar)
    local, every = {}, {}
    for ph in itertools.product(range(4), repeat=len(rest)):
        g = lambda r: sum(p * r[i] for p, i in zip(ph, rest)) % 4; net = lambda S: sum((g(r) == 3) - (g(r) == 1) for r in S); a, b = net(ten), net(fbar)
        key = (sum(g(r) % 2 for r in ten), sum(g(r) % 2 for r in fbar), sum(g(r) % 2 for r in own)); every.setdefault(key, set()).add((a, b))
        if a == b: local.setdefault(key, set()).add(a)                       # the two points share the class of g.g; each has no anomaly by itself
    fam = sorted({abs(x + y) / 2 for S in local.values() for x in S for y in S}); at = sorted({abs(x) for S in local.values() for x in S})
    weak = sorted({abs(x[0] + y[0]) / 2 for S in every.values() for x in S for y in S if x[0] + y[0] == x[1] + y[1]})                      # if only the sum over both points had to vanish
    show = lambda L: ", ".join(str(int(x)) if x == int(x) else str(x) for x in L)
    print("%-6s roots %3d, tens %d, five-bars %2d | whole families over a history with two special points, no sum left at either: %-10s | if only the two together had to have none: %s" % (name, len(allr), len(ten), len(fbar), show(fam), show(weak)))
    return fam, weak
got = {}
for n in (6, 7, 8): got[n] = study("E%d" % n, E(n), (0, 1, 2, 3))
for n in (5, 6, 7, 8): study("SO(%d)" % (2 * n), D(n), None or tuple(range(n - 5, n - 1)))
print("three among them, for E6, E7, E8:", [3 in got[n][0] for n in (6, 7, 8)], "| by the weaker rule:", [3 in got[n][1] for n in (6, 7, 8)])
