#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0104: an own recomputation from the claim card's definitions, sharing nothing
with the producer's code (it reuses this seat's own Q0007 and Q0166 code).
  the census: every <L, R>-orbit on (Z/N)^3, N = 9, 27, 49, 81, with W_6 = sum_j C^j (L + R) C^-j; an orbit is (c) when
     its top charged eigenvalue lambda has no neutral eigenvalue within 1e-6 of 2 lambda (Lanczos, shift-invert), or when
     the doubled charged spectrum is not a sub-multiset of the neutral one (dense spectra, 1e-7); every other orbit is
     decided exactly (p_neutral over Z, S by GF(p) charpolys joined by CRT);
  the lattice of G_3 and G_4 (this seat's Q0166 search) with the card's W_6: (a') <=> H <= ker rho, (a) <=> [<C>, M_6];
  the cusp cones C_N, C_{N,ab} and M_ab; the 625 division on the 600-point quotient; the gap's series;
  the mod-243 new fiber: x_max against f_new, f_new's irreducibility, x_max^2's interval, Delta_64 against 35^32.
    python3 relays/claims/banking/q0104_own.py             the decisive run
    python3 relays/claims/banking/q0104_own.py --control   the failing control: 9 replaced by 4 in x(x^2 - 9)
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys, time
from collections import deque, Counter
import numpy as np
import scipy.sparse as sps
from scipy.sparse.linalg import eigsh, LinearOperator, splu
import mpmath as mp
import sympy as sp
from sympy.combinatorics import Permutation, PermutationGroup
from flint import fmpz_mat, fmpz_poly, fmpq_poly, nmod_mat, nmod_poly, fmpz, fmpq

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
NINE = 4 if CONTROL else 9
ok = True
t0 = time.time()


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


def primes_1mod3(start=10 ** 9):
    p = start
    while True:
        p += 1
        if p % 3 == 1 and all(p % q for q in range(2, int(p ** 0.5) + 1)):
            yield p


PRIMES = []
_g = primes_1mod3()


def prime166(i):
    while len(PRIMES) <= i:
        PRIMES.append(next(_g))
    return PRIMES[i]


def cube_root_of_unity(p):
    for a in range(2, p):
        w = pow(a, (p - 1) // 3, p)
        if w != 1:
            return w


def build(n):
    C = lambda v: (v[1], v[2], v[0])
    s = lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % n)
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n)
    R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n)
    Li = lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1])
    Ri = lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0])
    om = (3, 3, 3)
    seen = {om}; dq = deque([om])
    while dq:
        v = dq.popleft()
        for f in (L, R, Li, Ri):
            u = f(v)
            if u not in seen:
                seen.add(u); dq.append(u)
    pts = sorted(seen); ix = {v: i for i, v in enumerate(pts)}; N = len(pts)
    Cp = np.array([ix[C(v)] for v in pts]); sp = np.array([ix[s(v)] for v in pts])
    # the group: permutations as arrays; composition (a o b)[i] = a[b[i]]
    e = np.arange(N)
    els = [e]; key = {e.tobytes(): 0}; dq = deque([0])
    while dq:
        a = els[dq.popleft()]
        for gp in (Cp, sp):
            b = gp[a]
            k = b.tobytes()
            if k not in key:
                key[k] = len(els); els.append(b); dq.append(key[k])
    A = np.array(els)
    G = len(els)
    base = []
    while True:                                                      # a base: images of these points fix the element
        codes = np.zeros(G, dtype=np.int64)
        for b_ in base:
            codes = codes * N + A[:, b_]
        if len(set(codes.tolist())) == G:
            break
        best = max(range(N), key=lambda i: len(set(zip(codes.tolist(), A[:, i].tolist()))))
        base.append(best)
    order = np.argsort(codes); sc = codes[order]
    def lookup(c):
        return order[np.searchsorted(sc, c)]
    mul = np.empty((G, G), dtype=np.int32)                           # mul[a, b] = a o b
    Bimg = A[:, base]
    for a in range(G):
        c = np.zeros(G, dtype=np.int64)
        for t in range(len(base)):
            c = c * N + A[a][Bimg[:, t]]
        mul[a] = lookup(c)
    inv = np.argmax(mul == 0, axis=1)
    iC, isg = key[Cp.tobytes()], key[sp.tobytes()]
    omi = ix[om]
    return dict(N=N, G=G, A=A, mul=mul, inv=inv, C=iC, s=isg, om=omi)


