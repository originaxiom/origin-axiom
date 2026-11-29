#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0055. Part 1: the 3-adic orbits of (3,3,3) mod 27, 81, 243, their groups G_k = <L, R>, the stabilisers
H_k, K_p at mod 243, and the native bundles Ind_{H_k}^{G_k}(psi) built from coset representatives t_v exactly as the card defines them,
g(e_v) = psi(t_{g v}^-1 g t_v) e_{g v}; the spectra of W_6 on their C-sectors, q = 0 halved. Part 2: the 5-adic cusp cover
O_3125 -> O_625 -> O_125 in scaled coordinates from (0, 1, 7), its Deck groups, the six order-5 subgroups and the 16-step column-sum
l^1 norms of 5 (W_+ Pi_line)^16 on the quotients; the Hensel sheet counts for p = 5, 7, 11 and the p = 2, 3 counts. numpy, scipy,
sympy, the standard library.

    python3 relays/claims/banking/code/sm2_Q0055_markers.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0055_markers.py --control  # K_p's character conjugated (m -> -m) and Pi_line replaced by
                                                                       # the identity: the ordered quotients and the norm bound must fail
"""
import cmath, math, sys
from collections import Counter
from fractions import Fraction as Fr
import numpy as np
import scipy.sparse as sps
from sympy.combinatorics import Permutation, PermutationGroup
CONTROL = "--control" in sys.argv
W3 = cmath.exp(2j * math.pi / 3)
ok = {}

def setup(N):
    f = {"L": lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), "R": lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
         "Li": lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), "Ri": lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]),
         "C": lambda v: (v[1], v[2], v[0]), "tau": lambda v: (v[1], v[0], v[2])}
    O = {(3, 3, 3)}; st = [(3, 3, 3)]
    while st:
        v = st.pop()
        for k in ("L", "R", "Li", "Ri"):
            u = f[k](v)
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}
    P = {k: np.array([ix[g(v)] for v in O], dtype=np.int32) for k, g in f.items() if all(g(v) in ix for v in O[:50]) and
         all(g(v) in ix for v in O)}
    return O, ix, P

def inv(p):
    q = np.empty_like(p); q[p] = np.arange(len(p), dtype=p.dtype); return q

def cosets(P, n, b):
    """t_v with t_v(b) = v, by breadth-first search over L, R and their inverses"""
    T = {b: np.arange(n, dtype=np.int32)}; order = [b]; k = 0
    while k < len(order):
        v = order[k]; k += 1
        for g in ("L", "R", "Li", "Ri"):
            u = int(P[g][v])
            if u not in T: T[u] = P[g][T[v]]; order.append(u)
    return T

res = {}
for k, N in ((3, 27), (4, 81), (5, 243)):
    O, ix, P = setup(N); n = len(O); b = ix[(3, 3, 3)]
    G = PermutationGroup([Permutation(P["L"].tolist()), Permutation(P["R"].tolist())])
    GC = PermutationGroup([Permutation(P["L"].tolist()), Permutation(P["R"].tolist()), Permutation(P["C"].tolist())])
    res[k] = dict(n=n, G=G.order(), C_in=G.order() == GC.order(), H=G.order() // n)
    print("   k = %d: |O| = %d, |G_k| = %d, C in <L, R>: %s, |H_k| = %d" % (k, n, res[k]["G"], res[k]["C_in"], res[k]["H"]))
    res[k].update(O=O, ix=ix, P=P, b=b)
print("DECISIVE: |O_{3^k}| = %s, |G_k| = %s, |H_k| = %s for k = 3, 4, 5; C in <L, R> at each: %s"
      % ([res[k]["n"] for k in (3, 4, 5)], [res[k]["G"] for k in (3, 4, 5)], [res[k]["H"] for k in (3, 4, 5)],
         all(res[k]["C_in"] for k in (3, 4, 5))))
ok["groups"] = ([res[k]["n"] for k in (3, 4, 5)] == [72, 648, 5832] and [res[k]["G"] for k in (3, 4, 5)] == [216, 1944, 52488]
                and [res[k]["H"] for k in (3, 4, 5)] == [3, 3, 9] and all(res[k]["C_in"] for k in (3, 4, 5)))

def stabiliser(r):
    """H_k from the Schreier elements t_{g v}^-1 g t_v, closed under composition; each element as a full permutation"""
    P, n, b = r["P"], r["n"], r["b"]
    T = cosets(P, n, b); Ti = {v: inv(t) for v, t in T.items()}
    els = {np.arange(n, dtype=np.int32).tobytes(): np.arange(n, dtype=np.int32)}
    rng = list(T)
    for v in rng:
        for g in ("L", "R", "C"):
            u = int(P[g][v]); c = Ti[u][P[g][T[v]]]
            els.setdefault(c.tobytes(), c)
    while True:
        new = {}
        for a in list(els.values()):
            for c in list(els.values()):
                d = a[c]
                if d.tobytes() not in els: new[d.tobytes()] = d
        if not new: break
        els.update(new)
    return T, Ti, list(els.values())

def bundle_spectra(r, label, Hels, T, Ti):
    """for each character psi of H (given as label: element bytes -> character value), the W_6 spectra of the three C-sectors"""
    P, n = r["P"], r["n"]
    X = P["C"][P["L"][inv(P["C"])]]; Xi = inv(X)
    gens = [P["L"], P["R"], P["Li"], P["Ri"], X, Xi]
    probe = np.arange(0, n, max(1, n // 60))[:60]
    key = {tuple(h[probe]): h.tobytes() for h in Hels}
    assert len(key) == len(Hels)
    def cocycle(g):
        rows, phase = np.empty(n, dtype=np.int64), []
        for v in range(n):
            u = int(g[v]); c = Ti[u][g[T[v][probe]]]
            rows[v] = u; phase.append(key[tuple(c)])
        return rows, phase
    cg = [cocycle(g) for g in gens]; cC = cocycle(P["C"])
    out = {}
    for name, psi in label.items():
        W = sum(sps.csc_matrix((np.array([psi[ph] for ph in phase]), (rows, np.arange(n))), shape=(n, n)) for rows, phase in cg)
        Cm = sps.csc_matrix((np.array([psi[ph] for ph in cC[1]]), (cC[0], np.arange(n))), shape=(n, n))
        C2 = Cm @ Cm
        sec = {}
        for q in range(3):
            Pq = (sps.identity(n, dtype=complex, format="csc") + W3 ** (-q) * Cm + W3 ** (-2 * q) * C2) / 3
            # a basis of the image: the columns P_q e_v for one v in each C-orbit, orthonormalised within the orbit
            seen = set(); cols = []
            for v in range(n):
                if v in seen: continue
                orbit = {v, int(P["C"][v]), int(P["C"][P["C"][v]])}; seen |= orbit
                col = Pq[:, v].toarray().ravel()
                if np.linalg.norm(col) > 1e-9: cols.append(col / np.linalg.norm(col))
            Q = sps.csc_matrix(np.array(cols).T)
            H = (Q.conj().T @ W @ Q).toarray()
            ev = np.linalg.eigvalsh((H + H.conj().T) / 2)
            sec[q] = ev / 2 if q == 0 else ev
        out[name] = sec
    return out

def r6(x): return round(float(x), 6) + 0.0
def quotients(sec):
    ms = [Counter(r6(x) for x in sec[q]) for q in range(3)]
    core = ms[0] & ms[1] & ms[2]
    return sum(core.values()), [sorted((ms[q] - core).elements()) for q in range(3)], [len(sec[q]) for q in range(3)]
s3, s6 = math.sqrt(3), math.sqrt(6)
M0 = sorted(r6(t) for t in (0, s3, -s3, s6, -s6, s6, -s6)); Mp = sorted(r6(t) for t in (0, 0, s6, -s6)); Mm = sorted(r6(t) for t in (s3, s3, -s3, -s3))
X9 = sorted(r6(t) for t in (0, 3, -3))

# k = 3, 4: H = <C>, psi_j(C^a) = w^(ja)
for k in (3, 4):
    r = res[k]; T, Ti, Hels = stabiliser(r)
    Cb = r["P"]["C"]; a_of = {np.arange(r["n"], dtype=np.int32).tobytes(): 0, Cb.tobytes(): 1, Cb[Cb].tobytes(): 2}
    label = {j: {h: W3 ** (j * a_of[h]) for h in a_of} for j in range(3)}
    sp_ = bundle_spectra(r, label, [np.frombuffer(h, dtype=np.int32) for h in a_of], T, Ti)
    qs = {j: quotients(sp_[j]) for j in range(3)}
    print("DECISIVE: k = %d, Ind_<C>(psi_j): exceptional modes by sector %s" % (k, {j: qs[j][1] for j in range(3)}))
    ok["k%d" % k] = len(Hels) == 3 and all(qs[j][1][j] == X9 and all(not qs[j][1][q] for q in range(3) if q != j) for j in range(3))

# k = 5
r = res[5]; n = r["n"]; P = r["P"]; O = r["O"]; ix = r["ix"]
T, Ti, Hels = stabiliser(r)
O81 = {v: i for i, v in enumerate(sorted({tuple(t % 81 for t in v) for v in O}))}
redix = np.array([O81[tuple(t % 81 for t in v)] for v in O])
kern = [h for h in Hels if np.array_equal(redix[h], redix)]
pt, img = ix[(3, 3, 6)], ix[(165, 84, 6)]
Kp = [h for h in kern if h[pt] == img]
Kp = Kp[0] if Kp else None
Cb = P["C"]; e = np.arange(n, dtype=np.int32)
tau_ok = "tau" in P
if Kp is not None and tau_ok:
    tau = P["tau"]
    tCt = tau[Cb[tau]]; tKt = tau[Kp[tau]]
    rel = (np.array_equal(tCt, inv(Cb)), np.array_equal(tKt, inv(Kp)))
else:
    rel = (None, None)
fixK = int((Kp == e).sum()) if Kp is not None else -1
print("DECISIVE: k = 5: |H_5| = %d, |ker(G_5 -> G_4) cap H_5| = %d, K_p(3,3,6) = (165,84,6) found: %s, K_p^-1(3,3,6) = %s, K_p fixes %d "
      "points, tau C tau = C^-1 and tau K_p tau = K_p^-1: %s"
      % (len(Hels), len(kern), Kp is not None, O[int(inv(Kp)[pt])] if Kp is not None else None, fixK, rel))
ok["Kp"] = len(Hels) == 9 and len(kern) == 3 and Kp is not None and O[int(inv(Kp)[pt])] == (84, 165, 6) and fixK == 972 and rel == (True, True)
# H_5 = <C> x <K_p>: label each element C^a K_p^b
ab = {}
for a in range(3):
    for bb in range(3):
        g = e.copy()
        for _ in range(a): g = Cb[g]
        for _ in range(bb): g = Kp[g]
        ab[g.tobytes()] = (a, bb)
ok["Kp"] &= len(ab) == 9 and set(ab) == {h.tobytes() for h in Hels}
sgn = -1 if CONTROL else 1
label = {(j, m): {h: W3 ** (j * ab[h][0] + sgn * m * ab[h][1]) for h in ab} for j in range(3) for m in range(3)}
sp5 = bundle_spectra(r, label, Hels, T, Ti)
good = True
for j in range(3):
    for m in range(3):
        core, exc, dims = quotients(sp5[(j, m)])
        if m == 0:
            want = [X9 if q == j else [] for q in range(3)]
        else:
            want = [None] * 3; want[j] = M0; want[(j + m) % 3] = Mp; want[(j - m) % 3] = Mm
        hit = exc == want and (m == 0 or core == 1939)
        good &= hit
        print("DECISIVE: k = 5, B_{%d,%d}: sector dims %s, core %d, exceptional modes by sector %s, as the card orders them: %s"
              % (j, m, dims, core, exc, hit))
ok["curved"] = good

# ---------- part 2
p = 5

def orbit(M, seed=(0, 1, 7)):
    Ls = lambda v: (v[0], v[2], (p * v[0] * v[2] - v[1]) % M); Rs = lambda v: (v[2], v[1], (p * v[1] * v[2] - v[0]) % M)
    O = {seed}; st = [seed]
    while st:
        v = st.pop()
        for f in (Ls, Rs):
            u = f(v)
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}
    return O, ix, np.array([ix[Ls(v)] for v in O]), np.array([ix[Rs(v)] for v in O])

O5, ix5, L5, R5 = orbit(625); O4, ix4, _, _ = orbit(125); O3, ix3, _, _ = orbit(25)
n = len(O5)
to4 = np.array([ix4[tuple(t % 125 for t in v)] for v in O5]); to3 = np.array([ix3[tuple(t % 25 for t in v)] for v in O5])
print("   |O_3125| = %d, |O_625| = %d, |O_125| = %d" % (n, len(O4), len(O3)))

# a breadth-first tree from the base point, by levels
base = ix5[(0, 1, 7)]
depth = -np.ones(n, dtype=np.int64); parent = np.zeros(n, dtype=np.int64); via = np.zeros(n, dtype=np.int64)
depth[base] = 0; frontier = np.array([base]); d = 0; levels = []
while len(frontier):
    nxt = []
    for gi, Pg in enumerate((L5, R5)):
        ch = Pg[frontier]; new = depth[ch] < 0
        ch, par = ch[new], frontier[new]
        ch, first = np.unique(ch, return_index=True); par = par[first]
        keep = depth[ch] < 0
        ch, par = ch[keep], par[keep]
        depth[ch] = d + 1; parent[ch] = par; via[ch] = gi
        if len(ch): levels.append((gi, ch, par)); nxt.append(ch)
    frontier = np.concatenate(nxt) if nxt else np.array([], dtype=np.int64); d += 1

def deck_from(target):
    phi = -np.ones(n, dtype=np.int64); phi[base] = target
    for gi, ch, par in levels:
        phi[ch] = (L5, R5)[gi][phi[par]]
    if (phi < 0).any() or len(np.unique(phi)) != n: return None
    if not (np.array_equal(phi[L5], L5[phi]) and np.array_equal(phi[R5], R5[phi])): return None
    return phi
fib4 = np.nonzero(to4 == to4[base])[0]; fib3 = np.nonzero(to3 == to3[base])[0]
deck4 = [phi for t in fib4 if (phi := deck_from(t)) is not None]
deck3 = [phi for t in fib3 if (phi := deck_from(t)) is not None]
covers4 = all(np.array_equal(to4[phi], to4) for phi in deck4)
print("DECISIVE: |Deck(O_3125/O_625)| = %d of a fibre of %d (regular: %s), |Deck(O_3125/O_125)| = %d of a fibre of %d"
      % (len(deck4), len(fib4), len(deck4) == len(fib4), len(deck3), len(fib3)))
ok["deck"] = len(deck4) == 25 and len(fib4) == 25 and covers4 and len(deck3) == 125 and len(fib3) == 625

# the six order-5 subgroups
e = np.arange(n)
orders = []
subs = {}
for phi in deck4:
    if np.array_equal(phi, e): continue
    els = [e]; g = phi.copy()
    while not np.array_equal(g, e): els.append(g); g = phi[g]
    orders.append(len(els))
    key = tuple(sorted(int(h[0]) for h in els))
    subs[key] = els
print("   element orders in Deck(O_3125/O_625): %s; order-5 subgroups: %d" % (sorted(set(orders)), len(subs)))
ok["deck"] &= set(orders) == {5} and len(subs) == 6

def norm16(els):
    cls = np.min(np.stack([h for h in els]), axis=0)          # class of v under the subgroup: the least point of its orbit
    reps, cid = np.unique(cls, return_inverse=True)
    m = len(reps)
    Lq = cid[L5[reps]]; Rq = cid[R5[reps]]
    fq = to4[reps]                                            # the O_625 point under each class: fibres of 5
    Li, Ri = np.empty(m, dtype=np.int64), np.empty(m, dtype=np.int64); Li[Lq] = np.arange(m); Ri[Rq] = np.arange(m)
    order = np.argsort(fq, kind="stable"); fsize = np.bincount(fq)
    best = 0
    for s in range(0, m, 1000):
        cols = np.arange(s, min(m, s + 1000))
        V = np.zeros((m, len(cols)), dtype=np.int64)
        if CONTROL:
            V[cols, np.arange(len(cols))] = 5
        else:
            V[cols, np.arange(len(cols))] = 5
            V -= (fq[:, None] == fq[cols][None, :]).astype(np.int64)        # 5 Pi_line e_c = 5 e_c - (fibre of c)
        for _ in range(16):
            V = V[Li] + V[Ri]                                                # (W_+ V)[w] = V[L^-1 w] + V[R^-1 w]
        best = max(best, int(np.abs(V).sum(axis=0).max()))
    return m, set(fsize.tolist()), best
norms = []
for key, els in subs.items():
    m, fs, b = norm16(els); norms.append(b)
    print("   subgroup through %s: quotient %d states, fibres over O_625 of %s, max column l^1 norm of 5 (W_+ Pi)^16 = %d" % (key[:2], m, fs, b))
norms.sort()
bound = 5 * Fr(197, 100) ** 16
print("DECISIVE: sorted 16-step norms %s; all below 5 (197/100)^16 = %.1f: %s; below 5 (1989420/10^6)^16: %s"
      % (norms, float(bound), all(x < bound for x in norms), all(x < 5 * Fr(1989420, 10 ** 6) ** 16 for x in norms)))
ok["norms"] = norms == [43376, 46256, 46256, 51104, 51104, 238456] and all(x < bound for x in norms)

# Hensel sheets: base points mod p^(k-2) on the zero sheet, their lifts mod p^(k-1), counted by sheet eta
def sheets(q, k):
    Mb, M = q ** (k - 2), q ** (k - 1)
    rng = np.arange(Mb)
    a, b, c = [t.ravel() for t in np.meshgrid(rng, rng, rng, indexing="ij")]
    prim = (a % q != 0) | (b % q != 0) | (c % q != 0)
    F = a * a + b * b + c * c - (q * a * b * c if k > 2 else 0)
    basemask = prim & (F % Mb == 0)
    A, B_, Cc = a[basemask], b[basemask], c[basemask]
    counts = np.zeros((len(A), q), dtype=np.int64)
    for i in range(q):
        for j in range(q):
            for l in range(q):
                x, y, z = A + Mb * i, B_ + Mb * j, Cc + Mb * l
                Fl = (x * x + y * y + z * z - q * x * y * z) % M
                eta = Fl // Mb
                np.add.at(counts, (np.arange(len(A)), eta), 1)
    return len(A), set(counts.ravel().tolist())
def SFp(q):
    r = np.arange(q); a, b, c = [t.ravel() for t in np.meshgrid(r, r, r, indexing="ij")]
    return int((((a * a + b * b + c * c) % q == 0) & ((a > 0) | (b > 0) | (c > 0))).sum())
hen = {}
for q in (5, 7, 11):
    s = SFp(q); base3, f3 = sheets(q, 3)
    S03 = base3 * q * q if f3 == {q * q} else None
    hen[q] = (s, S03, f3)
    if q in (5, 7):
        base4, f4 = sheets(q, 4); hen[q] += (base4, f4)
print("DECISIVE: Hensel: (|S(F_p)|, |S_0(Z/p^3)|) = %s; lift counts per base point and sheet (k = 3; k = 4 for p = 5, 7): %s"
      % ([[hen[q][0], hen[q][1]] for q in (5, 7, 11)], {q: hen[q][2:] for q in hen}))
r4 = np.arange(4); a, b, c = [t.ravel() for t in np.meshgrid(r4, r4, r4, indexing="ij")]
p2 = int((((a * a + b * b + c * c - 2 * a * b * c) % 4 == 0) & ((a % 2) | (b % 2) | (c % 2)).astype(bool)).sum())
r3 = np.arange(3); a, b, c = [t.ravel() for t in np.meshgrid(r3, r3, r3, indexing="ij")]
p3 = int((((a * a + b * b + c * c) % 3 == 0) & ((a > 0) | (b > 0) | (c > 0))).sum())
print("DECISIVE: primitive mod-4 lifts at p = 2: %d; primitive mod-3 roots at p = 3: %d" % (p2, p3))
ok["hensel"] = ([[hen[q][0], hen[q][1]] for q in (5, 7, 11)] == [[24, 600], [48, 2352], [120, 14520]]
                and all(hen[q][2] == {q * q} for q in hen) and all(hen[q][4] == {q * q} for q in (5, 7)) and [p2, p3] == [0, 8])
print("NOT COMPUTED: the A_243 Clifford decomposition (17 C-free and 3 C-fixed orbits, 5616 dimensions, the K_27 block [26, 23, 23] with core 19), the all-k and all-p proofs (only the instances above)")
print("RESULT: %s" % ", ".join("%s %s" % (k, "holds" if v else "fails") for k, v in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
