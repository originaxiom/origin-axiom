#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0265 (refiles Q0256): an own recomputation from the card's definitions, sharing
nothing with the producer's code (it grows from this seat's own Q0256 code). Derivation only: nothing is compared with a
measured value. Every decision is exact: integers, rationals and residues, no floating point.
  A1 for every odd prime 3 <= p <= 251 and every d | p - 1: on the principal series of one character of exact order d
     (on the p + 1 lines of F_p^2), the ranks of W - phi^2 and W - phi^-2, W = W_{6,omega} = sum_j C^j (L + R) C^-j, at a
     prime q = 1 mod 5 d where zeta_d and phi live in F_q: full rank there is full rank in characteristic 0;
  A2 over Z: dim ker_Q(W^2 - 3W + I) on Rays(p) minus on P^1(F_p), p = 5, 7, 23, 31, and on P^1(F_23);
  B  the census: every <L, R>-orbit on (Z/NZ)^3, N in {5, 7, 9, 11, 13, 25, 27, 49, 81}, each closed under C. If S_1 divides
     h(x) = 2^-d_0 p_neu(2 x), the quotient has degree d_0 - d_1 = c, the number of points C fixes, and the differences of the
     power sums D_k = 2^-k tr(W^k on H_0) - tr(W^k on H_1) are the power sums of c numbers, so Newton's identities hold for
     them. The traces are closed walks counted in integers for k <= 6; one identity that fails proves category (c). What this
     leaves is decided from the characteristic polynomials, at a prime and then over Z;
  C  O_81 and O_243 from (3, 3, 3) under the six moves; the bipartite colouring (exists, unique); the odd half, its free
     C-orbits; the mirror tau split; P_81, P_243, P_new = P_243 / P_81 exactly, its irreducible factors; the roots of P_new
     with multiplicity in [a / 10^13, 36], a = 321725642458145 and 321725642458146 (Sturm sequences over Q).
    python3 relays/claims/banking/q0265_own.py             the decisive run
    python3 relays/claims/banking/q0265_own.py --control   the failing control: R replaced by L in W_{6,omega}
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import os
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")             # one thread: the linear algebra does not wait on its own threads
import sys, time
from collections import deque, Counter
from fractions import Fraction
import numpy as np
import scipy.sparse as sps
from scipy.sparse.csgraph import connected_components
from sympy import primerange, divisors, totient, primitive_root, isprime, primefactors
from flint import fmpz_mat, fmpz_poly, fmpq_poly, nmod_mat, nmod_poly, fmpz, fmpq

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


def sector(p, d):
    """W on the induced representation of a character of exact order d, as (row, column, exponent of zeta_d)"""
    g = primitive_root(p); log = {}; x = 1
    for k in range(p - 1):
        log[x] = k; x = x * g % p
    ent = []
    for i, r in enumerate([(1, b) for b in range(p)] + [(0, 1)]):
        for gi in INV:
            v = act(gi, r, p)
            lam, j = (v[0], v[1] * pow(v[0], -1, p) % p) if v[0] else (v[1], p)
            ent.append((i, j, log[lam] % d))
    return ent