def solvable(T):
    G = T["G"]; mul, inv = T["mul"], T["inv"]
    cur = np.arange(G)
    while len(cur) > 1:
        comms = set()
        for a in cur:
            comms.update(mul[mul[mul[a, cur], inv[a]], inv[cur]].tolist())
        gens = sorted(comms); grp = {0}; dq = deque([0])
        while dq:
            x = dq.popleft()
            for g in gens:
                y = int(mul[x, g])
                if y not in grp:
                    grp.add(y); dq.append(y)
        nxt = np.array(sorted(grp))
        if len(nxt) == len(cur):
            return False
        cur = nxt
    return True


def subgroup_classes(T):
    G = T["G"]; mul, inv = T["mul"], T["inv"]
    conj = np.empty((G, G), dtype=np.int32)
    for g in range(G):
        conj[g] = mul[mul[g], inv[g]]                                # conj[g][x] = g x g^-1
    def mask_of(idx):
        m = np.zeros(G, dtype=bool); m[idx] = True; return m
    seen = set()
    reps = []
    def add_class(H):
        m = mask_of(H)
        if m.tobytes() in seen:
            return False
        conjs = set()
        for g in range(G):
            conjs.add(mask_of(conj[g][H]).tobytes())
        seen.update(conjs)
        reps.append((np.array(sorted(H)), len(conjs)))
        return True
    add_class(np.array([0]))
    i = 0
    while i < len(reps):
        K = reps[i][0]; i += 1
        mK = mask_of(K)
        Nm = np.array([g for g in range(G) if mK[conj[g][K]].all()])
        done = mK.copy()
        for x in Nm:
            if done[x]:
                continue
            done[mul[x][K]] = True
            for p in (2, 3):
                xp = 0
                for _ in range(p):
                    xp = mul[xp, x]
                if mK[xp]:
                    H = set(K.tolist()); xi = 0
                    for _ in range(p - 1):
                        xi = mul[xi, x]
                        H.update(mul[K, xi].tolist())
                    add_class(np.array(sorted(H)))
                    break
    return reps, len(seen)


def rho_values(T):
    """rho(C) = omega -> 1 (mod 3), rho(sigma) = -1 -> 1 (mod 2); returns (a mod 3, b mod 2) per element, or None"""
    G = T["G"]; mul = T["mul"]
    val = {0: (0, 0)}; dq = deque([0]); good = True
    while dq:
        x = dq.popleft()
        for g, d in ((T["C"], (1, 0)), (T["s"], (0, 1))):
            y = int(mul[x, g]); v = ((val[x][0] + d[0]) % 3, (val[x][1] + d[1]) % 2)
            if y in val:
                good &= val[y] == v
            else:
                val[y] = v; dq.append(y)
    return val, good


def coset_data(T, H):
    G = T["G"]; mul = T["mul"]
    lab = mul[H][:, np.arange(G)].min(axis=0)                        # label of Hg = min of H g
    labels = np.unique(lab); idx = {int(l): i for i, l in enumerate(labels)}; n = len(labels)
    def act(x):
        return np.array([idx[int(lab[mul[l, x]])] for l in labels])
    C, s = T["C"], T["s"]
    C2 = mul[C, C]
    def w(*xs):
        r = 0
        for x in xs:
            r = mul[r, x]
        return r
    # the six moves as group elements, composed as maps: L = sigma C^2, R = sigma C, X = C sigma C
    LL = w(s, C2); RR = w(s, C); Ci_ = T["inv"][C]
    moves = [w(*([C] * j + [X_] + [Ci_] * j)) for j in range(3) for X_ in (LL, RR)]
    Wm = np.zeros((n, n), dtype=np.int64)
    for m_ in moves:
        pm = act(m_)
        Wm[pm, np.arange(n)] += 1
    c = act(C)
    return n, c, Wm


