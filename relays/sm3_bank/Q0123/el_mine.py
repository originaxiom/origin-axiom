"""sm3's pieces of Q0123 that the card defines and a banking seat can reach (standard library, numpy, scipy, sympy)."""
from collections import deque
import numpy as np
import scipy.sparse as sp


def moves(n):
    return {
        "L": lambda t: (t[0], t[2], (t[0] * t[2] - t[1]) % n),
        "Li": lambda t: (t[0], (t[0] * t[1] - t[2]) % n, t[1]),
        "R": lambda t: (t[2], t[1], (t[1] * t[2] - t[0]) % n),
        "Ri": lambda t: ((t[1] * t[0] - t[2]) % n, t[1], t[0]),
        "C": lambda t: (t[1], t[2], t[0]),
        "Ci": lambda t: (t[2], t[0], t[1]),
        "S": lambda t: (t[1], t[0], (t[0] * t[1] - t[2]) % n),
        "X": lambda t: (t[1], (t[1] * t[2] - t[0]) % n, t[2]),
        "Xi": lambda t: ((t[0] * t[2] - t[1]) % n, t[0], t[2]),
        "tau": lambda t: (t[1], t[0], t[2]),
    }


def orbit(n, start, gens):
    mv = moves(n)
    idx = {start: 0}
    pts = [start]
    dq = deque([start])
    while dq:
        t = dq.popleft()
        for g in gens:
            u = mv[g](t)
            if u not in idx:
                idx[u] = len(pts)
                pts.append(u)
                dq.append(u)
    return pts, idx


def perm(n, pts, idx, g):
    mv = moves(n)
    return np.array([idx[mv[g](t)] for t in pts])


def W6(n, pts, idx):
    N = len(pts)
    rows, cols = [], []
    for g in ("L", "R", "X", "Li", "Ri", "Xi"):
        p = perm(n, pts, idx, g)
        rows.append(np.arange(N))
        cols.append(p)
    r, c = np.concatenate(rows), np.concatenate(cols)
    return sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(N, N))


def perm_order(p):
    seen = np.zeros(len(p), dtype=bool)
    from math import gcd
    o = 1
    for i in range(len(p)):
        if not seen[i]:
            L, j = 0, i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                L += 1
            o = o * L // gcd(o, L)
    return o


def ppow(p, e):
    r = np.arange(len(p))
    b = p.copy()
    while e:
        if e & 1:
            r = b[r]
        b = b[b]
        e >>= 1
    return r


def gf3_rank(rows):
    M = np.array(rows, dtype=np.int64) % 3
    r = 0
    ncol = M.shape[1]
    for c in range(ncol):
        piv = None
        for i in range(r, M.shape[0]):
            if M[i, c]:
                piv = i
                break
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        M[r] = (M[r] * (1 if M[r, c] == 1 else 2)) % 3
        for i in range(M.shape[0]):
            if i != r and M[i, c]:
                M[i] = (M[i] - M[i, c] * M[r]) % 3
        r += 1
        if r == M.shape[0]:
            break
    return r


