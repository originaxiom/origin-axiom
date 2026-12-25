#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0279, the census of the halving on (Z/N)^3, N = 9, 27, 49, 81. numpy, scipy (integers), python-flint.

    python3 relays/claims/banking/code/sm2_Q0279_census.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0279_census.py --control  # x^2 - 9 replaced by x^2 - 4: the (a) orbits are lost, exit 1

  * W_6 on H_0 in the basis of C-orbit sums (integers), on H_1 with entries in Z[omega].
  * If S(x) divides h(x) in Z[x], q = h/S is monic with integer coefficients, of degree f = |Fix(C)|, and its power sums are P_m = tr_0(m)/2^m - tr_1(m). The traces are
    exact integers, m = 1..8, from the powers up to the fourth. P_1..P_f give q's coefficients by Newton; they must be integers, and give P_m for every m <= 8.
    Failure proves (c). What passes is decided by exact characteristic polynomials over Z (S from the integer form of H_1, whose polynomial is S^2).
"""
import sys, collections, itertools
from fractions import Fraction as Fr
import numpy as np, scipy.sparse as sps, flint
NINE = 4 if "--control" in sys.argv else 9; ok = {}
def orbits(N):
    n = N ** 3; i = np.arange(n); x, y, z = i // (N * N), i // N % N, i % N
    Lp, Rp = x * N * N + z * N + (x * z - y) % N, z * N * N + y * N + (y * z - x) % N
    k, lab = sps.csgraph.connected_components(sps.csr_matrix((np.ones(2 * n), (np.r_[i, i], np.r_[Lp, Rp])), shape=(n, n)), directed=False); return k, lab, Lp, Rp, y * N * N + z * N + x
def sectors(L, R, C):
    n = len(L); i = np.arange(n); C2 = C[C]; root = np.minimum(i, np.minimum(C[i], C2[i])); fix = C == i; ph = np.where(i == root, 0, np.where(C[root] == i, 1, 2)); Ci = np.empty(n, dtype=int); Ci[C] = i
    src, dst = [], []
    for X in (L, R): src += [i] * 3; dst += [X[i], C[X[Ci[i]]], C2[X[Ci[Ci[i]]]]]
    src, dst = np.concatenate(src), np.concatenate(dst); reps = np.flatnonzero(root == i); ix = -np.ones(n, dtype=int); ix[reps] = np.arange(len(reps)); m = ix[src] >= 0; s, d = src[m], dst[m]
    A0 = sps.csr_matrix((np.ones(len(s), dtype=np.int64), (ix[root[d]], ix[s])), shape=(len(reps),) * 2)
    r1 = reps[~fix[reps]]; i1 = -np.ones(n, dtype=int); i1[r1] = np.arange(len(r1)); m = (i1[s] >= 0) & (i1[root[d]] >= 0); s, d = s[m], d[m]; w = np.array([[1, 0], [0, 1], [-1, -1]])[ph[d]]
    A1 = [sps.csr_matrix((w[:, k], (i1[root[d]], i1[s])), shape=(len(r1),) * 2) for k in (0, 1)]; return len(reps), len(r1), int(fix.sum()), A0, A1
mul = lambda A, B: [A[0] @ B[0] - A[1] @ B[1], A[0] @ B[1] + A[1] @ B[0] - A[1] @ B[1]]
def traces(d0, d1, A0, A1):
    P = [None, A0]; Q = [None, A1]
    for _ in range(3): P.append(P[-1] @ A0); Q.append(mul(Q[-1], A1))
    dot = lambda A, B: int(A.multiply(B.T).sum()); t0, t1 = [d0, int(A0.diagonal().sum())], [d1, int(A1[0].diagonal().sum())]; im = [int(A1[1].diagonal().sum())]
    for m in range(2, 9):
        a = m // 2; b = m - a; t0.append(dot(P[a], P[b])); (x, y), (u, v) = Q[a], Q[b]; yv = dot(y, v); t1.append(dot(x, u) - yv); im.append(dot(x, v) + dot(y, u) - yv)
    assert not any(im); return t0, t1                       # H_1's traces are rational integers
def survives(f, t0, t1):
    P = [None] + [Fr(t0[m], 2 ** m) - t1[m] for m in range(1, 9)]; e = [Fr(1)]
    for k in range(1, f + 1): e.append(sum((-1) ** (j - 1) * e[k - j] * P[j] for j in range(1, k + 1)) / k)
    if any(x.denominator != 1 for x in e): return False
    for m in range(1, 9):
        s = sum((-1) ** (j - 1) * e[j] * P[m - j] for j in range(1, min(f, m - 1) + 1)) + ((-1) ** (m - 1) * m * e[m] if m <= f else 0)
        if s != P[m]: return False
    return True
def exact(d0, d1, A0, A1):
    p = flint.fmpz_mat(A0.toarray().tolist()).charpoly(); a, b = A1[0].toarray(), A1[1].toarray(); big = np.block([[a, -b], [b, a - b]]); q = flint.fmpz_mat(big.tolist()).charpoly(); S = flint.fmpz_poly([1])
    for g, m in q.factor()[1]:
        assert m % 2 == 0; S *= g ** (m // 2)
    cs = [int(c) * 2 ** i for i, c in enumerate(p.coeffs())]
    if any(c % 2 ** d0 for c in cs): return "c"
    h = flint.fmpz_poly([c // 2 ** d0 for c in cs])
    return "a" if h == flint.fmpz_poly([0, -NINE, 0, 1]) * S else "a'" if h == S else "b" if h % S == 0 else "c"
res = {}
for N in (9, 27, 49, 81):
    k, lab, Lp, Rp, Cp = orbits(N); order = np.argsort(lab, kind="stable"); cut = np.r_[0, np.cumsum(np.bincount(lab))]; pos = np.empty(N ** 3, dtype=int); rows = []
    for o in range(k):
        mem = order[cut[o]:cut[o + 1]]; pos[mem] = np.arange(len(mem)); d0, d1, f, A0, A1 = sectors(pos[Lp[mem]], pos[Rp[mem]], pos[Cp[mem]]); tr = None
        if d1 == 0: cat = "c"
        else: cat = exact(d0, d1, A0, A1) if survives(f, *traces(d0, d1, A0, A1)) else "c"; tr = 1
        x, y, z = (int(v) for v in (mem[0] // (N * N), mem[0] // N % N, mem[0] % N)); rows.append(dict(rep=(x, y, z), size=len(mem), d0=d0, d1=d1, fix=f, k=(x * x + y * y + z * z - x * y * z) % N, cat=cat, core=all((v % 3 == 0).all() for v in (mem // (N * N), mem // N % N, mem % N)), mem=mem))
    res[N] = rows; print("mod %d: %d orbits, %s, sizes above 2400: %d" % (N, k, dict(sorted(collections.Counter(r["cat"] for r in rows).items())), sum(r["size"] > 2400 for r in rows)), flush=True)
cats = {N: collections.Counter(r["cat"] for r in res[N]) for N in res}
g27 = [r for r in res[27] if r["size"] > 1200]; g49 = [r for r in res[49] if 1200 < r["size"] <= 2400]; big49 = [r for r in res[49] if r["size"] > 2400]
ok["B2017's 41"] = (len(g27), len(g49), len(big49)) == (6, 14, 21) and all(r["cat"] == "c" and r["fix"] in (0, 1) for r in g27 + g49 + big49)
ok["mod 9"] = len(res[9]) == 24 and cats[9] == {"c": 24}; H = [r for r in res[81] if r["cat"] != "c"]; big = [r for r in res[81] if r["size"] > 2400]
ok["mod 81"] = len(res[81]) == 489 and cats[81] == {"a": 6, "a'": 12, "c": 471} and len(big) == 63 and all(r["cat"] == "c" for r in big) and not any(c["b"] for c in cats.values())
want = {(s, k): (648, 218, 215, 3, "a") for k, ss in ((0, ((3, 3, 3), (3, 3, 30), (3, 3, 33))), (54, ((3, 3, 12), (3, 3, 24), (3, 3, 39)))) for s in ss}
want.update({(s, 27): (648, 216, 216, 0, "a'") for s in ((3, 3, 15), (3, 3, 21), (3, 3, 42))}); want.update({(s, k): (216, 72, 72, 0, "a'") for k, ss in ((9, ((3, 9, 9), (9, 9, 24), (9, 9, 30))), (36, ((6, 9, 9), (9, 9, 21), (9, 9, 33))), (63, ((9, 9, 12), (9, 9, 15), (9, 9, 39)))) for s in ss})
ok["the 18 as listed"] = {(r["rep"], r["k"]): (r["size"], r["d0"], r["d1"], r["fix"], r["cat"]) for r in H} == want
ok["in the 3-adic core"] = all(r["core"] for r in H) and sum(r["k"] != 0 for r in H) == 15
at = {int(m): r for r in res[27] for m in r["mem"]}; red = []
for r in H:
    if r["size"] == 216: m = r["mem"]; q = {int((v // 6561 % 27) * 729 + (v // 81 % 81 % 27) * 27 + v % 81 % 27) for v in m}; t = at[min(q)]; red.append((len(q), t["size"], t["k"], t["cat"], q == set(t["mem"].tolist())))
ok["the nine reduce"] = len(red) == 9 and all(x == (24, 24, 9, "c", True) for x in red)
print("the 18: %s" % sorted((r["cat"], r["k"], r["rep"], r["size"], r["d0"], r["d1"], r["fix"]) for r in H))
print("DECISIVE: mod 9: 24 orbits, all (c); B2017's 6 orbits mod 27 and 14 + 21 mod 49, |Fix(C)| 0 or 1, all (c), proved by exact traces: %s" % (ok["mod 9"] and ok["B2017's 41"]))
print("DECISIVE: mod 81: 489 orbits, 6 (a), 12 (a'), 471 (c) of which 63 above 2400 points, no strict (b) at any of the four levels: %s" % ok["mod 81"])
print("DECISIVE: the 18 halving orbits have the printed representatives, sizes, dimensions, leaves and |Fix(C)|; all lie in 3 | x, y, z, 15 off F = 0; the nine of size 216 reduce to 24-point (c) orbits on F = 9 mod 27: %s" % (ok["the 18 as listed"] and ok["in the 3-adic core"] and ok["the nine reduce"]))
good = all(ok.values()) and NINE == 9
print("RESULT: %s" % ("ACCEPT: the census reproduces exactly" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v])); sys.exit(0 if good else 1)