def charpoly_mod(Mrows, p):
    return nmod_mat(Mrows, p).charpoly()


def analyse(T, H):
    n, c, Wm = coset_data(T, H)
    seen = np.zeros(n, dtype=bool); orbits = []
    for y in range(n):
        if not seen[y]:
            o = [y]; seen[y] = True; u = c[y]
            while u != y:
                o.append(int(u)); seen[u] = True; u = c[u]
            orbits.append(o)
    d = len(orbits); three = [o for o in orbits if len(o) == 3]; d1 = len(three)
    oid = np.empty(n, dtype=np.int64)
    for k, o in enumerate(orbits):
        oid[o] = k
    Wn = np.zeros((d, d), dtype=np.int64)
    for k, o in enumerate(orbits):
        col = Wm[:, o].sum(axis=1)
        for k2, o2 in enumerate(orbits):
            Wn[k2, k] = col[o2[0]]
    pn = fmpz_mat(Wn.tolist()).charpoly()
    S = fmpz_poly([1])
    if d1:
        pos = {}
        for k, o in enumerate(three):
            for t, y in enumerate(o):
                pos[y] = (k, t)                                      # y = base * c^t
        bound = fmpz(2) * fmpz(7) ** d1
        mods, res = fmpz(1), None
        i = 0
        while mods <= bound:
            p = prime166(i); i += 1
            wq = cube_root_of_unity(p)
            M = [[0] * d1 for _ in range(d1)]
            for k, o in enumerate(three):
                vec = {}                                             # v_O = sum_t w^-t e_{y c^t}
                for t, y in enumerate(o):
                    coef = pow(wq, (-t) % 3, p)
                    for y2 in np.nonzero(Wm[:, y])[0]:
                        vec[int(y2)] = (vec.get(int(y2), 0) + coef * int(Wm[y2, y])) % p
                for k2, o2 in enumerate(three):
                    M[k2][k] = vec.get(o2[0], 0)
            cp = [int(x) for x in charpoly_mod(M, p).coeffs()]
            if res is None:
                res = [fmpz(x) for x in cp]
            else:                                                     # CRT
                res = [fmpz(r) + mods * ((fmpz(x) - fmpz(r)) * pow(int(mods % p), -1, p) % p) for r, x in zip(res, cp)]
            mods *= p
        S = fmpz_poly([int(r) if 2 * r < mods else int(r - mods) for r in res])
    # the check S^2 p_neutral == charpoly(W), modulo two primes
    full_ok = True
    for i in (0, 1):
        p = prime166(i)
        cw = nmod_poly([int(x) for x in charpoly_mod(Wm.tolist(), p).coeffs()], p)
        rhs = nmod_poly([int(x) % p for x in (S * S * pn).coeffs()], p)
        full_ok &= cw == rhs
    x = fmpq_poly([0, 1])
    h = fmpq_poly([fmpq(int(a) * 2 ** k, 2 ** d) for k, a in enumerate(pn.coeffs())])
    Sq = fmpq_poly([int(a) for a in S.coeffs()])
    if d1 > 0 and h == (x * x - NINE) * x * Sq:
        cat = "a"
    elif d1 > 0 and h == Sq:
        cat = "a'"
    elif d1 > 0 and h % Sq == 0:
        cat = "b"
    else:
        cat = "c"
    return dict(n=n, d=d, d1=d1, cat=cat, full_ok=full_ok, sym=bool((Wm == Wm.T).all()))



