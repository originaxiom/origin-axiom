#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0256 (refiles Q0068): an own recomputation from the card's definitions, sharing
nothing with the producer's code (it reuses this seat's own Q0068 and Q0104 code). Derivation only: nothing is compared
with a measured value.
  A1 for every odd prime 3 <= p <= 251 and every d | p - 1: on the principal series of one character of exact order d
     (realised on the p + 1 lines of F_p^2), the kernels of W - phi^2 and W - phi^-2, W = W_{6,omega} =
     sum_j C^j (L + R) C^-j, by singular values (the gap kept as a tested bound);
  A2 exactly over Z (python-flint): dim ker_Q(W^2 - 3W + I) on Rays(p) minus on P^1(F_p), p = 5, 7, 23, 31;
  B  the census: every <L, R>-orbit on (Z/NZ)^3, N in {5, 7, 9, 11, 13, 25, 27, 49, 81}; each orbit's closure under C;
     the categories (a), (a'), (b), (c) of the card from p_neu and S_1 over Z; an orbit is put in (c) by a numerical
     screen when its top charged eigenvalue has no neutral eigenvalue within 1e-6 of twice it, or the doubled charged
     spectrum is not a sub-multiset of the neutral one (1e-7); every other orbit is decided exactly;
  C  O_81 and O_243 from (3, 3, 3) under the six moves; the bipartite colouring (exists, unique); the odd half, its free
     C-orbits; the mirror tau split; P_81, P_243, P_new = P_243 / P_81 exactly, its irreducible factors; the roots of P_new
     with multiplicity in [a / 10^13, 36], a = 321725642458145 and 321725642458146 (exact real-root isolation).
    python3 relays/claims/banking/q0256_own.py             the decisive run
    python3 relays/claims/banking/q0256_own.py --control   the failing control: R replaced by L in W_{6,omega}
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import os
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")             # one thread: the linear algebra does not wait on its own threads
import sys, time
from collections import deque, Counter
import numpy as np
import scipy.sparse as sps
from scipy.sparse.linalg import eigsh, LinearOperator, splu
from sympy import primerange, divisors, totient, primitive_root
from flint import fmpz_mat, fmpz_poly, fmpq_poly, nmod_mat, fmpz, fmpq, fmpq_mat

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True
T0 = time.time()


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


# ---------------- A: the two-counts walk on F_p^2 (this seat's Q0068 code)
def mm(A, B):
    return ((A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
            (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]))
def minv(A):                                    # det 1
    return ((A[1][1], -A[0][1]), (-A[1][0], A[0][0]))


L2 = ((1, 1), (0, 1)); R2 = ((1, 0), (1, 1))
RR2 = L2 if CONTROL else R2
C2 = mm(L2, minv(R2))
MOVES = []
Cj = ((1, 0), (0, 1))
for j in range(3):
    for X in (L2, RR2):
        MOVES.append(mm(mm(Cj, X), minv(Cj)))
    Cj = mm(C2, Cj)
INV = [minv(g) for g in MOVES]
PHI2 = (3 + 5 ** 0.5) / 2


def act(M, v, p):
    return ((M[0][0] * v[0] + M[0][1] * v[1]) % p, (M[1][0] * v[0] + M[1][1] * v[1]) % p)


def sector_W(p, d):
    g = primitive_root(p)
    log = {}
    x = 1
    for k in range(p - 1):
        log[x] = k; x = x * g % p
    chi = lambda lam: np.exp(2j * np.pi * (log[lam] % d) / d)
    reps = [(1, b) for b in range(p)] + [(0, 1)]
    def where(v):
        if v[0] % p:
            lam = v[0] % p
            return v[1] * pow(lam, -1, p) % p, lam
        return p, v[1] % p
    W = np.zeros((p + 1, p + 1), dtype=complex)
    for i, r in enumerate(reps):
        for gi in INV:
            j, lam = where(act(gi, r, p))
            W[i, j] += chi(lam)
    return W, chi(p - 1)                        # chi(-1)


hits, gapmin, zmax = [], np.inf, 0.0
for p in primerange(3, 252):
    for d in divisors(p - 1):
        W, sgn = sector_W(p, d)
        ks = []
        for lam in (PHI2, 1 / PHI2):
            s = np.linalg.svd(W - lam * np.eye(p + 1), compute_uv=False)
            zero = s < 1e-7 * s[0]
            k = int(zero.sum())
            if k:
                zmax = max(zmax, s[zero].max()); gapmin = min(gapmin, s[~zero].min())
            ks.append(k)
        if ks[0] or ks[1]:
            hits.append((int(p), int(d), ks[0], ks[1], int(totient(d)), "even" if abs(sgn - 1) < 1e-9 else "odd"))
quad = sorted({h[0] for h in hits if h[1] == 2})
pure = sorted({h[0] for h in hits if h[5] == "even" and h[1] > 1})
show("A1 sectors with a golden kernel (p, d, k_phi^2, k_phi^-2, phi(d), parity); kernel singular values below 1e-9 and the "
     "others above 1e-3 at every kernel found",
     (hits, bool(zmax < 1e-9 and gapmin > 1e-3)), bool(zmax < 1e-9 and gapmin > 1e-3))
show("A1 d = 2 golden primes; even non-trivial (pure ray) golden primes; the d at p = 31:",
     (quad, pure, sorted(h[1] for h in hits if h[0] == 31 and h[5] == "even")),
     quad == [5] and pure == [5, 31])


def exact_dim(p, pts, key):
    ix = {q: i for i, q in enumerate(pts)}
    n = len(pts)
    W = [[0] * n for _ in range(n)]
    for i, q in enumerate(pts):
        for g in MOVES:
            W[ix[key(act(g, q, p))]][i] += 1
    Wm = fmpz_mat(W)
    A = Wm * Wm - 3 * Wm + fmpz_mat([[int(i == j) for j in range(n)] for i in range(n)])
    return n - A.rank()


diff = []
for p in (5, 7, 23, 31):
    vecs = [(a, b) for a in range(p) for b in range(p) if (a, b) != (0, 0)]
    rays = sorted({min(v, ((-v[0]) % p, (-v[1]) % p)) for v in vecs})
    rk = lambda v: min(v, ((-v[0]) % p, (-v[1]) % p))
    lines = [(1, b) for b in range(p)] + [(0, 1)]
    lk = lambda v: (1, v[1] * pow(v[0], -1, p) % p) if v[0] % p else (0, 1)
    diff.append(exact_dim(p, rays, rk) - exact_dim(p, lines, lk))
show("A2 dim ker_Q(W^2 - 3W + I) on Rays(p) minus on P^1(F_p), p = 5, 7, 23, 31 (exact):", diff, diff == [4, 0, 0, 8])
if CONTROL:
    sys.exit(1 if not ok else 0)


# ---------------- B: the census (this seat's Q0104 code)
def prime(i, _P=[]):
    p = _P[-1] if _P else (1 << 62)
    while len(_P) <= i:
        p -= 1
        while not (p % 3 == 1 and fmpz(p).is_prime()):
            p -= 1
        _P.append(p)
    return _P[i]


def cube_root(p):
    a = 2
    while True:
        w = pow(a, (p - 1) // 3, p)
        if w != 1:
            return w
        a += 1


def maps(N):
    n3 = N ** 3; idx = np.arange(n3)
    x, y, z = idx // (N * N), (idx // N) % N, idx % N
    enc = lambda a, b, c: (a % N) * N * N + (b % N) * N + (c % N)
    return dict(L=enc(x, z, x * z - y), R=enc(z, y, y * z - x), C=enc(y, z, x), leaf=(x * x + y * y + z * z - x * y * z) % N)


def orbits_LR(M, n3):
    lab = -np.ones(n3, dtype=np.int64); out = []
    Li, Ri = np.argsort(M["L"]), np.argsort(M["R"])
    for s in range(n3):
        if lab[s] >= 0:
            continue
        k = len(out); lab[s] = k; st = [s]; mem = [s]
        while st:
            v = st.pop()
            for g in (M["L"], M["R"], Li, Ri):
                u = int(g[v])
                if lab[u] < 0:
                    lab[u] = k; st.append(u); mem.append(u)
        out.append(np.array(sorted(mem)))
    return out


def local(M, O):
    n = len(O); loc = np.full(M["L"].shape[0], -1, dtype=np.int64); loc[O] = np.arange(n)
    Lp, Rp, Cp = loc[M["L"][O]], loc[M["R"][O]], loc[M["C"][O]]
    if (Cp < 0).any():
        return n, None, None
    Ci = np.argsort(Cp)
    imgs = []
    Cj_, Cmj = np.arange(n), np.arange(n)
    for j in range(3):
        for G in (Lp, Rp):
            imgs.append(Cj_[G[Cmj]])
        Cj_, Cmj = Cp[Cj_], Cmj[Ci]
    W = sps.csr_matrix((np.ones(6 * n), (np.concatenate(imgs), np.tile(np.arange(n), 6))), shape=(n, n))
    return n, W.tocsc(), Cp


def refuted(n, W, Cp):
    w = np.exp(2j * np.pi / 3)
    Ci = np.argsort(Cp); Cii = Ci[Ci]
    P0 = lambda v: (v + v[Ci] + v[Cii]) / 3
    P1 = lambda v: (v + w ** -1 * v[Ci] + w ** -2 * v[Cii]) / 3
    if n <= 600:
        Wd = W.toarray().astype(complex); I = np.eye(n, dtype=complex)
        A0 = np.array([P0(Wd @ P0(I[:, k])) for k in range(n)]).T
        A1 = np.array([P1(Wd @ P1(I[:, k])) for k in range(n)]).T
        e0 = np.linalg.eigvalsh((A0 + A0.conj().T) / 2); e1 = np.linalg.eigvalsh((A1 + A1.conj().T) / 2)
        lam = e1.max()
        if abs(lam) < 1e-9:
            return False
        return np.abs(e0 - 2 * lam).min() > 1e-6
    op1 = LinearOperator((n, n), matvec=lambda v: P1(W @ P1(v)), dtype=complex)
    lam = float(np.real(eigsh(op1, k=1, which="LA", tol=1e-12, return_eigenvectors=False)).max())
    if lam < 1e-6:
        return False
    sig = 2 * lam
    Wf = W.astype(float)
    lu = splu((Wf - sig * sps.identity(n, format="csc")).tocsc())
    opi = LinearOperator((n, n), matvec=lambda v: P0(lu.solve(P0(v))), dtype=float)
    vals = eigsh(opi, k=4, which="LM", tol=1e-12, return_eigenvectors=False)
    nearest = min(abs(1 / v) for v in vals if abs(v) > 1e-12)
    return nearest > 1e-6


def corbits(n, Cp):
    seen = np.zeros(n, dtype=bool); corb = []
    for v in range(n):
        if not seen[v]:
            o = [v]; seen[v] = True; u = Cp[v]
            while u != v:
                o.append(int(u)); seen[u] = True; u = Cp[u]
            corb.append(o)
    return corb


def included(n, W, Cp):
    corb = corbits(n, Cp)
    three = [o for o in corb if len(o) == 3]
    if not three:
        return False
    w = np.exp(2j * np.pi / 3)
    B0 = sps.csr_matrix((np.concatenate([[1 / np.sqrt(len(o))] * len(o) for o in corb]),
                         (np.concatenate(corb), np.concatenate([[k] * len(o) for k, o in enumerate(corb)]))), shape=(n, len(corb)))
    B1 = sps.csr_matrix((np.concatenate([[w ** (-t) / np.sqrt(3) for t in range(3)] for o in three]),
                         (np.concatenate(three), np.concatenate([[k] * 3 for k in range(len(three))]))), shape=(n, len(three)))
    A0 = (B0.T @ (W @ B0)).toarray(); A1 = (B1.conj().T @ (W @ B1)).toarray()
    e0 = np.sort(np.linalg.eigvalsh((A0 + A0.T) / 2)); e1 = np.sort(np.linalg.eigvalsh((A1 + A1.conj().T) / 2)) * 2
    used = np.zeros(len(e0), dtype=bool)
    for x in e1:
        i = np.searchsorted(e0, x - 1e-7)
        while i < len(e0) and e0[i] <= x + 1e-7 and used[i]:
            i += 1
        if i < len(e0) and abs(e0[i] - x) <= 1e-7:
            used[i] = True
        else:
            return False
    return True


def exact(n, W, Cp):
    corb = corbits(n, Cp)
    d = len(corb); three = [o for o in corb if len(o) == 3]; d1 = len(three)
    Wd = W.toarray().astype(np.int64)
    Wn = np.zeros((d, d), dtype=np.int64)
    for k, o in enumerate(corb):
        col = Wd[:, o].sum(axis=1)
        for k2, o2 in enumerate(corb):
            Wn[k2, k] = col[o2[0]]
    pn = fmpz_mat(Wn.tolist()).charpoly()
    S = fmpz_poly([1])
    if d1:
        bound = fmpz(2) * fmpz(7) ** d1; mods = fmpz(1); res = None; i = 0
        while mods <= bound:
            p = prime(i); i += 1; wq = cube_root(p)
            A = [[0] * d1 for _ in range(d1)]
            for k, o in enumerate(three):
                vec = {}
                for t, v in enumerate(o):
                    cf = pow(wq, (-t) % 3, p)
                    for u in np.nonzero(Wd[:, v])[0]:
                        vec[int(u)] = (vec.get(int(u), 0) + cf * int(Wd[u, v])) % p
                for k2, o2 in enumerate(three):
                    A[k2][k] = vec.get(o2[0], 0)
            cp = [int(t) for t in nmod_mat(A, p).charpoly().coeffs()]
            if res is None:
                res = [fmpz(t) for t in cp]
            else:
                inv = pow(int(mods % p), -1, p)
                res = [r + mods * (((fmpz(t) - r) * inv) % p) for r, t in zip(res, cp)]
            mods *= p
        S = fmpz_poly([int(r) if 2 * r < mods else int(r - mods) for r in res])
    xq = fmpq_poly([0, 1])
    h = fmpq_poly([fmpq(int(a) * 2 ** k, 2 ** d) for k, a in enumerate(pn.coeffs())])
    Sq = fmpq_poly([int(a) for a in S.coeffs()])
    if d1 > 0 and h == xq * (xq * xq - 9) * Sq:
        return "a"
    if d1 > 0 and h == Sq:
        return "a'"
    if d1 > 0 and h % Sq == 0:
        return "b"
    return "c"


def census(N):
    M = maps(N); orbs = orbits_LR(M, N ** 3)
    cats = Counter(); leaves = {"a": set(), "a'": set()}; screened = exact_n = notC = 0
    for O in orbs:
        n, W, Cp = local(M, O)
        if W is None:
            notC += 1; continue
        if n > 3 and (refuted(n, W, Cp) or not included(n, W, Cp)):
            cats["c"] += 1; screened += 1; continue
        c = exact(n, W, Cp); exact_n += 1
        cats[c] += 1
        if c in leaves:
            leaves[c].add(int(M["leaf"][O[0]]))
    abc = tuple(cats.get(k, 0) for k in ("a", "a'", "b", "c"))
    return dict(orbits=len(orbs), not_C_closed=notC, abc=abc, screened=screened, exact=exact_n,
                leaves_a=sorted(leaves["a"]), leaves_ap=sorted(leaves["a'"]))


CEN = {}
for N in (5, 7, 9, 11, 13, 25, 27, 49, 81):
    CEN[N] = census(N)
show("B census per N: (orbits, orbits not closed under C, (a, a', b, c), put in (c) by a numerical screen, decided exactly, "
     "F-leaves of the (a) orbits, of the (a') orbits)",
     {N: (v["orbits"], v["not_C_closed"], v["abc"], v["screened"], v["exact"], v["leaves_a"], v["leaves_ap"]) for N, v in CEN.items()},
     all(v["not_C_closed"] == 0 for v in CEN.values()) and CEN[49]["abc"] == (0, 0, 0, 149) and CEN[81]["abc"] == (6, 12, 0, 471))


# ---------------- C: O_81, O_243, the colouring, the tau split, P_new and its roots
def six_orbit(N, s0=(3, 3, 3)):
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N)
    R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N)
    C = lambda v: (v[1], v[2], v[0])
    Ci = lambda v: (v[2], v[0], v[1])
    moves = [L, R, lambda v: C(L(Ci(v))), lambda v: C(R(Ci(v))), lambda v: Ci(L(C(v))), lambda v: Ci(R(C(v)))]
    col = {s0: 0}; dq = deque([s0]); clash = 0
    while dq:
        v = dq.popleft()
        for m in moves:
            u = m(v)
            if u not in col:
                col[u] = 1 - col[v]; dq.append(u)
            elif col[u] != 1 - col[v]:
                clash += 1
    pts = sorted(col); ix = {v: i for i, v in enumerate(pts)}
    # the colouring is forced along the moves from the seed, so it is unique when it exists; check every move both ways
    clash += sum(1 for v in pts for m in moves if col[m(v)] != 1 - col[v])
    return pts, ix, col, clash, moves, C


