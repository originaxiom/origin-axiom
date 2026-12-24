#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0278 (refiles Q0273; part E3 of Q0104): an own recomputation from the claim card's definitions, sharing nothing with the producer's code (it grows from this seat's Q0265 polynomials). Derivation
only: no value is compared with a measured one. Every decision is exact.
  A  K = the normal closure of [C^-1, sigma]^3 in G_5, as permutations of the 5832 points: order, abelian, keeps the fibres over O_81, free on each
  B  P_N, the characteristic polynomial of W_6^2 on the C-invariant functions on the odd half of O_N, N = 81 and 243, over Z; the new part P_243 / P_81 and its roots near the top, counted by Sturm sequences on every factor; g_new and f_new.
     On the charged sectors W_6 is -3 Q sigma Q, so |W_6| <= 3 there (by hand), and the even half has the same eigenvalues but for 0.
  C  the witness: the integer kernel of 4^18 g_new(S / 4) on the tau-even block, by its echelon form mod p, rational reconstruction, saturation and LLL; every vector used is checked over Z
  D  Delta_64 = tr S_243^32 - tr S_81^32 from the two polynomials by Newton's identities; cos(pi / 9) > 15 / 16
    python3 relays/claims/banking/q0278_own.py             the decisive run
    python3 relays/claims/banking/q0278_own.py --control   the failing control: 32 for 35 in the ceiling
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from collections import deque
import numpy as np
from flint import fmpq, fmpq_poly, fmpz, fmpz_mat, fmpz_poly, nmod_mat

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
CEIL = 32 if CONTROL else 35
ok = True


def show(label, got, good=True):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    ok &= bool(good)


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
    return info, Mp, Mm, corb, plus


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


# ---------------- A
N = 243; pts = [(3, 3, 3)]; ix = {pts[0]: 0}; mv = {"L": lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), "R": lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N), "C": lambda v: (v[1], v[2], v[0]), "s": lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % N)}
for v in pts:
    for k in "LR":
        u = mv[k](v)
        if u not in ix: ix[u] = len(pts); pts.append(u)
p = {k: np.array([ix[f(v)] for v in pts]) for k, f in mv.items()}; inv = np.argsort
def after(*q):
    r = q[-1]
    for a in reversed(q[:-1]): r = a[r]
    return r
words = np.array_equal(p["C"], after(inv(p["R"]), p["L"])) and np.array_equal(p["s"], after(p["R"], inv(p["L"]), p["R"])); c = after(inv(p["C"]), p["s"], p["C"], inv(p["s"])); c3 = after(c, c, c)
K = {np.arange(len(pts)).tobytes(): np.arange(len(pts))}; todo = deque([c3]); gens = []
while todo:                                                                                                              # the subgroup generated by the conjugates found so far, until L and R keep it
    g = todo.popleft()
    if g.tobytes() in K: continue
    gens.append(g); new = deque(K.values()); K = dict(K); dq = deque([g] + [after(g, x) for x in K.values()])
    while dq:
        x = dq.popleft()
        if x.tobytes() in K: continue
        K[x.tobytes()] = x; assert len(K) < 5000
        for y in gens: dq.append(after(y, x)); dq.append(after(x, y))
    for x in list(K.values()):
        for s in "LR": todo.append(after(p[s], x, inv(p[s])))
Kl = list(K.values()); fib = {}; lab = np.array([fib.setdefault(tuple(t % 81 for t in v), len(fib)) for v in pts]); orbs = np.min(np.array(Kl), axis=0)
show("A C = R^-1 L and sigma = R L^-1 R; K = <<[C^-1, sigma]^3>>: (order, abelian, fibres over O_81, K keeps every fibre, K is free, orbits, every orbit a whole fibre):",
     (words, (len(Kl), all(np.array_equal(a[b], b[a]) for a in Kl for b in Kl), len(fib), all((lab[x] == lab).all() for x in Kl), sum(int((x == np.arange(len(pts))).any()) for x in Kl) == 1, len(np.unique(orbs)), len(np.unique(orbs)) == len(fib))),
     words and len(Kl) == 9 and all(np.array_equal(a[b], b[a]) for a in Kl for b in Kl) and len(fib) == 648 and all((lab[x] == lab).all() for x in Kl) and sum(int((x == np.arange(len(pts))).any()) for x in Kl) == 1 and len(np.unique(orbs)) == 648)

# ---------------- B
GN = [180361, -7444224, 72709677, -346325130, 986438304, -1846648809, 2396964081, -2231533503, 1524253446, -775628381, 296843940, -85809456, 18711432, -3053187, 366453, -31359, 1809, -63, 1]
g_new = fmpz_poly(GN); f_new = fmpz_poly(sum(([co * 4 ** (18 - k), 0] for k, co in enumerate(GN)), [])[:-1]); fu = [co * 4 ** (18 - k) for k, co in enumerate(GN)]; f_u = fmpz_poly(fu)
irr = lambda f: len(f.factor()[1]) == 1 and f.factor()[1][0][1] == 1
ROWMAX = 0; I81, Mp81, Mm81, _, _ = tau_split(81); I243, Mp, Mm, corb, plus = tau_split(243); cp = lambda M: fmpz_mat(M.tolist()).charpoly()
Pp, Pm = cp(Mp), cp(Mm); P81, P243 = cp(Mp81) * cp(Mm81), Pp * Pm; Pnew, rem = divmod(P243, P81); lo, hi, top = fmpq(321725642458145, 10 ** 13), fmpq(321725642458146, 10 ** 13), fmpq(36)
def times(P):
    n = 0
    while True:
        q, r = divmod(P, f_u)
        if r != 0: return n
        P, n = q, n + 1
