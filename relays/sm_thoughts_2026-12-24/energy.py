"""The leading energy at the cusp (B2057's sum) for the quarter turn times a field T of SU(5): is it lowest with the field off? No value is compared with a measured one. python3 energy.py
Cross-section: a flat Klein bottle, T: (x, y) -> (x + M/2, -y), l: y -> y + L. A field gives minus (fermions: plus) the sum over the elements that are not 1 of its trace over displacement^7, averaged over the place.
Matter, a state with angle theta in the doublet with turn b: 16 real states, only even powers count, cos(4 pi m theta) cos(4 pi m b). SU(5)'s bosons, angle a_i - a_j: 5 real states, trace 5 on the even powers and 3 on the odd ones."""
import itertools
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(57); TENS = list(itertools.combinations(range(5), 2)); MM = np.arange(1, 25)


def weights(s):
    """L = 1, M = s: the even sums W_m, and the averages for the odd powers 2 k + 1"""
    n = np.arange(-4000, 4001); W = np.array([np.sum(((m * s) ** 2 + n ** 2.0) ** -3.5) for m in MM]); return W, np.array([16 / 15 / ((2 * k + 1) * s / 2) ** 6 for k in range(12)])


def energy(al, b, s, r, wt):
    W, O = wt; y = np.concatenate([[al[i] + al[k] for i, k in TENS], -al, [0.0]]); th = 0.25 + y
    F = 2 * np.sum(W[:, None] * np.cos(4 * np.pi * MM[:, None] * th[None, :]) * np.cos(4 * np.pi * MM * b)[:, None]); d = (al[:, None] - al[None, :])[~np.eye(5, dtype=bool)]; k = np.arange(12)
    return r * F - 2 * np.sum(5 * W[:, None] * np.cos(4 * np.pi * MM[:, None] * d[None, :])) - 2 * np.sum(3 * O[:, None] * np.cos(2 * np.pi * (2 * k + 1)[:, None] * d[None, :]))


full = lambda x: np.append(x, -np.sum(x)); sg = lambda x: 0 if abs(np.sin(2 * np.pi * x)) < 1e-6 else int(np.sign(np.sin(2 * np.pi * x))); S = lambda t, b: (sg(t + b) + sg(t - b)) // 2
cent = lambda k: full(np.full(4, k / 5)) - np.array([0, 0, 0, 0, 0])


def name(al):
    a = np.round((al - np.round(al)), 4); c = [k for k in range(-2, 3) if np.max(np.abs((al - k / 5 + 0.5) % 1 - 0.5)) < 1e-3]
    return "off" if c == [0] else "centre %+d/5" % c[0] if c else "angles " + str(sorted(float(x) for x in a))


def lowest(b, s, r, wt, starts=24):
    f = lambda x: energy(full(x), b, s, r, wt) / scale; scale = abs(energy(np.zeros(5), b, s, r, wt)) + 1; best = []
    for x0 in [np.full(4, k / 5) for k in range(5)] + [rng.random(4) for _ in range(starts)]:
        q = minimize(f, x0 + 1e-3 * rng.normal(size=4), method="BFGS", options={"gtol": 1e-9}); best.append((q.fun, name(full(q.x))))
    lo = min(v for v, _ in best); return sorted({n for v, n in best if v < lo + 1e-7})


TURN = {0: "none", 1 / 8: "a quarter", 1 / 6: "a third (the tick)", 1 / 4: "a half"}
for b, nm in TURN.items():
    print("turn of the cube: %s; at field off the generation has %s" % (nm, "one hand" if S(0.25, b) else "no hand"))
    for r, why in ((16, "the count of states"), (0.8, "matter 20 times weaker"), (320, "matter 20 times stronger")):
        out = {}
        for s in (1 / 4, 1 / (2 * np.sqrt(3)), 1, 4): out.setdefault(tuple(lowest(b, s, r, weights(s))), []).append(round(float(s), 3))
        print("   weight %-5s (%s): lowest at" % (r, why), {" and ".join(k): v for k, v in out.items()}, "for M/L")
one = lambda th, b, W: 2 * np.sum(W * np.cos(4 * np.pi * MM * th) * np.cos(4 * np.pi * MM * b)); grid = np.arange(0, 0.5001, 1 / 240)
for b, nm in TURN.items():
    lo, hi = set(), set()
    for s in (1 / 8, 1 / 4, 1 / (2 * np.sqrt(3)), 1, 4, 8):
        W = weights(s)[0]; v = np.array([one(t, b, W) for t in grid]) / W[0]; w = np.ptp(v); lo.add(tuple(float(np.round(t, 4)) for t in grid[v < v.min() + 1e-9 * w])); hi.add(tuple(float(np.round(t, 4)) for t in grid[v > v.max() - 1e-9 * w]))
    print("one state of matter alone, turn %s: lowest at theta in" % nm, sorted(lo), "| highest at", sorted(hi), "(0 to 1/2, six shapes)")
b, s = 1 / 6, 1 / (2 * np.sqrt(3)); wt = weights(s); E = [energy(np.full(5, k / 5), b, s, 16, wt) for k in range(3)]; print("the tick, its own shape: energy at the centre's elements 0, 1, 2 fifths, less that at 0:", [round(float(e - E[0]), 2) for e in E])
for k in (1, 2): print("   hands on the tick at %d/5: tens %d, five-bar %d, the neutral state %d" % (k, S(0.25 + 2 * k / 5, b), S(0.25 - k / 5, b), S(0.25, b)))