def tau_split(N):
    pts, ix, col, clash, moves, C = six_orbit(N)
    odd = [v for v in pts if col[v] == 1]
    oset = set(odd)
    Cclosed = all(C(v) in oset for v in odd)
    corb, seen = [], set()
    for v in odd:
        if v not in seen:
            o = [v, C(v), C(C(v))]
            seen.update(o); corb.append(o)
    free = all(len(set(o)) == 3 for o in corb)
    cid = {v: k for k, o in enumerate(corb) for v in o}
    tau = lambda v: (v[1], v[0], v[2])
    tclosed = all(tau(v) in oset for v in odd)
    tmap = [cid[tau(o[0])] for o in corb]
    tconsistent = all(cid[tau(v)] == tmap[cid[v]] for v in odd)
    # W_6 on functions, (W f)(v) = sum_m f(m v); W_6^2 on C-invariant functions on the odd half:
    # A[k, k'] = the number of two-move paths m2 m1 from the base point of C-orbit k into C-orbit k'
    m = len(corb)
    A = np.zeros((m, m), dtype=np.int64)
    for k, o in enumerate(corb):
        for m1 in moves:
            for m2 in moves:
                A[k, cid[m2(m1(o[0]))]] += 1
    rows36 = int(max(np.abs(A).sum(axis=1)))
    commute = bool((A[np.ix_(tmap, tmap)] == A).all())
    fixed = [k for k in range(m) if tmap[k] == k]
    pairs = sorted({(min(k, tmap[k]), max(k, tmap[k])) for k in range(m) if tmap[k] != k})
    # + space: basis e_f (fixed), e_a + e_b (pairs); - space: e_a - e_b; coefficients read at e_f and e_a
    plus = [(f,) for f in fixed] + [p_ for p_ in pairs]
    Mp = np.array([[sum(int(A[r[0], c]) for c in cb) for cb in plus] for r in plus], dtype=np.int64)
    Mm = np.array([[int(A[r[0], cb[0]]) - int(A[r[0], cb[1]]) for cb in pairs] for r in pairs], dtype=np.int64)
    info = (len(pts), clash == 0, len(odd), m, bool(Cclosed and free), bool(tclosed and tconsistent and commute),
            len(fixed), len(pairs), Mp.shape[0], Mm.shape[0])
    global ROWMAX
    ROWMAX = max(ROWMAX, rows36, int(np.abs(Mp).sum(axis=1).max()), int(np.abs(Mm).sum(axis=1).max()))
    return info, Mp, Mm