def kernel_rank(k, samples=60, seed=0):
    """a lower bound for the GF(3)-rank of K_k = ker(G_k -> G_(k-1)), by kernel elements g^o (o the order of g's image
    on O_(3^(k-1))) and their conjugates by C and S; each is checked to fix O_(3^(k-1)) pointwise, to have exponent 3,
    and to commute with the others"""
    n, n1 = 3 ** k, 3 ** (k - 1)
    pts, idx = orbit(n, (3, 3, 3), ("C", "S"))
    pts1, idx1 = orbit(n1, (3, 3, 3), ("C", "S"))
    P = {g: perm(n, pts, idx, g) for g in ("C", "S")}
    P1 = {g: perm(n1, pts1, idx1, g) for g in ("C", "S")}
    red = np.array([idx1[(t[0] % n1, t[1] % n1, t[2] % n1)] for t in pts])
    T = np.array(pts)
    rng = np.random.default_rng(seed)
    ker = []
    for _ in range(samples):
        g, g1 = np.arange(len(pts)), np.arange(len(pts1))
        for s in rng.choice(["C", "S"], size=300):
            g, g1 = P[s][g], P1[s][g1]
        o = perm_order(g1)
        h = ppow(g, o)
        if not np.array_equal(h, np.arange(len(pts))):
            ker.append(h)
    # the normal closure: conjugate by C and S until the GF(3)-span stops growing (a basis is kept)
    T0 = np.array(pts)
    vec = lambda h: (((T0[h] - T0) // n1) % 3).ravel()
    basis = []
    def add(h):
        if gf3_rank([vec(b) for b in basis] + [vec(h)]) > len(basis):
            basis.append(h)
            return True
        return False
    for h in ker:
        add(h)
    grew = True
    while grew:
        grew = False
        for h in list(basis):
            for s in ("C", "S"):
                inv = np.argsort(P[s])
                if add(P[s][h[inv]]):
                    grew = True
    ker = ker + basis
    ok = all(np.array_equal(red[h], red) for h in ker)
    exp3 = all(np.array_equal(h[h[h]], np.arange(len(pts))) for h in ker[:40])
    comm = all(np.array_equal(a[b], b[a]) for a in ker[:20] for b in ker[:20])
    rows = [(((T[h] - T) // n1) % 3).ravel() for h in ker]
    return gf3_rank(rows), len(ker), ok, exp3, comm, len(pts)


def big_orbit(k):
    """O_(3^k) by a vectorised BFS from (3, 3, 3) under C and S; a point is indexed by (x, y, (z/3) mod 3), checked to
    be injective on the orbit; returns the triples and the permutations of C and S"""
    n = 3 ** k
    m = 3 ** (k - 1)

    def key(T):
        x, y, z = T[:, 0], T[:, 1], T[:, 2]
        return (((x // 3) * m + (y // 3)) * 3 + (z // 3) % 3).astype(np.int64)

    size = m * m * 3
    slot = np.full(size, -1, dtype=np.int64)
    T = np.array([[3, 3, 3]], dtype=np.int64)
    slot[key(T)] = 0
    pts = [T]
    count = 1
    front = T
    while len(front):
        new = []
        for f in ("C", "S"):
            if f == "C":
                U = front[:, [1, 2, 0]]
            else:
                U = np.stack([front[:, 1], front[:, 0], (front[:, 0] * front[:, 1] - front[:, 2]) % n], axis=1)
            kk = key(U)
            fresh = slot[kk] == -1
            U, kk = U[fresh], kk[fresh]
            kk, first = np.unique(kk, return_index=True)
            U = U[first]
            slot[kk] = np.arange(count, count + len(kk))
            count += len(kk)
            new.append(U)
        front = np.concatenate(new)
        pts.append(front)
    P = np.concatenate(pts)
    assert np.array_equal(slot[key(P)], np.arange(len(P)))       # injective on the orbit
    PC = slot[key(P[:, [1, 2, 0]])]
    PS = slot[key(np.stack([P[:, 1], P[:, 0], (P[:, 0] * P[:, 1] - P[:, 2]) % n], axis=1))]
    ok = (PC >= 0).all() and (PS >= 0).all()
    # each image must be the same triple as the one stored at its slot
    okC = np.array_equal(P[PC], P[:, [1, 2, 0]])
    okS = np.array_equal(P[PS], np.stack([P[:, 1], P[:, 0], (P[:, 0] * P[:, 1] - P[:, 2]) % n], axis=1))
    del slot
    return P, PC.astype(np.int32), PS.astype(np.int32), ok and okC and okS


def top_below6(Wm, k=8):
    from scipy.sparse.linalg import eigsh
    N = Wm.shape[0]
    if N <= 3000:
        ev = np.linalg.eigvalsh(Wm.toarray())
    else:
        ev = eigsh(Wm.astype(float), k=k, which="LA", tol=1e-13, return_eigenvectors=False)
    ev = np.sort(ev)
    below = ev[ev < 6 - 1e-8]
    return float(below.max()), int(np.sum(ev > 6 - 1e-8))


def graphene(cases):
    out = []
    for n, start, M in cases:
        pts, idx = orbit(n, start, ("L", "Li", "R", "Ri", "C", "Ci", "tau"))
        Wm = W6(n, pts, idx)
        sym = abs(Wm - Wm.T).max() == 0
        val, n6 = top_below6(Wm)
        out.append(dict(n=n, M=M, size=len(pts), sym=sym, val=val, n6=n6, want=2 * np.sqrt(5 + 4 * np.cos(np.pi / M))))
    return out


def mod243_ceiling():
    from scipy.sparse.linalg import eigsh, LinearOperator
    n, n1 = 243, 81
    pts, idx = orbit(n, (3, 3, 3), ("L", "Li", "R", "Ri"))
    pts1, idx1 = orbit(n1, (3, 3, 3), ("L", "Li", "R", "Ri"))
    red = np.array([idx1[(t[0] % n1, t[1] % n1, t[2] % n1)] for t in pts])
    cnt = np.bincount(red, minlength=len(pts1)).astype(float)
    Wm = W6(n, pts, idx)

    def proj(v):
        avg = np.bincount(red, weights=v, minlength=len(pts1)) / cnt
        return v - avg[red]
    op = LinearOperator((len(pts), len(pts)), matvec=lambda v: proj(Wm @ proj(v)), dtype=float)
    ev = eigsh(op, k=4, which="LA", tol=1e-13, return_eigenvectors=False)
    return float(np.max(ev)), len(pts), len(pts1)


# ---------- 2I
PHI = (1 + 5 ** 0.5) / 2


def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


def two_I():
    key = lambda q: tuple(round(x, 9) + 0.0 for x in q)
    gens = [(0.0, 1.0, 0.0, 0.0), (0.0, 0.0, 1.0, 0.0), (0.5, PHI / 2, 1 / (2 * PHI), 0.0)]
    one = (1.0, 0.0, 0.0, 0.0)
    seen = {key(one): one}
    todo = [one]
    while todo:
        g = todo.pop()
        for s in gens:
            n = qmul(g, s)
            if key(n) not in seen:
                seen[key(n)] = n
                todo.append(n)
    return list(seen.values())


def qinv(q):
    return (q[0], -q[1], -q[2], -q[3])


def tr(q):
    return 2 * q[0]


def leaves():
    G = two_I()
    kap_vals = [-2, -PHI, -1, -1 / PHI, 0, 1 / PHI, 1, PHI, 2]
    rk = lambda x: round(x, 7) + 0.0
    sets = {i: set() for i in range(9)}
    S2 = []
    for A in G:
        for B in G:
            kap = tr(qmul(qmul(A, B), qmul(qinv(A), qinv(B))))
            i = min(range(9), key=lambda j: abs(kap_vals[j] - kap))
            assert abs(kap_vals[i] - kap) < 1e-9
            sets[i].add((rk(tr(A)), rk(tr(B)), rk(tr(qmul(A, B)))))
            if i == 0:
                S2.append((A, B))
    mv = {"L": lambda t: (t[0], t[2], rk(t[0] * t[2] - t[1])), "R": lambda t: (t[2], t[1], rk(t[1] * t[2] - t[0])),
          "X": lambda t: (t[1], rk(t[1] * t[2] - t[0]), t[2]), "C": lambda t: (t[1], t[2], t[0])}
    inv = {"Li": lambda t: (t[0], rk(t[0] * t[1] - t[2]), t[1]), "Ri": lambda t: (rk(t[1] * t[0] - t[2]), t[1], t[0]),
           "Xi": lambda t: (rk(t[0] * t[2] - t[1]), t[0], t[2])}
    mv.update(inv)
    table = []
    closed = True
    w = np.exp(2j * np.pi / 3)
    for i in range(9):
        X = sorted(sets[i])
        ix = {t: j for j, t in enumerate(X)}
        N = len(X)
        for f in mv.values():
            closed &= all(f(t) in ix for t in X)
        Wm = np.zeros((N, N))
        for g in ("L", "R", "X", "Li", "Ri", "Xi"):
            for j, t in enumerate(X):
                Wm[j, ix[mv[g](t)]] += 1          # (W f)(x) = sum f(g x)
        Cm = np.zeros((N, N))
        for j, t in enumerate(X):
            Cm[ix[mv["C"](t)], j] = 1             # (Cop f)(x) = f(C^-1 x): Cop e_t = e_(C t)
        P0 = (np.eye(N) + Cm + Cm @ Cm) / 3
        P1 = (np.eye(N) + np.conj(w) * Cm + w * Cm @ Cm) / 3
        P1 = (np.eye(N) + w ** -1 * Cm + w ** -2 * Cm @ Cm) / 3

        def spec(P):
            ev, V = np.linalg.eigh((P + P.conj().T) / 2)
            B = V[:, ev > 0.5]
            return np.sort(np.linalg.eigvalsh(B.conj().T @ Wm @ B)) if B.shape[1] else np.array([])
        s0, s1 = spec(P0), spec(P1)
        # maximum one-to-one matching of s1 with s0/2 within 1e-12: both sorted, greedy is optimal on the line
        half = sorted(s0 / 2)
        used = [False] * len(half)
        paired = 0
        for x in s1:
            for j, y in enumerate(half):
                if not used[j] and abs(x - y) < 1e-12:
                    used[j] = True
                    paired += 1
                    break
        fix = sum(1 for t in X if mv["C"](t) == t)
        table.append(dict(size=N, d0=len(s0), d1=len(s1), d1_formula=(N - fix) // 3, paired=paired))
    chi = [tr(qmul(A1, B2)) - tr(qmul(B1, A2)) for (A1, B1) in S2 for (A2, B2) in S2]
    counts = [sum(1 for c in chi if c > 1e-9), sum(1 for c in chi if c < -1e-9), sum(1 for c in chi if abs(c) <= 1e-9)]
    return len(G), table, closed, len(S2), counts
