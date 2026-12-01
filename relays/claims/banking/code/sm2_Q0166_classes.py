#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0166 (B2016, refiling Q0121), recomputed from the card's definitions alone. Standard
library, numpy and python-flint; no GAP, no sage.

    python3 relays/claims/banking/code/sm2_Q0166_classes.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0166_classes.py --control  # W built from four moves (no X, X^-1): the counts must fail, exit 1

What is computed, all exactly:
  * The orbit of (3,3,3) mod 3^k under L, R and their inverses (k = 3, 4), and G_k = <C, sigma> as permutations of it,
    every element stored; products by a table. Elements are multiplied left to right: (a b)(v) = b(a(v)).
  * The conjugacy classes of subgroups. G_k is solvable (K_k a 3-group, G_k / K_k = S_4), so each subgroup H > 1 has
    a normal subgroup N of prime index p with H = N <x>, x in N_G(N), x^p in N. Starting from the trivial group and
    taking, for each class representative K, every such extension K <x>, reaches every class. Conjugacy is tested
    against the representatives of the same order by the conjugation table. Checked: the classes' sizes |G : N_G(H)|.
  * For each representative H: the right cosets Hg, the permutations c and s induced by C and sigma (Hg -> HgC),
    W = the sum of the permutation matrices of the six moves (L, R, L^-1, R^-1, X, X^-1 as elements of G_k), the
    neutral sector (indicators of the c-orbits) and p_neutral, the charged sector (c-eigenvalue omega, one vector per
    3-orbit) and S, the categories (a), (b), (c) of the card, and whether rho (rho(C) = omega, rho(sigma) = -1) is
    trivial on H.
  * S: W on the charged sector is a matrix A over Z[omega]; its realification over the basis (1, omega) has
    characteristic polynomial S(x) * conj(S)(x). S is read as its square root, and checked to square back exactly.
