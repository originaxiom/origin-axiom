#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0251 (refiles Q0215): an own recomputation from the claim card's definitions (the characteristic-3
jet Lie algebra of the Markoff moves near (1, 1, 1)), sharing nothing with the producer's code. Exact F_3 arithmetic.
  1 z(s, t) with z^2 = -(1 + s)^2 - (1 + t)^2, z(0, 0) = 1, in R_N = F_3[s, t]/(s^N, t^N); X = (0, (1 + s) z) d_t,
    Y = ((1 + t) z, 0) d_s; G_N = Lie(X, Y), D_N = [G_N, G_N], [D_N, D_N] for N = 3, 6, 9
  2 psl_3(F_3) = sl_3(F_3)/F_3 I_3, simple of dimension 7; an isomorphism D_3 -> psl_3(F_3) found by this seat's search
  3 (ad X)^3, (ad Y)^3 on D_3 and the two-sided ideals they generate in End(D_3)
  4 D_9 stable under s^3 and t^3; dim D_9 = 63
  5 L_M^4 and R_M^4 against id + 3 X, id + 3 Y modulo 9, as polynomial identities
    python3 relays/claims/banking/q0251_own.py            the decisive run
    python3 relays/claims/banking/q0251_own.py --control  the bracket's second term dropped: exit 1"""
import sys
import itertools
import numpy as np
import sympy as sp

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control")
    sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True
P = 3


def check(label, cond, shown):
    global ok
    print("DECISIVE: %s %s %s" % (label, shown, "holds" if cond else "FAILS"), flush=True)
    if not cond:
        ok = False


# ---- the truncated ring R_N: N x N arrays a[i, j] = coefficient of s^i t^j
def rmul(a, b):
    N = a.shape[0]
    c = np.zeros((N, N), dtype=np.int64)
    for i, j in zip(*np.nonzero(a)):
        c[i:, j:] += a[i, j] * b[:N - i, :N - j]
    return c % P


def ds(a):
    N = a.shape[0]
    c = np.zeros_like(a)
    c[:N - 1, :] = (a[1:, :] * np.arange(1, N)[:, None]) % P
    return c


def dt(a):
    N = a.shape[0]
    c = np.zeros_like(a)
    c[:, :N - 1] = (a[:, 1:] * np.arange(1, N)[None, :]) % P
    return c


def one(N):
    a = np.zeros((N, N), dtype=np.int64); a[0, 0] = 1
    return a


def inv(a):
    """inverse of a unit of R_N by Newton"""
    N = a.shape[0]
    x = one(N) * pow(int(a[0, 0]), -1, P)
    for _ in range(2 * N + 2):
        x = (2 * x - rmul(rmul(x, x), a)) % P
    return x


def zfun(N):
    s = np.zeros((N, N), dtype=np.int64); s[0, 0] = 1
    if N > 1:
        s[1, 0] = 1
    t = np.zeros((N, N), dtype=np.int64); t[0, 0] = 1
    if N > 1:
        t[0, 1] = 1
    c = (-rmul(s, s) - rmul(t, t)) % P
    z = one(N)
    for _ in range(2 * N + 2):
        z = (2 * (z + rmul(c, inv(z)))) % P          # (z + c/z)/2, and 1/2 = 2 in F_3
    return z, s, t, c


def bracket(A, B):
    As, At = A
    Bs, Bt = B
    first = [(rmul(As, ds(Bs)) + rmul(At, dt(Bs))) % P, (rmul(As, ds(Bt)) + rmul(At, dt(Bt))) % P]
    if CONTROL:
        return tuple(first)
    second = [(rmul(Bs, ds(As)) + rmul(Bt, dt(As))) % P, (rmul(Bs, ds(At)) + rmul(Bt, dt(At))) % P]
    return ((first[0] - second[0]) % P, (first[1] - second[1]) % P)


def vec(A):
    return np.concatenate([A[0].ravel(), A[1].ravel()]) % P


def unvec(v, N):
    return (v[:N * N].reshape(N, N) % P, v[N * N:].reshape(N, N) % P)


