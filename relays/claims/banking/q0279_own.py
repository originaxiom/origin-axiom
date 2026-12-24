#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0279 (refiles Q0274; part E1 of Q0104): an own recomputation from the claim card's definitions, sharing nothing with the producer's code (it grows from this seat's Q0265 census). Derivation only: no
value is compared with a measured one. Every decision is exact.
  All orbits of <L, R> on (Z/N)^3 for N = 9, 27, 49, 81. W_6 = sum_j C^j (L + R) C^-j. If S divides h the quotient has degree |Fix(C)|, and tr(W|H_0^k) / 2^k - tr(W|H_1^k) are the power sums of that many numbers. The traces are closed walks
  counted in integers for k <= 6; one Newton identity that fails proves category (c). What this leaves is decided by p_neu and S themselves: at one prime, where a failure is a proof, and then over Z by CRT.
    python3 relays/claims/banking/q0279_own.py             the decisive run
    python3 relays/claims/banking/q0279_own.py --control   the failing control: 4 for 9 in x (x^2 - 9)
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from collections import Counter
from fractions import Fraction
import numpy as np
import scipy.sparse as sps
from scipy.sparse.csgraph import connected_components
from flint import fmpz_mat, fmpz_poly, fmpq_poly, nmod_mat, nmod_poly, fmpz, fmpq

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
NINE = 4 if CONTROL else 9
ok = True


def show(label, got, good=True):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    ok &= bool(good)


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
    if d1 > 0 and h == xq * (xq * xq - NINE) * Sq:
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
    cat = [None] * m; how = Counter(); rest = []
    for o in range(m):
        c = int(fixed[o])
        if size[o] == c:                                                             # C is the identity there: d_1 = 0
            cat[o] = "c"; how["C trivial"] += 1; continue
        D = [None] + [Fraction(int(T[k][0][o] + 2 * T[k][1][o]) - 2 ** k * int(T[k][0][o] - T[k][1][o]), 3 * 2 ** k) for k in range(1, K + 1)]
        e_, fails = [Fraction(1)], False
        for k in range(1, K + 1):
            x = sum((-1) ** (i - 1) * (e_[k - i] if k - i < len(e_) else 0) * D[i] for i in range(1, k + 1))
            if k <= c: e_.append(x / k)
            elif x != 0: fails = True; break
        if fails:
            cat[o] = "c"; how["walks"] += 1
        else:
            rest.append(o)
    order = np.argsort(lab, kind="stable"); cut = np.searchsorted(lab[order], np.arange(m + 1))
    members = lambda o: np.sort(order[cut[o]:cut[o + 1]])
    for o in rest: cat[o] = exact(*local(M, members(o))); how["polynomials"] += 1
    return dict(N=N, m=m, lab=lab, size=size, fixed=fixed, cat=cat, how=how, notC=notC, leaf=M["leaf"], members=members)


CEN = {N: census(N) for N in (9, 27, 49, 81)}
count = lambda c, sel=lambda o: True: tuple(sum(1 for o in range(c["m"]) if c["cat"][o] == x and sel(o)) for x in ("a", "a'", "b", "c"))
show("orbits and their categories (a, a', strict b, c) at N = 9, 27, 49, 81; orbits that C does not keep; how decided:", {N: (c["m"], count(c), c["notC"], dict(sorted(c["how"].items()))) for N, c in CEN.items()},
     {N: (c["m"], count(c)) for N, c in CEN.items()} == {9: (24, (0, 0, 0, 24)), 27: (118, (2, 1, 0, 115)), 49: (149, (0, 0, 0, 149)), 81: (489, (6, 12, 0, 471))} and all(c["notC"] == 0 for c in CEN.values()))
band = lambda N, lo, hi: [o for o in range(CEN[N]["m"]) if lo < CEN[N]["size"][o] <= hi]
open41 = [(27, band(27, 1200, 2400)), (49, band(49, 1200, 2400)), (49, band(49, 2400, 10 ** 9))]
show("the orbits that B2017 had numerically (1200 to 2400 points, N = 27 and 49) or left out (above 2400, N = 49): (number, sizes, categories, fixed points of C on them):",
     [(len(os), sorted({int(CEN[N]["size"][o]) for o in os}), sorted({CEN[N]["cat"][o] for o in os}), sorted({int(CEN[N]["fixed"][o]) for o in os})) for N, os in open41],
     [len(os) for _, os in open41] == [6, 14, 21] and all(CEN[N]["cat"][o] == "c" and CEN[N]["fixed"][o] in (0, 1) for N, os in open41 for o in os))
c = CEN[81]; big = [o for o in range(c["m"]) if c["size"][o] > 2400]
show("N = 81: orbits above 2400 points, and their categories; those in (c) with at most 2400 points:", (len(big), sorted({c["cat"][o] for o in big}), count(c, lambda o: c["size"][o] <= 2400)[3]), (len(big), count(c, lambda o: c["size"][o] <= 2400)[3]) == (63, 408) and all(c["cat"][o] == "c" for o in big))
CARD = [("a", 0, 648, 218, 215, [(3, 3, 3), (3, 3, 30), (3, 3, 33)]), ("a", 54, 648, 218, 215, [(3, 3, 12), (3, 3, 24), (3, 3, 39)]), ("a'", 27, 648, 216, 216, [(3, 3, 15), (3, 3, 21), (3, 3, 42)]),
        ("a'", 9, 216, 72, 72, [(3, 9, 9), (9, 9, 24), (9, 9, 30)]), ("a'", 36, 216, 72, 72, [(6, 9, 9), (9, 9, 21), (9, 9, 33)]), ("a'", 63, 216, 72, 72, [(9, 9, 12), (9, 9, 15), (9, 9, 39)])]
found, agree = [], 0
for cat, leaf, size, d0, d1, reps in CARD:
    for v in reps:
        i = v[0] * 81 * 81 + v[1] * 81 + v[2]; o = int(c["lab"][i]); f = int(c["fixed"][o]); n = int(c["size"][o]); found.append(o); agree += (c["cat"][o], int(c["leaf"][i]), n, (n + 2 * f) // 3, (n - f) // 3) == (cat, leaf, size, d0, d1)
halving = sorted(o for o in range(c["m"]) if c["cat"][o] in ("a", "a'", "b")); core3 = all(all(((c["members"](o) // 81 ** t) % 81 % 3 == 0).all() for t in range(3)) for o in halving)
off = sum(int(c["leaf"][c["members"](o)[0]]) != 0 for o in halving); down = Counter()
for cat, leaf, size, d0, d1, reps in CARD[3:]:
    for v in reps:
        w = [x % 27 for x in v]; i = w[0] * 27 * 27 + w[1] * 27 + w[2]; p = CEN[27]["lab"][i]; down[(int(CEN[27]["size"][p]), CEN[27]["cat"][p], int(CEN[27]["leaf"][i]))] += 1
show("N = 81: of the 18 printed representatives, how many have the printed category, leaf, size, d_0 and d_1; they are 18 orbits and all that halve; every coordinate divisible by 3; off the leaf 0; the nine of 216 points at mod 27 (size, category, leaf):",
     (agree, len(set(found)), sorted(found) == halving, core3, off, dict(down)), agree == 18 and sorted(found) == halving and core3 and off == 15 and dict(down) == {(24, "c", 9): 9})
sys.exit((1 if not ok else 0) if CONTROL else 0)
