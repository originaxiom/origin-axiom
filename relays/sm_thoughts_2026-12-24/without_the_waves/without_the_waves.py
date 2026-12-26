"""WITHOUT_THE_WAVES.md: does one of the d-kinds stay without mass to first order?  The part of the tables that joins bendings with bendings is a product of classes, so it is asked of the group alone.
A history is closed along the run done twice; the even shape (motions of space and time for each loop) from SnapPy 3.3.2.  E: the four directions; X: a sign on the records that the turn keeps; s: the closed step with that sign.
The bendings are the first cohomology with values in E and in E with the sign.  W is E beside E with the sign, joined by s:  g -> [[g, 0], [s(g) g, X(g) g]].  First cohomology of W = bendings with the sign + the kernel of "times s" on the bendings without.
    python3 without_the_waves.py MOVES PART OF"""
import sys, warnings; warnings.filterwarnings("ignore")
import itertools
import numpy as np, snappy
from scipy.optimize import minimize
ETA = np.diag([-1., 1, 1, 1])
sys.path.insert(0, "."); from least import runs, twice, act, least_turn; from pairs import told
def curved(r): i = r.index("F"); w = r[i + 1:] + r[:i + 1]; m = [len(x) + 1 for x in w.split("F")[:-1]]; return len(m) >= 5 or (len(m) == 3 and min(m) > 1)
def shape(run, tries=30):
    M0 = snappy.Manifold("b++" + twice(run)); M0.dehn_fill((0, 1)); best = None
    for _ in range(tries):
        if M0.solution_type() in ("all tetrahedra positively oriented", "contains negatively oriented tetrahedra") and M0.volume() > .9:
            M = M0.high_precision(); G = M.fundamental_group(); g = {x: np.array([[float(G.O31(x)[i, j]) for j in range(4)] for i in range(4)]) for x in G.generators()}
            # seen from the place that the loops move least, so that nothing gets large
            pt = lambda u: np.concatenate([[np.sqrt(1 + u @ u)], u]); far = lambda u: sum(-(pt(u) @ ETA @ A @ pt(u)) for A in g.values()); p = pt(minimize(far, np.zeros(3), method="BFGS").x); B = np.eye(4); B[0] = p; B[:, 0] = p; B[1:, 1:] += np.outer(p[1:], p[1:]) / (1 + p[0]); Bi = ETA @ B.T @ ETA
            m = {}
            for x, A in g.items(): C = Bi @ A @ B; m[x] = C; m[x.upper()] = ETA @ C.T @ ETA
            off = max(np.abs(word(m, r) - np.eye(4)).max() for r in G.relators())
            if best is None or off < best[2]: best = (G, m, off, float(M.volume()))
            if off < 1e-6: break
        M0.randomize()
    return best if best and best[2] < 1e-4 else None
def word(m, w):
    A = np.eye(len(next(iter(m.values()))))
    for c in w: A = A @ m[c]
    return A
def fox(gens, rels, m):
    """rows: what the relations ask of z(x_1), ..., z(x_g), if z(gh) = z(g) + g z(h)"""
    n = len(next(iter(m.values()))); out = np.zeros((n * len(rels), n * len(gens)))
    for k, r in enumerate(rels):
        A = np.eye(n)
        for c in r:
            j = gens.index(c.lower())
            if c.islower(): out[n * k:n * k + n, n * j:n * j + n] += A; A = A @ m[c]
            else: A = A @ m[c]; out[n * k:n * k + n, n * j:n * j + n] -= A
    return out
def first(gens, rels, m):
    """dimension of the first cohomology, and the gap by which it is seen: the last number that counts as nothing and the first that does not"""
    n = len(next(iter(m.values()))); D = fox(gens, rels, m); u, d, v = np.linalg.svd(D); d = np.concatenate([d, np.zeros(D.shape[1] - len(d))]); d = d[::-1] / max(d.max(), 1e-3); z = int((d < 1e-7).sum()); c = np.vstack([m[g] - np.eye(n) for g in gens]); b = int((np.linalg.svd(c, compute_uv=False) > 1e-7).sum()); return z - b, d[z - 1] if z else 0., d[z] if z < len(d) else 9., v[::-1][:z], c
if __name__ == "__main__":
    n, part, of = (int(x) for x in sys.argv[1:4])
    for i, run in enumerate(r for r in runs(n) if curved(r) and int(np.trace(act(r))) % 2 == 0):
        if i % of != part: continue
        q = shape(run); t = int(np.trace(act(run))); kept, free, own = told(run)
        if q is None: print(run, "no shape", flush=True); continue
        G, m, off, vol = q; gens, rels = G.generators(), G.relators(); e = first(gens, rels, m); found = []
        for c in itertools.product((1, -1), repeat=len(gens)):
            X = {g: np.array([[float(y)]]) for g, y in zip(gens, c)}; X.update({g.upper(): X[g] for g in gens})
            if min(c) == 1 or any(word(X, r)[0, 0] < 0 for r in rels): continue
            s = first(gens, rels, X); es = first(gens, rels, {g: X[g][0, 0] * m[g] for g in m})
            if s[0] != 1: found.append((s[0], es[0], None, None, None)); continue
            Z, cb = s[3], s[4][:, 0]; cb = cb / np.linalg.norm(cb); st = Z.T @ (Z @ np.random.default_rng(1).normal(size=len(gens))); st -= cb * (cb @ st); st /= np.linalg.norm(st); sv = {g: st[k] for k, g in enumerate(gens)}; sv.update({g.upper(): -X[g][0, 0] * sv[g] for g in gens})
            W = {g: np.block([[m[g], np.zeros((4, 4))], [sv[g] * m[g], X[g][0, 0] * m[g]]]) for g in m}; w = first(gens, rels, W); found.append((s[0], es[0], w[0] - es[0], w[1], w[2]))
        # the signs that the turn changes over come in pairs of one kind, the sign that it keeps stands alone; if it keeps all three, all three count
        kinds = [f[:2] for f in found]; mine = found if len(kept) == 3 else [f for f in found if kinds.count(f[:2]) == 1]; ok = len(found) in (1, 3) and len(mine) == len(kept) and all(f[0] == 1 for f in mine); worst = min([f[4] for f in mine if f[4]] or [0])
        print("%-14s trace %4d volume %7.3f (relations to %.0e) | bendings without a sign %d | signs that the turn keeps %d, by no reversal %d | %s%s" % (run, t, vol, off, e[0], len(kept), len(free), "; ".join("steps %d, bendings with it %d, kernel %s (gap %.0e to %.0e)" % f if f[0] == 1 else "steps %d, bendings with it %d" % f[:2] for f in mine), "" if ok else "  <- NOT AS EXPECTED: %s" % found), flush=True)