class Span:
    """row-reduced span over F_3"""
    def __init__(self, n):
        self.rows, self.piv, self.n = [], [], n

    def reduce(self, v):
        v = v.copy() % P
        for r, p in zip(self.rows, self.piv):
            if v[p]:
                v = (v - v[p] * r) % P
        return v

    def add(self, v):
        v = self.reduce(v)
        nz = np.nonzero(v)[0]
        if len(nz) == 0:
            return False
        p = nz[0]
        v = (v * pow(int(v[p]), -1, P)) % P
        for i, r in enumerate(self.rows):
            if r[p]:
                self.rows[i] = (r - r[p] * v) % P
        self.rows.append(v); self.piv.append(p)
        return True

    def __len__(self):
        return len(self.rows)


def closure(N, gens):
    sp_ = Span(2 * N * N)
    basis = []
    for g in gens:
        if sp_.add(vec(g)):
            basis.append(g)
    i = 0
    while i < len(basis):
        for j in range(i):
            c = bracket(basis[j], basis[i])
            if sp_.add(vec(c)):
                basis.append(c)
        i += 1
    return basis, sp_


def derived(N, basis):
    sp_ = Span(2 * N * N)
    out = []
    for a, b in itertools.combinations(basis, 2):
        c = bracket(a, b)
        if sp_.add(vec(c)):
            out.append(c)
    return out, sp_


dims = {}
store = {}
for N in (3, 6, 9):
    z, s, t, c = zfun(N)
    zok = np.array_equal(rmul(z, z), c) and z[0, 0] == 1
    X = (np.zeros((N, N), dtype=np.int64), rmul(s, z))
    Y = (rmul(t, z), np.zeros((N, N), dtype=np.int64))
    G, _ = closure(N, [X, Y])
    D, Dsp = derived(N, G)
    DD, _ = derived(N, D)
    dims[N] = (len(G), len(D), len(DD), zok)
    store[N] = (X, Y, G, D, Dsp, s, t)
check("1 dim G_N, dim D_N, dim [D_N, D_N] at N = 3, 6, 9 (card: 8, 7, 7; 29, 28; 64, 63, 63); z^2 = c",
      [dims[N][:3] for N in (3, 6, 9)] == [(8, 7, 7), (29, 28, 28), (64, 63, 63)] and all(dims[N][3] for N in dims),
      "%s" % [dims[N][:3] for N in (3, 6, 9)])

# ---- 2. psl_3(F_3)
def E(i, j):
    m = np.zeros((3, 3), dtype=np.int64); m[i, j] = 1
    return m


sl_basis = [E(0, 1), E(0, 2), E(1, 0), E(1, 2), E(2, 0), E(2, 1), np.diag([1, 2, 0])]   # diag(1, -1, 0)
H2 = np.diag([0, 1, 2])


def sl_coords(m):
    """coordinates of a traceless m modulo F_3 I in the 7-element basis (diag(0, 1, -1) = diag(1, -1, 0) mod I)"""
    m = m % P
    assert (np.trace(m)) % P == 0
    # m = sum off-diagonal + a diag(1,-1,0) + b diag(0,1,-1); diag = (a, b - a, -b)
    a = m[0, 0]; b = (-m[2, 2]) % P
    # mod I: diag(0,1,-1) == diag(1,-1,0) + I*... since I = diag(1,-1,0) + 2 diag(0,1,-1): diag(0,1,-1) == diag(1,-1,0) (mod I)
    return np.array([m[0, 1], m[0, 2], m[1, 0], m[1, 2], m[2, 0], m[2, 1], (a + b) % P], dtype=np.int64)


def psl_br(u, v):
    U = sum(int(u[k]) * sl_basis[k] for k in range(7))
    V = sum(int(v[k]) * sl_basis[k] for k in range(7))
    return sl_coords(U @ V - V @ U)


# simplicity: the ideal generated by each nonzero element (up to scalar) is everything
def ideal_dim(x, br, n):
    sp_ = Span(n); sp_.add(x)
    frontier = [x]
    while frontier:
        nf = []
        for y in frontier:
            for k in range(n):
                e = np.zeros(n, dtype=np.int64); e[k] = 1
                w = br(e, y)
                if sp_.add(w):
                    nf.append(sp_.rows[-1].copy())
        frontier = nf
    return len(sp_)


