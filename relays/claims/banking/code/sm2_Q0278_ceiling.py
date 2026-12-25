#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0278 (Q0104's part E3), the new fibre at mod 243. numpy, scipy, python-flint.

    python3 relays/claims/banking/code/sm2_Q0278_ceiling.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0278_ceiling.py --control  # g_new's constant term 180360: its kernel is empty, exit 1

  * K, the normal closure of (C^-1 sigma C sigma^-1)^3 in G_5, as permutations of the 5832 points.
  * S = Q Q^T-type block of W_6^2 on the odd half of O_N (C-orbit sums), its split under x <-> y; characteristic polynomials over Z; the quotient by level 81.
  * Roots are counted by sign changes after a shift, exact because every root of these polynomials is real (S is similar to a symmetric matrix).
  * The witness: the kernel of 4^18 g_new(S/4) on the even block mod a 61-bit prime, reduced; vectors lifted to integers and tested over Z on all 972 C-orbits.
  * That the largest new eigenvalue of W_6 is the one of f_new: all eigenvalues of both sectors at 243 and 81 in double precision, the old ones removed.
"""
import sys, itertools, math
from fractions import Fraction as Fr
import numpy as np, scipy.sparse as sps, flint
CONTROL = "--control" in sys.argv; ok = {}
gco = [1, -63, 1809, -31359, 366453, -3053187, 18711432, -85809456, 296843940, -775628381, 1524253446, -2231533503, 2396964081, -1846648809, 986438304, -346325130, 72709677, -7444224, 180360 if CONTROL else 180361]
g = flint.fmpz_poly(gco[::-1]); fu = flint.fmpz_poly([c * 4 ** (18 - k) for k, c in enumerate(gco[::-1])]); fx = flint.fmpz_poly([0 if k % 2 else int(fu[k // 2]) for k in range(37)])
irr = lambda p: (lambda F: len(F) == 1 and F[0][1] == 1)(p.factor()[1])
class Orb:
    def __init__(s, N):
        s.N = N; L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N); R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N); O = {(3, 3, 3): 0}; st = [(3, 3, 3)]
        for v in st:
            for u in (L(v), R(v)):
                if u not in O: O[u] = len(O); st.append(u)
        s.O = sorted(O); s.ix = {v: i for i, v in enumerate(s.O)}; pm = lambda f: np.array([s.ix[f(v)] for v in s.O]); s.L, s.R, s.C = pm(L), pm(R), pm(lambda v: (v[1], v[2], v[0])); s.sig = pm(lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % N)); s.tau = pm(lambda v: (v[1], v[0], v[2]))
        n = len(s.O); i = np.arange(n); inv = np.empty(n, dtype=int); inv[s.C] = i; s.Ci = inv; dst = []
        for X in (s.L, s.R): dst += [X, s.C[X[inv]], s.C[s.C[X[inv[inv]]]]]
        s.mv = dst; s.W = sps.csr_matrix((np.ones(6 * n, dtype=np.int64), (np.concatenate(dst), np.tile(i, 6))), shape=(n, n)); col = -np.ones(n, dtype=int); col[s.ix[(3, 3, 3)]] = 0; st = [s.ix[(3, 3, 3)]]; s.bip = True
        for v in st:
            for d in dst:
                w = d[v]
                if col[w] < 0: col[w] = 1 - col[v]; st.append(w)
                elif col[w] == col[v]: s.bip = False
        s.col = col; root = np.minimum(i, np.minimum(s.C, s.C[s.C])); s.reps = [np.array(sorted({int(root[v]) for v in i if col[v] == c})) for c in (0, 1)]; s.root = root
    def block(s):                                           # S on the C-orbits of the odd half: B maps orbit sums of one half to the other
        n = len(s.O); P = []
        for r in s.reps: pos = {int(v): k for k, v in enumerate(r)}; m = [(v, pos[int(s.root[v])]) for v in range(n) if int(s.root[v]) in pos]; P.append(sps.csr_matrix((np.ones(len(m), dtype=np.int64), ([a for a, _ in m], [b for _, b in m])), shape=(n, len(r))))
        pick = [sps.csr_matrix((np.ones(len(r), dtype=np.int64), (np.arange(len(r)), r)), shape=(len(r), n)) for r in s.reps]
        return (pick[1] @ s.W @ P[0] @ pick[0] @ s.W @ P[1]).tocsr()
A, B = Orb(81), Orb(243); ok["orbits"] = (len(A.O), len(B.O), len(A.reps[1]), len(B.reps[1])) == (648, 5832, 108, 972) and A.bip and B.bip
# ---- K; words act right to left
n = len(B.O); si = np.empty(n, dtype=int); si[B.sig] = np.arange(n); w = B.Ci[B.sig[B.C[si]]]; k0 = w[w[w]]; key = lambda p: p.tobytes(); inv = lambda p: np.argsort(p); gens = [B.C, B.sig, B.Ci, si]; nor = {key(k0): k0}; fr = [k0]
while fr:                                                   # conjugates
    x = fr.pop()
    for q in gens:
        c = q[x[inv(q)]]
        if key(c) not in nor: nor[key(c)] = c; fr.append(c)
e = np.arange(n); K = {key(e): e}; fr = [e]
while fr and len(K) < 5000:
    x = fr.pop()
    for c in nor.values():
        y = c[x]
        if key(y) not in K: K[key(y)] = y; fr.append(y)
Ks = list(K.values()); fib = np.array([A.ix[tuple(t % 81 for t in v)] for v in B.O]); ok["K"] = len(Ks) == 9 and all((a[b] == b[a]).all() for a in Ks for b in Ks) and all((fib[a] == fib).all() for a in Ks) and all(not (a == e).any() for a in Ks if not (a == e).all()) and set(np.bincount(fib)) == {9}
print("K has order %d, abelian, keeps the 648 fibres of nine points and acts freely on them: %s" % (len(Ks), ok["K"]))
# ---- the blocks
S5, S4 = B.block(), A.block(); r = B.reps[1]; pos = {int(v): k for k, v in enumerate(r)}; ta = np.array([pos[int(B.root[B.tau[v]])] for v in r]); fixd = np.flatnonzero(ta == np.arange(972)); prs = [(i, int(j)) for i, j in enumerate(ta) if i < j]
bas = sorted([(i,) for i in fixd.tolist()] + prs); Pp = np.zeros((972, len(bas)), dtype=np.int64); Pm = np.zeros((972, len(prs)), dtype=np.int64)
for k, b in enumerate(bas): Pp[list(b), k] = 1
for k, (i, j) in enumerate(prs): Pm[i, k], Pm[j, k] = 1, -1
D5 = S5.toarray(); Sp = (D5 @ Pp)[[b[0] for b in bas]]; Sm = (D5 @ Pm)[[i for i, _ in prs]]; ok["blocks"] = (len(bas), len(prs)) == (513, 459) and (Pp @ Sp == D5 @ Pp).all() and (Pm @ Sm == D5 @ Pm).all()
poly = lambda M: flint.fmpz_mat(M.tolist()).charpoly(); Pn = poly(Sp) * poly(Sm); P81 = poly(S4.toarray()); q_, rem = divmod(Pn, P81); ok["g_new, f_new irreducible"] = irr(g) and irr(fx) and fx.degree() == 36; ok["divides the new part"] = rem == 0 and q_ % fu == 0 and P81 % fu != 0
def above(p, x):                                            # roots of a real-rooted p above x: sign changes of p(t + x)
    a, b = x.numerator, x.denominator; c = [int(v) for v in p.coeffs()]; d = len(c) - 1; c = [v * b ** (d - k) for k, v in enumerate(c)]
    c = [int(v) for v in flint.fmpz_poly(c)(flint.fmpz_poly([a, 1])).coeffs()]; s = [v > 0 for v in c if v]; return sum(x != y for x, y in zip(s, s[1:]))
lo, hi = Fr(321725642458145, 10 ** 13), Fr(321725642458146, 10 ** 13); cnt = (above(q_, lo), above(q_, hi), above(fu, lo), above(fu, hi)); ok["bracket"] = cnt == (2, 0, 1, 0)
print("odd half: %d C-orbits, blocks %d + %d; new factor of degree %d; roots above the two ends of the bracket: all of it %d, %d; f_new %d, %d" % (len(r), len(bas), len(prs), q_.degree(), *cnt))
# ---- the largest new eigenvalue among both sectors, in double precision
def spec(o):
    n = len(o.O); d = o.W.toarray().astype(float); i = np.arange(n); reps = np.unique(o.root); V = np.zeros((n, len(reps)))
    for k, a in enumerate(reps): t = {int(a), int(o.C[a]), int(o.C[o.C[a]])}; V[list(t), k] = len(t) ** -0.5
    z = np.zeros((n, len(reps)), complex); keep = []
    for k, a in enumerate(reps):
        if o.C[a] != a: z[[a, o.C[a], o.C[o.C[a]]], k] = np.exp(-2j * np.pi * np.arange(3) / 3) / 3 ** 0.5; keep.append(k)
    z = z[:, keep]; Ws = o.W.astype(float); return np.linalg.eigvalsh(V.T @ (Ws @ V)), np.linalg.eigvalsh(z.conj().T @ (Ws @ z))
new = []
for big, small in zip(spec(B), spec(A)):
    b = list(big); 
    for x in small: j = int(np.argmin(np.abs(np.array(b) - x))); assert abs(b[j] - x) < 1e-8; b.pop(j)
    new.append(np.array(b))
ok["the largest new eigenvalue"] = len(new[0]) + 2 * len(new[1]) == 5184 and abs(max(new[0].max(), new[1].max()) - float(lo) ** 0.5) < 1e-9 and new[1].max() < new[0].max() - 1e-3
# ---- the trace
S2 = flint.fmpz_mat(D5.tolist()); T2 = flint.fmpz_mat(S4.toarray().tolist())
for _ in range(4): S2, T2 = S2 * S2, T2 * T2
tr2 = lambda M: sum(int(a) * int(b) for a, b in zip(M.entries(), M.transpose().entries())); Dl = tr2(S2) - tr2(T2); c9 = Fr(15, 16); ok["trace"] = 32 ** 32 < Dl < 35 ** 32 and Dl.bit_length() == 164 and 8 * c9 ** 3 - 6 * c9 - 1 < 0 and 8 - 6 - 1 > 0
print("Delta_64 = %d, %d bits, between 32^32 and 35^32; 8c^3 - 6c - 1 < 0 at 15/16 and > 0 at 1, so cos(pi/9), its largest root, exceeds 15/16: %s" % (Dl, Dl.bit_length(), ok["trace"]))
# ---- the witness
p = (1 << 61) - 1; M = flint.nmod_mat(513, 513, [int(x) % p for x in Sp.ravel()], p); X = flint.nmod_mat(513, 513, [0] * 513 ** 2, p); I = flint.nmod_mat(513, 513, [int(i == j) for i in range(513) for j in range(513)], p)
for k in range(18, -1, -1): X = X * M + I * (int(fu[k]) % p)
def kernel(X, perm):
    Y = flint.nmod_mat(513, 513, [int(X[i, j]) for i in range(513) for j in perm], p); Rr, rk = Y.rref(); piv = []; i = 0
    for j in range(513):
        if i < rk and int(Rr[i, j]) == 1 and all(int(Rr[k, j]) == 0 for k in range(rk) if k != i): piv.append(j); i += 1
    out = []
    for j in (j for j in range(513) if j not in set(piv)):
        v = [0] * 513; v[perm[j]] = 1
        for i, c in enumerate(piv): t = -int(Rr[i, j]) % p; v[perm[c]] = t - p if t > p // 2 else t
        out.append(v)
    return out
A81 = np.array([A.root[A.ix[tuple(t % 81 for t in B.O[v])]] for v in r]); good = []
def test(v):
    z = [int(x) for x in Pp @ np.array(v, dtype=object)]; idx = [(row, S5.indices[S5.indptr[row]:S5.indptr[row + 1]].tolist(), S5.data[S5.indptr[row]:S5.indptr[row + 1]].tolist()) for row in range(972)]; acc = [0] * 972
    for k in range(18, -1, -1): acc = [sum(d * acc[j] for j, d in zip(js, ds)) + int(fu[k]) * z[row] for row, js, ds in idx]
    s = {}
    for a, x in zip(A81.tolist(), z): s[a] = s.get(a, 0) + x
    return not any(acc), len(s) == 108 and not any(s.values())
ker = kernel(X, list(range(513))); small = [v for v in ker if max(map(abs, v)) == 1]; rows = [(sum(map(abs, v)), *test(v)) for v in small]
print("kernel of g_new(S/4) on the even block: dimension %d; reduced kernel vectors with entries -1, 0, 1: %d, with (non-zero entries, killed over Z, zero on the 108 fibres) %s" % (len(ker), len(small), sorted(set(rows))))
def mult(P):
    k = 0
    while P.degree() >= 18 and P % fu == 0: P = P // fu; k += 1
    return k
mu = (mult(poly(Sp)), mult(poly(Sm))); print("f_new's polynomial divides the characteristic polynomial of the even block %d times and of the odd block %d times, exactly" % mu)
ok["kernel"] = len(ker) == 36 and mu == (2, 0); ok["witness"] = any(x == (38, True, True) for x in rows)
print("DECISIVE: K has order 9, is abelian, keeps all 648 fibres and acts freely on them: %s" % ok["K"])
print("DECISIVE: g_new and f_new (degree 36) are irreducible and belong to the new part, whose largest root is x_max^2, the only root of f_new above the bracket's lower end, with none above its upper end; it is the largest new eigenvalue of W_6: %s" % all(ok[k] for k in ("orbits", "blocks", "g_new, f_new irreducible", "divides the new part", "bracket", "the largest new eigenvalue")))
print("DECISIVE: a witness with entries -1, 0, 1, 38 of them non-zero in the 513-dimensional block, sums to 0 on all 108 fibres and is killed over Z: %s" % ok["witness"])
print("DECISIVE: the kernel of g_new(S/4) on the 513-dimensional block has dimension 36, not 18 as the card prints: %s" % ok["kernel"])
print("DECISIVE: 32^32 < Delta_64 < 35^32 < (20 + 16 cos(pi/9))^32, exactly: %s" % ok["trace"])
g_ = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("RETURN: the theorem reproduces; one printed number, the nullity 18, is 36" if g_ else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v])); sys.exit(0 if g_ else 1)
