#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0166: an own recomputation from the claim card's definitions, sharing nothing
with the producer's code and using no GAP. G3, G4 as permutation groups of the orbit of (3,3,3) mod 27, 81 generated
by C and sigma; every conjugacy class of subgroups by cyclic extension over normalisers (complete for a solvable group);
on the right cosets of one representative per class: W, the neutral sector's p_neutral, the charged sector's S(x)
(exactly: GF(p) charpolys for p == 1 mod 3 joined by CRT past the bound 7^d_1), the categories (a), (b), (c), rho on H.
    python3 relays/claims/banking/q0166_own.py             the decisive run
    python3 relays/claims/banking/q0166_own.py --control   the failing control: W from five moves (X^-1 left out)
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from collections import deque
import numpy as np
from flint import fmpz_mat, fmpz_poly, fmpq_poly, nmod_mat, nmod_poly, fmpz, fmpq

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


def primes_1mod3(start=10 ** 9):
    p = start
    while True:
        p += 1
        if p % 3 == 1 and all(p % q for q in range(2, int(p ** 0.5) + 1)):
            yield p


PRIMES = []
_g = primes_1mod3()


def prime(i):
    while len(PRIMES) <= i:
        PRIMES.append(next(_g))
    return PRIMES[i]


def cube_root_of_unity(p):
    for a in range(2, p):
        w = pow(a, (p - 1) // 3, p)
        if w != 1:
            return w


def build(n):
    C = lambda v: (v[1], v[2], v[0])
    s = lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % n)
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n)
    R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n)
    Li = lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1])
    Ri = lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0])
    om = (3, 3, 3)
    seen = {om}; dq = deque([om])
    while dq:
        v = dq.popleft()
        for f in (L, R, Li, Ri):
            u = f(v)
            if u not in seen:
                seen.add(u); dq.append(u)
    pts = sorted(seen); ix = {v: i for i, v in enumerate(pts)}; N = len(pts)
    Cp = np.array([ix[C(v)] for v in pts]); sp = np.array([ix[s(v)] for v in pts])
    # the group: permutations as arrays; composition (a o b)[i] = a[b[i]]
    e = np.arange(N)
    els = [e]; key = {e.tobytes(): 0}; dq = deque([0])
    while dq:
        a = els[dq.popleft()]
        for gp in (Cp, sp):
            b = gp[a]
            k = b.tobytes()
            if k not in key:
                key[k] = len(els); els.append(b); dq.append(key[k])
    A = np.array(els)
    G = len(els)
    base = []
    while True:                                                      # a base: images of these points fix the element
        codes = np.zeros(G, dtype=np.int64)
        for b_ in base:
            codes = codes * N + A[:, b_]
        if len(set(codes.tolist())) == G:
            break
        best = max(range(N), key=lambda i: len(set(zip(codes.tolist(), A[:, i].tolist()))))
        base.append(best)
    order = np.argsort(codes); sc = codes[order]
    def lookup(c):
        return order[np.searchsorted(sc, c)]
    mul = np.empty((G, G), dtype=np.int32)                           # mul[a, b] = a o b
    Bimg = A[:, base]
    for a in range(G):
        c = np.zeros(G, dtype=np.int64)
        for t in range(len(base)):
            c = c * N + A[a][Bimg[:, t]]
        mul[a] = lookup(c)
    inv = np.argmax(mul == 0, axis=1)
    iC, isg = key[Cp.tobytes()], key[sp.tobytes()]
    omi = ix[om]
    return dict(N=N, G=G, A=A, mul=mul, inv=inv, C=iC, s=isg, om=omi)


def solvable(T):
    G = T["G"]; mul, inv = T["mul"], T["inv"]
    cur = np.arange(G)
    while len(cur) > 1:
        comms = set()
        for a in cur:
            comms.update(mul[mul[mul[a, cur], inv[a]], inv[cur]].tolist())
        gens = sorted(comms); grp = {0}; dq = deque([0])
        while dq:
            x = dq.popleft()
            for g in gens:
                y = int(mul[x, g])
                if y not in grp:
                    grp.add(y); dq.append(y)
        nxt = np.array(sorted(grp))
        if len(nxt) == len(cur):
            return False
        cur = nxt
    return True


