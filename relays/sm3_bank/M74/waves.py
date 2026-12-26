"""M74, question 3: the light waves themselves, and whether one family stands alone. Own code.
python3 waves.py DIRECTORY RUN [RUN ...] [--control]   (the control takes a wave with the wrong hand under the turn of space: nothing fits; exit 1)"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, os.pardir, "M69"))
from ways import ETA, boost, ball, faces, join, undo
from words import lift

CONTROL = "--control" in sys.argv
runs = [a for a in sys.argv[2:] if not a.startswith("--")]
ok = True


def cell(nm):
    d = np.load(os.path.join(sys.argv[1], "gen_%s.npz" % nm))
    gen = [d["A"], d["B"], d["T"]]
    from scipy.optimize import minimize
    far = lambda x: max(-(p := np.concatenate([[np.sqrt(1 + x @ x)], x])) @ ETA @ (W @ p) for W in gen)
    x = minimize(far, np.zeros(3), method="Nelder-Mead", options={"maxiter": 4000}).x + np.array([0.021, -0.013, 0.017])
    rng, best = np.random.default_rng(3), None
    for tries in range(14):
        B = boost(np.concatenate([[np.sqrt(1 + x @ x)], x]))
        Bi = ETA @ B.T @ ETA
        g = [Bi @ a @ B for a in gen]
        g += [ETA @ a.T @ ETA for a in g]
        N, tag = ball(g, [1, 2, 0] * 2, max(max(np.arccosh(a[0, 0]) for a in g) + (0.4 if tries < 7 else 0.9), 2.9 if tries < 7 else 3.5))
        N, tag = N[1:], tag[1:]
        act, r = faces(N)
        if np.isfinite(r):
            for rounds in range(12):
                Fc, tc = N[act], tag[act]
                iv = np.einsum("ij,akj,kl->ail", ETA, Fc, ETA)
                two, t2 = np.concatenate([Fc, iv]), np.concatenate([tc, tc])
                new = np.concatenate([two, np.einsum("aij,bjk->abik", two, two).reshape(-1, 4, 4)])
                nt = np.concatenate([t2, (t2[:, None] ^ t2[None]).ravel()])
                k = (new[:, 0, 0] <= np.cosh(2 * r + 0.05)) & (new[:, 0, 0] > 1 + 1e-7)
                new, nt = new[k], nt[k]
                o = np.lexsort(np.round(new[:, 1:, 0], 4).T)
                st = np.ones(len(o), bool)
                st[1:] = np.abs(new[o][1:, :, 0] - new[o][:-1, :, 0]).max(1) > 1e-4
                new, nt = new[o][st], nt[o][st]
                a2, r2 = faces(new)
                same = len(a2) == len(Fc) and abs(r2 - r) < 1e-9 and rounds
                N, tag, act, r = new, nt, a2, r2
                if same:
                    break
            if best is None or r < best[0]:
                best = (r, N[act], tag[act], x.copy())
        x = (best[3] if best else x) + rng.normal(0, 0.12, 3)
    return best[:3] + (float(d["vol"]),)


def sphere(n, turn=0.0):
    i = np.arange(n) + 0.5
    z = 1 - 2 * i / n
    p = i * np.pi * (3 - np.sqrt(5)) + turn
    s = np.sqrt(1 - z * z)
    return np.stack([s * np.cos(p), s * np.sin(p), z], 1)


def solve(kind, F, tags, x_in, bd, face, q, tau, want, K=int(os.environ.get("RAYS", 340))):
    """fields that fit across the walls. kind 2: bendings, sum c n n/(-x.n) with sum c n = 0; kind 1: steps, sum c n/(-x.n) with sum c = 0"""
    n = np.hstack([np.ones((K, 1)), sphere(K, 0.3)])
    C = n.T if kind == 2 else np.ones((1, K))
    free = np.linalg.svd(C)[2][C.shape[0]:].T
    iu = np.triu_indices(4)
    parts = (n[:, iu[0]] * n[:, iu[1]]) if kind == 2 else n

    def field(x):                                            # points x comps x coefficients
        w = 1 / -(x @ ETA @ n.T)
        return np.einsum("pk,kc->pck", w, parts)
    sgn = np.array([(-1.0) ** (q[0] * (t & 1) + q[1] * (t >> 1 & 1)) * (tau if np.linalg.det(g) < 0 else 1) for g, t in zip(F, tags)])
    # p on the wall towards g: field(p) = sign g field(g^-1 p) g^T
    g = F[face]
    qn = np.einsum("aij,aj->ai", np.einsum("ij,akj,kl->ail", ETA, g, ETA), bd)
    f0, f1 = field(bd), field(qn)
    if kind == 2:
        full = np.zeros((len(bd), 4, 4, K))
        full[:, iu[0], iu[1]] = f1
        full[:, iu[1], iu[0]] = f1
        full = np.einsum("aij,ajmk->aimk", g, full)
        full = np.einsum("aimk,anm->aink", full, g)
        f1 = full[:, iu[0], iu[1]]
    else:
        f1 = np.einsum("aij,ajk->aik", g, f1)
    D = (f0 - sgn[face][:, None, None] * f1).reshape(-1, K) @ free
    S = np.vstack([field(x_in).reshape(-1, K), f0.reshape(-1, K)]) @ free
    u, s, vt = np.linalg.svd(S, full_matrices=False)
    keep = s > 1e-11 * s[0]
    V = vt[keep].T / s[keep]
    sv = np.linalg.svd(D @ V)
    small = sv[1][::-1]
    c = free @ V @ sv[2][::-1][:want].T
    return n, c, small[:want + 1]


print("run, kept sign: how badly the waves fit (steps; bendings with it; bendings without), each beside the next best; then the test")
rows = []
for nm in runs:
    r, F, tags, vol = cell(nm)
    # rays through the cell
    n_r = 9000
    dirs = sphere(n_r)
    Q = F[:, :, 0]
    # wall towards q along direction e: tanh(rho) = (q0 - 1) / (q . e)
    with np.errstate(all="ignore"):
        th = (Q[:, 0] - 1)[None] / (dirs @ Q[:, 1:].T)
    th[(th <= 0) | (th >= 1)] = np.inf
    face = th.argmin(1)
    rho = np.arctanh(th.min(1))
    gx, gw = np.polynomial.legendre.leggauss(12)
    R = rho[:, None] * (gx + 1) / 2
    X = np.concatenate([np.cosh(R)[..., None], np.sinh(R)[..., None] * dirs[:, None]], 2).reshape(-1, 4)
    W = (4 * np.pi / n_r * np.sinh(R) ** 2 * gw * rho[:, None] / 2).ravel()
    pick = np.arange(0, n_r, 10)
    bd = np.concatenate([np.cosh(rho)[:, None], np.sinh(rho)[:, None] * dirs], 1)[pick]
    x_in = X[::241]
    H = np.array([[sum(int(np.sign(v)) for v in lift(tuple(int(c == "F") for c in nm))[k] if abs(v) == j) for k in (1, 2)] for j in (1, 2)])
    signs = [s for s in ((0, 1), (1, 0), (1, 1)) if tuple(np.array(s) @ H % 2) == s]
    n0, c0, e0 = solve(2, F, tags, x_in, bd, face[pick], (0, 0), -1 if CONTROL else 1, 2)

    def bend(n, c):
        w = 1 / -(X @ ETA @ n.T)
        return np.einsum("pk,ki,kj,ks->psij", w, n, n, c, optimize=True)

    def unit(b, up):
        """make them orthonormal over the cell"""
        G = np.einsum("p,psij,ptij->st", W, b @ ETA, np.einsum("ij,ptjk->ptik", ETA, b), optimize=True) if up == 2 else np.einsum("p,psi,ij,ptj->st", W, b, ETA, b, optimize=True)
        L = np.linalg.inv(np.linalg.cholesky((G + G.T) / 2))
        return np.einsum("st,pt...->ps...", L, b)
    b0 = unit(bend(n0, c0), 2)
    for q in signs:
        n1, c1, e1 = solve(1, F, tags, x_in, bd, face[pick], q, -1, 1)
        n2, c2, e2 = solve(2, F, tags, x_in, bd, face[pick], q, 1, 2)
        st = unit(np.einsum("pk,ki,ks->psi", 1 / -(X @ ETA @ n1.T), n1, c1, optimize=True), 1)[:, 0]
        b1 = unit(bend(n2, c2), 2)
        low = st @ ETA
        v = np.einsum("p,pi,psij,pj->s", W, low, b0, low, optimize=True)
        eps = np.zeros((4, 4, 4, 4))
        import itertools
        for p_ in itertools.permutations(range(4)):
            eps[p_] = np.linalg.det(np.eye(4)[list(p_)])
        # step x (bending with sign . bending) with the turn of three directions
        E = np.einsum("ijkl,pi,pj->pkl", eps, X, st, optimize=True)
        prod = np.einsum("psam,mn,ptbn->pstab", b1, ETA, b0, optimize=True)
        T = np.einsum("p,pab,pstab->st", W, E, prod, optimize=True)
        s_, n_, d_ = (T ** 2).sum(), ((T @ v) ** 2).sum() / (v @ v), np.linalg.det(T) ** 2
        rows.append((nm, q, (s_ - n_) * n_ / d_))
        # how far v is from the nearer own direction of T* T
        w_, V_ = np.linalg.eigh(T.T @ T)
        lean = np.degrees(np.arcsin(min(1, np.abs(V_.T @ v).min() / max(np.linalg.norm(v), 1e-12)))) if np.linalg.norm(v) > 1e-3 else 0.0
        print("%-10s %-2s  %.0e|%.0e  %.0e|%.0e  %.0e|%.0e   volume %.4f of %.4f; step-step-bending %.4f, table's own numbers %.4f %.4f; (s - n) n / d = %.4f, off by %.2f degrees"
              % (nm, {(0, 1): "b", (1, 0): "a", (1, 1): "ab"}[q], e1[0], e1[1], e2[1], e2[2], e0[1], e0[2], W.sum(), vol, np.linalg.norm(v), *np.linalg.svd(T)[1], rows[-1][2], lean), flush=True)
        ok &= max(e1[0] / e1[1], e2[1] / e2[2], e0[1] / e0[2]) < 0.1
print("the waves fit, a tenth of the next at the worst:", ok)
sys.exit(0 if ok else 1)