LAT = {}
for k, n in ((3, 27), (4, 81)):
    T = build(n)
    reps, nsub = subgroup_classes(T)
    rho, rho_ok = rho_values(T)
    G = T["G"]; mul, inv = T["mul"], T["inv"]
    Cconj = {int(mul[mul[g, T["C"]], inv[g]]) for g in range(G)}
    rows = []
    for H, ncon in reps:
        r = analyse(T, H)
        rows.append((r["cat"], all(rho[int(h)] == (0, 0) for h in H), bool(set(H.tolist()) & Cconj) and (G // len(H)) % 6 == 0))
    LAT[n] = (len(reps), {c: sum(1 for r in rows if r[0] == c) for c in ("a", "a'", "b", "c")},
              all((r[0] == "a'") == r[1] for r in rows), all((r[0] == "a") == r[2] for r in rows))
show("lattice: per level (classes, categories, (a') <=> H <= ker rho, (a) <=> H holds a conjugate of C and 6 | [G : H])", LAT,
     LAT[27][0] == 45 and LAT[81][0] == 100 and LAT[27][1]["b"] == 0 and LAT[81][1]["b"] == 0
     and all(v[2] and v[3] for v in LAT.values()) and LAT[27][1]["a"] == 4 and LAT[81][1]["a"] == 8)
PRIMES = []
def prime(i):
    p = PRIMES[-1] if PRIMES else (1 << 62)
    while len(PRIMES) <= i:
        p -= 1
        while not (p % 3 == 1 and fmpz(p).is_prime()):
            p -= 1
        PRIMES.append(p)
    return PRIMES[i]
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
def orbits81(M, n3):
    lab = -np.ones(n3, dtype=np.int64); out = []
    for s in range(n3):
        if lab[s] >= 0:
            continue
        k = len(out); lab[s] = k; st = [s]; mem = [s]
        while st:
            v = st.pop()
            for g in (M["L"], M["R"]):
                u = int(g[v])
                if lab[u] < 0:
                    lab[u] = k; st.append(u); mem.append(u)
        out.append(np.array(sorted(mem)))
    return out
def local(M, O):
    n = len(O); loc = np.full(M["L"].shape[0], -1, dtype=np.int64); loc[O] = np.arange(n)
    Lp, Rp, Cp = loc[M["L"][O]], loc[M["R"][O]], loc[M["C"][O]]
    assert (Cp >= 0).all()
    Ci = np.argsort(Cp)
    # W_6 = sum_j C^j (L + R) C^-j as maps on points: v -> C^j(L(C^-j v))
    imgs = []
    Cj, Cmj = np.arange(n), np.arange(n)
    for j in range(3):
        for G in (Lp, Rp):
            imgs.append(Cj[G[Cmj]])
        Cj, Cmj = Cp[Cj], Cmj[Ci]
    W = sps.csr_matrix((np.ones(6 * n), (np.concatenate(imgs), np.tile(np.arange(n), 6))), shape=(n, n))
    return n, W.tocsc(), Cp
def refuted(n, W, Cp):
    """True when the top charged eigenvalue lam has no neutral eigenvalue within 1e-6 of 2 lam: then S does not divide h"""
    w = np.exp(2j * np.pi / 3)
    Ci = np.argsort(Cp); Cii = Ci[Ci]
    P0 = lambda v: (v + v[Ci] + v[Cii]) / 3
    P1 = lambda v: (v + w ** -1 * v[Ci] + w ** -2 * v[Cii]) / 3
    if n <= 600:
        Wd = W.toarray().astype(complex); I = np.eye(n, dtype=complex)
        A0 = np.array([P0(Wd @ P0(I[:, k])) for k in range(n)]).T
        A1 = np.array([P1(Wd @ P1(I[:, k])) for k in range(n)]).T
        e0 = np.linalg.eigvalsh((A0 + A0.conj().T) / 2); e1 = np.linalg.eigvalsh((A1 + A1.conj().T) / 2)
        # the projected operators carry zeros off their sectors; the sectors' own spectra are what is compared
        d0 = len({tuple(sorted((v, int(Cp[v]), int(Cp[Cp[v]])))) for v in range(n)})
        lam = e1.max()
        if abs(lam) < 1e-9:
            return False
        return np.abs(e0 - 2 * lam).min() > 1e-6
    op1 = LinearOperator((n, n), matvec=lambda v: P1(W @ P1(v)), dtype=complex)
    lam = float(np.real(eigsh(op1, k=1, which="LA", tol=1e-12, return_eigenvectors=False)).max())
    if lam < 1e-6:
        return False
    sig = 2 * lam
    op0 = LinearOperator((n, n), matvec=lambda v: P0(W @ P0(v)), dtype=float)
    near = eigsh(op0, k=6, sigma=sig, which="LM", tol=1e-12, return_eigenvectors=False,
                 OPinv=None) if False else None
    # shift-invert on the full W restricted by the neutral projector: use the sparse W and filter neutral vectors
    from scipy.sparse.linalg import splu
    Wf = W.astype(float)
    lu = splu((Wf - sig * sps.identity(n, format="csc")).tocsc())
    opi = LinearOperator((n, n), matvec=lambda v: P0(lu.solve(P0(v))), dtype=float)
    vals = eigsh(opi, k=4, which="LM", tol=1e-12, return_eigenvectors=False)
    nearest = min(abs(1 / v) for v in vals if abs(v) > 1e-12)
    return nearest > 1e-6
def included(n, W, Cp):
    """numerically: is the doubled charged spectrum a sub-multiset of the neutral spectrum (tolerance 1e-7)?"""
    seen = np.zeros(n, dtype=bool); corb = []
    for v in range(n):
        if not seen[v]:
            o = [v]; seen[v] = True; u = Cp[v]
            while u != v:
                o.append(int(u)); seen[u] = True; u = Cp[u]
            corb.append(o)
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
    seen = np.zeros(n, dtype=bool); corb = []
    for v in range(n):
        if not seen[v]:
            o = [v]; seen[v] = True; u = Cp[v]
            while u != v:
                o.append(int(u)); seen[u] = True; u = Cp[u]
            corb.append(o)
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
    if d1 > 0 and h == xq * (xq * xq - NINE) * Sq:
        return "a"
    if d1 > 0 and h == Sq:
        return "a'"
    if d1 > 0 and h % Sq == 0:
        return "b"
    return "c"
def census(N, verbose=False):
    M = maps(N); orbs = orbits81(M, N ** 3)
    cats = Counter(); halving = []; screened = 0; exact_n = 0
    for O in orbs:
        n, W, Cp = local(M, O)
        if n > 3 and refuted(n, W, Cp):
            cats["c"] += 1; screened += 1; continue
        if n > 3 and not included(n, W, Cp):
            cats["c"] += 1; screened += 1; continue
        c = exact(n, W, Cp); exact_n += 1
        cats[c] += 1
        if c != "c":
            halving.append((n, int(M["leaf"][O[0]]), c))
    return len(orbs), dict(sorted(cats.items())), screened, exact_n, sorted(halving)

CEN = {N: census(N) for N in (9, 27, 49, 81)}
h81 = CEN[81][4]
off = sorted({k for n_, k, c in h81 if k != 0})
show("census: per level (orbits, categories, screened, decided exactly, the halving orbits (size, leaf, category))",
     {N: v for N, v in CEN.items()},
     CEN[81][0] == 489 and len(h81) == 18 and sum(1 for n_, k, c in h81 if k != 0) == 15 and off == [9, 27, 36, 54, 63]
     and sum(1 for n_, k, c in h81 if c == "a") == 6 and len(CEN[27][4]) == 3 and CEN[49][4] == [])
SEEDS = {27: (3, 3, 3), 81: (3, 3, 3), 243: (3, 3, 3), 125: (0, 5, 10), 625: (0, 5, 35), 343: (7, 14, 21)}
def orbitc(N, s0):
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N); R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N)
    Li = lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]); Ri = lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0])
    seen = {s0}; dq = deque([s0])
    while dq:
        v = dq.popleft()
        for f in (L, R, Li, Ri):
            u = f(v)
            if u not in seen:
                seen.add(u); dq.append(u)
    pts = sorted(seen); ix = {v: i for i, v in enumerate(pts)}
    return pts, [ix[L(v)] for v in pts], [ix[R(v)] for v in pts], [ix[(v[1], v[2], v[0])] for v in pts]
