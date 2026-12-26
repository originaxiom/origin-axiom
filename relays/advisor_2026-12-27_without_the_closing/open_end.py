"""What is left of matter on an odd history that is NOT closed (the advisor seat, 2026-12-27).

    python3 open_end.py [N]          needs SnapPy; N = the longest word (6), under a minute

An odd history left open is a once-punctured-torus bundle over a circle whose gluing turns the surface over: a space of finite volume with one cusp, a Klein bottle. T goes once along it and has
no fixed point.  A field that is the forms has the waves H0 + (H1 that dies on the cusp); one that is the forms with a direction has beside them the kind (1, 2), whose waves are the first
cohomology with space-time R^(3,1) for coefficients that dies on the cusp.  Printed for every history: the waves that T takes to themselves (+) and to minus themselves (-), for both kinds."""
import itertools, sys, warnings
warnings.filterwarnings("ignore")
import numpy as np, snappy
def inv(M): J = np.diag([-1., 1, 1, 1]); return J @ M.T @ J
def rank(M, cut=1e-6):
    if min(M.shape) == 0: return 0, 1.0
    s = np.linalg.svd(M, compute_uv=False); s = s / max(s[0], 1.0); r = int((s > cut).sum()); return r, (s[r - 1] / s[r] if 0 < r < len(s) and s[r] > 0 else np.inf)
def fox(word, gens, rep, d):
    """the derivative of a word: a d x (d * gens) matrix, the cocycle's value on the word as a function of its values on the generators"""
    out = np.zeros((d, d * len(gens))); P = np.eye(d)
    for c in word:
        i = gens.index(c.lower()); A = rep[c.lower()]
        if c.islower(): out[:, d * i:d * i + d] += P; P = P @ A
        else: P = P @ np.linalg.inv(A); out[:, d * i:d * i + d] -= P
    return out, P
def waves(G, rep, d):
    """(dim H0, dim H1, dim of the H1 that dies on the cusp, the worst gap between a singular value kept and one dropped)"""
    gens = G.generators(); R = np.vstack([fox(w, gens, rep, d)[0] for w in G.relators()]); B = np.vstack([rep[g] - np.eye(d) for g in gens]); rr, g1 = rank(R); rb, g2 = rank(B)
    _, _, Vt = np.linalg.svd(R); Z = Vt[rr:].T                                              # the cocycles
    # a class dies on the cusp if on its two ways round the cocycle is v -> (A - 1) v for one v
    P, C = zip(*[fox(w, gens, rep, d) for w in G.peripheral_curves()[0]]); P = np.vstack(P); C = np.vstack([c - np.eye(d) for c in C]); rc, g3 = rank(C); both, g4 = rank(np.hstack([P @ Z, C]))
    dead = Z.shape[1] - (both - rc); assert dead >= rb; return d - rb, Z.shape[1] - rb, dead - rb, min(g1, g2, g3, g4)
def history(name):
    M = snappy.Manifold(name)
    if M.solution_type() not in ("all tetrahedra positively oriented", "contains degenerate tetrahedra") or M.is_orientable() or M.num_cusps() != 1: return None
    M = M.high_precision(); G = M.fundamental_group(); L = {g: np.array([float(x) for x in G.O31(g).list()]).reshape(4, 4) for g in G.generators()}
    s = {g: float(np.sign(np.linalg.det(L[g]))) for g in L}; assert all(np.allclose(inv(L[g]) @ L[g], np.eye(4), atol=1e-7) and L[g][0, 0] > 0 for g in L)
    out = {}
    for sign in (1, -1):
        c = {g: (1.0 if sign > 0 else s[g]) for g in L}
        out["forms", sign] = waves(G, {g: np.array([[c[g]]]) for g in L}, 1); out["space-time", sign] = waves(G, {g: c[g] * L[g] for g in L}, 4)
    return float(M.volume()), out
if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 6; seen = {}; print("%-12s %9s | %-22s | %-30s | net, forms  net, (1, 2)  with a direction" % ("history", "volume", "forms: H0+ H0- die+ die-", "space-time: H1+ H1- die+ die-"))
    for n in range(1, N + 1):
        for w in itertools.product("RL", repeat=n):
            w = "".join(w)
            for head in ("b-+", "b--"):
                if w != min(w[i:] + w[:i] for i in range(n)): continue
                h = history(head + w)
                if h is None: continue
                v, o = h; f, t = (o["forms", 1], o["forms", -1]), (o["space-time", 1], o["space-time", -1]); worst = min(x[3] for x in o.values()); a = f[0][0] - f[1][0] - (f[0][2] - f[1][2]); assert t[0][0] == t[1][0] == 0; b = t[0][2] - t[1][2]
                key = (f[0][0], f[1][0], f[0][2], f[1][2], t[0][1], t[1][1], t[0][2], t[1][2], a, b, a + b); seen.setdefault(key, []).append(head + w)
                if n <= 3 or worst < 1e3: print("%-12s %9.4f | %4d %4d %4d %4d      | %6d %4d %4d %4d            | %6d %10d %10d   gap %.0e" % ((head + w, v) + key + (worst,)))
    print("\nall together, up to length %d:" % N)
    for k, L in sorted(seen.items()): print("%4d histories: forms H0 %d %d, dying %d %d; space-time H1 %d %d, dying %d %d; net %d and %d, together %d   (%s ...)" % ((len(L),) + k + (L[0],)))