def field(d):
    """a prime q = 1 mod 5 d below 2^61, zeta of exact order d, and phi^2, phi^-2 in F_q (1/phi = zeta_5 + zeta_5^4)"""
    m = 5 * d; q = (2 ** 61 // m) * m + 1
    while not isprime(q): q -= m
    def root(n):
        for x in range(2, 400):
            z = pow(x, (q - 1) // n, q)
            if all(pow(z, n // r, q) != 1 for r in primefactors(n)): return z
    z5 = root(5); u = (z5 + pow(z5, 4, q)) % q; lo = u * u % q; hi = pow(lo, -1, q)
    assert (hi + lo) % q == 3 and pow(root(d) if d > 1 else 1, d, q) == 1
    return q, (root(d) if d > 1 else 1), hi, lo


hits, F_, nsec = [], {}, 0
for p in primerange(3, 252):
    for d in divisors(p - 1):
        nsec += 1
        if d not in F_: F_[d] = field(int(d))
        q, z, hi_, lo_ = F_[d]; n = p + 1; pw = [pow(z, k, q) for k in range(d)]
        W = [0] * (n * n)
        for i, j, k in sector(p, d): W[i * n + j] = (W[i * n + j] + pw[k]) % q
        ks = []
        for lam in (hi_, lo_):
            M = W[:]
            for i in range(n): M[i * n + i] = (M[i * n + i] - lam) % q
            ks.append(n - nmod_mat(n, n, M, q).rank())
        if any(ks):
            hits.append((int(p), int(d), sum(ks), int(totient(d)), "even" if (p - 1) // 2 % d == 0 else "odd"))
quad = sorted({h[0] for h in hits if h[1] == 2})
pure = sorted({h[0] for h in hits if h[4] == "even" and h[1] > 1})
show("A1 sectors with a golden kernel at a prime q = 1 mod 5 d: (p, d, dim ker(W - phi^2) + dim ker(W - phi^-2), phi(d), parity); all the other sectors of the %d have none in characteristic 0" % nsec,
     hits, sorted(h[:3] for h in hits) == [(5, 2, 4), (23, 1, 4), (31, 5, 2)])
show("A1 d = 2 golden primes; even non-trivial (pure ray) golden primes; the d at p = 31:",
     (quad, pure, sorted(h[1] for h in hits if h[0] == 31 and h[4] == "even")),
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
    on_lines = exact_dim(p, lines, lk); diff.append(exact_dim(p, rays, rk) - on_lines)
    if p == 23: triv23 = on_lines
show("A2 dim ker_Q(W^2 - 3W + I) on Rays(p) minus on P^1(F_p), p = 5, 7, 23, 31, over Z; on P^1(F_23):", (diff, triv23), diff == [4, 0, 0, 8] and triv23 == 4)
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


def local(M, O):
    n = len(O); loc = np.full(M["L"].shape[0], -1, dtype=np.int64); loc[O] = np.arange(n)
    Lp, Rp, Cp = loc[M["L"][O]], loc[M["R"][O]], loc[M["C"][O]]
    Ci = np.argsort(Cp); imgs = []; Cj_, Cmj = np.arange(n), np.arange(n)
    for j in range(3):
        for G in (Lp, Rp): imgs.append(Cj_[G[Cmj]])
        Cj_, Cmj = Cp[Cj_], Cmj[Ci]
    W = sps.csr_matrix((np.ones(6 * n), (np.concatenate(imgs), np.tile(np.arange(n), 6))), shape=(n, n))
    return n, W.tocsc(), Cp


def corbits(n, Cp):
    seen = np.zeros(n, dtype=bool); corb = []
    for v in range(n):
        if not seen[v]:
            o = [v]; seen[v] = True; u = Cp[v]
            while u != v:
                o.append(int(u)); seen[u] = True; u = Cp[u]
            corb.append(o)
    return corb


def exact(n, W, Cp):
    corb = corbits(n, Cp)
    d = len(corb); three = [o for o in corb if len(o) == 3]; d1 = len(three)
    Wd = W.toarray().astype(np.int64)
    Wn = np.zeros((d, d), dtype=np.int64)
    for k, o in enumerate(corb):
        col = Wd[:, o].sum(axis=1)
        for k2, o2 in enumerate(corb):
            Wn[k2, k] = col[o2[0]]
    if not d1:
        return "c"
    def charged(p, wq):
        A = [[0] * d1 for _ in range(d1)]
        for k, o in enumerate(three):
            vec = {}
            for t, v in enumerate(o):
                cf = pow(wq, (-t) % 3, p)
                for u in np.nonzero(Wd[:, v])[0]:
                    vec[int(u)] = (vec.get(int(u), 0) + cf * int(Wd[u, v])) % p
            for k2, o2 in enumerate(three):
                A[k2][k] = vec.get(o2[0], 0)
        return nmod_mat(A, p).charpoly()
    # first at one prime: S_1 is monic and 2 is a unit there, so if it does not divide h mod p it does not over Z
    p = prime(0); h2 = pow(2, -1, p); pc = nmod_mat([[int(x) % p for x in r_] for r_ in Wn.tolist()], p).charpoly().coeffs()
    hp = nmod_poly([int(c) * pow(2, k, p) * pow(h2, d, p) % p for k, c in enumerate(pc)], p)
    if hp % charged(p, cube_root(p)) != 0:
        return "c"
    pn = fmpz_mat(Wn.tolist()).charpoly()
    S = fmpz_poly([1])
    if d1:
        bound = fmpz(2) * fmpz(7) ** d1; mods = fmpz(1); res = None; i = 0
        while mods <= bound:
            p = prime(i); i += 1; wq = cube_root(p)
            cp = [int(t) for t in charged(p, wq).coeffs()]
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


def census(N, K=6):
    M = maps(N); n3 = N ** 3; v0 = np.arange(n3); C = M["C"]; C2_ = C[C]
    lab = connected_components(sps.csr_matrix((np.ones(2 * n3), (np.tile(v0, 2), np.concatenate([M["L"], M["R"]]))), shape=(n3, n3)), directed=False)[1]
    m = int(lab.max()) + 1; notC = len(np.unique(lab[lab[C] != lab]))
    fixed, size = np.bincount(lab[C == v0], minlength=m), np.bincount(lab)
    # closed walks: tr(W^k) and tr(W^k C) on each orbit, from the rows of W^1 .. W^(K/2) at one point of every C-orbit (W commutes with C)
    imgs = []; cj, cmj = v0, v0
    for j in range(3):
        for G in (M["L"], M["R"]): imgs.append(cj[G[cmj]])
        cj, cmj = C[cj], C2_[cmj]
    W = sps.csr_matrix((np.ones(6 * n3, dtype=np.int64), (np.tile(v0, 6), np.concatenate(imgs))), shape=(n3, n3))
    assert (W != W.T).nnz == 0 and all((lab[u] == lab).all() for u in imgs)
    rep = np.nonzero((v0 <= C) & (v0 <= C2_))[0]; wt = np.where(C[rep] == rep, 1, 3); nr = len(rep)
    P = [sps.csr_matrix((np.ones(nr, dtype=np.int64), (np.arange(nr), rep)), shape=(nr, n3)), W[rep]]
    while len(P) <= (K + 1) // 2: P.append(P[-1] @ W)
    turned = [sps.csr_matrix((A.data.copy(), C[A.indices], A.indptr.copy()), shape=A.shape) for A in P]
    def tot(A, B):
        row = np.asarray(A.multiply(B).sum(axis=1)).ravel() * wt
        out = np.zeros(m, dtype=np.int64); np.add.at(out, lab[rep], row); return out
    T = [None] + [(tot(P[k // 2], P[k - k // 2]), tot(P[k // 2], turned[k - k // 2])) for k in range(1, K + 1)]
    cats, leaves, fx = Counter(), {"a": set(), "a'": set()}, {"a": set(), "a'": set()}; proved = single = 0; rest = []
    for o in range(m):
        c = int(fixed[o])
        if size[o] == c:                                                             # C is the identity there: d_1 = 0
            cats["c"] += 1; single += 1; continue
        D = [None] + [Fraction(int(T[k][0][o] + 2 * T[k][1][o]) - 2 ** k * int(T[k][0][o] - T[k][1][o]), 3 * 2 ** k) for k in range(1, K + 1)]
        e_, fails = [Fraction(1)], False
        for k in range(1, K + 1):
            x = sum((-1) ** (i - 1) * (e_[k - i] if k - i < len(e_) else 0) * D[i] for i in range(1, k + 1))
            if k <= c: e_.append(x / k)
            elif x != 0: fails = True; break
        if fails:
            cats["c"] += 1; proved += 1
        else:
            rest.append(o)
    order = np.argsort(lab, kind="stable"); cut = np.searchsorted(lab[order], np.arange(m + 1))
    for o in rest:
        O = np.sort(order[cut[o]:cut[o + 1]]); cat = exact(*local(M, O)); cats[cat] += 1
        if cat in leaves: leaves[cat].add(int(M["leaf"][O[0]])); fx[cat].add(int(fixed[o]))
    return dict(orbits=m, not_C_closed=notC, abc=tuple(cats.get(x, 0) for x in ("a", "a'", "b", "c")), proved=proved, single=single, rest=len(rest),
                leaves_a=sorted(leaves["a"]), leaves_ap=sorted(leaves["a'"]), fix_a=sorted(fx["a"]), fix_ap=sorted(fx["a'"]))


CEN = {}
for N in (5, 7, 9, 11, 13, 25, 27, 49, 81):
    CEN[N] = census(N)
card = {5: 10, 7: 15, 9: 24, 11: 26, 13: 27, 25: 72}
show("B census per N, every decision exact: (orbits, orbits not closed under C, (a, a', b, c), put in (c) by closed walks of length <= 6 failing a Newton identity, orbits of points that C fixes, "
     "decided from the polynomials, F-leaves of the (a) orbits and the numbers of fixed points of C on them, the same for the (a') orbits)",
     {N: (v["orbits"], v["not_C_closed"], v["abc"], v["proved"], v["single"], v["rest"], v["leaves_a"], v["fix_a"], v["leaves_ap"], v["fix_ap"]) for N, v in CEN.items()},
     all(v["not_C_closed"] == 0 for v in CEN.values()) and all(CEN[N]["abc"] == (0, 0, 0, CEN[N]["orbits"]) for N in card) and CEN[27]["abc"] == (2, 1, 0, 115)
     and CEN[49]["abc"] == (0, 0, 0, 149) and CEN[81]["abc"] == (6, 12, 0, 471) and CEN[81]["leaves_a"] == [0, 54] and CEN[81]["leaves_ap"] == [9, 27, 36, 63]
     and CEN[81]["fix_a"] == [3] and CEN[81]["fix_ap"] == [0])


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
     rem == 0 and Pnew.degree() == 864 and nfac == (12, 52) and [cnt_lo, cnt_hi] == [2, 0])
# what the ceiling sits under: the largest root of P_81, exactly located (P-630's settled rate, squared: 4 (5 + 4 cos(pi/9)))
top81 = sum(e * count_in(f, fmpq(3503, 100), top) for f, e in P81.factor()[1]), sum(e * count_in(f, fmpq(3504, 100), top) for f, e in P81.factor()[1])
show("C roots of P_81 with multiplicity in [35.03, 36] and in [35.04, 36]: the largest eigenvalue of W_6^2 on the odd half of O_81 below 36 lies above the ceiling of the new modes at 243",
     top81, top81[0] > 0 and top81[1] in (0, 1))
print("seconds %.0f" % (time.time() - T0))
sys.exit(0 if not CONTROL else (1 if not ok else 0))