out = {}
for N, s0 in SEEDS.items():
    pts, PL, PR, PC = orbitc(N, s0)
    F_ok = all((x * x + y * y + z * z - x * y * z) % N == 0 for x, y, z in pts)
    L, R = Permutation(PL), Permutation(PR)
    G = PermutationGroup([L, R])
    L2, R2 = L ** 2, R ** 2
    comm = (~L2) * (~R2) * L2 * R2
    NC = G.normal_closure(PermutationGroup([comm]))
    orbs = NC.orbits()
    cls = {}
    for k, o in enumerate(orbs):
        for p in o:
            cls[p] = k
    rep = [min(o) for o in orbs]
    q = [cls[L2.array_form[r]] for r in rep]
    # order of L^2 on the quotient
    o_, cur = 1, q[:]
    while cur != list(range(len(rep))):
        cur = [q[c] for c in cur]; o_ += 1
    out[N] = (len(pts), F_ok, len(orbs), o_, o_ // 2 if o_ % 2 == 0 else None)
import sympy as sp
from flint import fmpz_mat, fmpz_poly
# the Z[u] division at 625 on the 600-point quotient
pts, PL, PR, PC = orbitc(625, SEEDS[625])
L, R = Permutation(PL), Permutation(PR)
G = PermutationGroup([L, R]); NC = G.normal_closure(PermutationGroup([(~(L ** 2)) * (~(R ** 2)) * L ** 2 * R ** 2]))
orbs = NC.orbits(); cls = {}
for k, o in enumerate(orbs):
    for p in o:
        cls[p] = k
rep = [min(o) for o in orbs]; m = len(rep)
qL = [cls[PL[r]] for r in rep]; qR = [cls[PR[r]] for r in rep]; qC = [cls[PC[r]] for r in rep]
qCi = [0] * m
for i, j in enumerate(qC):
    qCi[j] = i
def composec(*ps):
    out = list(range(m))
    for p in reversed(ps):
        out = [p[i] for i in out]
    return out
W = np.zeros((m, m), dtype=np.int64)
for j in range(3):
    for X in (qL, qR):
        img = composec(*([qC] * j + [X] + [qCi] * j))
        W[img, np.arange(m)] += 1
W2 = W @ W
cp = fmpz_mat(W2.tolist()).charpoly()
u = sp.Symbol("u")
mpoly = sp.minimal_polynomial(20 + 16 * sp.cos(sp.pi / 25), u)
mp_f = fmpz_poly([int(c) for c in reversed(sp.Poly(mpoly, u).all_coeffs())])
DIV625 = (bool((W == W.T).all()), mp_f.degree(), cp % mp_f == 0)
Ms = sp.Symbol("M", positive=True); e = sp.Symbol("e", positive=True)
gap = 6 - 2 * sp.sqrt(5 + 4 * sp.cos(sp.pi * e))
ser = sp.series(gap, e, 0, 6).removeO()
GAP_OK = sp.simplify(ser - (sp.Rational(2, 3) * sp.pi ** 2 * e ** 2 - sp.Rational(1, 54) * sp.pi ** 4 * e ** 4)) == 0
def orbitf(N, s0=(3, 3, 3)):
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N); R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N)
    Li = lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]); Ri = lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0])
    seen = {s0}; dq = deque([s0])
    while dq:
        v = dq.popleft()
        for f in (L, R, Li, Ri):
            u = f(v)
            if u not in seen:
                seen.add(u); dq.append(u)
    pts = sorted(seen); ix = {v: i for i, v in enumerate(pts)}
    return pts, ix, np.array([ix[L(v)] for v in pts]), np.array([ix[R(v)] for v in pts]), np.array([ix[(v[1], v[2], v[0])] for v in pts])