elts = [np.array(v, dtype=np.int64) for v in itertools.product(range(3), repeat=7) if any(v)]
simple = all(ideal_dim(x, psl_br, 7) == 7 for x in elts if x[np.nonzero(x)[0][0]] == 1)
_S = Span(7)
for _i in range(7):
    for _j in range(7):
        _S.add(psl_br(np.eye(7, dtype=np.int64)[_i], np.eye(7, dtype=np.int64)[_j]))
perfect_psl = len(_S) == 7

# D_3 in coordinates
X3, Y3, G3, D3, D3sp, _, _ = store[3]
n3 = 18
Dmat = np.array([vec(d) for d in D3])          # 7 x 18 basis rows


def coords_D(v):
    """coordinates of v in the basis D3 (solve over F_3)"""
    # Gaussian elimination by hand on the augmented system
    A = np.concatenate([Dmat.T % P, (v % P)[:, None]], axis=1)
    rows, cols = A.shape
    r = 0; pivc = []
    for cidx in range(cols - 1):
        piv = [i for i in range(r, rows) if A[i, cidx] % P]
        if not piv:
            continue
        A[[r, piv[0]]] = A[[piv[0], r]]
        A[r] = (A[r] * pow(int(A[r, cidx]), -1, P)) % P
        for i in range(rows):
            if i != r and A[i, cidx]:
                A[i] = (A[i] - A[i, cidx] * A[r]) % P
        pivc.append(cidx); r += 1
    if any(A[i, -1] % P for i in range(r, rows)):
        return None
    x = np.zeros(cols - 1, dtype=np.int64)
    for i, cidx in enumerate(pivc):
        x[cidx] = A[i, -1]
    return x


def d_br(u, v):
    a = unvec(u @ Dmat % P, 3); b = unvec(v @ Dmat % P, 3)
    return coords_D(vec(bracket(a, b)))


def adm(br, x, n):
    return np.array([br(x, np.eye(n, dtype=np.int64)[k]) for k in range(n)]).T % P


def charpoly(M):
    return tuple(int(c) % P for c in sp.Matrix(M.tolist()).charpoly().all_coeffs())


found = None
ngen = 0
if not CONTROL and dims[3][1] == 7:
    I7 = np.eye(7, dtype=np.int64)
    import random
    rng = random.Random(7)

    def closure_words(gens, br):
        """a basis of the subalgebra the gens generate, as bracket words: ('g', i) or (j, k)"""
        sp_ = Span(7); bas, wd = [], []
        for i, w in enumerate(gens):
            if sp_.add(w):
                bas.append(w); wd.append(("g", i))
        i = 0
        while i < len(bas):
            for j in range(i):
                cc = br(bas[j], bas[i])
                if sp_.add(cc):
                    bas.append(cc); wd.append((j, i))
            i += 1
        return bas, wd

    gens = []
    for _ in range(200):                      # a small generating set of D_3, greedy from random elements
        gens = [rng.choice(elts)]
        while len(closure_words(gens, d_br)[0]) < 7:
            gens.append(rng.choice(elts))
        if len(gens) <= 3:
            break
    ngen = len(gens)
    bas, wd = closure_words(gens, d_br)
    Bm = np.array(bas).T % P
    Binv = np.array(sp.Matrix(Bm.tolist()).inv_mod(3).tolist(), dtype=np.int64)
    cache = {}

    def cp_psl(x):
        k = tuple(int(c) for c in x % P)
        if k not in cache:
            cache[k] = charpoly(adm(psl_br, x % P, 7))
        return cache[k]

    cpg = [charpoly(adm(d_br, g, 7)) for g in gens]
    cpgg = {(i, j): charpoly(adm(d_br, d_br(gens[i], gens[j]), 7)) for i in range(ngen) for j in range(i)}
    cands = [[x for x in elts if cp_psl(x) == cpg[i]] for i in range(ngen)]

    def search(chosen):
        global found
        i = len(chosen)
        if i == ngen:
            img = []
            for w in wd:
                img.append(chosen[w[1]] if w[0] == "g" else psl_br(img[w[0]], img[w[1]]))
            Im = np.array(img).T % P
            if int(sp.Matrix(Im.tolist()).det()) % 3 == 0:
                return False
            phi = (Im @ Binv) % P
            if all(np.array_equal((phi @ d_br(I7[a], I7[b])) % P, psl_br(phi @ I7[a] % P, phi @ I7[b] % P))
                   for a in range(7) for b in range(7)):
                found = phi
                return True
            return False
        for x in cands[i]:
            if all(cp_psl(psl_br(x, chosen[j])) == cpgg[(i, j)] for j in range(i)):
                if search(chosen + [x]):
                    return True
        return False

    search([])
