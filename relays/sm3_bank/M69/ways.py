"""M69: the closed ways of an evenly curved closed history, by own code. Matrices from spaces.py (M35); then the group in four real dimensions,
a cell about a place, and for every motion the piece of its axis inside the cell. Summed over motions that piece is the length that the sum over ways asks for.
python3 ways.py RUN CUT   writes ways_RUN.npz"""
import sys, time
import numpy as np
from spaces import Run, start, close

ETA = np.diag([-1.0, 1, 1, 1])
# what a motion remembers of its records: by twos (the plain use), or their numbers up to MODULUS, as na * MODULUS + nb
MODULUS = 0


def join(x, y):
    if not MODULUS:
        return x ^ y
    m = MODULUS
    return (x // m + y // m) % m * m + (x % m + y % m) % m


def undo(x):
    if not MODULUS:
        return x
    m = MODULUS
    return (-(x // m)) % m * m + (-(x % m)) % m


S = [np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]


def real4(g, mirror=False):
    """X -> g X g*, or g (X conjugated) g*, on 2 x 2 hermitian X"""
    M = np.zeros((4, 4))
    for j, s in enumerate(S):
        Y = g @ (s.conj() if mirror else s) @ g.conj().T
        for i, r in enumerate(S):
            M[i, j] = np.trace(r @ Y).real / 2
    return M


def boost(p):
    """takes (1,0,0,0) to p"""
    t, x = p[0], p[1:]
    M = np.eye(4)
    M[0, 0], M[0, 1:], M[1:, 0] = t, x, x
    M[1:, 1:] += np.outer(x, x) / (1 + t)
    return M


def ball(gens, tags, R):
    """a first list of motions near the place, by products of the generators; each with its tag (records counted by twos)"""
    lim = np.cosh(R)
    out, front = [(np.eye(4), 0)], [(np.eye(4), 0)]
    P = np.array([[1.0, 0, 0, 0]])
    while front:
        G = np.array([a[0] for a in front])
        N = np.einsum("aij,bjk->abik", G, np.array(gens)).reshape(-1, 4, 4)
        T = join(np.array([a[1] for a in front])[:, None], np.array(tags)[None]).ravel()
        k = np.nonzero(N[:, 0, 0] <= lim)[0]
        front = []
        for q in k:
            if np.abs(P - N[q, :, 0]).max(1).min() > 1e-4:
                P = np.vstack([P, N[q, :, 0]])
                front.append((N[q], int(T[q])))
        out += front
    return np.array([a[0] for a in out]), np.array([a[1] for a in out])


def faces(M):
    """motions whose bisecting planes bound the cell about the place, and the farthest corner"""
    from scipy.spatial import HalfspaceIntersection
    q = M[:, :, 0]
    # in the ball of Klein: x = p / p0; plane: p.(q - o) = 0 ->  -(q0 - 1) + x . q_ <= 0
    A = np.hstack([q[:, 1:], -(q[:, :1] - 1)])
    H = HalfspaceIntersection(A, np.zeros(3))
    V = H.intersections
    r2 = (V ** 2).sum(1)
    act = sorted({i for f in H.dual_facets for i in f})
    return act, (np.arccosh(1 / np.sqrt(1 - r2.max())) if r2.max() < 1 else np.inf)


def build(name, cut, rng=np.random.default_rng(1)):
    bits = tuple(int(c == "F") for c in name)
    R = Run(bits)
    R.n = 1                                             # no axis: the turn done twice is nothing
    v, eps = start(R, rng)
    cur, w = close(R, v, eps, 2 * np.pi)
    assert cur > 2 * np.pi - 1e-9
    vol = abs(R.vol(w))
    M, Mi = R.mats(w)
    U, miss = R.U(w, eps)
    gen = [real4(M[1]), real4(M[2]), real4(U, True)]
    TT = gen[2] @ gen[2]
    assert np.allclose(TT, np.eye(4), atol=1e-6), TT
    par = [np.array(v_) for v_ in ((1, 0), (0, 1))]
    # signs on the records that the history keeps
    h2 = np.array([[sum(abs(1) for x in R.h[k] if abs(x) == j) % 2 for k in (1, 2)] for j in (1, 2)])
    signs = [c for c in ((0, 1), (1, 0), (1, 1)) if tuple(np.array(c) @ h2 % 2) == c]
    # a good place: where the generators and their products move little
    from scipy.optimize import minimize
    words = [a for a in gen] + [a @ b for a in gen for b in gen] + [np.linalg.inv(gen[0]) @ gen[1]]

    def far(x):
        p = np.concatenate([[np.sqrt(1 + x @ x)], x])
        return max(-p @ ETA @ (W @ p) for W in words[:3])
    x = minimize(far, np.zeros(3), method="Nelder-Mead", options={"maxiter": 4000}).x + np.array([0.021, -0.013, 0.017])
    best = None
    for tries in range(6):
        B = boost(np.concatenate([[np.sqrt(1 + x @ x)], x]))
        Bi = ETA @ B.T @ ETA
        g = [Bi @ a @ B for a in gen]
        g += [ETA @ a.T @ ETA for a in g]
        rad = max(np.arccosh(a[0, 0]) for a in g) + 0.4
        first = [MODULUS, 1, 0] if MODULUS else [1, 2, 0]
        N, tag = ball(g, first + [undo(x) for x in first], max(rad, 2.9))
        N, tag = N[1:], tag[1:]
        act, far_ = faces(N)
        if not np.isfinite(far_):
            x = x + rng.normal(0, 0.12, 3)
            continue
        # multiply the face motions until the cell closes on itself
        for rounds in range(12):
            Fc, tc = N[act], tag[act]
            inv_ = np.einsum("ij,akj,kl->ail", ETA, Fc, ETA)
            new = np.concatenate([Fc, inv_, np.einsum("aij,bjk->abik", np.concatenate([Fc, inv_]), np.concatenate([Fc, inv_])).reshape(-1, 4, 4)])
            t2 = np.concatenate([tc, undo(tc)])
            nt = np.concatenate([t2, join(t2[:, None], t2[None]).ravel()])
            k = (new[:, 0, 0] <= np.cosh(2 * far_ + 0.05)) & (new[:, 0, 0] > 1 + 1e-7)
            new, nt = new[k], nt[k]
            K = np.round(new[:, 1:, 0], 4)
            o = np.lexsort(K.T)
            step = np.ones(len(o), bool)
            step[1:] = np.abs(new[o][1:, :, 0] - new[o][:-1, :, 0]).max(1) > 1e-4
            new, nt = new[o][step], nt[o][step]
            act2, far2 = faces(new)
            same = len(act2) == len(Fc) and abs(far2 - far_) < 1e-9 and rounds
            N, tag, act, far_ = new, nt, act2, far2
            if same:
                break
        if best is None or far_ < best[0]:
            best = (far_, N[act], B, x.copy(), tag[act])
        x = best[3] + rng.normal(0, 0.12, 3)
    far_, F, B, x, tag = best
    assert np.isfinite(far_), "the cell is open"
    return dict(name=name, tags=tag, vol=vol, faces=F, far=far_, signs=signs, gen=[ETA @ B.T @ ETA @ a @ B for a in gen], h=R.h, turn=R.turn)


def spectrum(D, cut, size=4000):
    """every motion whose axis meets the cell and that is no longer than cut: length, cos of the turning (2 where space is turned over), piece of the axis in the cell, tag"""
    F, tags, far_ = D["faces"], D["tags"], D["far"]
    n = len(F)
    Q = F[:, :, 0].T
    assert np.isfinite(far_)
    back = np.array([np.argmin(np.abs(Fi @ F - np.eye(4)).max((1, 2))) for Fi in F])
    assert max(np.abs(F[i] @ F[back[i]] - np.eye(4)).max() for i in range(n)) < 1e-6
    lim = np.cosh(far_) ** 2 * np.cosh(cut) + np.sinh(far_) ** 2
    W = (ETA @ (Q - np.eye(4)[:, :1])).T                  # p inside: W . p <= 0 for all faces, with p.q the Lorentz product
    out, total = [], 0
    stack = [(np.eye(4)[None], np.zeros(1, int), np.full(1, -1))]
    odd = 0
    while stack:
        G, T, came = stack.pop()
        if len(G) > size:
            stack += [(G[:size], T[:size], came[:size]), (G[size:], T[size:], came[size:])]
            continue
        # children: g f_j, kept if the nearest neighbour of g f_j to the place is g itself
        row = np.einsum("aj,bjk->abk", G[:, 0], F)          # first rows of g f_j
        ok = row[:, :, 0] <= lim
        a, b = np.nonzero(ok)
        d = row[a, b] @ Q
        k = np.argmin(d, 1)
        good = (k == back[b]) & (row[a, b, 0] > 1 + 1e-9)
        a, b = a[good], b[good]
        if not len(a):
            continue
        N = G[a] @ F[b]
        Tn = join(T[a], tags[b])
        total += len(N)
        stack.append((N, Tn, b))
        det = np.sign(np.linalg.det(N))
        t1 = np.einsum("aii->a", N)
        t2 = np.einsum("aij,aji->a", N, N)
        #  2 cosh l + 2 cos x = t1,  the squares add up to t2 + 4
        disc = np.sqrt(np.maximum(2 * (t2 + 4) - t1 ** 2, 0))
        A, C = (t1 + disc) / 2, (t1 - disc) / 2
        keep = det > 0
        A = np.where(keep, A, t1)
        point = ~keep & (np.abs(t1 + 2) < 1e-6)
        odd += int(point.sum())
        use = (A <= 2 * np.cosh(cut)) & ~point
        assert (A[use] > 2 + 1e-7).all(), "a motion that should not be there"
        N, Tn, A, C, keep = N[use], Tn[use], A[use], C[use], keep[use]
        if not len(N):
            continue
        L = np.arccosh(A / 2)
        I = np.eye(4)[None]
        e1 = np.exp(L)[:, None, None]
        mid = np.where(keep[:, None, None], N @ N - C[:, None, None] * N + I, N @ N - I)
        # the two ends of the axis: columns of the two projections; take the largest column
        ends = []
        for lam in (1 / e1, e1):
            X = (N - lam * I) @ mid
            c = np.abs(X[:, 0]).argmax(1)
            v = X[np.arange(len(X)), :, c]
            ends.append(v / v[:, :1])
        u, v = ends
        s_ = np.sqrt(-1 / (2 * np.einsum("ai,ij,aj->a", u, ETA, v)))[:, None]
        u, v = u * s_, v * s_                               # p(s) = e^s u + e^-s v
        al, be = u @ W.T, v @ W.T                           # e^(2s) al + be <= 0
        with np.errstate(all="ignore"):
            r = np.log(-be / al) / 2
        lo = np.where((al < 0) & (be > 0), r, -np.inf).max(1)
        hi = np.where((al > 0) & (be < 0), r, np.inf).min(1)
        hi = np.where(((al >= 0) & (be >= 0)).any(1), -np.inf, hi)
        piece = hi - lo
        h = piece > 0
        out.append(np.stack([L[h], np.where(keep[h], C[h] / 2, 2.0), piece[h], Tn[h]], 1))
    Z = np.concatenate(out)
    return Z[np.argsort(Z[:, 0])], total, odd


if __name__ == "__main__":
    cut = float(sys.argv[2])
    t = time.time()
    D = build(sys.argv[1], cut)
    Z, total, odd = spectrum(D, cut)
    np.savez_compressed((sys.argv[3] + "/" if len(sys.argv) > 3 else "") + "ways_%s.npz" % sys.argv[1], Z=Z, vol=D["vol"], signs=np.array(D["signs"]).reshape(-1, 2), turn=D["turn"], cut=cut, far=D["far"])
    k = Z[:, 1] < 1.5
    print(sys.argv[1], "volume %.6f, turn %d, faces %d, corner %.3f, signs %s; motions %d, with an axis through the cell %d; shortest that keep the hand:" % (D["vol"], D["turn"], len(D["faces"]), D["far"], D["signs"], total, len(Z)),
          "; ".join("%.4f at %.1f" % (a, np.degrees(np.arccos(np.clip(c, -1, 1)))) for a, c in sorted({(round(x[0], 5), round(x[1], 5)) for x in Z[k][:60]})[:4]),
          "; that turn it over: %.4f" % Z[~k][0, 0], " %.1f s" % (time.time() - t), flush=True)