def W6f(PL, PR, PC):
    n = len(PL); Ci = np.argsort(PC)
    imgs = []
    Cj, Cmj = np.arange(n), np.arange(n)
    for j in range(3):
        for G in (PL, PR):
            imgs.append(Cj[G[Cmj]])
        Cj, Cmj = PC[Cj], Cmj[Ci]
    return sps.csr_matrix((np.ones(6 * n), (np.concatenate(imgs), np.tile(np.arange(n), 6))), shape=(n, n)).tocsc()
p243, ix243, L5, R5, C5 = orbitf(243)
p81, ix81, L4, R4, C4 = orbitf(81)
red = np.array([ix81[tuple(t % 81 for t in v)] for v in p243])
W = W6f(L5, R5, C5); W81 = W6f(L4, R4, C4)
n = len(p243)
cnt = np.bincount(red, minlength=len(p81))
def Ppull(v):                                                     # projection onto pullbacks from O_81
    s = np.bincount(red, weights=v, minlength=len(p81)) / cnt
    return s[red]
Q = lambda v: v - Ppull(v)
op = LinearOperator((n, n), matvec=lambda v: Q(W @ Q(v)), dtype=float)
vals = eigsh(op, k=3, which="LA", tol=1e-14, return_eigenvectors=False)
xmax = float(max(vals))
dimnew = n - len(p81)
gco = [180361, -7444224, 72709677, -346325130, 986438304, -1846648809, 2396964081, -2231533503, 1524253446, -775628381,
       296843940, -85809456, 18711432, -3053187, 366453, -31359, 1809, -63, 1]