ROWMAX = 0
I81, Mp81, Mm81 = tau_split(81)
I243, Mp243, Mm243 = tau_split(243)
P81 = fmpz_mat(Mp81.tolist()).charpoly() * fmpz_mat(Mm81.tolist()).charpoly()
P243 = fmpz_mat(Mp243.tolist()).charpoly() * fmpz_mat(Mm243.tolist()).charpoly()
Pnew, rem = divmod(P243, P81)
fac = Pnew.factor()
nfac = (len(fac[1]), sum(e for f, e in fac[1]))
lo, hi = fmpq(321725642458145, 10 ** 13), fmpq(321725642458146, 10 ** 13)
top = fmpq(36)


def count_in(f, a, b):
    """real roots of the squarefree integer polynomial f in [a, b], exactly (Sturm sequence over Q)"""
    fq = fmpq_poly([int(c) for c in f.coeffs()])
    seq = [fq, fq.derivative()]
    while seq[-1].degree() > 0:
        r = -(seq[-2] % seq[-1])
        if r == 0:
            break
        seq.append(r)
    def var(x):
        vals = [s(x) for s in seq]
        sg = [1 if v > 0 else -1 for v in vals if v != 0]
        return sum(1 for i in range(len(sg) - 1) if sg[i] != sg[i + 1])
    n = var(a) - var(b)
    return n + (1 if fq(a) == 0 else 0)


