"""P-992: three ticks, done twice and closed (the flat space with three screw motions, any three lengths; here each is 1).  Exact: 1. it is the history (six records, each the product of the two before, come back); its turn; 2. shifts by half a length take it to itself; 3. the two points; 4. which waves are odd.   python3 shifts_by_half.py"""
import itertools
from fractions import Fraction as Q
import numpy as np
H = Q(1, 2); D = {"a": ((1, -1, -1), (H, H, Q(0))), "b": ((-1, 1, -1), (Q(0), H, H))}
mul = lambda g, h: (tuple(x * y for x, y in zip(g[0], h[0])), tuple(x * v + u for x, v, u in zip(g[0], h[1], g[1]))); inv = lambda g: (g[0], tuple(-x * v for x, v in zip(*g))); one = ((1, 1, 1), (Q(0),) * 3)
def coset(g): return (g[0], tuple(v % 1 for v in g[1]))
grp = {coset(one)}; todo = [one]
while todo:
    g = todo.pop()
    for h in D.values():
        for k in (h, inv(h)):
            n = coset(mul(g, k))
            if n not in grp: grp.add(n); todo.append(n)
print("motions up to whole lengths:", len(grp)); inside = lambda g: coset(g) in grp
best = None
for e in itertools.product((1, -1), repeat=2):
    for s1, s2 in itertools.product(itertools.product((0, 1, -1), repeat=3), repeat=2):
        x = [(D["a"][0], tuple(v + Q(s) for v, s in zip(D["a"][1], s1))), (D["b"][0], tuple(v + Q(s) for v, s in zip(D["b"][1], s2)))]; x = [x[0] if e[0] > 0 else inv(x[0]), x[1] if e[1] > 0 else inv(x[1])]
        for i in range(6): x.append(mul(x[-2], x[-1]))
        if x[6] == x[0] and x[7] == x[1]: best = x; break
    if best: break
print("six records, each the product of the two before, come back to the first:", best is not None); T0 = (-1, -1, -1); ws = [w for w in itertools.product((Q(0), H, Q(1), -H, Q(3, 2)), repeat=3) if all(mul(mul((T0, w), best[i]), inv((T0, w))) == best[i + 3] for i in range(3))]; T = (T0, ws[0]); print("the turn, three records on, is all three steps turned over about a place:", bool(ws), [str(v) for v in ws[0]])
halves = [v for v in itertools.product((Q(0), H), repeat=3)]; ok = lambda v: all(inside(mul(mul((one[0], v), g), inv((one[0], v)))) for g in list(D.values())) and inside(mul(mul(mul((one[0], v), T), inv((one[0], v))), inv(T)))
print("of the eight shifts by half a length take the history and its turn to themselves:", sum(ok(v) for v in halves), "| by a quarter:", ok((Q(1, 4), Q(0), Q(0))))
signs = [{"a": p, "b": q} for p, q in ((1, -1), (-1, 1), (-1, -1))]; word = {coset(one): (1, 1)}; todo = [one]
while todo:
    g = todo.pop()
    for n_, h in D.items():
        k = coset(mul(g, h))
        if k not in word: w = word[coset(g)]; word[k] = (w[0] * (-1 if n_ == "a" else 1), w[1] * (-1 if n_ == "b" else 1)); todo.append(k)
chi = lambda s, g: (word[coset(g)][0] if s["a"] < 0 else 1) * (word[coset(g)][1] if s["b"] < 0 else 1); print("a shift leaves each of the three signs on the records as it is:", all(chi(s, mul(mul((one[0], v), g), inv((one[0], v)))) == chi(s, g) for s in signs for v in halves for g in D.values()))
fixed = {tuple((w / 2 + l) % 1 for w, l in zip(T[1], v)) for v in halves}; orb = lambda p: frozenset(tuple((x * q + u) % 1 for x, q, u in zip(g[0], p, g[1])) for g in grp); pts = {orb(p) for p in fixed}; print("special points:", len(pts), "| shifts that keep each: %d, that exchange the two: %d" % (sum(all(frozenset(tuple((a + b) % 1 for a, b in zip(p, v)) for p in o) == o for o in pts) for v in halves), sum(all(frozenset(tuple((a + b) % 1 for a, b in zip(p, v)) for p in o) != o for o in pts) for v in halves)))
def waves(sign, comp, tsign):
    """lowest waves of a field with one of the signs (or none), a way of its own along one step (or none), and a sign under the turn: steps k, and which shifts they are odd under"""
    rng = np.random.default_rng(3); X = rng.random((40, 3)); full = [(g, 1) for g in grp] + [(mul(T, g), tsign) for g in grp]; out = []
    for k in sorted(itertools.product(range(3), repeat=3), key=lambda k: sum(x * x for x in k)):
        f = 0
        for g, s in full:
            base = coset(mul(inv(T), g)) if s == tsign and g[0][0] * g[0][1] * g[0][2] < 0 else coset(g); c = (chi(sign, base) if sign else 1) * (g[0][comp] if comp is not None else 1) * (tsign if g[0][0] * g[0][1] * g[0][2] < 0 else 1); Y = X * np.array(g[0]) + np.array([float(v) for v in g[1]]); f = f + c * np.exp(2j * np.pi * Y @ np.array(k))
        if np.abs(f).max() > 1e-9: out.append(k)
    return out
for nm, sg in (("no sign", None), ("sign 1", signs[0]), ("sign 2", signs[1]), ("sign 3", signs[2])):
    w = waves(sg, None, 1); odd = [k for k in w if any(sum(int(2 * v) * q for v, q in zip(s, k)) % 2 for s in halves if sum(int(2 * v) for v in s) % 2 == 0)]; print("a field that is the same under the turn, %-7s: light wave %s; lowest waves %s; lowest that is odd under one of the four shifts that keep each point: %s" % (nm, (0, 0, 0) in w, w[:4], odd[0] if odd else None))