g = fmpz_poly(gco)
f = fmpz_poly([0])
v2 = fmpz_poly([0, 0, 1])                                         # f_new(x) = 4^18 g((x/2)^2) = sum g_k 4^(18-k) x^(2k)
f = fmpz_poly(sum(([int(c) * 4 ** (18 - k)] + [0] if True else [] for k, c in enumerate(gco)), [])[:-1] if False else [0])
coef = [0] * 37
for k, c in enumerate(gco):
    coef[2 * k] = c * 4 ** (18 - k)
f = fmpz_poly(coef)
fac = f.factor()
irreducible = len(fac[1]) == 1 and fac[1][0][1] == 1 and fac[1][0][0].degree() == 36
mp.mp.dps = 40
roots = mp.polyroots([int(c) for c in reversed(coef)], maxsteps=500, extraprec=800)
rmax = max(mp.re(r) for r in roots if abs(mp.im(r)) < 1e-20)
lo, hi = mp.mpf(321725642458145) / 10 ** 13, mp.mpf(321725642458146) / 10 ** 13
FIB = (n, dimnew, abs(xmax - float(rmax)) < 1e-9, mp.nstr(rmax, 15), bool(lo < rmax ** 2 < hi), irreducible)
# Delta_64 = (tr(W0_243^64) - tr(W0_81^64)) / 2, from the neutral spectra (C-invariant functions)
def neutral_spec(Wm, PC):
    n_ = Wm.shape[0]; seen = np.zeros(n_, dtype=bool); orbs = []
    for v in range(n_):
        if not seen[v]:
            o = [v]; seen[v] = True; u = PC[v]
            while u != v:
                o.append(int(u)); seen[u] = True; u = PC[u]
            orbs.append(o)
    B = np.zeros((n_, len(orbs)))
    for k, o in enumerate(orbs):
        B[o, k] = 1 / np.sqrt(len(o))
    M = B.T @ (Wm @ B)
    return np.linalg.eigvalsh((M + M.T) / 2)
e243, e81 = neutral_spec(W, C5), neutral_spec(W81, C4)
t243 = sum(mp.mpf(float(x)) ** 64 for x in e243); t81 = sum(mp.mpf(float(x)) ** 64 for x in e81)
D = (t243 - t81) / 2
bound = mp.mpf(35) ** 32
# error: eigenvalues to ~1e-13 relative; |d(lambda^64)| <= 64 * 6^63 * 1e-12 per eigenvalue
err = len(e243) * 64 * mp.mpf(6) ** 63 * mp.mpf(10) ** -12
DELTA = (bool(D + err < bound), mp.nstr(D / bound, 3))

show("cusp cones: per N (|C_N|, F == 0 on it, |C_{N,ab}|, order of L^2 there, M_ab); the 625 division (W symmetric, "
     "deg minpoly, divides); the gap series", (out, DIV625, GAP_OK),
     [out[N][4] for N in (27, 81, 243, 125, 625, 343)] == [3, 9, 9, 5, 25, 7] and out[625][2] == 600 and DIV625[2] and GAP_OK)
show("mod-243 new fiber: (|O_243|, its dimension, x_max (Lanczos) = the largest real root of f_new, that root, x_max^2 in the "
     "card's interval, f_new irreducible of degree 36); Delta_64 < 35^32 with the error bound, and Delta_64 / 35^32",
     (FIB, DELTA), FIB[1] == 5184 and FIB[2] and FIB[4] and FIB[5] and DELTA[0])
sys.exit((1 if not ok else 0) if CONTROL else 0)
