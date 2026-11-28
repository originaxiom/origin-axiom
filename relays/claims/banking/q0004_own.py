#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0004: an own recomputation, sharing nothing with the producer's code.
  S1 the walks W+ = L + X + R^-1, W- = R + L^-1 + X^-1 as integer push-forward matrices (e_v -> e_g(v)) on the orbit of
     (3,3,3) mod 27, 81, 243 and the largest orbit on the leaf k = 5 mod 7: [W+, W-], C W+ C^-1 - W+, W+ + W- against
     the six-move sum, W- against W+^T, all exact.
  S2 the sector law exactly over Z[w] (w^2 = -1 - w, matrices as integer pairs): with T_q = 3 Pi_q = sum_j w^-qj C^j,
     T_q W+ T_q = 3 w^-q T_q sigma T_q and T_q W- T_q = 3 w^q T_q sigma T_q, mod 27 and 81.
  S3 the cusp's leaf mod 27, its orbits; kappa = x^2 + y^2 + z^2 - xyz over Z; on (3,3,15) the sectors: p_neutral over Z
     with python-flint, the charged S modulo four primes p = 1 mod 3 near 2^61, and charpoly(W) = p_neutral T^2 exactly
     over Z with T(x) = p_neutral(2x)/2^d; x S_(3,3,15) = (x^2 - 9) S_(3,3,3) modulo the same primes.
  S5 fixed points of this seat's elements (the 216 elements of G_3 by shortest words in C and sigma, and 1 000 random words
     of seed 27) on the orbit of (3,3,3) mod 3^k, k = 3..8, the orbit found by a vectorised search; the elements that act
     trivially on the mod-27 orbit (the identity among them) are reported apart, since their count must change.
    python3 relays/claims/banking/q0004_own.py                   the decisive run
    python3 relays/claims/banking/q0004_own.py --plant-swap-x    the failing control: W+ built with X^-1 and W- with X,
                                                                 which must break the commutation or the sector law