check("2 psl_3(F_3) simple and perfect of dimension 7; an isomorphism D_3 -> psl_3(F_3) preserving all 21 brackets",
      simple and perfect_psl and found is not None,
      ("found (D_3 generated by %d elements)" % ngen) if found is not None else "none found")

# ---- 3. (ad X)^3, (ad Y)^3 on D_3 and their two-sided ideals in End(D_3)
def ad_on_D(Z):
    return np.array([coords_D(vec(bracket(Z, unvec(Dmat[k], 3)))) if coords_D(vec(bracket(Z, unvec(Dmat[k], 3)))) is not None
                     else np.zeros(7, dtype=np.int64) for k in range(7)]).T % P


def assoc_basis(gens):
    """a basis of the associative algebra the matrices generate (no unit put in)"""
    sp_ = Span(49)
    bas = [g for g in gens if sp_.add(g.ravel())]
    i = 0
    while i < len(bas):
        for g in gens:
            for m in (bas[i] @ g % P, g @ bas[i] % P):
                if sp_.add(m.ravel()):
                    bas.append(m)
        i += 1
    return bas


def ideal_rank(M, alg):
    """the two-sided ideal of M inside the algebra spanned by alg"""
    sp_ = Span(49)
    front = [M] if sp_.add(M.ravel()) else []
    while front:
        nf = []
        for m in front:
            for g in alg:
                for w in (m @ g % P, g @ m % P):
                    if sp_.add(w.ravel()):
                        nf.append(w)
        front = nf
    return len(sp_)


if dims[3][1] == 7:
    AX, AY = ad_on_D(X3), ad_on_D(Y3)
    alg = assoc_basis([AX, AY])
    AX3, AY3 = np.linalg.matrix_power(AX, 3) % P, np.linalg.matrix_power(AY, 3) % P
    rx, ry = ideal_rank(AX3, [AX, AY]), ideal_rank(AY3, [AX, AY])
else:
    rx = ry = 0
    alg = []
check("3 the associative algebra of ad X and ad Y on D_3 has dimension 49; the ideals of (ad X)^3 and (ad Y)^3 in it have rank (card: 49, 49)",
      (len(alg), rx, ry) == (49, 49, 49), "%d; %d, %d" % (len(alg), rx, ry))

# ---- 4. D_9 under s^3 and t^3
X9, Y9, G9, D9, D9sp, s9, t9 = store[9]
s3 = np.zeros((9, 9), dtype=np.int64); s3[3, 0] = 1
t3 = np.zeros((9, 9), dtype=np.int64); t3[0, 3] = 1
stab = all(not np.any(D9sp.reduce(vec((rmul(m, d[0]), rmul(m, d[1]))))) for d in D9 for m in (s3, t3))
# the Frobenius-central subring is Lie-central: its elements have zero derivatives
cent = all(not np.any(ds(m)) and not np.any(dt(m)) for m in (s3, t3))
check("4 D_9 stable under multiplication by s^3 and t^3 (whose d_s, d_t vanish); dim D_9 = 7 x 9", stab and cent and dims[9][1] == 63,
      "dim D_9 = %d" % dims[9][1])

# ---- 5. the moves modulo 9
x, y, zz = sp.symbols("x y z")


def Lm(p):
    return (p[0], p[2], 3 * p[0] * p[2] - p[1])


def Rm(p):
    return (p[2], p[1], 3 * p[1] * p[2] - p[0])


def four(f):
    p = (x, y, zz)
    for _ in range(4):
        p = f(p)
    return [sp.expand(c) for c in p]


def mod9(e):
    return sp.Poly(e, x, y, zz).trunc(9).as_expr() if e != 0 else 0