def subgroup_classes(T):
    G = T["G"]; mul, inv = T["mul"], T["inv"]
    conj = np.empty((G, G), dtype=np.int32)
    for g in range(G):
        conj[g] = mul[mul[g], inv[g]]                                # conj[g][x] = g x g^-1
    def mask_of(idx):
        m = np.zeros(G, dtype=bool); m[idx] = True; return m
    seen = set()
    reps = []
    def add_class(H):
        m = mask_of(H)
        if m.tobytes() in seen:
            return False
        conjs = set()
        for g in range(G):
            conjs.add(mask_of(conj[g][H]).tobytes())
        seen.update(conjs)
        reps.append((np.array(sorted(H)), len(conjs)))
        return True
    add_class(np.array([0]))
    i = 0
    while i < len(reps):
        K = reps[i][0]; i += 1
        mK = mask_of(K)
        Nm = np.array([g for g in range(G) if mK[conj[g][K]].all()])
        done = mK.copy()
        for x in Nm:
            if done[x]:
                continue
            done[mul[x][K]] = True
            for p in (2, 3):
                xp = 0
                for _ in range(p):
                    xp = mul[xp, x]
                if mK[xp]:
                    H = set(K.tolist()); xi = 0
                    for _ in range(p - 1):
                        xi = mul[xi, x]
                        H.update(mul[K, xi].tolist())
                    add_class(np.array(sorted(H)))
                    break
    return reps, len(seen)


def rho_values(T):
    """rho(C) = omega -> 1 (mod 3), rho(sigma) = -1 -> 1 (mod 2); returns (a mod 3, b mod 2) per element, or None"""
    G = T["G"]; mul = T["mul"]
    val = {0: (0, 0)}; dq = deque([0]); good = True
    while dq:
        x = dq.popleft()
        for g, d in ((T["C"], (1, 0)), (T["s"], (0, 1))):
            y = int(mul[x, g]); v = ((val[x][0] + d[0]) % 3, (val[x][1] + d[1]) % 2)
            if y in val:
                good &= val[y] == v
            else:
                val[y] = v; dq.append(y)
    return val, good


def coset_data(T, H):
    G = T["G"]; mul = T["mul"]
    lab = mul[H][:, np.arange(G)].min(axis=0)                        # label of Hg = min of H g
    labels = np.unique(lab); idx = {int(l): i for i, l in enumerate(labels)}; n = len(labels)
    def act(x):
        return np.array([idx[int(lab[mul[l, x]])] for l in labels])
    C, s = T["C"], T["s"]
    C2 = mul[C, C]
    def w(*xs):
        r = 0
        for x in xs:
            r = mul[r, x]
        return r
    # the six moves as group elements, composed as maps: L = sigma C^2, R = sigma C, X = C sigma C
    Lm = w(s, C2); Rm = w(s, C); Xm = w(C, s, C)
    moves = [Lm, Rm, T["inv"][Lm], T["inv"][Rm], Xm] + ([] if CONTROL else [T["inv"][Xm]])
    Wm = np.zeros((n, n), dtype=np.int64)
    for m_ in moves:
        pm = act(m_)
        Wm[pm, np.arange(n)] += 1
    c = act(C)
    return n, c, Wm


def charpoly_mod(Mrows, p):
    return nmod_mat(Mrows, p).charpoly()


