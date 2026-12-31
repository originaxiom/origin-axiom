"""M207. How uneven is what goes round on an evenly curved room, how far do the weights spread by it, and is the bend along the open motion of one_motion.py still below nought?
What goes round at a place y: r(y) = - (sum over the ways round that come back to y, of length d) of the bell-curve sum for a field without length in seven directions, (d / sinh d) 2 (d/2)^(-7/2) K_7/2(d); the many long ones by their mean.
The weights by Einstein's law:  lap w = w (2 r - (4/5) constant), w = e^(4A), the constant fitted; r scaled so that the mean of the law along the history holds, 6 = 8 X + (7/2) mean |r|.
The bend is at most  80 X + 115 [e e] - 150 [e][e] / [1],  [f] = the sum of |r| e^(4A) f, e = e^(-2A), if each way round pulls.   python3 how_uneven.py rows ... [--halved=1] [--near=2.4]"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(HERE, "..", "sm_thoughts_2026-12-31", "who_pulls_whom"); [sys.path.insert(0, p) for p in (os.path.join(HERE, "..", "sm_M198_P1011"), W)]
import json
import numpy as np
from scipy.special import kv
from scipy.integrate import quad
import sheets as S
import one_alone as O
SHAPES = {tuple(o["run"]): o["X"] for o in json.load(open(os.path.join(HERE, "..", "sm_M197_P1008", "shapes65.json")))}
from scipy.spatial import HalfspaceIntersection, cKDTree
import scipy.sparse as sp, scipy.sparse.linalg as sla
opt = lambda k, d: next((float(x.split("=")[1]) for x in sys.argv if x.startswith("--%s=" % k)), d); HALVED, NEAR = int(opt("halved", 1)), opt("near", 2.4); ETA = S.ETA; unit = lambda x: x / np.sqrt(np.einsum("...i,ij,...j", x, ETA, x))[..., None]
kernel = lambda d: d / np.sinh(d) * 2 * (d / 2) ** -3.5 * kv(3.5, d)
def pieces(G, halved):
    """the cell about a place that is no special one, cut into small pieces; what is one and the same on the closed room; the matrices for the slopes and for the sizes of functions"""
    H = np.column_stack([G[:, 1:, 0], 1 - G[:, 0, 0]]); box = np.vstack([np.column_stack([s * np.eye(3), -np.ones(3)]) for s in (1, -1)]); P = np.unique(np.round(HalfspaceIntersection(np.vstack([H, box]), np.zeros(3)).intersections, 10), axis=0); P = np.array([v for n, v in enumerate(P) if n == 0 or np.abs(P[:n] - v).max(1).min() > 1e-8]); assert ((P ** 2).sum(1) < 1 - 1e-9).all()
    V, tets, walls = [np.array([1., 0, 0, 0])] + [unit(np.array([1., *v])) for v in P], [], []; near = np.abs(H[:, :3] @ P.T + H[:, 3:])
    for f in np.nonzero((near < 1e-8).sum(1) >= 3)[0]:
        on = np.nonzero(near[f] < 1e-8)[0] + 1; m = unit(sum(V[n] for n in on)); q = np.array([V[n][1:] / V[n][0] - m[1:] / m[0] for n in on]); e = np.linalg.svd(q)[2][:2]; on = on[np.argsort(np.arctan2(q @ e[1], q @ e[0]))]; V.append(m); walls.append(G[f]); tets += [(0, len(V) - 1, on[n], on[(n + 1) % len(on)]) for n in range(len(on))]
    V = np.array(V); T = np.array(tets)
    for step in range(halved + 1):
        ed = np.sort(np.concatenate([T[:, [a, b]] for a, b in ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))]), 1); u, w = np.unique(ed, axis=0, return_inverse=True); w = w.ravel().reshape(6, -1) + len(V); V = np.vstack([V, unit(V[u[:, 0]] + V[u[:, 1]])]); a, b, c, d = T.T; ab, ac, ad, bc, bd, cd = w
        T = np.concatenate([np.stack(x, 1) for x in ((a, ab, ac, ad), (b, ab, bc, bd), (c, ac, bc, cd), (d, ad, bd, cd), (ab, cd, ac, ad), (ab, cd, ad, bd), (ab, cd, bd, bc), (ab, cd, bc, ac))])
    up = np.arange(len(V)); tree = cKDTree(V)
    def root(n):
        while up[n] != n: n = up[n]
        return n
    for L in walls:
        on = np.nonzero(np.abs(V[:, 0] - V @ ETA @ L[:, 0]) < 1e-7)[0]; miss, to = tree.query(V[on] @ (ETA @ L.T @ ETA).T); assert miss.max() < 1e-5, miss.max()
        for x, y in zip(on, to): x, y = root(x), root(y); up[max(x, y)] = min(x, y)
    top = np.array([root(n) for n in range(len(V))]); first, cl = np.unique(top, return_inverse=True); g = (5 - 5 ** .5) / 20; LA = np.full((4, 4), g) + np.eye(4) * (1 - 4 * g); BB = np.array([[-1., 1, 0, 0], [-1, 0, 1, 0], [-1, 0, 0, 1]]); X = V[T]; GR = np.einsum("tia,ab,tjb->tij", X, ETA, X); K, M = 0, 0; I, J = np.repeat(cl[T], 4, 1).ravel(), np.tile(cl[T], (1, 4)).ravel(); n = len(first)
    for la in LA: y2 = np.einsum("i,tij,j->t", la, GR, la); q = np.einsum("ai,tij,j->ta", BB, GR, la); gg = -(np.einsum("ai,tij,bj->tab", BB, GR, BB) - q[:, :, None] * q[:, None] / y2[:, None, None]) / y2[:, None, None]; dv = np.sqrt(np.linalg.det(gg)) / 24; gi = np.einsum("ai,tab,bj->tij", BB, np.linalg.inv(gg), BB); K = K + dv[:, None, None] * gi; M = M + dv[:, None, None] * np.outer(la, la)
    return V[first], sp.csc_matrix((K.ravel(), (I, J)), shape=(n, n)), sp.csc_matrix((M.ravel(), (I, J)), shape=(n, n))
def room(r):
    t0 = time.time(); R = S.Room(r, 5.2); q = unit(np.array([1.2, .11, .07, -.13])); q[0] = np.sqrt(1 + (q[1:] ** 2).sum()); Bq = O.boost_to(q); Bi = ETA @ Bq.T @ ETA; near = np.einsum("ij,njk,kl->nil", Bi, R.G[R.G[:, 0, 0] < np.cosh(5.15)], Bq); near = near[near[:, 0, 0] > 1 + 1e-9]; Y, K, M = pieces(near, HALVED); lump = np.asarray(M.sum(1)).ravel(); vol = lump.sum(); far = np.arccosh(Y[:, 0].max()); assert abs(vol / S.SHAPES[r][1] - 1) < .02, (vol, S.SHAPES[r][1])
    need = NEAR + 2 * far + .3; R = S.Room(r, need) if need > 5.2 else R; G = np.einsum("ij,njk,kl->nil", Bi, R.G[R.G[:, 0, 0] > 1 + 1e-9], Bq); reach = np.arccosh(G[:, 0, 0]); o = np.argsort(reach); G, reach = G[o], reach[o]; tail = quad(lambda d: kernel(d) * 4 * np.pi * np.sinh(d) ** 2 / vol, NEAR, 40)[0]; r0, shortest = np.zeros(len(Y)), 99.
    for i in range(0, len(Y), 40):
        y = Y[i:i + 40]; H = G[:np.searchsorted(reach, NEAR + 2 * np.arccosh(y[:, 0].max()) + 1e-6)]; ch = np.einsum("npi,ij,pj->np", np.einsum("nij,pj->npi", H, y), ETA, y); d = np.arccosh(np.maximum(ch, 1 + 1e-12)); shortest = min(shortest, d.min()); r0[i:i + 40] = np.where(d < NEAR, kernel(np.maximum(d, 1e-3)), 0).sum(0) + tail
    mean = lambda f: (lump * f).sum() / vol; m1 = mean(r0); u = np.sqrt(mean((r0 / m1 - 1) ** 2)); scale = 12 / 7 / m1
    def ground(scale):                                                      # the ground wave of  - lap w + 2 r w, and the mean slope of A squared
        w = sla.eigsh(K - 2 * scale * sp.diags(lump * r0), 1, sp.diags(lump).tocsc(), sigma=-2 * scale * r0.max() - .5)[1][:, 0]; a4 = np.log(np.maximum(np.abs(w), 1e-140)); a4 -= mean(a4); return a4, a4 @ (K @ a4) / 16 / vol
    lo, hi = 0., scale                                                     # the mean law: the larger the scale, the larger both terms
    for _ in range(22):
        mid = (lo + hi) / 2; a4, X_ = ground(mid); lo, hi = (mid, hi) if 8 * X_ + 3.5 * mid * m1 < 6 else (lo, mid)
    scale = (lo + hi) / 2; a4, X_ = ground(scale)
    rr = scale * r0; w = np.exp(a4); i0, i1, i2 = mean(rr * w), mean(rr * np.sqrt(w)), mean(rr); bend = 80 * X_ + 115 * i2 - 150 * i1 ** 2 / i0; spread = i2 * i0 / i1 ** 2 - 1
    print("%-15s t=%-3d shortest way %.2f | what goes round: spread over mean %.2f, greatest over least %.0f | weights: e^4A from %.2f to %.2f of the mean, spread of e^-2A as what goes round sees it %.3f | its mean %.2f of what an even one has to pay | bend at most %+.1f (even: -60) (%.0f s)" % (",".join(map(str, r)), R.t, shortest, u, r0.max() / r0.min(), w.min() / mean(w), w.max() / mean(w), spread, scale * m1 * 7 / 12, bend, time.time() - t0), flush=True); return u, bend, spread
if __name__ == "__main__":
    for x in sys.argv[1:]:
        if x[0] != "-": room(tuple(int(c) for c in x.split(",")))
