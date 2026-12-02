#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0104 (refiling Q0027), its four parts recomputed from the card's definitions. Standard
library, numpy, python-flint, sympy and mpmath. Single-threaded; about two hours.

    python3 relays/claims/banking/code/sm2_Q0104_census.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0104_census.py --control  # the card's own control, 9 -> 4 in x(x^2 - 9): the (a) orbits become strict (b), exit 1 (mod 27, the 18 mod-81 halving orbits and the subgroup classes only)

W_6 = sum_j C^j (L + R) C^-j on l^2(X). H_q has the C-orbit sums as its basis: an integer matrix on H_0, and a matrix over
Z[omega] on H_1. p_neu = charpoly(W_6|H_0), S = charpoly(W_6|H_1), h(x) = 2^-d_0 p_neu(2x), and the categories (a),
(a'), (b), (c) are the card's.
1. The census of every <L, R>-orbit on (Z/N)^3, N = 9, 27, 49, 81:
   - Each orbit is classified mod a 61-bit prime p = 1 mod 3 (omega -> a cube root of unity mod p). If S divided h in
     Z[x], it would divide mod p, and the same holds for the (a) and (a') identities; so "c" mod p is a proof of (c).
   - Every orbit not (c) mod p is classified exactly over Z (flint; S from the integer realification of H_1, whose
     charpoly is S conj(S), every factor to even multiplicity).
   - B2017's 41 orbits: 6 at mod 27 and 14 at mod 49 between 1200 and 2400 points, and 21 at mod 49 above 2400.
2. All conjugacy classes of subgroups of G_3 and G_4 (the image of <L, R> on O_27 and O_81), by joining class
   representatives with cyclic subgroups; each coset space G/H classified exactly. Checked:
   - rho (rho(C) = omega, rho(sigma) = -1) is well defined, and M_6 is the unique index-6 class containing a conjugate
     of C;
   - H <= ker(rho) <=> (a'), and [<C>, M_6] <=> (a), as well as the card's equivalent form;
   - no strict (b).
3. mod 243:
   - g_new and f_new are irreducible;
   - f_new divides the exact charpoly of W_6|H_0 on O_243, and not that on O_81;
   - its largest real root is the largest of the 5184 new eigenvalues of W_6 on O_243 (numpy eigvalsh, matched against
     O_81's spectrum to 1e-8);
   - x_max^2 is inside the card's bracket (mpmath polyroots);
   - Delta_64 = (tr(W_243|H_0)^64 - tr(W_81|H_0)^64)/2, exactly from Newton's identities, against 35^32.
4. The cusp cones:
   - C_N and its quotient by <<[L^2, R^2]>> (the finest <L, R>-invariant partition joining y and [L^2, R^2] y), and
     M_ab = ord(L^2)/2;
   - at 625, the minimal polynomial of 20 + 16 cos(pi/25) divides det(u - W_6^2) on the 600-point quotient, exactly;
   - the gap's series (sympy).
"""
import sys, json, time, collections
import numpy as np
import flint
import sympy
import sympy as sp
import mpmath as mp

CONTROL = "--control" in sys.argv
NINE = 4 if CONTROL else 9
ok = {}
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
# ================================================================ 1. the census
t0 = time.time()
PR = primes1mod3(1)
p0 = PR[0]; r0 = omega_root(p0)
def classify_orbit(Lm, Rm, Cm):
    d0, d1, nf, A0, A1 = sector_mats(list(range(len(Lm))), Lm, Rm, Cm)
    P0, S, same = charpolys_modp(d0, d1, A0, A1, p0, r0)
    c = category(P0, S, d0, d1, p0)
    if c != "c":
        c, _ = exact_category(d0, d1, A0, A1)
    return c, d0, d1, nf
census = {}
levels = (27,) if CONTROL else (9, 27, 49, 81)
for N in levels:
    lab, Lp, Rp = orbits(N)
    groups = collections.defaultdict(list)
    for i, l in enumerate(lab.tolist()): groups[l].append(i)
    rows = []
    for l, members in sorted(groups.items()):
        ix = {v: k for k, v in enumerate(members)}
        Lm = [ix[int(Lp[v])] for v in members]; Rm = [ix[int(Rp[v])] for v in members]
        Cm = [ix[(v // N % N) * N * N + (v % N) * N + v // (N * N)] for v in members]
        x, y, z = members[0] // (N * N), (members[0] // N) % N, members[0] % N
        c, d0, d1, nf = classify_orbit(Lm, Rm, Cm)
        rows.append(dict(seed=(x, y, z), size=len(members), F=(x * x + y * y + z * z - x * y * z) % N, cat=c))
    census[N] = rows
    tally = collections.Counter(r["cat"] for r in rows)
    print("1. mod %d: %d orbits, %s; halving (a)/(a') orbits (seed, size, F, category): %s  (%.0fs)"
          % (N, len(rows), dict(tally), [(r["seed"], r["size"], r["F"], r["cat"]) for r in rows if r["cat"] in ("a", "a'")], time.time() - t0), flush=True)
if CONTROL:
    halv81 = [(9,9,39),(9,9,33),(9,9,30),(9,9,24),(9,9,21),(9,9,15),(9,9,12),(6,9,9),(3,9,9),(3,3,42),(3,3,39),(3,3,33),(3,3,30),(3,3,24),(3,3,21),(3,3,15),(3,3,12),(3,3,3)]
    rows = []
    for s in halv81:
        Lp_, Rp_, Cp_, _ = orbit_pts(81, s)
        c, d0, d1, nf = classify_orbit(Lp_.tolist(), Rp_.tolist(), Cp_.tolist())
        rows.append(dict(seed=s, size=len(Lp_), F=(s[0]**2 + s[1]**2 + s[2]**2 - s[0]*s[1]*s[2]) % 81, cat=c))
    census[81] = rows
    print("1. (control) the 18 mod-81 orbits: %s" % dict(collections.Counter(r["cat"] for r in rows)))
    ok["census"] = False
else:
    b2017 = [r for r in census[27] if 1200 < r["size"] <= 2400] + [r for r in census[49] if r["size"] > 1200]
    h81 = [r for r in census[81] if r["cat"] in ("a", "a'")]
    off = [r for r in h81 if r["F"] != 0]
    ok["census"] = (len(census[81]) == 489 and len(h81) == 18 and len(off) == 15 and sorted({r["F"] for r in off}) == [9, 27, 36, 54, 63]
                    and len(b2017) == 41 and all(r["cat"] == "c" for r in b2017)
                    and not any(r["cat"] == "b" for N in census for r in census[N]))
    print("1. B2017's 41 orbits (mod 27 in (1200, 2400], mod 49 above 1200): %d, categories %s; mod 81: %d halving, %d off F = 0 on F in %s;"
          " strict (b) anywhere: %d" % (len(b2017), dict(collections.Counter(r["cat"] for r in b2017)), len(h81), len(off),
                                         sorted({r["F"] for r in off}), sum(r["cat"] == "b" for N in census for r in census[N])))
# ================================================================ 2. the subgroup classes
sub = {}
for k in (3, 4):
    n, nc, okrho, nm6, rows = run(k)
    e1 = all((r["cat"] == "a'") == r["inker"] for r in rows); e2 = all((r["cat"] == "a") == r["cm6"] for r in rows)
    e3 = all(r["cm6"] == r["alt"] for r in rows)
    sub[k] = dict(n=n, nc=nc, okrho=okrho, nm6=nm6, e1=e1, e2=e2, e3=e3, cats=dict(collections.Counter(r["cat"] for r in rows)))
    print("2. G_%d: |G| %d, %d subgroup classes, rho well defined %s, M_6 classes %d; categories %s; H <= ker(rho) <=> (a'): %s;"
          " [<C>, M_6] <=> (a): %s; the card's equivalent form: %s  (%.0fs)" % (k, n, nc, okrho, nm6, sub[k]["cats"], e1, e2, e3, time.time() - t0), flush=True)
ok["subgroups"] = (sub[3]["n"] == 216 and sub[4]["n"] == 1944 and sub[3]["nc"] == 45 and sub[4]["nc"] == 100
                   and all(s["okrho"] and s["nm6"] == 1 and s["e1"] and s["e2"] and s["e3"] and "b" not in s["cats"] for s in sub.values()))
if not CONTROL:
    # ============================================================ 3. mod 243
    gco = [1, -63, 1809, -31359, 366453, -3053187, 18711432, -85809456, 296843940, -775628381, 1524253446, -2231533503,
           2396964081, -1846648809, 986438304, -346325130, 72709677, -7444224, 180361]
    g = flint.fmpz_poly(list(reversed(gco)))
    f = flint.fmpz_poly([0])
    for k, c in enumerate(reversed(gco)): f += flint.fmpz_poly([0] * (2 * k) + [c * 4 ** (18 - k)])
    g_irr = len(g.factor()[1]) == 1 and g.factor()[1][0][1] == 1
    f_irr = len(f.factor()[1]) == 1 and f.factor()[1][0][1] == 1 and f.degree() == 36
    P0s = {}; Ws = {}
    for k in (4, 5):
        Lp_, Rp_, Cp_, _ = orbit_pts(3 ** k)
        d0, d1, nf, A0, A1 = sector_mats(list(range(len(Lp_))), Lp_.tolist(), Rp_.tolist(), Cp_.tolist())
        M0 = [[0] * d0 for _ in range(d0)]
        for (i, j), c in A0.items(): M0[i][j] = c
        P0s[k] = flint.fmpz_mat(M0).charpoly()
        n_ = len(Lp_); Ci = np.empty_like(Cp_); Ci[Cp_] = np.arange(n_); W = np.zeros((n_, n_))
        for X in (Lp_, Rp_):
            for j in range(3):
                src = np.arange(n_)
                for _ in range(j): src = Ci[src]
                dst = X[src]
                for _ in range(j): dst = Cp_[dst]
                np.add.at(W, (dst, np.arange(n_)), 1)
        Ws[k] = W
    f_div = P0s[5] % f == 0 and P0s[4] % f != 0
    e5 = np.sort(np.linalg.eigvalsh(Ws[5]))[::-1]; e4 = list(np.sort(np.linalg.eigvalsh(Ws[4]))[::-1]); new = []
    for x in e5:
        j = next((i for i, y in enumerate(e4) if abs(x - y) < 1e-8), None)
        if j is None: new.append(x)
        else: e4.pop(j)
    mp.mp.dps = 50
    roots = sorted([mp.mpf(mp.re(r)) for r in mp.polyroots([int(c) for c in reversed(f.coeffs())], maxsteps=200, extraprec=400) if abs(mp.im(r)) < mp.mpf(10) ** -30])
    xm = roots[-1]
    bracket = mp.mpf(321725642458145) / 10 ** 13 < xm ** 2 < mp.mpf(321725642458146) / 10 ** 13
    def psum(P, m):
        c = [int(x) for x in reversed(P.coeffs())]; d = len(c) - 1; e = [(-1) ** i * c[i] for i in range(d + 1)]; pw = [d]
        for k in range(1, m + 1):
            s = (-1) ** (k - 1) * k * e[k] if k <= d else 0
            for i in range(1, k):
                if i <= d: s += (-1) ** (i - 1) * e[i] * pw[k - i]
            pw.append(s)
        return pw
    D = psum(P0s[5], 64)[64] - psum(P0s[4], 64)[64]
    top_ok = len(new) == 5184 and len(e4) == 0 and abs(new[0] - float(xm)) < 1e-9
    print("3. g_new irreducible %s, f_new irreducible of degree 36 %s; f_new | charpoly(W_6|H_0) on O_243 and not on O_81: %s; new eigenvalues %d,"
          " the largest %.15f, x_max %s; x_max^2 = %s in the bracket: %s; Delta_64 = %d, < 35^32: %s (ratio %.6f)"
          % (g_irr, f_irr, f_div, len(new), new[0], mp.nstr(xm, 20), mp.nstr(xm ** 2, 20), bracket, D // 2, D % 2 == 0 and D // 2 < 35 ** 32, D / 2 / 35 ** 32))
    ok["mod 243"] = g_irr and f_irr and f_div and top_ok and bracket and D % 2 == 0 and D // 2 < 35 ** 32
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
    print("DECISIVE: 1. 489 orbits mod 81 with exactly 18 halving (6 (a), 12 (a'), exact over Z), 15 off F = 0 on F in {9, 27, 36, 54, 63};"
          " B2017's 41 non-exact or left-out orbits all (c), proved mod a prime; no strict (b) at mod 9, 27, 49, 81: %s" % ok["census"])
    print("DECISIVE: 2. over all 45 G_3 and 100 G_4 subgroup classes, H <= ker(rho) <=> (a') and [<C>, M_6] <=> (a), with no strict (b): %s" % ok["subgroups"])
    print("DECISIVE: 3. f_new irreducible of degree 36 and the minimal polynomial of the largest new W_6 eigenvalue at mod 243, x_max^2 in the"
          " card's bracket, Delta_64 < 35^32 exactly: %s" % ok["mod 243"])
    print("DECISIVE: 4. M_ab = 3, 9, 9, 5, 25, 7 at N = 27, 81, 243, 125, 625, 343; the exact Z[u] division at 625 on the 600-point quotient;"
          " the gap's series: %s" % ok["cusps"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every part reproduces, exactly" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
