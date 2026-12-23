"""Card W-G4, the check of level 8 by a second route: the group of order 20480 itself, its classes, its characters by class sums modulo a prime
(Dixon), and the parts at the cusp counted from them. Compared with irreps.json only at the end, as a multiset."""
import json, os, sys, random
from collections import Counter
from fractions import Fraction as Fr
import numpy as np, flint
HERE = os.path.dirname(os.path.abspath(__file__)); m = 8
def mul(g, h):
    g, h = np.broadcast_arrays(np.asarray(g), np.asarray(h)); r = np.empty(g.shape, dtype=np.int64)
    for i in (0, 1):
        for j in (0, 1):
            p = q = 0
            for k in (0, 1): a, b, c, d = g[..., 4*i+2*k], g[..., 4*i+2*k+1], h[..., 4*k+2*j], h[..., 4*k+2*j+1]; p = p+a*c-b*d; q = q+a*d+b*c-b*d
            r[..., 4*i+2*j] = p % m; r[..., 4*i+2*j+1] = q % m
    return r
inv = lambda g: np.stack([g[..., 6], g[..., 7], -g[..., 2], -g[..., 3], -g[..., 4], -g[..., 5], g[..., 0], g[..., 1]], -1) % m
M = lambda *x: np.array(x, dtype=np.int64) % m
a, b, one, neg = M(1, 0, 1, 0, 0, 0, 1, 0), M(1, 0, 0, 0, 0, -1, 1, 0), M(1, 0, 0, 0, 0, 0, 1, 0), M(-1, 0, 0, 0, 0, 0, -1, 0); G = {"a": a, "b": b, "A": inv(a), "B": inv(b)}; pw = 8**np.arange(8); lut = np.full(8**8, -1, np.int32)
E = [one]; lut[one@pw] = 0; fr = np.array([one]); n = 1
while len(fr):
    nx = np.concatenate([mul(fr, a), mul(fr, b)]); c, i = np.unique(nx@pw, return_index=True); new = lut[c] < 0; fr = nx[i[new]]; lut[c[new]] = np.arange(n, n+new.sum()); n += int(new.sum()); E.append(fr) if len(fr) else None
E = np.concatenate([np.atleast_2d(x) for x in E]); ix = lambda g: lut[g@pw]; print("order of G8:", len(E))
ca, cb = ix(mul(mul(a, E), inv(a))), ix(mul(mul(b, E), inv(b))); cls = np.arange(n)
while True:
    c2 = np.minimum(cls, np.minimum(cls[ca], cls[cb])); np.minimum.at(c2, ca, cls); np.minimum.at(c2, cb, cls)
    if (c2 == cls).all(): break
    cls = c2
reps, cls = np.unique(cls, return_inverse=True); r = len(reps); size = np.bincount(cls); iE = inv(E); icl = cls[ix(iE[reps])]; print("classes:", r)
P = next(p for p in range(10**6//240*240+1, 10**7, 240) if flint.fmpz(p).is_prime()); random.seed(8); co = np.array([random.randrange(1, P) for _ in range(r)])
tab = np.zeros((r, r), dtype=np.int64)
for k in range(r): i = cls[ix(mul(iE, E[reps[k]]))]; np.add.at(tab[:, k], i, co[cls]); tab[:, k] %= P
T = flint.nmod_mat(r, r, [int(x) for x in tab.ravel()], P); ro = [int(-f.coeffs()[0]) % P for f, e in T.charpoly().factor()[1] if f.degree() == 1 and e == 1]; print("separate roots:", len(ro)); assert len(ro) == r
z = next(pow(g, (P-1)//8, P) for g in range(2, 99) if pow(g, (P-1)//2, P) != 1); Lw = one
for c in "BabAAbaB": Lw = mul(Lw, G[c])
A = [one]; B = [one]
for _ in range(7): A.append(mul(A[-1], a)); B.append(mul(B[-1], Lw))
per = np.array([[cls[int(ix(mul(x, y)))] for y in B] for x in A]); nc = cls[int(ix(neg))]; W = np.array([[pow(z, -(t*i), P) for i in range(8)] for t in range(8)], dtype=object); got = Counter(); sq = 0
for e in ro:
    K = flint.nmod_mat(r, r, [int(tab[j, i])-(e if i == j else 0) for i in range(r) for j in range(r)], P); X, nu = K.nullspace(); assert nu == 1; v = [int(X[i, 0]) for i in range(r)]; s = pow(v[int(cls[0])], -1, P); v = [x*s % P for x in v]
    d2 = n*pow(sum(int(size[i])*v[i]*v[icl[i]] for i in range(r)) % P, -1, P) % P; d = next(d for d in range(1, 144) if d*d % P == d2); sq += d*d; v = [d*x % P for x in v]; X8 = np.array([[v[per[i, j]] for j in range(8)] for i in range(8)], dtype=object); mm = (W@X8@W.T)*pow(64, -1, P) % P
    got[d, 1 if v[nc] == d else -1, tuple(sorted((str(Fr(t, 8)), str(Fr(l, 8)), int(mm[t, l])) for t in range(8) for l in range(8) if mm[t, l]))] += 1
print("squares of the dimensions sum to", sq); J = json.load(open(os.path.join(HERE, "irreps.json")))["irreps"]; one_ = Counter((x["dim"], x["sign of -1"], tuple(sorted((p, q, k) for p, q, k in x["parts"]))) for x in J if x["level"] <= 8)
ok = sq == n == 20480 and got == one_; print("the %d irreducibles agree with the first route in dimension, sign of -1 and every part at the cusp: %s" % (sum(got.values()), got == one_)); sys.exit(0 if ok else 1)
