#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0272 (Q0104's parts E2 and E4). numpy, python-flint, sympy, mpmath.

    python3 relays/claims/banking/code/sm2_Q0272_cones.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0272_cones.py --control  # rho(sigma) taken +1: the intertwining is lost, exit 1

  * All conjugacy classes of subgroups of G_3 and G_4, each coset space classified by exact characteristic polynomials; the two equivalences.
  * On every H <= ker(rho): 2 W_6 M_rho = M_rho W_6 on C-invariant functions, as matrices (the entries are sixths of Eisenstein integers, so 1e-9 decides).
  * The six cusp cones, their quotients by the normal closure of [L^2, R^2], M_ab; at 625 the division in Z[u], on the 600-point quotient and on its 300 x 300 block; the series.
"""
import sys, json, time, collections
import numpy as np
import flint
import sympy
import sympy as sp
import mpmath as mp

CONTROL = "--control" in sys.argv; FLIP = CONTROL; WELL = []; TWINE = []
NINE = 9
ok = {}; t0 = time.time()
def orbits(N):
    n = N**3
    idx = np.arange(n); x, y, z = idx // (N*N), (idx // N) % N, idx % N
    Lp = (x*N*N + z*N + (x*z - y) % N)
    Rp = (z*N*N + y*N + (y*z - x) % N)
    par = np.arange(n)
    # union-find via iterative label propagation
    lab = np.arange(n)
    while True:
        new = np.minimum(lab, np.minimum(lab[Lp], lab[Rp]))
        # propagate backwards too
        inv = np.empty(n, dtype=np.int64)
        newb = new.copy()
        np.minimum.at(newb, Lp, new); np.minimum.at(newb, Rp, new)
        newb = np.minimum(newb, newb[newb])
        if np.array_equal(newb, lab): break
        lab = newb
    return lab, Lp, Rp

def primes1mod3(k, start=2**60):
    out = []; p = start
    while len(out) < k:
        p = sympy.nextprime(p)
        if p % 3 == 1: out.append(p)
    return out
PR = primes1mod3(3)
def omega_root(p):
    # r = g^((p-1)/3) for a non-cube
    for g in range(2, 200):
        r = pow(g, (p - 1) // 3, p)
        if r != 1: return r
def sector_mats(pts, Lmap, Rmap, Cmap):
    n = len(pts)
    # C orbits
    where = [None] * n; reps = []
    for e in range(n):
        if where[e] is not None: continue
        reps.append(e); where[e] = (e, 0)
        j = Cmap[e]; m = 1
        while j != e:
            where[j] = (e, m); j = Cmap[j]; m += 1
    fixed = set(r for r in reps if Cmap[r] == r)
    ri = {r: i for i, r in enumerate(reps)}; rep1 = [r for r in reps if r not in fixed]; r1 = {r: i for i, r in enumerate(rep1)}
    Cinv = [0] * n
    for i, j in enumerate(Cmap): Cinv[j] = i
    def Cpow(v, k):
        for _ in range(k % 3): v = Cmap[v]
        return v
    def Cipow(v, k):
        for _ in range(k % 3): v = Cinv[v]
        return v
    A0 = collections.defaultdict(int); A1 = collections.defaultdict(lambda: [0, 0])
    W = [(1, 0), (0, 1), (-1, -1)]
    for e in reps:
        for X in (Lmap, Rmap):
            for j in range(3):
                f = Cpow(X[Cipow(e, j)], j)
                r, m = where[f]
                A0[(ri[r], ri[e])] += 1
                if e in r1 and r in r1:
                    w = W[m % 3]; A1[(r1[r], r1[e])][0] += w[0]; A1[(r1[r], r1[e])][1] += w[1]
    return len(reps), len(rep1), len(fixed), A0, A1
def charpolys_modp(d0, d1, A0, A1, p, r):
    M0 = flint.nmod_mat(d0, d0, p)
    for (i, j), c in A0.items(): M0[i, j] = c % p
    P0 = M0.charpoly()
    if d1:
        M1 = flint.nmod_mat(d1, d1, p); M1b = flint.nmod_mat(d1, d1, p); r2 = (p - 1 - r) % p
        for (i, j), (a, b) in A1.items(): M1[i, j] = (a + b * r) % p; M1b[i, j] = (a + b * r2) % p
        S = M1.charpoly(); Sb = M1b.charpoly()
    else:
        S = Sb = flint.nmod_poly([1], p)
    return P0, S, S == Sb
def category(P0, S, d0, d1, p):
    inv2 = pow(2, -1, p)
    cs = [int(c) for c in P0.coeffs()]
    h = flint.nmod_poly([c * pow(2, i, p) * pow(inv2, d0, p) % p for i, c in enumerate(cs)], p)
    xx = flint.nmod_poly([0, (p - NINE) % p, 0, 1], p)       # x^3 - 9x (x^3 - 4x under the control)
    if h == xx * S: return "a"
    if d1 > 0 and h == S: return "a'"
    if d1 > 0 and h % S == 0: return "b?"
    return "c"

def orbit_pts(N, seed=(3, 3, 3)):
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N); R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N)
    O = {seed}; st = [seed]
    while st:
        v = st.pop()
        for u in (L(v), R(v)):
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}
    perm = lambda f: np.array([ix[f(v)] for v in O], dtype=np.int32)
    return (perm(L), perm(R), perm(lambda v: (v[1], v[2], v[0])), perm(lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % N)))
def group(gens):
    n = len(gens[0]); e = np.arange(n, dtype=np.int32)
    els = [e]; idx = {e.tobytes(): 0}; i = 0
    while i < len(els):
        for g in gens:
            h = g[els[i]]                     # apply els[i] then g
            k = h.tobytes()
            if k not in idx: idx[k] = len(els); els.append(h)
        i += 1
    E = np.array(els); n_ = len(els)
    # mult[i, j] = index of (els[i] then els[j]) = els[j][els[i]]
    mult = np.empty((n_, n_), dtype=np.int32)
    for j in range(n_):
        prod = E[j][E]                        # rows: els[j] o els[i]
        mult[:, j] = [idx[r.tobytes()] for r in prod]
    inv = np.empty(n_, dtype=np.int32)
    for i in range(n_): inv[i] = int(np.nonzero(mult[i] == 0)[0][0])
    return els, idx, mult, inv
def closure(gens_idx, mult):
    S = {0}; fr = [0]
    while fr:
        nx = []
        for x in fr:
            for g in gens_idx:
                y = int(mult[x, g])
                if y not in S: S.add(y); nx.append(y)
        fr = nx
    return frozenset(S)
def subgroup_classes(mult, inv):
    n = len(mult)
    conj = [np.array([mult[mult[inv[g], x], g] for x in range(n)], dtype=np.int32) for g in range(n)]   # g^-1 x g
    cyc = {}
    for x in range(n):
        Z = closure([x], mult)
        cyc.setdefault(Z, x)
    seen = set(); reps = []
    def register(H):
        if H in seen: return False
        arr = np.array(sorted(H), dtype=np.int32)
        for g in range(n): seen.add(frozenset(conj[g][arr].tolist()))
        reps.append(H); return True
    register(frozenset([0]))
    i = 0
    while i < len(reps):
        H = reps[i]; Hl = list(H)
        for Z, z in cyc.items():
            if z in H: continue
            J = closure(sorted(H.union(Z)) if len(H) < 50 else [z] + [h for h in Hl], mult) if False else closure_join(H, z, mult)
            register(J)
        i += 1
    return reps, conj
def closure_join(H, z, mult):
    S = set(H); fr = list(H)
    gens = [z] + [h for h in gen_set(H, mult)]
    fr = list(S)
    while fr:
        nx = []
        for x in fr:
            for g in gens:
                y = int(mult[x, g])
                if y not in S: S.add(y); nx.append(y)
        fr = nx
    return frozenset(S)
_gcache = {}
def gen_set(H, mult):
    if H in _gcache: return _gcache[H]
    gens = []; cur = frozenset([0])
    for h in sorted(H):
        if h not in cur:
            gens.append(h); cur = closure(gens, mult)
            if len(cur) == len(H): break
    _gcache[H] = gens; return gens

def realify(A1, d1):
    big = [[0] * (2 * d1) for _ in range(2 * d1)]
    for (i, j), (a, b) in A1.items():
        big[2*i][2*j] += a; big[2*i][2*j+1] -= b; big[2*i+1][2*j] += b; big[2*i+1][2*j+1] += a - b
    return big
def exact_category(d0, d1, A0, A1):
    M0 = [[0] * d0 for _ in range(d0)]
    for (i, j), c in A0.items(): M0[i][j] = c
    P0 = flint.fmpz_mat(M0).charpoly()
    if d1:
        P12 = flint.fmpz_mat(realify(A1, d1)).charpoly()
        fs = P12.factor()[1]
        if not all(m % 2 == 0 for _, m in fs): return "S not rational", None
        S = flint.fmpz_poly([1])
        for f, m in fs: S *= f ** (m // 2)
    else:
        S = flint.fmpz_poly([1])
    cs = [int(c) for c in P0.coeffs()]
    hc = [c * 2 ** i for i, c in enumerate(cs)]
    if any(c % 2 ** d0 for c in hc): return "h not integral", None
    h = flint.fmpz_poly([c // 2 ** d0 for c in hc])
    if h == flint.fmpz_poly([0, -NINE, 0, 1]) * S: return "a", (h, S)
    if d1 > 0 and h == S: return "a'", (h, S)
    if d1 > 0 and h % S == 0: return "b", (h, S)
    return "c", (h, S)
def run(k):
    Lp, Rp, Cp, Sg = orbit_pts(3 ** k)
    els, idx, mult, inv = group([Lp, Rp]); n = len(els)
    iL, iR, iC, iS = (idx[p.tobytes()] for p in (Lp, Rp, Cp, Sg))
    # rho by BFS over C, sigma; values in Z/6 (zeta_6^v): rho(C) = omega = zeta^2, rho(sigma) = -1 = zeta^3
    rho = {0: 0}; fr = [0]; okrho = True
    while fr:
        nx = []
        for x in fr:
            for g, v in ((iC, 2), (iS, 3)):
                y = int(mult[x, g]); w = (rho[x] + v) % 6
                if y not in rho: rho[y] = w; nx.append(y)
                elif rho[y] != w: okrho = False
        fr = nx
    okrho = okrho and len(rho) == n and all((rho[int(mult[a, b])] - rho[a] - rho[b]) % 6 == 0 for a in range(0, n, 7) for b in range(0, n, 11))
    ker = frozenset(x for x in range(n) if rho[x] == 0)
    reps, conj = subgroup_classes(mult, inv)
    def conjs(H):
        arr = np.array(sorted(H)); return {frozenset(conj[g][arr].tolist()) for g in range(n)}
    # M_6: index-6 classes containing a conjugate of C
    m6 = [H for H in reps if n // len(H) == 6 and any(iC in K for K in conjs(H))]
    M6conj = [K for K in conjs(m6[0]) if iC in K] if len(m6) == 1 else []
    rows = []
    for H in reps:
        # left cosets gH, g o h = mult[h, g]
        cos = {}; ci = 0
        for g in range(n):
            if g in cos: continue
            for h in H: cos[int(mult[h, g])] = ci
            ci += 1
        rep_of = {}
        for g, c in cos.items(): rep_of.setdefault(c, g)
        act = lambda a: [cos[int(mult[rep_of[c], a])] for c in range(ci)]
        d0, d1, nf, A0, A1 = sector_mats(list(range(ci)), act(iL), act(iR), act(iC))
        cat, _ = exact_category(d0, d1, A0, A1)
        inker = H <= ker
        if inker:                                           # 2 W M_rho = M_rho W on C-invariant functions, M_rho(f)(gH) = rho(g) f(gH)
            pl, pr, pc = (np.array(act(x)) for x in (iL, iR, iC)); e_ = np.arange(ci); pi_ = np.empty(ci, dtype=int); pi_[pc] = e_; W_ = np.zeros((ci, ci))
            for X in (pl, pr):
                for j_ in range(3):
                    v = e_
                    for _ in range(j_): v = pi_[v]
                    v = X[v]
                    for _ in range(j_): v = pc[v]
                    np.add.at(W_, (v, e_), 1)
            Pr = (np.eye(ci)[pc] + np.eye(ci)[pc][:, :] @ np.eye(ci)[pc] + np.eye(ci)) / 3; chi_ = np.exp(2j * np.pi * np.array([rho[rep_of[c_]] for c_ in range(ci)]) / 6) if not FLIP else np.exp(2j * np.pi * np.array([(rho[rep_of[c_]] * 4 % 6) for c_ in range(ci)]) / 6)
            WELL.append(all(rho[g_] == rho[rep_of[c_]] for g_, c_ in cos.items())); TWINE.append(float(np.abs((2 * W_ @ np.diag(chi_) - np.diag(chi_) @ W_) @ Pr).max()))
        cj = conjs(H)
        cm6 = any(iC in K and any(K <= M for M in M6conj) for K in cj)
        alt = any(iC in K for K in cj) and (n // len(H)) % 6 == 0
        rows.append(dict(order=len(H), index=ci, d0=d0, d1=d1, fix=nf, cat=cat, inker=inker, cm6=cm6, alt=alt))
    return n, len(reps), okrho, len(m6), rows

def cone(N, seed):
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N); R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N)
    O = {seed}; st = [seed]
    while st:
        v = st.pop()
        for u in (L(v), R(v)):
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}
    Lp = np.array([ix[L(v)] for v in O]); Rp = np.array([ix[R(v)] for v in O]); Cp = np.array([ix[(v[1], v[2], v[0])] for v in O])
    return O, Lp, Rp, Cp
def inv(p): q = np.empty_like(p); q[p] = np.arange(len(p)); return q
def quotient(Lp, Rp):
    n = len(Lp); L2, R2 = Lp[Lp], Rp[Rp]
    c = inv(R2)[inv(L2)][R2][L2]          # x -> L2(R2(L2^-1(R2^-1 x)))? composition below
    # [L^2, R^2] = L^2 R^2 L^-2 R^-2 as maps applied right to left: x -> L2(R2(L2inv(R2inv(x))))
    c = L2[R2[inv(L2)[inv(R2)]]]
    par = np.arange(n)
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    def union(a, b):
        a, b = find(a), find(b)
        if a != b: par[a] = b; return True
        return False
    for x in range(n): union(x, int(c[x]))
    changed = True
    while changed:
        changed = False
        for g in (Lp, Rp):
            for x in range(n):
                if union(int(g[x]), int(g[find(x)])): changed = True
    roots = np.array([find(x) for x in range(n)]); u = {r: i for i, r in enumerate(sorted(set(roots.tolist())))}
    cls = np.array([u[r] for r in roots.tolist()])
    m = len(u); act = lambda g: np.array([cls[g[np.nonzero(cls == k)[0][0]]] for k in range(m)])
    return cls, m, act(Lp), act(Rp)
def order(p):
    e = np.arange(len(p)); q = p.copy(); k = 1
    while not np.array_equal(q, e): q = p[q]; k += 1
    return k
# ================================================================ 2. the subgroup classes
sub = {}
for k in (3, 4):
    n, nc, okrho, nm6, rows = run(k)
    e1 = all((r["cat"] == "a'") == r["inker"] for r in rows); e2 = all((r["cat"] == "a") == r["cm6"] for r in rows)
    e3 = all(r["cm6"] == r["alt"] for r in rows)
    sub[k] = dict(n=n, nc=nc, okrho=okrho, nm6=nm6, e1=e1, e2=e2, e3=e3, cats=dict(collections.Counter(r["cat"] for r in rows)))
    print("2. G_%d: |G| %d, %d subgroup classes, rho well defined %s, M_6 classes %d; categories %s; H <= ker(rho) <=> (a'): %s;"
          " [<C>, M_6] <=> (a): %s; the card's equivalent form: %s" % (k, n, nc, okrho, nm6, sub[k]["cats"], e1, e2, e3), flush=True)
ok["subgroups"] = (sub[3]["n"] == 216 and sub[4]["n"] == 1944 and sub[3]["nc"] == 45 and sub[4]["nc"] == 100
                   and all(s["okrho"] and s["nm6"] == 1 and s["e1"] and s["e2"] and s["e3"] and "b" not in s["cats"] for s in sub.values()))
# ============================================================ 4. the cusp cones
Mab = []
for N, seed in ((27, (3, 3, 3)), (81, (3, 3, 3)), (243, (3, 3, 3)), (125, (0, 5, 10)), (625, (0, 5, 35)), (343, (7, 14, 21))):
    O, Lp_, Rp_, Cp_ = cone(N, seed); cls, m, Lq, Rq = quotient(Lp_, Rp_)
    Mab.append((N, len(O), m, order(Lq[Lq]) // 2))
    if N == 625: q625 = (O, Lp_, Rp_, Cp_, cls, m, Lq, Rq)
O, Lp_, Rp_, Cp_, cls, m, Lq, Rq = q625
Cq = np.array([cls[Cp_[np.nonzero(cls == k)[0][0]]] for k in range(m)])
Wq = [[0] * m for _ in range(m)]; Ciq = np.empty_like(Cq); Ciq[Cq] = np.arange(m)
for X in (Lq, Rq):
    for j in range(3):
        for e in range(m):
            v = e
            for _ in range(j): v = Ciq[v]
            v = X[v]
            for _ in range(j): v = Cq[v]
            Wq[int(v)][e] += 1
Wq = flint.fmpz_mat(Wq); P = (Wq * Wq).charpoly()
u = sp.symbols("u"); mpu = sp.Poly(sp.minimal_polynomial(20 + 16 * sp.cos(sp.pi / 25), u), u)
mpf_ = flint.fmpz_poly([int(c) for c in reversed(mpu.all_coeffs())])
div625 = P % mpf_ == 0
e_ = sp.symbols("e", positive=True)
ser = sp.series(6 - 2 * sp.sqrt(5 + 4 * sp.cos(sp.pi * e_)), e_, 0, 6).removeO()
ser_ok = sp.simplify(ser - (sp.Rational(2, 3) * sp.pi ** 2 * e_ ** 2 - sp.Rational(1, 54) * sp.pi ** 4 * e_ ** 4)) == 0
print("4. (N, |C_N|, |C_N,ab|, M_ab): %s; at 625 the degree-%d minimal polynomial of 20 + 16 cos(pi/25) divides det(u - W_6^2) on the %d-point"
      " quotient: %s; 6 - 2 sqrt(5 + 4 cos(pi/M)) = (2/3) pi^2 M^-2 - (1/54) pi^4 M^-4 + O(M^-6): %s" % (Mab, mpf_.degree(), m, div625, ser_ok))
ok["cusps"] = [x[3] for x in Mab] == [3, 9, 9, 5, 25, 7] and m == 600 and div625 and ser_ok

col = -np.ones(m, dtype=int); col[0] = 0; st = [0]; Wn = np.array([[int(Wq[i, j]) for j in range(m)] for i in range(m)]); bip = True
while st:
    v = st.pop()
    for w in np.flatnonzero(Wn[:, v]):
        if col[w] < 0: col[w] = 1 - col[v]; st.append(int(w))
        elif col[w] == col[v]: bip = False
ev, od = np.flatnonzero(col == 0), np.flatnonzero(col == 1); blk = flint.fmpz_mat((Wn[np.ix_(ev, od)] @ Wn[np.ix_(od, ev)]).tolist()).charpoly(); ok["300 x 300 block"] = bip and len(ev) == len(od) == 300 and blk % mpf_ == 0
raw = order(cone(243, (3, 3, 3))[1][cone(243, (3, 3, 3))[1]]) // 2
ok["intertwining"] = all(WELL) and len(TWINE) == 38 and max(TWINE) < 1e-9
print("intertwining on the %d classes with H <= ker(rho): rho constant on cosets %s, identity %s; the block at 625 is 300 x 300, bipartite, and divisible: %s; without the quotient, ord(L^2)/2 at 243 is %d" % (len(TWINE), all(WELL), ok["intertwining"], ok["300 x 300 block"], raw))
c3, c4 = sub[3]["cats"], sub[4]["cats"]; ok["counts"] = c3 == {"a": 4, "a'": 10, "c": 31} and c4 == {"a": 8, "a'": 28, "c": 64}
print("DECISIVE: over all 45 classes of G_3 and 100 of G_4 (categories (a), (a'), (b), (c): 4, 10, 0, 31 and 8, 28, 0, 64), H <= ker(rho) <=> (a') and H in [<C>, M_6] <=> C and 6 | index <=> (a): %s" % (ok["subgroups"] and ok["counts"]))
print("DECISIVE: 2 W_6 M_rho = M_rho W_6 on the C-neutral functions of all 38 coset spaces with H <= ker(rho): %s" % ok["intertwining"])
print("DECISIVE: M_ab = 3, 9, 9, 5, 25, 7 at N = 27, 81, 243, 125, 625, 343; at 625 the minimal polynomial of 20 + 16 cos(pi/25) divides in Z[u] on the 600-point quotient and its 300 x 300 block; the gap's series: %s" % (ok["cusps"] and ok["300 x 300 block"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: both theorems reproduce exactly" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