near = [(f.degree(), e, count_in(f, lo, top), count_in(f, hi, top), f == f_u) for f, e in Pnew.factor()[1] if count_in(f, fmpq(30), top)]
show("B g_new irreducible of degree 18, f_new(x) = 4^18 g_new(x^2 / 4) irreducible of degree 36; dimensions of the odd halves' blocks at 81 and 243; P_243 / P_81 exact, of degree; its factors with a root in [30, 36]: (degree, multiplicity, roots from ...145 / 10^13 up, roots from ...146 / 10^13 up, is it 4^18 g_new(u / 4)); no entry sum above 36; the factor's multiplicity on the tau-even and the tau-odd block:",
     ((irr(g_new), g_new.degree(), irr(f_new), f_new.degree()), (P81.degree(), P243.degree(), Mp.shape[0], Mm.shape[0]), (rem == 0, Pnew.degree()), near, ROWMAX <= 36, (times(Pp), times(Pm))),
     irr(g_new) and irr(f_new) and f_new.degree() == 36 and (P81.degree(), P243.degree(), Mp.shape[0], Mm.shape[0]) == (108, 972, 513, 459) and rem == 0 and ROWMAX <= 36 and sum(e * a for _, e, a, b, t in near if t) > 0 and all(b == 0 for _, _, _, b, _ in near) and all(a == 0 for _, _, a, _, t in near if not t))

# ---------------- C
Q = (1 << 61) - 1; n = len(Mp); A = nmod_mat(Mp.tolist(), Q); X = nmod_mat(n, n, Q)
for co in reversed(fu):
    X = X * A
    for t in range(n): X[t, t] = X[t, t] + co % Q
Nl, r = X.nullspace(); E = nmod_mat([[int(Nl[a, b]) for a in range(n)] for b in range(r)], Q).rref()[0]
def rational(a):
    r0, r1, s0, s1 = Q, int(a), 0, 1
    while 2 * r1 * r1 > Q: q = r0 // r1; r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
    return (r1, s1) if s1 > 0 else (-r1, -s1)
R = [[rational(E[a, b]) for b in range(n)] for a in range(r)]; den = max(d for row in R for _, d in row); B = np.array([[den * a // d for a, d in row] for row in R], dtype=object); assert den in (1, 2, 4, 8)
while True:                                                                                                              # the denominators are powers of 2: saturate there
    k, nul = nmod_mat([[int(x) % 2 for x in row] for row in B.T.tolist()], 2).nullspace()
    if nul == 0: break
    x = [int(k[a, 0]) for a in range(r)]; w = sum(B[a] for a in range(r) if x[a]); B[x.index(1)] = np.array([int(t) // 2 for t in w], dtype=object)
Lr = fmpz_mat([[int(x) for x in row] for row in B]).lll(); V = np.array([[int(Lr[a, b]) for b in range(n)] for a in range(r)]); Ao = Mp.astype(object)
def killed(v):
    w = np.zeros(n, dtype=object); v = np.array([int(x) for x in v], dtype=object)
    for co in reversed(fu): w = Ao.dot(w) + co * v
    return not any(w)
short = [v for v in V if abs(v).max() == 1 and (v != 0).sum() == 38]; down = {}; fibre = np.array([down.setdefault(min(tuple(t % 81 for t in u) for u in o), len(down)) for o in corb])     # C-orbits of the odd half over those of O_81
def sums(v):
    f = np.zeros(len(corb), dtype=np.int64)
    for a, orb in zip(v, plus):
        for o in orb: f[o] = a
    return np.bincount(fibre, weights=f, minlength=len(down))
show("C the kernel on the tau-even block: dimension; vectors with entries -1, 0, 1 and exactly 38 not 0 in its reduced basis; each is killed over Z, and sums to 0 on every fibre; fibres:",
     (r, len(short), all(killed(v) for v in short), all(not sums(v).any() for v in short), len(down)), len(short) > 0 and all(killed(v) and not sums(v).any() for v in short) and len(down) == 108)

# ---------------- D
def power_sum(P, m):
    """the sum of the m-th powers of the roots of a monic polynomial, by Newton's identities"""
    d = P.degree(); e = [int(P[d - k]) for k in range(m + 1)]; s = [0]
    for k in range(1, m + 1): s.append(-k * e[k] - sum(e[a] * s[k - a] for a in range(1, k)))
    return s[m]
D = power_sum(P243, 32) - power_sum(P81, 32); q3 = fmpq_poly([-1, -6, 0, 8]); x0 = fmpq(15, 16)                              # cos(pi / 9) is the largest root of 8 x^3 - 6 x - 1
cos_ok = q3(x0) < 0 and all(q3.derivative()(t) > 0 for t in (x0, fmpq(1))) and q3(fmpq(1)) > 0
show("D Delta_64: (bits, above 32^32, below %d^32); cos(pi / 9) > 15 / 16, so 35 < 20 + 16 cos(pi / 9):" % CEIL, (D.bit_length(), D > 32 ** 32, D < CEIL ** 32, bool(cos_ok)), D.bit_length() == 164 and D > 32 ** 32 and D < CEIL ** 32 and cos_ok)
sys.exit((1 if not ok else 0) if CONTROL else 0)
