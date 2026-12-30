"""M188, 3: the light step of each of the three signs with each root on the ring run, as a real wave; how it stands at the two special points, and the table of three by three that a term there makes.
Says whether things are alike or not, and gives no size.   python3 at_the_points.py"""
import itertools, sys
import numpy as np
from scipy.special import hyp2f1, sph_harm_y
import one_alone as O, where_the_sign_is_heard as W
ETA = O.ETA; run = "LLFLLFLLF"; D = W.history(run); t = O.trace(run); T = np.diag([1., -1, -1, -1]); walls = [(np.array(L), np.array(e)) for L, e in D["elems"]]; LMAX = 23
rad = lambda l, r: np.tanh(r)**l * hyp2f1(l / 2, (l + 1) / 2, l + 1.5, np.tanh(r)**2)                                                   # nothing in the law of waves without weight: the part that is even at the middle
lm = [(l, m) for l in range(1, LMAX + 1, 2) for m in range(-l, l + 1)]
def base(X):
    r = np.arccosh(np.maximum(X[:, 0], 1)); n = X[:, 1:] / np.maximum(np.sinh(r), 1e-300)[:, None]; th, ph = np.arccos(np.clip(n[:, 2], -1, 1)), np.arctan2(n[:, 1], n[:, 0])
    return np.column_stack([rad(l, r) * sph_harm_y(l, m, th, ph) for l, m in lm])
scale = np.array([rad(l, D["radius"]) for l, _ in lm])
rng = np.random.default_rng(4); pts = []
for L, e in walls:                                                                                                                       # points on both sides of each wall, near the cell
    B = O.boost_to(L[:, 0]); mid = L[:, 0] + np.array([1., 0, 0, 0]); mid /= np.sqrt(mid @ ETA @ mid); r = D["radius"]
    Y = rng.normal(size=(400, 3)); Y *= (np.minimum(r, np.abs(rng.normal(size=400)) * r * .7 + .05) / np.linalg.norm(Y, axis=1))[:, None]; n = np.linalg.norm(Y, axis=1); X = np.column_stack([np.cosh(n), np.sinh(n)[:, None] * Y / n[:, None]]); Z = X @ (ETA @ L.T @ ETA).T
    ok = (Z[:, 0] <= np.cosh(r)); pts.append((L, e, X[ok][:26], Z[ok][:26]))
def step(q):
    """wave f with f(L z) = phase(L) f(z) + a number for each wall; the turn takes f to its opposite"""
    rows = []
    for j, (L, e, X, Z) in enumerate(pts): c = np.exp(2j * np.pi * (e @ q) / t); num = np.zeros((len(X), len(pts)), complex); num[:, j] = -1; rows.append(np.column_stack([(base(X) - c * base(Z)) / scale, num]))
    M = np.vstack(rows); u, d, v = np.linalg.svd(M, full_matrices=False); return v[-1].conj()[:len(lm)] / scale, d[-1] / d[0], d[-2] / d[0]
def slope(c, p):
    """the wave's slope at a place, in three directions there that are at right angles"""
    F = O.boost_to(p); h = 1e-4; out = []
    for k in range(3):
        a = np.zeros(4); a[0] = np.cosh(h); a[1 + k] = np.sinh(h); b = a * np.array([1, -1, -1, -1.]); out.append(((base((F @ a)[None]) - base((F @ b)[None])) @ c / (2 * h))[0])
    return np.array(out)
p1 = np.array([1. + 1e-12, 1e-6, 0, 0]); p1 /= np.sqrt(p1 @ ETA @ p1)
orbit = [np.array(g) for g, _ in D["group"]] if "group" in D else [L for L, _ in walls] + [L1 @ L2 for (L1, _), (L2, _) in itertools.product(walls, walls)]
second = None
for g in sorted(orbit, key=lambda g: g[0, 0]):
    if g[0, 0] < 1 + 1e-6 or np.abs(T @ g @ T @ g - np.eye(4)).max() > 1e-5: continue
    m = g[:, 0] + np.array([1., 0, 0, 0]); m /= np.sqrt(m @ ETA @ m)
    if min(abs(m @ ETA @ h[:, 0]) for h in orbit) > 1 + 1e-4 and m[0] > 1 + 1e-6: second = m; break
print("second special point found:", second is not None, "" if second is None else "at distance %.3f from the first" % np.arccosh(second[0]))
signs = [np.array(x) * (t // 2) for x in ((1, 0), (0, 1), (1, 1))]; tw = [np.array(x) * (t // 3) for x in itertools.product(range(3), repeat=2) if x != (0, 0)]; H = np.eye(2, dtype=int)
roots = []
for q in tw:
    c, a, b = step(q)
    if a < 1e-2 * b: roots.append(q)
print("cube roots that carry a light step:", len(roots), "(two are wanted, one and its opposite)")
for nm, r in [("no root", np.zeros(2, int))] + [("root", roots[0]), ("its opposite", roots[-1])]:
    w = [step(s + r) for s in signs]; fit = max(x[1] for x in w); gap = min(x[2] for x in w)
    for pn, p in (("first", p1), ("second", second)):
        if p is None: continue
        v = np.array([slope(x[0], p) for x in w]); v0 = np.array([slope(x[0], p1) for x in w]); v = v / np.linalg.norm(v0, axis=1)[:, None]; ln = np.linalg.norm(v, axis=1); G = v @ v.conj().T; ev = np.sort(np.linalg.eigvalsh(G)); rel = np.diff(ev) / ev.sum()
        off = np.abs(G[~np.eye(3, dtype=bool)]); print("   %-13s %-6s point: the three stand alike there to %.0e | unlike signs are joined: %s, alike to %.0e | the table's three values unlike: %s" % (nm, pn, np.ptp(ln) / ln.mean(), off.min() > 1e-3 * ln.mean()**2, np.ptp(off) / off.mean(), bool(rel.min() > 1e-2)))
    print("       (the wave fits the walls to %.0e of the largest, the next would to %.0e)" % (fit, gap))
