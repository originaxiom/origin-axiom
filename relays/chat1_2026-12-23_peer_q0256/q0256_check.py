#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0256 (fam3-v1-high-02; refiles Q0176): golden kernels on the principal series to p = 251, the
orbit census of the Markoff walk modulo N, and the largest new eigenvalue modulo 243. This seat's own code; nothing of the
producer's, its referee's or the banking seats' was read or run. Data-free.

    python3 relays/chat1_2026-12-23_peer_q0256/q0256_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-23_peer_q0256/q0256_check.py --control    # each plant in turn; exits 1 if all are caught

METHOD (not the card's). Principal series: one character of each order as a complex matrix on the lines, singular values with a gap
(one character is enough: a Galois move carries the others to it, exchanging the two golden values at most). Census: the
power sums of the two sectors, as exact integers from closed walks, exclude divisibility for almost every orbit; for those
that pass, and for orbits with more than 3 points fixed by C, the characteristic polynomials modulo two 60-bit primes. Ceiling: no polynomial:
the symmetric matrices, an eigenvector refined to 60 digits, and the count of eigenvalues above from the whole spectrum.

THE CONDITION, written before the first run. The card holds where this seat checks it iff:
  P1. For the 53 odd primes to 251 and every d | p - 1, the kernel of W^2 - 3W + 1 on the principal series of order d is nonzero, for
      d = 2, only at p = 5; and among d > 1 with chi(-1) = 1 only at p = 5 (d = 2) and p = 31 (d = 5). The least kept singular value
      is above 1e-6 and the largest dropped below 1e-9.
  P2. The nullities on Rays(p) beyond the line P^1 are 4, 0, 0, 8 at p = 5, 7, 23, 31.
  P3. The orbits of <L, R> on (Z/N)^3 in the categories (a, a', b, c) are (0, 0, 0, all) for N = 5, 7, 9, 11, 13, 25, then (2, 1, 0, 115) at 27,
      (0, 0, 0, 149) at 49, (6, 12, 0, 471) at 81; the (a) orbits at 81 lie on the levels 0, 54 of x^2 + y^2 + z^2 - xyz and the (a') orbits
      on 9, 27, 36, 63.
  P4. The walk on the odd half of the orbit of (3, 3, 3): 324 and 2916 points; the squared walk on the C-orbits splits under the
      mirror as 63 + 45 and 513 + 459; the eigenvalues modulo 243 that are not already there modulo 81 number 864, with exactly 2
      in [321725642458145e-13, 36] and none in [321725642458146e-13, 36].
Nothing in the card's fail clause but the producer's control is left out. Reported: which orders d give a kernel for each prime.
BEFORE THE RUN: debugged at N = 5, 7 and p = 3, 5, 7 only.
AFTER THE FIRST RUN (all lines passed; kept as *_first_run.txt): one plant of the control, the level with the wrong sign, could not fail,
since z -> -z carries one level into the other. It is replaced; nothing else is changed.
"""
import itertools
import sys

import flint
import mpmath as mp
import numpy as np
import scipy.sparse as sps
from scipy.sparse.csgraph import connected_components

L2, R2, CO = np.array([[1, 1], [0, 1]]), np.array([[1, 0], [1, 1]]), np.array([[0, 1], [-1, 1]])
PHI2 = ((3 + 5 ** .5) / 2, (3 - 5 ** .5) / 2)
primes = lambda n: [p for p in range(3, n + 1, 2) if all(p % k for k in range(3, int(p ** .5) + 1, 2))]


# ------------------------------------------------------------------------------------------ the principal series
def logs(p):
    for g in range(2, p + 1):
        x, t = 1, {}
        for n in range(p - 1):
            t[x] = n
            x = x * g % p
        if len(t) == p - 1:
            return t


def series(p, d, lg):
    """W on functions f(x v) = chi(x) f(v), chi of exact order d; basis the lines (1, m) and (0, 1)"""
    reps = [(1, m) for m in range(p)] + [(0, 1)]
    chi = lambda x: np.exp(2j * np.pi * lg[x % p] / d)
    Ci = np.array([[1, -1], [1, 0]])
    W = np.zeros((p + 1, p + 1), complex)
    A = np.eye(2, dtype=int)
    for _ in range(3):
        B = np.linalg.inv(A).round().astype(int)
        for M in (L2, R2):
            g = A @ M @ B
            for i, v in enumerate(reps):
                x, y = int(g[0] @ v) % p, int(g[1] @ v) % p
                if x:
                    W[i, y * pow(x, -1, p) % p] += chi(x)
                else:
                    W[i, p] += chi(y)
        A = A @ CO
    assert (CO @ Ci == np.eye(2)).all()
    return W


def golden(plim, plant=None):
    hits, kept, dropped = [], 1.0, 0.0
    for p in primes(plim):
        lg = logs(p)
        for d in [d for d in range(1, p) if (p - 1) % d == 0]:
            W = series(p, d, lg)
            k = []
            for t in PHI2:
                s = np.linalg.svd(W - t * np.eye(p + 1), compute_uv=False)
                n = int((s < 1e-7).sum())
                k.append(n)
                kept = min(kept, s[-1 - n])
                dropped = max([dropped] + s[p + 1 - n:].tolist())
            if sum(k):
                even = lg[p - 1] % d == 0                                    # chi(-1) = 1
                hits.append((p, d, k[0], k[1], sum(1 for a in range(1, d + 1) if np.gcd(a, d) == 1), even))
    return hits, kept, dropped


# ------------------------------------------------------------------------------------------ the census
def moves(N):
    n = np.arange(N ** 3)
    x, y, z = n // N ** 2, n // N % N, n % N
    ix = lambda a, b, c: (a % N) * N * N + (b % N) * N + c % N
    return (x, y, z), ix(x, z, x * z - y), ix(z, y, y * z - x), ix(y, z, x)


def walks(l, r, c, plant=None):
    """W = sum C^j (L + R) C^-j as a sparse integer matrix on an orbit, operators f -> f o map"""
    n = len(l)
    P = lambda q: sps.csr_matrix((np.ones(n, np.int64), (np.arange(n), q)), shape=(n, n))
    C, Ci = P(c), P(np.argsort(c))
    S = P(l) + P(r)
    W = S + C @ S @ Ci + Ci @ S @ C
    return W.tocsr(), C, Ci


def sums(W, C, Ci, m):
    """p_k of the neutral and of the charged sector, k = 1..m, exact: traces of W^k C^j"""
    P = [sps.identity(W.shape[0], dtype=np.int64, format="csr")]
    h = (m + 1) // 2
    for _ in range(h):
        P.append((P[-1] @ W).tocsr())
    neu, ch = [], []
    for k in range(1, m + 1):
        a, b = P[k - k // 2], P[k // 2]
        t = [int((a.multiply((X @ b).T)).sum()) for X in (P[0], C, Ci)]      # tr(a X b)
        assert t[1] == t[2] and (t[0] + 2 * t[1]) % 3 == 0
        neu.append((t[0] + 2 * t[1]) // 3)
        ch.append((t[0] - t[1]) // 3)
    return neu, ch


def quotient_possible(neu, ch, f, two=2):
    """could the neutral eigenvalues, halved, be the charged ones and f more? the elementary functions beyond f must vanish"""
    from fractions import Fraction as F
    s = [F(a, two ** (k + 1)) - b for k, (a, b) in enumerate(zip(neu, ch))]
    e = [F(1)]
    for k in range(1, len(s) + 1):
        e.append(sum((-1) ** (i - 1) * e[k - i] * s[i - 1] for i in range(1, k + 1)) / k)
    return all(x == 0 for x in e[f + 1:]), e


def big_prime(skip):
    q = (1 << 60) + 1
    while True:
        q += 2
        if q % 3 == 1 and flint.fmpz(q).is_prime():
            if not skip:
                return q
            skip -= 1


QS = [big_prime(0), big_prime(1)]


def charpolys(W, c, q, two=2):
    """(h, S_1) modulo q: the neutral polynomial at 2x over 2^d_0, and the charged one"""
    w3 = next(x for x in (pow(a, (q - 1) // 3, q) for a in range(2, 50)) if x != 1)
    n = len(c)
    rep, cls, pw, size = [], -np.ones(n, int), np.zeros(n, int), []
    for i in range(n):
        if cls[i] < 0:
            j, k = i, 0
            while cls[j] < 0:
                cls[j], pw[j] = len(rep), k
                j, k = c[j], k + 1
            rep.append(i)
            size.append(k)
    free = [k for k in range(len(rep)) if size[k] == 3]
    pos = {k: i for i, k in enumerate(free)}
    d0, d1 = len(rep), len(free)
    A, B = [[0] * d0 for _ in range(d0)], [[0] * d1 for _ in range(d1)]
    W = W.tocoo()
    row = {i: [] for i in rep}
    for i, j, v in zip(W.row, W.col, W.data):
        if i in row:
            row[i].append((j, int(v)))
    wp = [1, w3, w3 * w3 % q]
    for a, i in enumerate(rep):
        for j, v in row[i]:
            b = cls[j]
            A[a][b] = (A[a][b] + v) % q
            if size[a] == 3 and size[b] == 3:
                B[pos[a]][pos[b]] = (B[pos[a]][pos[b]] + v * wp[pw[j]]) % q
    p = flint.nmod_mat(A, q).charpoly()
    x2 = [int(p[k]) * pow(two, k, q) * pow(pow(two, d0, q), -1, q) % q for k in range(d0 + 1)]
    return flint.nmod_poly(x2, q), flint.nmod_mat(B, q).charpoly() if d1 else None


def census(N, plant=None):
    two = 1 if plant == "half" else 2                                        # the plant: neutral eigenvalues not halved
    (x, y, z), l, r, c = moves(N)
    n = N ** 3
    G = sps.coo_matrix((np.ones(2 * n), (np.concatenate([np.arange(n)] * 2), np.concatenate([l, r]))), shape=(n, n))
    m, lab = connected_components(G, directed=False)
    order = np.argsort(lab, kind="stable")
    cut = np.searchsorted(lab[order], np.arange(m + 1))
    lev = (x * x + y * y + z * z - x * y * z) % N
    cat, where, full = {"a": 0, "a'": 0, "b": 0, "c": 0}, {"a": set(), "a'": set()}, 0
    loc = np.empty(n, int)
    for k in range(m):
        O = order[cut[k]:cut[k + 1]]
        loc[O] = np.arange(len(O))
        lo, ro, co = loc[l[O]], loc[r[O]], loc[c[O]]
        assert (lab[c[O]] == k).all()
        f = int((co == np.arange(len(O))).sum())
        d1 = (len(O) - f) // 3
        if d1 == 0:
            cat["c"] += 1
            continue
        W, C, Ci = walks(lo, ro, co)
        if f <= 3:
            deg = f + 3
            neu, ch = sums(W, C, Ci, deg)
            if not quotient_possible(neu, ch, f, two)[0]:
                cat["c"] += 1
                continue
        full += 1
        res = []
        for q in QS:
            h, S = charpolys(W, co, q, two)
            quo, rem = divmod(h, S)
            if any(int(v) for v in rem.coeffs()):
                res.append("c")
                break
            a = flint.nmod_poly([0, q - 9, 0, 1], q)
            res.append("a" if quo == a else "a'" if quo == flint.nmod_poly([1], q) and f == 0 else "b")
        t = res[-1] if len(set(res)) == 1 else "c"
        cat[t] += 1
        if t in where:
            where[t] |= set(lev[O].tolist())
    return (cat["a"], cat["a'"], cat["b"], cat["c"]), {k: sorted(v) for k, v in where.items()}, m, full


# ------------------------------------------------------------------------------------------ the ceiling modulo 243
def half(N):
    """the squared walk on the C-orbits of the odd half of the orbit of (3, 3, 3), split by the mirror"""
    (x, y, z), l, r, c = moves(N)
    ci = np.argsort(c)
    six = []
    for m in (l, r):
        for q in (m, c[m[ci]], ci[m[c]]):
            six.append(q)
    s0 = 3 * N * N + 3 * N + 3
    col, todo, ok = {s0: 0}, [s0], True
    for v in todo:
        for q in six:
            w = int(q[v])
            if w not in col:
                col[w] = 1 - col[v]
                todo.append(w)
            ok &= col[w] == 1 - col[v]
    odd = sorted(v for v in col if col[v])
    cls, reps = {}, []
    for v in odd:
        if v not in cls:
            j = v
            while j not in cls:
                cls[j] = len(reps)
                j = int(c[j])
            reps.append(v)
    free = len(odd) == 3 * len(reps)
    M = np.zeros((len(reps),) * 2)
    for a, v in enumerate(reps):
        for q in six:
            for q2 in six:
                M[a, cls[int(q2[q[v]])]] += 1
    mir = lambda v: (v // N % N) * N * N + (v // N ** 2) * N + v % N
    t = np.array([cls[mir(v)] for v in reps])
    T = np.zeros_like(M)
    T[np.arange(len(t)), t] = 1
    fix = [i for i in range(len(t)) if t[i] == i]
    pr = [i for i in range(len(t)) if t[i] > i]
    e = np.eye(len(t))
    Up = np.array([e[i] for i in fix] + [(e[i] + e[t[i]]) / 2 ** .5 for i in pr]).T
    Um = np.array([(e[i] - e[t[i]]) / 2 ** .5 for i in pr]).T
    good = ok and free and np.abs(M - M.T).max() == 0 and np.abs(T @ M - M @ T).max() == 0
    return len(col), len(odd), good, M, (Up.T @ M @ Up, Um.T @ M @ Um)


def ceiling(plant=None):
    n81, o81, g81, M81, (p81, m81) = half(81)
    n, o, g, M, (pp, mm) = half(243)
    lo, hi = mp.mpf(321725642458145) / 10 ** 13, mp.mpf(321725642458146) / 10 ** 13
    if plant == "sturm":
        lo, hi = lo + mp.mpf(10) ** -13, hi + mp.mpf(10) ** -13
    shape = (o81, o, p81.shape[0], m81.shape[0], pp.shape[0], mm.shape[0]) == (324, 2916, 63, 45, 513, 459)
    old = np.sort(np.linalg.eigvalsh(M81))
    new = np.sort(np.linalg.eigvalsh(M))
    left = new.tolist()                                                      # take the old spectrum out, one by one
    worst = 0
    for v in old:
        i = int(np.argmin(np.abs(np.array(left) - v)))
        worst = max(worst, abs(left[i] - v))
        left.pop(i)
    left = np.array(left)
    near = left[left > 32.0]
    # each eigenvalue near the bound, refined with 60 digits: Rayleigh quotient iteration on integers
    mp.mp.dps = 60
    lam, vec = np.linalg.eigh(M)
    exact, resid = [], []
    cand = [i for i in range(len(lam)) if min(abs(lam[i] - near), default=9) < 1e-9 and min(abs(lam[i] - old)) > 1e-9]
    S = sps.csr_matrix(M)
    rows = [(S.indices[S.indptr[i]:S.indptr[i + 1]].tolist(), [int(x) for x in S.data[S.indptr[i]:S.indptr[i + 1]]]) for i in range(len(lam))]
    apply = lambda v: [mp.fsum(a * v[j] for j, a in zip(*rw)) for rw in rows]
    for i in cand:
        others = np.delete(lam, [j for j in range(len(lam)) if abs(lam[j] - lam[i]) < 1e-9])
        gap = float(np.abs(others - lam[i]).min())
        v = [mp.mpf(float(t)) for t in vec[:, i]]
        near_inv = np.linalg.pinv(M - lam[i] * np.eye(len(lam)), rcond=1e-11)
        for _ in range(5):                                                   # Newton with the double-precision reduced inverse
            nv = mp.sqrt(mp.fsum(t * t for t in v))
            v = [t / nv for t in v]
            Mv = apply(v)
            mu = mp.fsum(a * b for a, b in zip(v, Mv))
            res = [a - mu * b for a, b in zip(Mv, v)]
            rn = mp.sqrt(mp.fsum(t * t for t in res))
            sc = float(rn) or 1.0
            d = near_inv @ np.array([float(t / sc) for t in res])
            v = [t - mp.mpf(float(u)) * mp.mpf(sc) for t, u in zip(v, d)]
        exact.append(mu)
        resid.append(rn ** 2 / gap)                                          # the error of a Rayleigh quotient
    r = g81 and g and shape and worst < 1e-9 and len(left) == 864 and len(near) == len(cand)
    cnt = [sum(1 for m_, e in zip(exact, resid) if m_ - e >= t) for t in (lo, hi)]
    sure = all(abs(m_ - t) > 10 * e + mp.mpf(10) ** -30 for m_, e in zip(exact, resid) for t in (lo, hi))
    return bool(r and sure and cnt == [2, 0]), dict(cnt=cnt, near=len(near), old_removed_to="%.0e" % worst, resid=mp.nstr(max(resid), 2) if resid else None)


CENSUS = {5: None, 7: None, 9: None, 11: None, 13: None, 25: None, 27: (2, 1, 0, 115), 49: (0, 0, 0, 149), 81: (6, 12, 0, 471)}


def main():
    if "--control" in sys.argv:
        h, _, _ = golden(31)
        got = {"golden primes 5 and 29 asked": not [p for p, d, *_, e in h if d > 1 and e] == [5, 29]}
        ref = census(27)
        got["neutral eigenvalues not halved"] = census(27, plant="half")[0] != ref[0]
        got["one (a) orbit fewer asked at 27"] = ref[0] != (1, 1, 0, 116)
        got["ceiling moved by 1e-13"] = not ceiling("sturm")[0]
        print("CONTROL: each planted fault fails its line:", all(got.values()), got)
        return 1 if all(got.values()) else 0
    ok = {}
    h, kept, dropped = golden(251)
    two = [p for p, d, *_ in h if d == 2]
    rays = [(p, d) for p, d, _, _, _, e in h if d > 1 and e]
    print("  report: primes %d; sectors with a kernel (p, d, k at phi^2, k at phi^-2, characters of order d, chi(-1) = 1): %s" % (len(primes(251)), h))
    print("  report: least kept singular value %.1e, largest dropped %.1e" % (kept, dropped), flush=True)
    ok["P1"] = len(primes(251)) == 53 and two == [5] and rays == [(5, 2), (31, 5)] and kept > 1e-6 and dropped < 1e-9
    nul = [sum((a + b) * m for p, d, a, b, m, e in h if p == q and d > 1 and e) for q in (5, 7, 23, 31)]
    ok["P2"] = nul == [4, 0, 0, 8]
    res = {}
    for N, want in CENSUS.items():
        cat, where, m, full = census(N)
        res[N] = cat == (want or (0, 0, 0, m)) and sum(cat) == m
        print("  report: N = %d: %d orbits, %d needed polynomials, as the card says: %s%s" % (N, m, full, res[N], " ; levels %s" % where if cat[0] + cat[1] else ""), flush=True)
    ok["P3"] = all(res.values()) and where == {"a": [0, 54], "a'": [9, 27, 36, 63]}
    ok["P4"], info = ceiling()
    print("  report:", info)
    for k, v in ok.items():
        print("DECISIVE: %s holds: %s" % (k, bool(v)))
    print("DECISIVE: VERDICT: the card holds where this seat checks it (P1 to P4): %s" % all(ok.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