Exit 0 when every value comes out as the card states; 1 otherwise."""
import sys
from collections import deque, Counter
import numpy as np
import scipy.sparse as sp
import flint

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-swap-x"]):
    print("usage: no argument, or --plant-swap-x"); sys.exit(2)
PLANT = ARGS == ["--plant-swap-x"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False


def maps(n):
    return dict(
        L=lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), Li=lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]),
        R=lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n), Ri=lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0]),
        X=lambda v: (v[1], (v[1] * v[2] - v[0]) % n, v[2]), Xi=lambda v: ((v[0] * v[2] - v[1]) % n, v[0], v[2]),
        C=lambda v: (v[1], v[2], v[0]), S=lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % n))


def orbit(start, n):
    m = maps(n)
    seen = {start}; q = deque([start])
    while q:
        v = q.popleft()
        for k in ("L", "R", "Li", "Ri"):
            u = m[k](v)
            if u not in seen:
                seen.add(u); q.append(u)
    return sorted(seen)


def push(pts, f):
    ix = {p: i for i, p in enumerate(pts)}
    cols = np.arange(len(pts))
    rows = np.array([ix[f(p)] for p in pts])
    return sp.csr_matrix((np.ones(len(pts), dtype=np.int64), (rows, cols)), shape=(len(pts), len(pts)))


def walks(pts, n):
    m = maps(n)
    P = {k: push(pts, f) for k, f in m.items()}
    Wp = P["L"] + (P["Xi"] if PLANT else P["X"]) + P["Ri"]
    Wm = P["R"] + P["Li"] + (P["X"] if PLANT else P["Xi"])
    return P, Wp, Wm


def nnz(M):
    M = M.tocsr(); M.eliminate_zeros(); return M.nnz


def s1(pts, n):
    P, Wp, Wm = walks(pts, n)
    six = sum(P[k] for k in ("L", "R", "Li", "Ri", "X", "Xi"))
    Ci = P["C"].T
    return (len(pts), nnz(Wp @ Wm - Wm @ Wp), nnz(P["C"] @ Wp @ Ci - Wp), nnz(Wp + Wm - six) == 0, nnz(Wm - Wp.T) == 0)

# Z[w] arithmetic on matrix pairs (A, B) = A + B w, w^2 = -1 - w
def zmul(x, y):
    A, B = x; Cc, D = y
    BD = B @ D
    return (A @ Cc - BD, A @ D + B @ Cc - BD)
def zscal(x, a, b):                                 # (a + b w) * x
    return zmul((a * sp.identity(x[0].shape[0], dtype=np.int64, format="csr"),
                 b * sp.identity(x[0].shape[0], dtype=np.int64, format="csr")), x)
WPOW = {0: (1, 0), 1: (0, 1), 2: (-1, -1)}         # w^0, w^1, w^2 = -1 - w

def s2(pts, n):
    P, Wp, Wm = walks(pts, n)
    N = len(pts); Z = sp.csr_matrix((N, N), dtype=np.int64)
    C1 = P["C"]; C2 = C1 @ C1; I = sp.identity(N, dtype=np.int64, format="csr")
    out = []
    for q in range(3):
        T = (Z.copy(), Z.copy())
        for jj, Cj in enumerate((I, C1, C2)):
            a, b = WPOW[(-q * jj) % 3]
            T = (T[0] + a * Cj, T[1] + b * Cj)
        H = zmul(zmul(T, (P["S"], Z)), T)
        for name, W, e in (("W+", Wp, (-q) % 3), ("W-", Wm, q % 3)):
            lhs = zmul(zmul(T, (W, Z)), T)
            a, b = WPOW[e]
            rhs = zscal(H, 3 * a, 3 * b)
            out.append(nnz(lhs[0] - rhs[0]) + nnz(lhs[1] - rhs[1]))
    return out

PR = [p for p in range(2 ** 61 - 1, 2 ** 61 - 40000, -2) if p % 3 == 1 and flint.fmpz(p).is_prime()][:4]

def sectors(pts, n):
    m = maps(n); six = [m[k] for k in ("L", "R", "Li", "Ri", "X", "Xi")]
    rep, corb = {}, []
    for v in pts:
        if v in rep:
            continue
        o = [v, m["C"](v), m["C"](m["C"](v))] if m["C"](v) != v else [v]
        for k, u in enumerate(o):
            rep[u] = (len(corb), k)
        corb.append(o)
    three = [i for i, o in enumerate(corb) if len(o) == 3]
    Nq = [[flint.fmpq(0)] * len(corb) for _ in corb]
    for i, o in enumerate(corb):
        for u in o:
            for f in six:
                t, _ = rep[f(u)]
                Nq[t][i] += flint.fmpq(1, len(corb[t]))
    pn = flint.fmpq_mat(Nq).charpoly()
    S = {}
    for p in PR:
        w = next(pow(g, (p - 1) // 3, p) for g in range(2, 50) if pow(g, (p - 1) // 3, p) != 1)
        wi, th = pow(w, p - 2, p), pow(3, p - 2, p)
        cidx = {i: k for k, i in enumerate(three)}
        M = [[0] * len(three) for _ in three]
        for i in three:
            for jj, u in enumerate(corb[i]):
                for f in six:
                    t, k = rep[f(u)]
                    if len(corb[t]) == 3:
                        M[cidx[t]][cidx[i]] = (M[cidx[t]][cidx[i]] + pow(wi, jj, p) * pow(w, k, p) * th) % p
        S[p] = flint.nmod_mat(M, p).charpoly()
    Wfull = [[0] * len(pts) for _ in pts]
    ix = {v: i for i, v in enumerate(pts)}
    for v in pts:
        for f in six:
            Wfull[ix[f(v)]][ix[v]] += 1
    full = flint.fmpz_mat(Wfull).charpoly()
    fixed = sum(1 for v in pts if m["C"](v) == v)
    return pn, S, full, fixed, len(corb), len(three)

def halved(pn):
    d = pn.degree()
    co = [pn.coeffs()[i] * flint.fmpq(2) ** i / flint.fmpq(2) ** d for i in range(d + 1)]
    return flint.fmpq_poly(co)

def as_nmod(f, p):
    return flint.nmod_poly([int(c.p) * pow(int(c.q), p - 2, p) % p if isinstance(c, flint.fmpq) else int(c) % p
                            for c in f.coeffs()], p)

# S1
labels = [("orbit of (3,3,3) mod 27", orbit((3, 3, 3), 27), 27), ("mod 81", orbit((3, 3, 3), 81), 81),
          ("mod 243", orbit((3, 3, 3), 243), 243)]
pts7 = {(x, y, z) for x in range(7) for y in range(7) for z in range(7) if (x * x + y * y + z * z - x * y * z) % 7 == 5}
best = []
while pts7:
    o = orbit(min(pts7), 7); pts7 -= set(o)
    if len(o) > len(best):
        best = o
labels.append(("leaf p = 7, k = 5 (largest orbit)", best, 7))
for name, pts, n in labels:
    got = s1(pts, n)
    show("S1 %s: points, non-zero entries of [W+, W-] and of C W+ C^-1 - W+, W+ + W- = six-move sum, W- = W+^T"
         % name, got, got[1:] == (0, 0, True, True) and got[0] == {27: 72, 81: 648, 243: 5832, 7: 64}[n])

# S2
for n in (27, 81):
    got = s2(orbit((3, 3, 3), n), n)
    show("S2 mod %d: non-zero entries of T W+ T - 3 w^-q T sigma T and T W- T - 3 w^q T sigma T, q = 0, 1, 2, exact over "
         "Z[w]" % n, got, got == [0] * 6)

# S3
surf = [(x, y, z) for x in range(27) for y in range(27) for z in range(27) if (x * x + y * y + z * z - x * y * z) % 27 == 0]
left, orbs = set(surf), []
while left:
    o = orbit(min(left), 27); left -= set(o); orbs.append((len(o), o[0]))
orbs.sort(key=lambda t: (-t[0], t[1]))
o333 = set(orbit((3, 3, 3), 27))
kap = lambda v: v[0] ** 2 + v[1] ** 2 + v[2] ** 2 - v[0] * v[1] * v[2]
show("S3 the cusp's leaf mod 27: residues, all divisible by 3, orbits (size, least point); (3,3,15) and (3,3,12) apart "
     "from (3,3,3), kappa and kappa/27 mod 3",
     (len(surf), all(c % 3 == 0 for v in surf for c in v), orbs, (3, 3, 15) in o333, (3, 3, 12) in o333,
      kap((3, 3, 15)), kap((3, 3, 15)) // 27 % 3, kap((3, 3, 12)), kap((3, 3, 12)) // 27 % 3),
     len(surf) == 243 and [s for s, _ in orbs] == [72, 72, 72, 12, 8, 6, 1] and (3, 3, 15) not in o333 and
     (3, 3, 12) not in o333 and (kap((3, 3, 15)), kap((3, 3, 12))) == (108, 54))
pn15, S15, full15, fx15, dn, dc = sectors(orbit((3, 3, 15), 27), 27)
pn3, S3, _, _, _, _ = sectors(orbit((3, 3, 3), 27), 27)
T15 = halved(pn15)
exact = flint.fmpq_poly(full15.coeffs()) == pn15 * T15 * T15
eq_primes = all(S15[p] == as_nmod(T15, p) for p in PR)
x = lambda p: flint.nmod_poly([0, 1], p)
rel = all(x(p) * S15[p] == (x(p) * x(p) - 9) * S3[p] for p in PR)
show("S3 on (3,3,15): C's fixed points, neutral and charged dimensions; charpoly(W) = p_neutral T^2 over Z; S = T at four "
     "primes; x S_(3,3,15) = (x^2 - 9) S_(3,3,3) at four primes", (fx15, dn, dc, exact, eq_primes, rel),
     (fx15, dn, dc, exact, eq_primes, rel) == (0, 24, 24, True, True, True))

# S5
m27 = maps(27)
o27 = orbit((3, 3, 3), 27); ix27 = {v: i for i, v in enumerate(o27)}
permC = tuple(ix27[m27["C"](v)] for v in o27); permS = tuple(ix27[m27["S"](v)] for v in o27)
e = tuple(range(72)); comp = lambda a, b: tuple(a[b[i]] for i in range(72))
word = {e: ""}; q = deque([e])
while q:
    a = q.popleft()
    for g, ch in ((permC, "C"), (permS, "S")):
        b = comp(g, a)
        if b not in word:
            word[b] = ch + word[a]; q.append(b)
rng = np.random.default_rng(27)
elems = list(word.values()) + ["".join(rng.choice(["C", "S"], size=int(rng.integers(1, 41)))) for _ in range(1000)]

def orbit_arrays(n):
    def apply(ch, x, y, z):
        if ch == "C":
            return y, z, x
        return y, x, (x * y - z) % n
    x = np.array([3], dtype=np.int64); y = x.copy(); z = x.copy()
    key = lambda a, b, c: (a * n + b) * n + c
    seen = np.unique(key(x, y, z)); fx, fy, fz = x, y, z
    while len(fx):
        nx, ny, nz = [], [], []
        for mv in ("L", "R", "Li", "Ri"):
            if mv == "L":
                a, b, c = fx, fz, (fx * fz - fy) % n
            elif mv == "R":
                a, b, c = fz, fy, (fy * fz - fx) % n
            elif mv == "Li":
                a, b, c = fx, (fx * fy - fz) % n, fy
            else:
                a, b, c = (fx * fy - fz) % n, fy, fx
            nx.append(a); ny.append(b); nz.append(c)
        a, b, c = np.concatenate(nx), np.concatenate(ny), np.concatenate(nz)
        k = key(a, b, c)
        k, first = np.unique(k, return_index=True)
        new = ~np.isin(k, seen, assume_unique=True)
        fx, fy, fz = a[first][new], b[first][new], c[first][new]
        seen = np.union1d(seen, k[new])
    x = seen // (n * n); y = (seen // n) % n; z = seen % n
    return x, y, z, apply

def fixed_counts(k):
    n = 3 ** k
    x0, y0, z0, apply = orbit_arrays(n)
    out = []
    for wd in elems:
        x, y, z = x0, y0, z0
        for ch in reversed(wd):
            x, y, z = apply(ch, x, y, z)
        out.append(int(np.sum((x == x0) & (y == y0) & (z == z0))))
    return len(x0), out

size27, base = fixed_counts(3)
tally = dict(sorted(Counter(base).items()))
tower = {}
for k in range(4, 9):
    sz, cnt = fixed_counts(k)
    tower[k] = [sz, sum(1 for a, b in zip(base, cnt) if a != b and a != 72),
                sorted(Counter(b for a, b in zip(base, cnt) if a == 72).items())]
show("S5 fixed-point counts at mod 27 over this seat's %d elements (all 216 of G_3 and 1 000 random words); at k = 4..8 "
     "(orbit size, mismatches with mod 27 among the elements not trivial on the mod-27 orbit, the counts of those that "
     "are)" % len(elems), (tally, tower),
     size27 == 72 and set(tally) <= {0, 3, 72} and all(v[1] == 0 for v in tower.values()) and
     [tower[k][0] for k in range(4, 9)] == [72 * 9 ** (k - 3) for k in range(4, 9)])
sys.exit(0 if ok else 1)
