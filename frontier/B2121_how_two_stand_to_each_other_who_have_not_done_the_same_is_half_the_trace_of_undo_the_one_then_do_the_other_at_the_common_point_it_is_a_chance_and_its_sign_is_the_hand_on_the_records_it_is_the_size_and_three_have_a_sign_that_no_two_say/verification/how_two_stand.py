"""The web seat's A181 made again by main, own code. How two stand to each other who began as the opposite pair, the one having done g and the other h: half the trace of g^-1 h. Exact where it can be. Data-free."""
import itertools
import numpy as np
rng = np.random.default_rng(1); eps = np.array([[0, 1], [-1, 0]]) / 2**.5
print("1. the theorem, matrices of determinant one at chance (they stretch as well): the part of (g x h) pair along the pair, against tr(g^-1 h)/2")
def sl2(): m = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); return m / np.sqrt(np.linalg.det(m) + 0j)
print("   largest difference in 1000: %.1e" % max(abs((eps * (g @ eps @ h.T)).sum() - np.trace(np.linalg.inv(g) @ h) / 2) for g, h in ((sl2(), sl2()) for _ in range(1000))))
# the common point: a = i, b = j, ab = k as unit quaternions; l and r as turns of the frame. l: b -> ba, a -> a;  r: a -> ab, b -> b.  Each is a turn of the three axes, up to signs, so a pair +- of unit quaternions
def qm(p, q): a, b, c, d = p; e, f, g, h = q; return np.array([a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e])
def inv(q): return q * np.array([1, -1, -1, -1])
one, i, j, k = np.eye(4)
units = [np.array(v, float) for v in itertools.product((-1, 0, 1), repeat=4) if sum(map(abs, v)) == 1] + [np.array(v) / 2 for v in itertools.product((-1., 1.), repeat=4)] + [np.array(v) / 2**.5 for v in itertools.product((-1, 0, 1), repeat=4) if sum(map(abs, v)) == 2]
def turn(im_a, im_b):
    """the unit quaternion (one of the two) that takes i to im_a and j to im_b"""
    return next(q for q in units if np.allclose(qm(qm(q, i), inv(q)), im_a) and np.allclose(qm(qm(q, j), inv(q)), im_b))
l, r = turn(i, qm(j, i)), turn(qm(i, j), j)
G = [np.round(one, 9)]; seen = {tuple(np.round(one, 6)), tuple(np.round(-one, 6))}
for g in G:
    for s in (l, r):
        h = qm(g, s)
        if tuple(np.round(h, 6) + 0.0) not in seen: seen |= {tuple(np.round(h, 6) + 0.0), tuple(np.round(-h, 6) + 0.0)}; G.append(h)
ch = {}
for g in G: ch[round(float(g[0])**2, 6)] = ch.get(round(float(g[0])**2, 6), 0) + 1
print("2. the turns that histories can be there: %d; the chance to be still a pair, and how many turns have it: %s; the mean %.4f" % (len(G), dict(sorted(ch.items(), reverse=True)), sum(g[0]**2 for g in G) / len(G)))
def canon(q): q = np.round(q, 6) + 0.0; return tuple(q) if tuple(q) >= tuple(-q + 0.0) else tuple(-q + 0.0)
from fractions import Fraction
print("3. the size: on the records half the trace of a ring is cosh(L/2), for l r %.3f; one who has gone round and one who has stayed" % (np.trace(np.array([[1, 1], [0, 1]]) @ np.array([[1, 0], [1, 1]])) / 2))
w = lambda s: __import__('functools').reduce(qm, [l if c == 'l' else r for c in s], one); share = lambda g, h: float(qm(inv(g), h)[0])
for name in ("lr rl", "lr llrl"):
    x, y = (w(s) for s in name.split()); s = (share(one, x), share(x, y), share(y, one)); print("4. three: nothing, %s and %s: the chances of the pairs %s, the product of the three shares %+.4f" % (*name.split(), [round(v * v, 4) for v in s], np.prod(s)))
print("   all triples of the 24: how many have pair chances that another triple with the opposite sign has too:", end=" ")
T = {}
for x, y in itertools.combinations(range(1, 24), 2): s = (share(G[0], G[x]), share(G[x], G[y]), share(G[y], G[0])); T.setdefault(tuple(sorted(round(v * v, 4) for v in s)), set()).add(int(np.sign(round(np.prod(s), 9))))
print({k: sorted(v) for k, v in sorted(T.items())})
p = {canon(one): 1.0}; out = []                                # both add l or r by a coin of their own: what counts is the undoing of the one and then the other
for n in range(8):
    out.append(sum(v * q[0]**2 for q, v in p.items())); new = {}
    for q, v in p.items():
        for s, u in itertools.product((l, r), repeat=2): h = canon(qm(qm(inv(s), np.array(q)), u)); new[h] = new.get(h, 0) + v / 4
    p = new
print("5. both add by a coin of their own: %s" % [str(Fraction(x).limit_denominator(1 << 16)) for x in out])
print("6. the hand: an odd run, carried exactly (each exchange once more by i, so that exchanged twice is nothing), has the trace 2 i times a share; its rings up to eight adds:")
x = (i + j) / 2**.5; assert np.allclose(qm(qm(x, i), inv(x)), j) and np.allclose(qm(x, x), -one)          # the exchange of a and b, a half turn
def ring(w): return min(w[m:] + w[:m] for m in range(len(w)))
rings = {ring("".join(w)) for n in range(1, 9) for w in itertools.product("LF", repeat=n) if w.count("F") % 2}
def run(w):
    q = one
    for c in w: q = qm(q, l) if c == "L" else qm(qm(q, l), x)
    return q
s6 = [round(abs(float(run(w)[0])), 6) for w in sorted(rings)]; print("   %d rings; no hand, a half turn: %d; a hand: %d; the shares %s" % (len(rings), s6.count(0.0), len(rings) - s6.count(0.0), {k: s6.count(k) for k in sorted(set(s6), reverse=True)}))
L0, an = rng.uniform(0, 4, 200), rng.uniform(0, 2 * np.pi, 200); tr = 2 * np.cosh((L0 + 1j * an) / 2)
print("7. with a length L and a turn by an angle: |share|^2 against (cosh L + cos angle)/2, the largest difference in 200: %.1e" % np.max(abs(abs(tr / 2)**2 - (np.cosh(L0) + np.cos(an)) / 2)))