# the roots near the top: only factors with a real root above 30 (by exact counting on [30, 36]) are counted further
cnt_lo = cnt_hi = 0; tops = []
for f, e in fac[1]:
    if count_in(f, fmpq(30), top) == 0:
        continue
    a = count_in(f, lo, top); b = count_in(f, hi, top)
    cnt_lo += e * a; cnt_hi += e * b
    tops.append((f.degree(), e, a, b))
above36 = "none: every absolute row sum of A, M_+, M_- is at most %d" % ROWMAX
show("C (|O_N|, the colouring exists and is unique, |O_N^-|, its C-orbits, C acts on it freely, tau preserves it and commutes "
     "with W_6^2 on C-orbits, tau-fixed C-orbits, swapped pairs, dim M_+, dim M_-) at N = 81 and 243",
     (I81, I243, "the card states 18, 45, 63, 45 at N = 81 and 54, 459, 513, 459 at N = 243"),
     I81 == (648, True, 324, 108, True, True, 18, 45, 63, 45) and I243 == (5832, True, 2916, 972, True, True, 54, 459, 513, 459))
show("C P_new = P_243 / P_81: (deg P_81, deg P_243, exact division, deg P_new, its irreducible factors with multiplicity, "
     "(distinct, with multiplicity), the factors with a root in [30, 36] (degree, multiplicity, roots in [a/10^13, 36] for a = ...145, ...146), roots above 36); "
     "sturm_lo_hi",
     (P81.degree(), P243.degree(), rem == 0, Pnew.degree(), nfac, tops, above36, [cnt_lo, cnt_hi]),
     rem == 0 and Pnew.degree() == 864 and nfac[0] == 12 and [cnt_lo, cnt_hi] == [2, 0])
print("seconds %.0f" % (time.time() - T0))
sys.exit(0 if not CONTROL else (1 if not ok else 0))
