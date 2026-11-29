#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0096 (refiles Q0083): an own recomputation of the parts of the card its definitions fix, sharing
nothing with the producer's code and not using its jet recipe.
  S the step kernels K_m = ker(G_m -> G_{m-1}), G_m = <L, R> on O_{3^m} (the orbit of (3, 3, 3)), m = 3..9, exactly:
    G_2 by enumeration and its Schreier relators (pairs of positive words x = y). K_m is the image of ker(F -> G_{m-1}),
    the normal closure of G_{m-1}'s relators, evaluated in G_m. Every relator is checked to translate each fibre of
    O_{3^m} -> O_{3^(m-1)} (a second point on every fibre for m <= 8, on every 27th at m = 9), so the generators lie in an elementary abelian group of fibre
    translations. K_m's rank is the F_3-dimension of the span of their translations, closed under conjugation by L and R.
    G_m's relators for the next level: b^3 = 1, b b' = b' b, s b = P s and each old x = P y, with P the product of basis
    elements its coordinates give. With them |F / <<R_m>>| <= |G_{m-1}| 3^rank = |G_m|, so the presentation is exact.
  K for m = 4..9, c_1 = [C, (L^12)^(3^(m-4))], c_2 = [C, (L^4 R^4)^(3^(m-4))] ([C, x] = C^-1 x^-1 C x): both in K_m, with
    F_3-independent translations at (3,3,3)'s fibre (so K_m = Stab + <c_1, c_2>, codimension 2).
  Q at m = 9: the K_9 elements whose translations at the orbit points with x_0 = 3(c_0 + 3u), x_1 = 3(c_1 + 3v), x_2 = 3 c_2
    mod 9 (u, v in {0, 1, 2}, each corner c) are affine in (u, v), components x_0 and x_1: that subspace's dimension.
  C C = R^-1 L on O_729: the C-neutral dimension (its cycles) and each charged sector's (its 3-cycles).
  W the six-move sum's largest eigenvalue below 6 on the card's seeds: (3,3,3) mod 27 and 81; (0, 5, 5 r_5) mod 125 and,
    with the same seed, mod 625; (7, 14, 7 r_7) mod 343. Then the mod-243 freeze over mod 81.
  X on X_omega (six translates of F): z(w) = Omega_LR^-1 int_{i inf}^w eta^4 by the q-series, as the card now writes it;
    the period lattice; Psi_q and D_+-; the quadratic norms against 8 pi^2 / sqrt(3), g_{4,+-}(q) and the overlap maxima,
    by Gauss-Legendre quadrature at two resolutions.
  I 2I: the nine leaves X_kappa of trace triples, closed under the moves and C; W_6's C-sectors on each and the leaves
    with full halving (as in this seat's Q0052 reading); chi_12 = tr(A_1 B_2 - B_1 A_2) on S_-2^2.
  J J_k as written on O_{3^k}, k = 4, 5, 6: a permutation preserving O^-, and [P_J, V^2] with V = s_1 + s_2 + s_3.
    python3 relays/claims/banking/q0096_own.py                  the decisive run
    python3 relays/claims/banking/q0096_own.py --plant-nocarry  the failing control: G_{m-1}'s relators not carried into
                                                                G_m's, which must lose part of the higher kernels
Exit 0 when every recomputed value comes out as the card states; 1 otherwise."""
import sys
from collections import deque, Counter
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
import scipy.sparse as sp

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-nocarry"]):
    print("usage: no argument, or --plant-nocarry"); sys.exit(2)
PLANT = ARGS == ["--plant-nocarry"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False

# S: the step kernels
def key_of(P, m):
    """index of a point of O_{3^m} (all coordinates 0 mod 3), from u = v / 3: u_1, u_2 mod 3^(m-1), the top digit of
    u_3 and its sign mod 3 (u_3 mod 3^(m-2) is fixed by u_1, u_2 and that sign)"""
    Q = 3 ** (m - 1)
    u = P // 3
    return ((u[:, 0] * Q + u[:, 1]) * 3 + u[:, 2] // (3 ** (m - 2))) * 2 + (u[:, 2] % 3 == 2)

def moves(P, n):
    x, y, z = P[:, 0], P[:, 1], P[:, 2]
    return (np.stack([x, z, (x * z - y) % n], 1), np.stack([z, y, (y * z - x) % n], 1),
            np.stack([x, (x * y - z) % n, y], 1), np.stack([(x * y - z) % n, y, x], 1))

def level(m):
    n = 3 ** m
    size = 6 * (3 ** (m - 1)) ** 2
    seen = np.zeros(size, dtype=bool)
    start = np.array([[3 % n, 3 % n, 3 % n]], dtype=np.int64)
    seen[key_of(start, m)] = True
    chunks, front = [start], start
    while len(front):
        new = np.concatenate(moves(front, n))
        k, first = np.unique(key_of(new, m), return_index=True)
        keep = ~seen[k]
        new = new[first[keep]]
        seen[k[keep]] = True
        chunks.append(new); front = new
    pts = np.concatenate(chunks)
    del seen
    idx = np.full(size, -1, dtype=np.int32)
    idx[key_of(pts, m)] = np.arange(len(pts), dtype=np.int32)
    perms = [idx[key_of(I, m)] for I in moves(pts, n)]
    if not all((p >= 0).all() for p in perms):
        raise SystemExit("a move left the orbit's index")
    return pts.astype(np.int32), idx, dict(L=perms[0], R=perms[1], Li=perms[2], Ri=perms[3])

def inverse(p):
    q = np.empty_like(p); q[p] = np.arange(len(p), dtype=p.dtype); return q

def apply_word(word, x, gens, bs):
    """a word f_1 ... f_k acts as the composite, f_k first"""
    for f in reversed(word):
        x = (gens[f[1]] if f[0] == "g" else bs[f[1]])[x]
    return x

pts2, idx2, g2 = level(2)
N2 = len(pts2)
e = tuple(range(N2)); elems = {e: []}; order = [e]
for t in order:
    for s in ("L", "R"):
        ts = tuple(np.array(t)[g2[s]])
        if ts not in elems:
            elems[ts] = elems[t] + [s]; order.append(ts)
pairs = []
for t in order:
    for s in ("L", "R"):
        x, y = elems[t] + [s], elems[tuple(np.array(t)[g2[s]])]
        if x != y:
            pairs.append(([("g", a) for a in x], [("g", a) for a in y]))
G2 = len(elems)

bdefs, ranks, sizes, translations = [], [], [], True
cliff, qwake = [], None
from itertools import product
prev = (pts2, idx2)
import time
T0 = time.time()
for m in range(3, 10):
    pts, idx, gens = level(m)
    N, n = len(pts), 3 ** m
    sizes.append(N)
    ginv = dict(L=gens["Li"], R=gens["Ri"])
    bs = []
    for d in bdefs:
        if d[0] == "rel":
            ar = np.arange(N, dtype=np.int32)
            bs.append(apply_word(d[1], ar, gens, bs)[inverse(apply_word(d[2], ar, gens, bs))])
        else:
            bs.append(gens[d[1]][bs[d[2]][ginv[d[1]]]])
    ppts, pidx = prev
    fib = pidx[key_of(pts.astype(np.int64) % (n // 3), m - 1)]
    Nf = len(ppts)
    rep = np.full(Nf, -1, dtype=np.int64); rep[fib] = np.arange(N)
    _, rep2 = np.unique(fib, return_index=True)
    if m == 9:
        rep2 = rep2[::27]
    def delta(xf, yf):
        """the translation of x y^-1 on every fibre, read at two points of each; None when x != y mod 3^(m-1) or
        when x y^-1 does not translate a fibre"""
        global translations
        D = None
        for r in (rep, rep2):
            a, b = xf(r), yf(r)
            diff = (pts[a].astype(np.int64) - pts[b]) % n
            if (diff % (n // 3)).any():
                return None
            if D is None:
                D = np.zeros((Nf, 3), dtype=np.int8)
                D[fib[b]] = diff // (n // 3)
            elif not np.array_equal(D[fib[b]], diff // (n // 3)):
                translations = False
                return None
        return D.ravel()
    echelon, basis = [], []
    def add(v, make):
        """reduce v; when new, append the element `make()` to the level's basis; return v's coordinates"""
        v = v.astype(np.int16) % 3
        c = {}
        for piv, row, co in echelon:
            if v[piv]:
                f = int(v[piv]) * int(row[piv]) % 3          # row[piv] is 1 or 2, its own inverse mod 3
                v = (v - f * row) % 3
                for k, val in co.items():
                    c[k] = (c.get(k, 0) + f * val) % 3
        nz = np.flatnonzero(v)
        if len(nz) == 0:
            return c
        k = len(basis)
        bs.append(make()); basis.append(len(bs) - 1)
        co = {kk: (-val) % 3 for kk, val in c.items()}; co[k] = 1
        echelon.append((int(nz[0]), v, co))
        return {k: 1}
    coords = []
    for xw, yw in pairs:
        v = delta(lambda r: apply_word(xw, r, gens, bs), lambda r: apply_word(yw, r, gens, bs))
        if v is None:
            raise SystemExit("level %d: a relator of G_%d fails, or does not translate a fibre" % (m, m - 1))
        def make(xw=xw, yw=yw):
            ar = np.arange(N, dtype=np.int32)
            return apply_word(xw, ar, gens, bs)[inverse(apply_word(yw, ar, gens, bs))]
        before = len(basis)
        coords.append(add(v, make))
        if len(basis) > before:
            bdefs.append(("rel", xw, yw))
    conj = {}
    i = 0
    while i < len(basis):
        j = basis[i]
        for s in ("L", "R"):
            v = delta(lambda r: gens[s][bs[j][r]], lambda r: gens[s][r])
            if v is None:
                raise SystemExit("level %d: a conjugate does not translate a fibre" % m)
            before = len(basis)
            conj[(i, s)] = add(v, lambda: gens[s][bs[j][ginv[s]]])
            if len(basis) > before:
                bdefs.append(("conj", s, j))
        i += 1
    d = len(basis)
    ranks.append(d)
    if m >= 4:
        def ppow(p, e):
            r = np.arange(len(p), dtype=p.dtype); b_ = p.copy()
            while e:
                if e & 1:
                    r = b_[r]
                b_ = b_[b_]; e >>= 1
            return r
        Cg = gens["Ri"][gens["L"]]; Cgi = inverse(Cg)
        comm_ = lambda x: Cgi[inverse(x)[Cg[x]]]
        e_ = 3 ** (m - 4)
        cs = [comm_(ppow(ppow(gens["L"], 12), e_)), comm_(ppow(ppow(gens["L"], 4)[ppow(gens["R"], 4)], e_))]
        inK = all(bool((fib[c] == fib).all()) for c in cs)
        tv = [((pts[c[0]].astype(np.int64) - pts[0]) % n) // (n // 3) % 3 for c in cs]
        indep = all(((a_ * tv[0] + b_ * tv[1]) % 3).any() for a_ in range(3) for b_ in range(3) if (a_, b_) != (0, 0))
        cliff.append((m, inK, indep))
        del cs
    if m == 9:
        rows, ambiguous, missing = [], 0, 0
        Dlist = []
        for j in basis:
            Dlist.append(delta(lambda r, j=j: bs[j][r], lambda r: r).reshape(Nf, 3))
        pp = ppts.astype(np.int64)
        for c in product((1, 2), repeat=3):
            f = {}
            for u_ in range(3):
                for v_ in range(3):
                    sel = np.flatnonzero((pp[:, 0] == 3 * (c[0] + 3 * u_)) & (pp[:, 1] == 3 * (c[1] + 3 * v_)) & (pp[:, 2] % 9 == 3 * c[2]))
                    if len(sel) == 0:
                        missing += 1; continue
                    vals = [tuple(int(Db[i, comp]) for Db in Dlist for comp in (0, 1)) for i in sel]
                    if len(set(vals)) > 1:
                        ambiguous += 1
                    f[(u_, v_)] = np.array(vals[0]).reshape(len(Dlist), 2)
            if len(f) < 9:
                continue
            for comp in (0, 1):
                for (u_, v_), val in f.items():
                    rows.append([(val[k][comp] - f[(0, 0)][k][comp] - (f[(1, 0)][k][comp] - f[(0, 0)][k][comp]) * u_
                                  - (f[(0, 1)][k][comp] - f[(0, 0)][k][comp]) * v_) % 3 for k in range(len(Dlist))])
        def f3rank(R):
            R = [list(r) for r in R]; rk = 0
            for col in range(len(R[0]) if R else 0):
                piv = next((i for i in range(rk, len(R)) if R[i][col] % 3), None)
                if piv is None:
                    continue
                R[rk], R[piv] = R[piv], R[rk]
                inv_ = R[rk][col] % 3
                R[rk] = [(x * inv_) % 3 for x in R[rk]]
                for i in range(len(R)):
                    if i != rk and R[i][col] % 3:
                        fct = R[i][col]
                        R[i] = [(x - fct * y) % 3 for x, y in zip(R[i], R[rk])]
                rk += 1
            return rk
        affine_dim = len(Dlist) - f3rank(rows)
        qwake = (affine_dim, len(Dlist) - affine_dim, missing, ambiguous)
        del Dlist
    print("level %d: %.0fs" % (m, time.time() - T0), flush=True)
    if m == 9:
        break
    B = [("b", basis[k]) for k in range(d)]
    P = lambda c: [w for k in range(d) for w in [B[k]] * c.get(k, 0)]
    new = []
    for k in range(d):
        new.append(([B[k]] * 3, []))
        for l in range(k + 1, d):
            new.append(([B[k], B[l]], [B[l], B[k]]))
        for s in ("L", "R"):
            new.append(([("g", s), B[k]], P(conj[(k, s)]) + [("g", s)]))
    if not PLANT:
        for (xw, yw), c in zip(pairs, coords):
            new.append((xw, P(c) + yw))
    pairs = new
    prev = (pts, idx)
    del gens, bs, idx
cum = [int(x) for x in np.cumsum(ranks)]
show("S |G_2|; orbit sizes mod 3^m (m = 3..9) against 8 * 3^(2m - 4); every relator a fibre translation; step ranks for "
     "m = 3..9; cumulative exponents; |G_9| = |G_2| 3^(sum)", (G2, sizes, translations, ranks, cum, "%d * 3^%d" % (G2, cum[-1])),
     G2 == 24 and sizes == [8 * 3 ** (2 * m - 4) for m in range(3, 10)] and translations and
     ranks == [2, 2, 3, 7, 7, 7, 12] and cum[-1] == 40)
show("K for m = 4..9: (m, c_1 and c_2 in K_m, their translations at (3,3,3)'s fibre F_3-independent)", cliff,
     len(cliff) == 6 and all(c[1] and c[2] for c in cliff))
show("Q at m = 9: (dimension of the affine-jet subspace of K_9, non-affine generators, corner points missing, ambiguous)", qwake,
     qwake is not None and qwake[:2] == (10, 2))
del prev, pts
if PLANT:
    sys.exit(1 if ranks != [2, 2, 3, 7, 7, 7, 12] else 0)

# C: the triality sectors on O_729, and W: the six-move sums
def orbit(start, n):
    mv = (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n),
          lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0]))
    seen = {start}; q = deque([start])
    while q:
        v = q.popleft()
        for f in mv:
            u = f(v)
            if u not in seen:
                seen.add(u); q.append(u)
    return sorted(seen)
def six(n):
    return (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n),
            lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0]),
            lambda v: (v[1], (v[1] * v[2] - v[0]) % n, v[2]), lambda v: ((v[0] * v[2] - v[1]) % n, v[0], v[2]))
def six_sum(O, n):
    ix = {v: i for i, v in enumerate(O)}
    r, c = [], []
    for v in O:
        for f in six(n):
            r.append(ix[f(v)]); c.append(ix[v])
    return sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(len(O), len(O))), ix

n = 729
O = orbit((3, 3, 3), n); ix = {v: i for i, v in enumerate(O)}
Lm, Ri = six(n)[0], six(n)[3]
Cp = [ix[Ri(Lm(v))] for v in O]
seenc, cyc = [False] * len(O), []
for i in range(len(O)):
    if not seenc[i]:
        j, l = i, 0
        while not seenc[j]:
            seenc[j] = True; j = Cp[j]; l += 1
        cyc.append(l)
cc = Counter(cyc)
show("C C = R^-1 L on O_729: points, cycle lengths, C-neutral dimension, each charged sector's dimension",
     (len(O), dict(sorted(cc.items())), len(cyc), cc.get(3, 0)), (len(cyc), cc.get(3, 0)) == (17498, 17495))

r5 = min(r for r in range(25) if (r * r + 1) % 25 == 0)
r7 = min(r for r in range(49) if (r * r - 14 * r + 5) % 49 == 0)
rows, good = [], True
for seed, n, M in (((3, 3, 3), 27, 3), ((3, 3, 3), 81, 9), ((0, 5, 5 * r5), 125, 5), ((0, 5, 5 * r5), 625, 25),
                   ((7, 14, 7 * r7), 343, 7)):
    O = orbit(tuple(c % n for c in seed), n)
    W, _ = six_sum(O, n)
    ev = np.linalg.eigvalsh(W.toarray())
    top = float(ev[ev < 6 - 1e-9].max())
    law = 2 * np.sqrt(5 + 4 * np.cos(np.pi / M))
    rows.append((n, M, seed, len(O), "%.11f" % top, "%.11f" % law))
    good &= abs(W - W.T).max() == 0 and abs(top - law) < 1e-10
show("W (modulus, M, seed, points, largest eigenvalue below 6, 2 sqrt(5 + 4 cos(pi/M)))", rows, good)

n = 243
O = orbit((3, 3, 3), n)
W, ix = six_sum(O, n)
fibres = {}
for v in O:
    fibres.setdefault(tuple(c % 81 for c in v), []).append(ix[v])
rr, cc2, vals = [], [], []
for c, ids in enumerate(fibres.values()):
    for i in ids:
        rr.append(c); cc2.append(i); vals.append(1 / np.sqrt(len(ids)))
Bm = sp.csr_matrix((vals, (rr, cc2)), shape=(len(fibres), len(O)))
keep = abs(W @ Bm.T - Bm.T @ (Bm @ W @ Bm.T)).max()
def mvec(x):
    x = x - Bm.T @ (Bm @ x)
    y = W @ x
    return y - Bm.T @ (Bm @ y)
newtop = float(spl.eigsh(spl.LinearOperator(W.shape, matvec=mvec, dtype=float), k=3, which="LA",
                         return_eigenvectors=False).max())
ceil81 = 2 * np.sqrt(5 + 4 * np.cos(np.pi / 9))
show("W mod 243: points, fibres over O_81, W keeps the pulled-back functions (residual); the new part's largest eigenvalue; "
     "mod 81's ceiling; below", (len(O), len(fibres), "%.1e" % keep, "%.11f" % newtop, "%.11f" % ceil81, newtop < ceil81),
     len(O) == 5832 and keep < 1e-12 and abs(newtop - 5.67208641029) < 1e-10 and newtop < ceil81)

# X: X_omega
K = 60
co = np.zeros(K + 1); co[0] = 1
for k in range(1, K + 1):
    for _ in range(4):
        co[k:] = co[k:] - co[:K + 1 - k]
ex = np.arange(K + 1) + 1 / 6
def eta4(w):
    return np.tensordot(co, np.exp(2j * np.pi * np.multiply.outer(ex, w)), 1)
def Fint(w):
    """int_{i inf}^w eta(u)^4 du"""
    return np.tensordot(co / (2j * np.pi * ex), np.exp(2j * np.pi * np.multiply.outer(ex, w)), 1)
mob = lambda g, w: (g[0][0] * w + g[0][1]) / (g[1][0] * w + g[1][1])
LR, RL = ((2, 1), (1, 1)), ((1, 1), (1, 2))
Om = complex(Fint(mob(LR, 1j)) - Fint(1j))
Om2 = complex(Fint(mob(LR, 0.2 + 1.3j)) - Fint(0.2 + 1.3j))
ratio = complex(Fint(mob(RL, 1j)) - Fint(1j)) / Om
I0 = -2 * complex(Fint(1j))
om = np.exp(2j * np.pi / 3)
dphi = [2 * np.pi * (0.5 + 0.5j / np.sqrt(3)), -2j * np.pi / np.sqrt(3)]
dphi.append(-(dphi[0] + dphi[1]))
def integrals(nx, nt):
    gx, wx = np.polynomial.legendre.leggauss(nx); gt, wt = np.polynomial.legendre.leggauss(nt)
    X, T = np.meshgrid(gx / 2, (gt + 1) / 2, indexing="ij"); WW = np.outer(wx / 2, wt / 2)
    sq = np.sqrt(1 - X ** 2); V = sq / T; meas = WW / sq          # v = sqrt(1 - x^2) / tau: dx dv / v^2 = dx dtau / sqrt(1 - x^2)
    acc = np.zeros((3, 5)); area = 0.0
    for k in range(6):
        w = k + X + 1j * V
        z = Fint(w) / Om
        J = eta4(w) / Om
        t = (2 / np.sqrt(3)) * z.imag; s = z.real - t / 2
        ph = (2 * np.pi * s, 2 * np.pi * t, -2 * np.pi * (s + t))
        area += meas.sum()
        for q in range(3):
            e = [om ** (q * a) * np.exp(1j * ph[a]) for a in range(3)]
            Psi = sum(e) / np.sqrt(3)
            Dp = 2j * V * J * sum(1j * e[a] * dphi[a] for a in range(3)) / np.sqrt(3)
            Dm = -2j * V * np.conj(J) * sum(1j * e[a] * np.conj(dphi[a]) for a in range(3)) / np.sqrt(3)
            acc[q] += [np.sum(meas * abs(Psi) ** 2), np.sum(meas * abs(Dp) ** 2), np.sum(meas * abs(Dp) ** 4),
                       np.sum(meas * abs(Dm) ** 2), np.sum(meas * abs(Dm) ** 4)]
    return acc, area
a1, area = integrals(80, 80)
a2, _ = integrals(140, 140)
conv = float(np.abs(a1 - a2).max())
N2p, N2m = a2[:, 1], a2[:, 3]
g4p, g4m = a2[:, 2] / a2[:, 0] ** 2, a2[:, 4] / a2[:, 0] ** 2
target = 8 * np.pi ** 2 / np.sqrt(3)
show("X X_omega: Omega_LR from two basepoints; the RL period over LR's (modulus, argument / pi); the hyperbolic area / pi; "
     "the change between two quadratures",
     ("%.12f%+.12fi" % (Om.real, Om.imag), abs(Om - Om2) < 1e-13, "%.12f" % abs(ratio), "%.12f" % (np.angle(ratio) / np.pi),
      "%.12f" % (area / np.pi), "%.1e" % conv),
     abs(Om - Om2) < 1e-13 and abs(abs(ratio) - 1) < 1e-12 and abs(abs(np.angle(ratio) / np.pi) - 1 / 3) < 1e-12 and
     abs(area - 2 * np.pi) < 1e-10 and conv < 1e-8)
show("X quadratic norms int |D_+ Psi_q|^2 and int |D_- Psi_q|^2 for q = 0, 1, 2 against 8 pi^2 / sqrt(3) = %.10f" % target,
     (["%.10f" % x for x in N2p], ["%.10f" % x for x in N2m]),
     np.abs(N2p - target).max() < 1e-8 and np.abs(N2m - target).max() < 1e-8)
ratio01 = a2[0, 0] / a2[1, 0]
mx = max(14 / 5, 4, 2, ratio01, g4p[2] / g4p[0])
collar = np.exp(np.pi * (np.sqrt(13) - 1) / np.sqrt(3))
split = len({round(x, 6) for x in g4p}) == 3 and np.allclose(g4m, g4p[[0, 2, 1]], rtol=1e-10)
show("X g_{4,+}(q), g_{4,-}(q) for q = 0, 1, 2; three values, swapped between + and -; ||Psi_0||^2 / ||Psi_1||^2; the "
     "single-surface maximum (below 10); exp(pi (sqrt 13 - 1) / sqrt 3) (below 150)",
     (["%.7f" % x for x in g4p], ["%.7f" % x for x in g4m], split, "%.7f" % ratio01, "%.7f" % mx, "%.9f" % collar),
     split and mx < 10 and max(mx, collar) < 150)
# I: 2I leaves and chi_12
from itertools import permutations
phi_ = (1 + 5 ** 0.5) / 2
els = set()
for i in range(4):
    for sg in (1, -1):
        q_ = [0.0] * 4; q_[i] = sg; els.add(tuple(q_))
for sg in product((1, -1), repeat=4):
    els.add(tuple(0.5 * x for x in sg))
for pm in permutations(range(4)):
    if sum(1 for i in range(4) for j in range(i + 1, 4) if pm[i] > pm[j]) % 2:
        continue
    for sg in product((1, -1), repeat=3):
        vals = [0.0, sg[0] * 1.0, sg[1] * phi_, sg[2] / phi_]
        q_ = [0.0] * 4
        for k in range(4):
            q_[pm[k]] = vals[k] / 2
        els.add(tuple(round(x, 12) for x in q_))
E2 = sorted({tuple(round(x, 12) for x in q_) for q_ in els}); key2 = {q_: i for i, q_ in enumerate(E2)}
def qm(p, q_):
    a1, b1, c1, d1 = p; a2, b2, c2, d2 = q_
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)
nE = len(E2)
MT = np.array([[key2[tuple(round(x, 12) for x in qm(E2[i], E2[j]))] for j in range(nE)] for i in range(nE)])
trq = np.array([2 * q_[0] for q_ in E2])
kap = lambda a_, b_: trq[a_] ** 2 + trq[b_] ** 2 + trq[MT[a_, b_]] ** 2 - trq[a_] * trq[b_] * trq[MT[a_, b_]] - 2
KV = [-2, -phi_, -1, -1 / phi_, 0, 1 / phi_, 1, phi_, 2]
rk6 = lambda v: tuple(round(x + 0.0, 6) + 0.0 for x in v)
leaves = {k: set() for k in range(9)}
for a_ in range(nE):
    for b_ in range(nE):
        kv = kap(a_, b_)
        k = min(range(9), key=lambda t: abs(KV[t] - kv))
        leaves[k].add(rk6((trq[a_], trq[b_], trq[MT[a_, b_]])))
mvq = [lambda v: (v[0], v[2], v[0] * v[2] - v[1]), lambda v: (v[2], v[1], v[1] * v[2] - v[0]), lambda v: (v[1], v[1] * v[2] - v[0], v[2]),
       lambda v: (v[0], v[0] * v[1] - v[2], v[1]), lambda v: (v[0] * v[1] - v[2], v[1], v[0]), lambda v: (v[0] * v[2] - v[1], v[0], v[2])]
Cq = lambda v: (v[1], v[2], v[0])
w3 = np.exp(2j * np.pi / 3)
full, closed_all = 0, True
for k, Ls in leaves.items():
    Ls = sorted(Ls); ixl = {p: i for i, p in enumerate(Ls)}; N_ = len(Ls)
    closed_all &= all(rk6(f(p)) in ixl for p in Ls for f in mvq) and all(rk6(Cq(p)) in ixl for p in Ls)
    Wl = np.zeros((N_, N_)); Pl = np.zeros((N_, N_))
    for p in Ls:
        for f in mvq:
            Wl[ixl[rk6(f(p))], ixl[p]] += 1
        Pl[ixl[rk6(Cq(p))], ixl[p]] = 1
    spec = []
    for q_ in range(3):
        Pq = (np.eye(N_) + w3 ** (-q_) * Pl + w3 ** (-2 * q_) * Pl @ Pl) / 3
        Uq, sv, _ = np.linalg.svd(Pq); Bq = Uq[:, sv > .5]
        ev = np.linalg.eigvalsh(Bq.conj().T @ Wl @ Bq) if Bq.shape[1] else np.array([])
        spec.append(Counter(round(float(x), 4) + 0.0 for x in ev))
    half = Counter(round(x / 2, 4) + 0.0 for x in spec[0].elements())
    core = half & spec[1] & spec[2]
    exc = [sum(((half if kk == 0 else spec[kk]) - core).values()) for kk in range(3)]
    full += sum(spec[1].values()) > 0 and exc == [0, 0, 0]
S2 = [(i, j) for i in range(nE) for j in range(nE) if abs(kap(i, j) + 2) < 1e-9]
chi = Counter()
for (a1, b1) in S2:
    for (a2, b2) in S2:
        x = trq[MT[a1, b2]] - trq[MT[b1, a2]]
        chi["pos" if x > 1e-9 else "neg" if x < -1e-9 else "zero"] += 1
show("I 2I: |2I|; leaf sizes; every leaf closed under the six moves and C; leaves with full halving; |S_-2|; chi_12 (pos, neg, zero)",
     (nE, sorted(len(L_) for L_ in leaves.values()), closed_all, full, len(S2), [chi["pos"], chi["neg"], chi["zero"]]),
     nE == 120 and sorted(len(L_) for L_ in leaves.values()) == [1, 6, 6, 6, 16, 40, 40, 72, 74] and closed_all and full == 0 and
     len(S2) == 120 and [chi["pos"], chi["neg"], chi["zero"]] == [4920, 4920, 4560])

# J
jrows, jgood = [], True
for k in (4, 5, 6):
    n = 3 ** k; O = orbit((3, 3, 3), n); ixo = {v: i for i, v in enumerate(O)}; N_ = len(O)
    i9 = lambda a_: pow(a_ % 9, -1, 9)
    Jk = lambda v: ((v[0] + 3 ** (k - 2) * i9(v[0] // 3)) % n, (v[1] + 3 ** (k - 2) * i9(v[1] // 3)) % n,
                    (v[2] + 3 ** (k - 2) * (i9(v[2] // 3) - 3 * (v[2] // 3))) % n)
    vs = (lambda v: ((v[1] * v[2] - v[0]) % n, v[1], v[2]), lambda v: (v[0], (v[0] * v[2] - v[1]) % n, v[2]),
          lambda v: (v[0], v[1], (v[0] * v[1] - v[2]) % n))
    minus = np.array([((v[0] * v[1] * v[2]) // 27) % 3 == 2 for v in O])
    img = [Jk(v) for v in O]
    on = all(u_ in ixo for u_ in img)
    PJ = sp.csr_matrix((np.ones(N_), ([ixo[u_] for u_ in img], np.arange(N_))), shape=(N_, N_))
    V = sum(sp.csr_matrix((np.ones(N_), ([ixo[f(v)] for v in O], np.arange(N_))), shape=(N_, N_)) for f in vs)
    V2 = (V @ V).tocsr()
    Dm = sp.diags(minus.astype(float))
    cm_ = PJ @ V2 - V2 @ PJ
    keeps = abs(Dm @ PJ - PJ @ Dm).max() == 0
    jrows.append((k, N_, int(minus.sum()), on, keeps, float(abs(cm_ @ Dm).max()), float(abs(cm_).max())))
    jgood &= on and keeps and abs(cm_ @ Dm).max() == 0
show("J (k, |O_{3^k}|, |O^-|, J_k a permutation of O, preserving O^-, ||[P_J, V^2]|| on functions on O^-, and on all of O)", jrows, jgood)
sys.exit(0 if ok else 1)
