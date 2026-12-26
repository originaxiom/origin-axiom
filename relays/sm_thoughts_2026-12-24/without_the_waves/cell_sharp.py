"""the cell of a history from its sharpened shape; the same tests as in one_alone.cell"""
import numpy as np, itertools
from sharp import *
from scipy.spatial import HalfspaceIntersection
def cell(run, X, sg, reach=4.8, cap=60000, short=3.2, say=print):
    E = O.ETA; X, off = sharpen(run, X, sg); T, L4, P = seen(run, X, sg); t = O.trace(run); gens, signs = [], []
    for Ls, (ea, eb) in zip(L4, O.record_pages(run + run, t)):
        for L, e in zip(Ls, (ea, eb, ea + eb, ea - eb)): gens += [L, E @ L.T @ E]; signs += [tuple(int(v) for v in e % t), tuple(int(v) for v in -e % t)]
    say("shape to %s, the form kept to %.0e" % (mp.nstr(off, 2), max(np.abs(L.T @ E @ L - E).max() for L in gens)), flush=True)
    key = lambda L: tuple(np.round(L[:, 0], 4) + 0.); todo = [(np.eye(4), (0, 0))]; keys = {key(np.eye(4)): todo[0]}; use = [(g, e) for g, e in zip(gens, signs) if g[0, 0] <= np.cosh(short)]
    while todo:
        L, e = todo.pop(0)
        for g, eg in use:
            N = L @ g
            if N[0, 0] > np.cosh(reach): continue
            k = key(N); n = ((e[0] + eg[0]) % t, (e[1] + eg[1]) % t)
            if k in keys:
                if keys[k][1] != n: say("two ways to one element with unlike records"); return None
                continue
            if N[0, 0] < 1 + 1e-7: say("something keeps the point"); return None
            keys[k] = (N, n); todo.append((N, n))
            if len(keys) > cap: say("too many elements"); return None
    G = [x for x in keys.values() if x[0][0, 0] > 1 + 1e-7]; near = min(x[0][0, 0] for x in G); H = np.array([[*(L[1:, 0]), -(L[0, 0] - 1)] for L, _ in G]); hs = HalfspaceIntersection(np.vstack([H, [[1, 0, 0, -1], [-1, 0, 0, -1], [0, 1, 0, -1], [0, -1, 0, -1], [0, 0, 1, -1], [0, 0, -1, -1]]]), np.zeros(3)); V = np.unique(np.round(hs.intersections, 9), axis=0)
    if (np.sum(V ** 2, 1) > 1 - 1e-9).any(): say("the cell is not closed yet, %d elements" % len(G)); return None
    faces = [i for i in range(len(G)) if np.sum(np.abs(H[i, :3] @ V.T + H[i, 3]) < 1e-7) >= 3]; F = [G[i][0] for i in faces]
    for g in gens:
        q = g[:, 0].copy()
        for _ in range(400):
            c = [(E @ L.T @ E @ q)[0] for L in F]; j = int(np.argmin(c))
            if c[j] >= q[0] - 1e-9: break
            q = E @ F[j].T @ E @ q
        if q[0] > 1 + 1e-5: say("a loop does not come back by the walls"); return None
    return dict(P=P, T=T, elems=[G[i] for i in faces], V=V, radius=np.arctanh(np.sqrt(np.max(np.sum(V ** 2, 1)))), group=G, near=np.arccosh(near), X=[complex(z) for z in X], sg=tuple(sg))
if __name__ == "__main__":
    import json, time
    Z, s = json.load(open("shape5.json"))
    for reach, short in ((4.8, 3.2), (5.4, 3.2), (6., 3.)):
        t = time.time(); D = cell("LLLLLFLFFFF", [complex(*z) for z in Z], tuple(s), reach, short=short)
        if D: print("reach %.1f: a cell, %d elements, %d walls, radius %.3f, fit to %.0e, volume %.4f, %.0f s" % (reach, len(D["group"]), len(D["elems"]), D["radius"], O.pairs_well(D), O.volume(D, 400000)[0], time.time() - t), flush=True); break
        print("   %.0f s" % (time.time() - t), flush=True)