L4, R4 = four(Lm), four(Rm)
dL = [mod9(L4[0] - x), mod9(L4[1] - y - 3 * x * zz), L4[2] - zz]
dR = [mod9(R4[0] - x - 3 * y * zz), mod9(R4[1] - y), R4[2] - zz]
okL = dL[0] == 0 and dL[1] == 0 and mod9(L4[2] - zz + 3 * x * y) == 0
okR = dR[0] == 0 and dR[1] == 0 and mod9(R4[2] - zz + 3 * x * y) == 0
check("5 L_M^4 = (x, y + 3 x z, z - 3 x y) and R_M^4 = (x + 3 y z, y, z - 3 x y) mod 9", okL and okR, "polynomial identities on Z^3")

# ---- 6. the basis H and the map to sl_3, from the card's digit strings
HS = ["000101011022202110", "012212000010220110", "000012212212101102", "000000101000011020", "101011110111201220",
      "000012212001022011", "000000012000210110"]
REC = [(1, 6), (0, 1), (0, 2), (0, 3), (4, 0), (5, 0), (6, 0)]
Hv = [np.array([int(c) for c in h], dtype=np.int64) for h in HS]
br3 = lambda u, v: vec(bracket(unvec(u, 3), unvec(v, 3)))
inD = all(not np.any(D3sp.reduce(h)) for h in Hv)
hs = Span(18)
rankH = sum(hs.add(h) for h in Hv)
rec_ok = all(np.array_equal(br3(Hv[i], Hv[j]), Hv[r]) for r, (i, j) in enumerate(REC))


def coordsH(v):
    """coordinates in H over F_3, or None"""
    M = np.array([h.copy() for h in Hv] + [v % P]).T % P
    piv = []
    for cidx in range(7):
        p_ = [i for i in range(len(piv), 18) if M[i, cidx]]
        if not p_:
            return None
        k = len(piv)
        M[[k, p_[0]]] = M[[p_[0], k]]
        M[k] = M[k] * pow(int(M[k, cidx]), -1, P) % P
        for i in range(18):
            if i != k and M[i, cidx]:
                M[i] = (M[i] - M[i, cidx] * M[k]) % P
        piv.append(cidx)
    return None if np.any(M[7:, 7]) else M[:7, 7]


IMG = [np.diag([1, 2, 0]), E(1, 0), E(0, 2), 2 * E(2, 1), E(1, 2), E(2, 0), 2 * E(0, 1)]
hom, scal = True, 0
if rankH == 7 and inD:
    for i, j in itertools.combinations(range(7), 2):
        c7 = coordsH(br3(Hv[i], Hv[j]))
        if c7 is None:
            hom = False
            continue
        dm = (IMG[i] @ IMG[j] - IMG[j] @ IMG[i] - sum(int(c7[k]) * IMG[k] for k in range(7))) % P
        if not np.array_equal(dm, dm[0, 0] * np.eye(3, dtype=np.int64)):
            hom = False
        elif dm[0, 0]:
            scal += 1
check("6 H: in D_3, rank, h_r = [h_i, h_j] for the 7 recipes, the card's map to sl_3 keeps the 21 brackets mod scalars, brackets with a scalar (card: 2)",
      inD and rankH == 7 and rec_ok and hom and scal == 2, "%s, %d, %s, %s, %d" % (inD, rankH, rec_ok, hom, scal))

# ---- 7. the words, built as the card writes them (words as tuples over 1, -1, 2, -2)
inv_w = lambda w: tuple(-c for c in reversed(w))
comm = lambda g, h: g + h + inv_w(g) + inv_w(h)
lead = lambda v: next((i for i in range(len(v)) if v[i]), None)


class Echelon:
    """pivots are the leading nonzero index after reduction by the rows kept so far"""
    def __init__(self):
        self.rows = {}

    def add(self, v):
        v = v.copy() % P
        while True:
            p_ = lead(v)
            if p_ is None:
                return False
            if p_ not in self.rows:
                self.rows[p_] = v * pow(int(v[p_]), -1, P) % P
                return True
            v = (v - v[p_] * self.rows[p_]) % P