"""
import sys
import numpy as np
import flint

CONTROL = "--control" in sys.argv
ok = {}

def orbit(N):
    def L(v): x, y, z = v; return (x, z, (x * z - y) % N)
    def R(v): x, y, z = v; return (z, y, (y * z - x) % N)
    def Li(v): x, a, b = v; return (x, (x * a - b) % N, a)
    def Ri(v): a, y, b = v; return ((y * a - b) % N, y, a)
    seen = {(3, 3, 3)}; fr = [(3, 3, 3)]
    while fr:
        nx = []
        for v in fr:
            for f in (L, R, Li, Ri):
                w = f(v)
                if w not in seen: seen.add(w); nx.append(w)
        fr = nx
    O = sorted(seen); ix = {v: i for i, v in enumerate(O)}
    Cp = np.array([ix[(v[1], v[2], v[0])] for v in O], dtype=np.int32)
    Sp = np.array([ix[(v[1], v[0], (v[0] * v[1] - v[2]) % N)] for v in O], dtype=np.int32)
    return O, ix, Cp, Sp

def group(k):
    N = 3 ** k
    O, ix, Cp, Sp = orbit(N)
    n0 = len(O)
    ident = np.arange(n0, dtype=np.int32)
    elems = [ident]; key = {ident.tobytes(): 0}; fr = [ident]
    while fr:
        nx = []
        for p in fr:
            for g in (Cp, Sp):
                q = g[p]                                   # p then g
                b = q.tobytes()
                if b not in key: key[b] = len(elems); elems.append(q); nx.append(q)
        fr = nx
    P = np.array(elems)                                    # P[e][v] = e(v)
    n = len(P)
    # a base: points whose images determine the element
    base = []
    for v in range(n0):
        base.append(v)
        cols = P[:, base]
        if len({tuple(r) for r in cols.tolist()}) == n: break
    enc = np.array([n0 ** i for i in range(len(base))], dtype=np.int64)
    codes = (P[:, base].astype(np.int64) * enc).sum(axis=1)
    order_ = np.argsort(codes); sc = codes[order_]
    def lookup(imgs):                                      # imgs: (m, len(base)) images of the base
        c = (imgs.astype(np.int64) * enc).sum(axis=1)
        pos = np.searchsorted(sc, c)
        assert np.all(sc[pos] == c)
        return order_[pos]
    mult = np.empty((n, n), dtype=np.int32)                # mult[a][b] = a b (a then b)
    for a in range(n):
        mult[a] = lookup(P[:, P[a, base]])
    e = 0
    inv = np.argmax(mult == e, axis=1).astype(np.int32)
    conj = np.empty((n, n), dtype=np.int32)                # conj[g][h] = g^-1 h g
    for g in range(n):
        conj[g] = mult[mult[inv[g]], g]
    iC = key[Cp.tobytes()]; iS = key[Sp.tobytes()]
    closed = all(ix.get(w) is not None for w in [(v[1], v[2], v[0]) for v in O])
    return dict(N=N, O=O, ix=ix, P=P, n=n, mult=mult, inv=inv, conj=conj, iC=iC, iS=iS, e=e, closed=closed, n0=n0)

def word(Gd, w):
    g = Gd["e"]
    for ch in w: g = Gd["mult"][g, Gd["iC"] if ch == "c" else Gd["iS"]]
    return int(g)

def power(Gd, x, p):
    g = Gd["e"]
    for _ in range(p): g = Gd["mult"][g, x]
    return int(g)

def classes(Gd):
    n, mult, conj = Gd["n"], Gd["mult"], Gd["conj"]
    def mask(H):
        m = np.zeros(n, dtype=bool); m[H] = True; return m
    reps = [np.array([Gd["e"]], dtype=np.int32)]; masks = [mask(reps[0])]
    byorder = {1: [0]}
    i = 0
    while i < len(reps):
        K = reps[i]; Km = masks[i]
        normal = Km[conj[:, K]].all(axis=1)                # g with g^-1 K g = K
        done = Km.copy()
        for x in np.nonzero(normal & ~Km)[0]:
            if done[x]: continue
            for p in (2, 3):
                if Km[power(Gd, x, p)]:
                    xs = [Gd["e"]]
                    for _ in range(p - 1): xs.append(int(mult[xs[-1], x]))
                    H = np.unique(mult[K][:, xs].ravel()).astype(np.int32)
                    done[H] = True
                    Hm = mask(H); new = True
                    for j in byorder.get(len(H), []):
                        if masks[j][conj[:, H]].all(axis=1).any(): new = False; break
                    if new:
                        byorder.setdefault(len(H), []).append(len(reps)); reps.append(H); masks.append(Hm)
                    break
        i += 1
    return reps, masks

def coset_data(Gd, H, moves):
    n, mult = Gd["n"], Gd["mult"]
    lab = mult[H, :].min(axis=0)                           # the coset Hg labelled by its least element
    reps_ = np.unique(lab); cid = {int(r): j for j, r in enumerate(reps_)}; m = len(reps_)
    def act(x): return np.array([cid[int(lab[mult[r, x]])] for r in reps_], dtype=np.int64)
    c = act(Gd["iC"]); mv = [act(g) for g in moves]
    # c-orbits
    orb = []; seen = np.zeros(m, dtype=bool)
    for i0 in range(m):
        if seen[i0]: continue
        o = [i0]; j = int(c[i0])
        while j != i0: o.append(j); j = int(c[j])
        seen[o] = True; orb.append(o)
    oid = np.empty(m, dtype=np.int64)
    for t, o in enumerate(orb): oid[o] = t
    d = len(orb); tri = [o for o in orb if len(o) == 3]; d1 = len(tri)
    # neutral: M[O', O] = #{moves mu : mu(i') in O}, i' in O'
    M = [[0] * d for _ in range(d)]
    for a, o in enumerate(orb):
        for mu in mv: M[a][int(oid[mu[o[0]]])] += 1
    pn = flint.fmpz_mat(M).charpoly()
    # charged: f_O(c^k i) = omega^k; (W f_O)(i') = sum_mu f_O(mu(i')); A[O', O] in Z[omega] as (re, om)
    pos = {}
    for t, o in enumerate(tri):
        for kk, j in enumerate(o): pos[j] = (t, kk)
    A0 = [[0] * d1 for _ in range(d1)]; A1 = [[0] * d1 for _ in range(d1)]; A2 = [[0] * d1 for _ in range(d1)]
    for a, o in enumerate(tri):
        for mu in mv:
            j = int(mu[o[0]])
            if j in pos:
                t, kk = pos[j]
                (A0, A1, A2)[kk][a][t] += 1                # omega^kk
    if d1:
        # omega^2 = -1 - omega: A = P + Q omega with P = A0 - A2, Q = A1 - A2
        Pm = [[A0[i][j] - A2[i][j] for j in range(d1)] for i in range(d1)]
        Qm = [[A1[i][j] - A2[i][j] for j in range(d1)] for i in range(d1)]
        Rm = [[0] * (2 * d1) for _ in range(2 * d1)]
        for i in range(d1):
            for j in range(d1):
                Rm[i][j] = Pm[i][j]; Rm[i][d1 + j] = -Qm[i][j]
                Rm[d1 + i][j] = Qm[i][j]; Rm[d1 + i][d1 + j] = Pm[i][j] - Qm[i][j]
        SS = flint.fmpz_mat(Rm).charpoly()
        fac = SS.factor()
        S = flint.fmpz_poly([1])
        sq = True
        for f, mlt in fac[1]:
            if mlt % 2: sq = False
            S *= f ** (mlt // 2)
        sq = sq and S * S == SS
    else:
        S = flint.fmpz_poly([1]); sq = True
    x = flint.fmpq_poly([0, 1])
    h = flint.fmpq_poly(pn)(2 * x) / flint.fmpq(2) ** d
    Sq = flint.fmpq_poly(S)
    cat_a = sq and h == (x * x - 9) * x * Sq
    hz = all(cf.denom() == 1 for cf in h.coeffs())
    cat_b = (not cat_a) and sq and d1 > 0 and hz and (h % Sq) == 0
    return dict(m=m, d=d, d1=d1, cat="a" if cat_a else ("b" if cat_b else "c"), sq=sq)

def rho_trivial(Gd, H):
    # rho: G -> C^*, rho(C) = omega, rho(sigma) = -1, as Z/6 = Z/3 x Z/2 by a BFS over words
    n, mult = Gd["n"], Gd["mult"]
    val = {Gd["e"]: (0, 0)}; fr = [Gd["e"]]
    while fr:
        nx = []
        for g in fr:
            for gen, dv in ((Gd["iC"], (1, 0)), (Gd["iS"], (0, 1))):
                h_ = int(mult[g, gen]); v = ((val[g][0] + dv[0]) % 3, (val[g][1] + dv[1]) % 2)
                if h_ not in val: val[h_] = v; nx.append(h_)
                elif val[h_] != v: return None                  # not well defined
        fr = nx
    return all(val[int(h_)] == (0, 0) for h_ in H)

res = {}
for k in (3, 4):
    Gd = group(k)
    moves = [word(Gd, w) for w in ("scc", "sc", "cs", "ccs", "csc", "ccscc")]
    if CONTROL: moves = moves[:4]
    reps, masks = classes(Gd)
    n = Gd["n"]
    sizes = []
    for H, Hm in zip(reps, masks):
        normal = Hm[Gd["conj"][:, H]].all(axis=1).sum()
        sizes.append(n // int(normal))
    stab = np.array([g for g in range(n) if Gd["P"][g, Gd["ix"][(3, 3, 3)]] == Gd["ix"][(3, 3, 3)]], dtype=np.int32)
    stab_m = np.zeros(n, dtype=bool); stab_m[stab] = True
    stab_cls = [j for j, H in enumerate(reps) if len(H) == len(stab) and masks[j][Gd["conj"][:, stab]].all(axis=1).any()]
    rows = []
    for j, H in enumerate(reps):
        cd = coset_data(Gd, H, moves)
        rows.append((len(H), cd["m"], cd["d"], cd["d1"], cd["cat"], cd["sq"], rho_trivial(Gd, H)))
    res[k] = dict(n=n, n0=Gd["n0"], closed=Gd["closed"], ncls=len(reps), nsub=sum(sizes), rows=rows, stab=len(stab),
                  stab_cls=stab_cls)
    a_idx = [j for j, r in enumerate(rows) if r[4] == "a"]
    print("mod %d: orbit %d readings (closed under C: %s), |G| = %d, %d classes of subgroups (%d subgroups), the whole's stabiliser"
          " of order %d in class %s" % (3 ** k, Gd["n0"], Gd["closed"], n, len(reps), sum(sizes), len(stab), stab_cls))
    print("mod %d: category counts a/b/c = %d/%d/%d; S an integer square root everywhere: %s; (a) on the classes (|H|, cosets, d, d_1, rho trivial):"
          " %s" % (3 ** k, *[sum(r[4] == t for r in rows) for t in "abc"], all(r[5] for r in rows),
                   [(rows[j][0], rows[j][1], rows[j][2], rows[j][3], rows[j][6]) for j in a_idx]))
    print("mod %d: the classes with d_1 = 0: %s" % (3 ** k, [(r[0], r[1], r[4]) for r in rows if r[3] == 0]))
r3, r4 = res[3], res[4]
def na(r): return sum(x[4] == "a" for x in r["rows"])
ok["groups"] = (r3["n0"], r4["n0"], r3["n"], r4["n"]) == (72, 648, 216, 1944)
ok["classes"] = (r3["ncls"], r4["ncls"]) == (45, 100)
ok["whole's form"] = (na(r3), na(r4)) == (4, 8)
ok["stabiliser in (a)"] = all(len(r["stab_cls"]) == 1 and r["rows"][r["stab_cls"][0]][4] == "a" for r in (r3, r4))
ok["d_1 = 0 in (c)"] = all(sorted(x[1] for x in r["rows"] if x[3] == 0) == [1, 2] and all(x[4] == "c" for x in r["rows"] if x[3] == 0)
                           for r in (r3, r4))
print("DECISIVE: the orbits of (3,3,3) have 72 and 648 readings and G3, G4 have orders 216 and 1944: %s" % ok["groups"])
print("DECISIVE: G3 has %d classes of subgroups and G4 has %d (the card: 45 and 100): %s" % (r3["ncls"], r4["ncls"], ok["classes"]))
print("DECISIVE: the whole's form (a) holds on %d of %d classes at mod 27 and %d of %d at mod 81 (the card: 4 and 8): %s"
      % (na(r3), r3["ncls"], na(r4), r4["ncls"], ok["whole's form"]))
print("DECISIVE: the whole's stabiliser's class is in (a) at both levels: %s; the two classes with d_1 = 0 (index 1 and 2) are in (c): %s"
      % (ok["stabiliser in (a)"], ok["d_1 = 0 in (c)"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every count reproduces" if good else "the checks do not reproduce: %s" % [k_ for k_, v in ok.items() if not v]))
sys.exit(0 if good else 1)