def analyse(T, H):
    n, c, Wm = coset_data(T, H)
    seen = np.zeros(n, dtype=bool); orbits = []
    for y in range(n):
        if not seen[y]:
            o = [y]; seen[y] = True; u = c[y]
            while u != y:
                o.append(int(u)); seen[u] = True; u = c[u]
            orbits.append(o)
    d = len(orbits); three = [o for o in orbits if len(o) == 3]; d1 = len(three)
    oid = np.empty(n, dtype=np.int64)
    for k, o in enumerate(orbits):
        oid[o] = k
    Wn = np.zeros((d, d), dtype=np.int64)
    for k, o in enumerate(orbits):
        col = Wm[:, o].sum(axis=1)
        for k2, o2 in enumerate(orbits):
            Wn[k2, k] = col[o2[0]]
    pn = fmpz_mat(Wn.tolist()).charpoly()
    S = fmpz_poly([1])
    if d1:
        pos = {}
        for k, o in enumerate(three):
            for t, y in enumerate(o):
                pos[y] = (k, t)                                      # y = base * c^t
        bound = fmpz(2) * fmpz(7) ** d1
        mods, res = fmpz(1), None
        i = 0
        while mods <= bound:
            p = prime(i); i += 1
            wq = cube_root_of_unity(p)
            M = [[0] * d1 for _ in range(d1)]
            for k, o in enumerate(three):
                vec = {}                                             # v_O = sum_t w^-t e_{y c^t}
                for t, y in enumerate(o):
                    coef = pow(wq, (-t) % 3, p)
                    for y2 in np.nonzero(Wm[:, y])[0]:
                        vec[int(y2)] = (vec.get(int(y2), 0) + coef * int(Wm[y2, y])) % p
                for k2, o2 in enumerate(three):
                    M[k2][k] = vec.get(o2[0], 0)
            cp = [int(x) for x in charpoly_mod(M, p).coeffs()]
            if res is None:
                res = [fmpz(x) for x in cp]
            else:                                                     # CRT
                res = [fmpz(r) + mods * ((fmpz(x) - fmpz(r)) * pow(int(mods % p), -1, p) % p) for r, x in zip(res, cp)]
            mods *= p
        S = fmpz_poly([int(r) if 2 * r < mods else int(r - mods) for r in res])
    # the check S^2 p_neutral == charpoly(W), modulo two primes
    full_ok = True
    for i in (0, 1):
        p = prime(i)
        cw = nmod_poly([int(x) for x in charpoly_mod(Wm.tolist(), p).coeffs()], p)
        rhs = nmod_poly([int(x) % p for x in (S * S * pn).coeffs()], p)
        full_ok &= cw == rhs
    x = fmpq_poly([0, 1])
    h = fmpq_poly([fmpq(int(a) * 2 ** k, 2 ** d) for k, a in enumerate(pn.coeffs())])
    Sq = fmpq_poly([int(a) for a in S.coeffs()])
    cat_a = h == (x * x - 9) * x * Sq
    cat_b = (not cat_a) and d1 > 0 and (h % Sq) == 0
    cat = "a" if cat_a else ("b" if cat_b else "c")
    return dict(n=n, d=d, d1=d1, cat=cat, full_ok=full_ok, sym=bool((Wm == Wm.T).all()))


summary = {}
for k, n in ((3, 27), (4, 81)):
    T = build(n)
    solv = solvable(T)
    reps, nsub = subgroup_classes(T)
    total = sum(m for _, m in reps)
    rho, rho_ok = rho_values(T)
    stab = np.array([g for g in range(T["G"]) if T["A"][g][T["om"]] == T["om"]])
    smask = set(stab.tolist())
    rows = []
    stab_class = None
    mul, inv = T["mul"], T["inv"]
    for ci, (H, ncon) in enumerate(reps):
        r = analyse(T, H)
        r["order"] = len(H); r["rho_trivial"] = all(rho[int(h)] == (0, 0) for h in H)
        rows.append(r)
        if stab_class is None and len(H) == len(stab):
            for g in range(T["G"]):
                if set(mul[mul[g][H], inv[g]].tolist()) == smask:
                    stab_class = ci; break
    cats = {cc: sum(1 for r in rows if r["cat"] == cc) for cc in "abc"}
    a_rows = [(r["order"], r["n"], r["rho_trivial"]) for r in rows if r["cat"] == "a"]
    summary[n] = (len(reps), cats, stab_class is not None and rows[stab_class]["cat"] == "a")
    show("mod %d: |G|, solvable, rho well defined, orbit size, subgroup classes, subgroups in all" % n,
         (T["G"], solv, rho_ok, T["N"], len(reps), total), T["G"] == {27: 216, 81: 1944}[n] and solv and total == nsub)
    show("mod %d: categories (a, b, c); W symmetric on every coset space; S^2 p_neutral = charpoly W on every one" % n,
         (cats, all(r["sym"] for r in rows), all(r["full_ok"] for r in rows)), True)
    show("mod %d: the (a) classes as (|H|, cosets, rho trivial on H); the stabiliser's class (|H|, cosets, category)" % n,
         (sorted(a_rows), (rows[stab_class]["order"], rows[stab_class]["n"], rows[stab_class]["cat"]) if stab_class is not None else None),
         stab_class is not None and rows[stab_class]["cat"] == "a")
good = (summary[27][0], summary[81][0]) == (45, 100) and (summary[27][1]["a"], summary[81][1]["a"]) == (4, 8) \
    and summary[27][2] and summary[81][2]
show("the card's outcome: 45 and 100 classes, (a) on 4 and 8, the stabiliser's class among them", good, good)
sys.exit((1 if not ok else 0) if CONTROL else 0)