deg = {1: [(vec(X3), (1, 1, 1, 1)), (vec(Y3), (2, 2, 2, 2))]}
for d in range(2, 7):
    deg[d], ech = [], Echelon()
    for i in range(1, d // 2 + 1):
        for (av, gw), (bv, hw) in itertools.product(deg[i], deg[d - i]):
            cv = br3(av, bv)
            if ech.add(cv):
                deg[d].append((cv, comm(gw, hw)))
kept, ech = [], Echelon()
for d in range(2, 7):
    for av, wd_ in deg[d]:
        if len(kept) < 7 and ech.add(av):
            kept.append((av, wd_ * 3 ** (6 - d)))
w6 = w12 = w13 = []
if len(kept) == 7 and not CONTROL:
    A7 = [k[0] for k in kept]
    sols = []
    for h in Hv:                                    # coordinates of h_r in the kept vectors
        M = np.array(A7 + [h]).T % P
        r_ = 0
        for cidx in range(7):
            p_ = next(i for i in range(r_, 18) if M[i, cidx])
            M[[r_, p_]] = M[[p_, r_]]
            M[r_] = M[r_] * pow(int(M[r_, cidx]), -1, P) % P
            for i in range(18):
                if i != r_ and M[i, cidx]:
                    M[i] = (M[i] - M[i, cidx] * M[r_]) % P
            r_ += 1
        sols.append(M[:7, 7] if not np.any(M[7:, 7]) else None)
    if all(x_ is not None for x_ in sols):
        w6 = [sum(((kept[k][1] if c_ == 1 else inv_w(kept[k][1])) for k, c_ in enumerate(x_) if c_), ()) for x_ in sols]
        w12 = [comm(w6[i], w6[j]) for i, j in REC]
        w13 = [comm(w6[i], w6[j] * 3) for i, j in REC]
lens = tuple(max((len(w) for w in ws), default=0) for ws in (w6, w12, w13))
check("7 the words built from the card's text: longest at depths 6, 12, 13 (card: 3832, 10928, 26256)", lens == (3832, 10928, 26256), "%d, %d, %d" % lens)


# ---- 8. the ten Hensel lifts and the displacements
def lift(p, M, da, db):
    x_, y_, z_ = p
    u, v = x_ + M * da, y_ + M * db
    dz = (-((u * u + v * v + z_ * z_ - 3 * u * v * z_) // M) * 2 * z_) % 3
    return (u, v, z_ + M * dz)


def act(w, p, m):
    x_, y_, z_ = p
    for c in w:                                     # left to right
        if c == 1:
            y_, z_ = z_, (3 * x_ * z_ - y_) % m
        elif c == -1:
            y_, z_ = (3 * x_ * y_ - z_) % m, y_
        elif c == 2:
            x_, z_ = z_, (3 * y_ * z_ - x_) % m
        else:
            x_, z_ = (3 * y_ * x_ - z_) % m, x_
    return x_, y_, z_


good, tested, on_surf, distinct = True, 0, True, True
for d, ws in ((6, w6), (12, w12), (13, w13)):
    base = (1, 1, 1)
    for m in range(1, d):
        base = lift(base, 3 ** m, 1, 2)
    pts = [(1, 1, 1)] + [lift(base, 3 ** d, a0, b0) for a0 in range(3) for b0 in range(3)]
    mod = 3 ** (d + 1)
    on_surf &= all((p[0] ** 2 + p[1] ** 2 + p[2] ** 2 - 3 * p[0] * p[1] * p[2]) % mod == 0 for p in pts)
    distinct &= len({tuple(c % mod for c in p) for p in pts}) == 10
    for r, w in enumerate(ws):
        want = (Hv[r][0], Hv[r][9], -(Hv[r][0] + Hv[r][9]))
        for p in pts:
            q = act(w, tuple(c % mod for c in p), mod)
            tested += 1
            if any((q[i] - p[i] - 3 ** d * int(want[i])) % mod for i in range(3)):
                good = False
check("8 the ten lifts at depths 6, 12, 13 are on the surface mod 3^(d+1) and distinct; every word shifts every lift by 3^d (h_r[0], h_r[9], -sum)",
      good and on_surf and distinct and tested == 210, "%d word-point pairs" % tested)
sys.exit(0 if ok else 1)
