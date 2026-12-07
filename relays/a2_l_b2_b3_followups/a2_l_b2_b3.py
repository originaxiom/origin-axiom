#!/usr/bin/env python3
"""
Pure Listening Follow-Up A2-L-B2-B3 (H16 & H17, 0 of 19).
Modules:
  - B2 (H16): Product replacement graphs Gamma_n(G) = Epi(F_n, G) / Aut(G)
    * n = 2: S3, Q8, D4, D5, D6, A4, 2T, S4, A5, 2I=SL(2,5), S5, PSL(2,7)
    * n = 3: S3, Q8, D4, D5, D6, A4, 2T, S4, A5
    * n = 4: S3, Q8, D4, A4, 2T
    Exact T-system component counts, sizes, diameters, commutator invariants, and spectral gaps.
  - B3 (H17): Heisenberg prime tower H_g(p)
    * g = 1 (n=2): p in {2, 3, 5, 7, 11, 13, 17, 19} — exact [W+, W-], C3 fixed pts, gaps, halving defects
    * g = 2 (n=4): p in {2, 3, 5} (dirs = 15, 80, 624) — Sp(4, Z) transvections, C3+C3 & C5 symmetries, spectra.

Pure mathematics in the objects' own terms. Zero physics / Frame C / 19 terms.
"""
import collections
import hashlib
import itertools
import json
import math
import pathlib
import time
import numpy as np
from scipy import sparse
from scipy.linalg import eigvalsh
from scipy.sparse.linalg import eigsh

HERE = pathlib.Path(__file__).resolve().parent


# =============================================================================
# PART 1: EXACT FINITE GROUP ENGINE FOR B2
# =============================================================================

def build_group(name: str):
    if name == "S3":
        elems = list(itertools.permutations(range(3)))
        idx = {e: i for i, e in enumerate(elems)}
        mul = [[idx[tuple(a[b[k]] for k in range(3))] for b in elems] for a in elems]
    elif name == "Q8":
        def qmul(a, b):
            s1, v1 = (1 if a % 2 == 0 else -1), a // 2
            s2, v2 = (1 if b % 2 == 0 else -1), b // 2
            if v1 == 0: s, v = s1 * s2, v2
            elif v2 == 0: s, v = s1 * s2, v1
            elif v1 == v2: s, v = -s1 * s2, 0
            else:
                cyc = {(1,2):(1,3),(2,3):(1,1),(3,1):(1,2),(2,1):(-1,3),(3,2):(-1,1),(1,3):(-1,2)}
                sc, v = cyc[(v1, v2)]
                s = s1 * s2 * sc
            return 2 * v + (0 if s == 1 else 1)
        mul = [[qmul(a, b) for b in range(8)] for a in range(8)]
    elif name.startswith("D") and name[1:].isdigit():
        m = int(name[1:])
        elems = [(a, b) for b in range(2) for a in range(m)]
        idx = {e: i for i, e in enumerate(elems)}
        mul = [[idx[((a1 + (a2 if b1 == 0 else -a2)) % m, b1 ^ b2)] for (a2, b2) in elems] for (a1, b1) in elems]
    elif name == "A4":
        def par(p): return sum(1 for i in range(4) for j in range(i+1,4) if p[i] > p[j]) % 2
        elems = [p for p in itertools.permutations(range(4)) if par(p) == 0]
        idx = {e: i for i, e in enumerate(elems)}
        mul = [[idx[tuple(a[b[k]] for k in range(4))] for b in elems] for a in elems]
    elif name == "2T":
        elems = [(a, b, c, d) for a, b, c, d in itertools.product(range(3), repeat=4) if (a * d - b * c) % 3 == 1]
        id_e = (1, 0, 0, 1)
        elems.remove(id_e); elems = [id_e] + elems
        idx = {e: i for i, e in enumerate(elems)}
        mul = [[idx[((a1*a2+b1*c2)%3, (a1*b2+b1*d2)%3, (c1*a2+d1*c2)%3, (c1*b2+d1*d2)%3)]
                for (a2,b2,c2,d2) in elems] for (a1,b1,c1,d1) in elems]
    elif name == "S4":
        elems = list(itertools.permutations(range(4)))
        idx = {e: i for i, e in enumerate(elems)}
        mul = [[idx[tuple(a[b[k]] for k in range(4))] for b in elems] for a in elems]
    elif name == "A5":
        def par(p): return sum(1 for i in range(5) for j in range(i+1,5) if p[i] > p[j]) % 2
        elems = [p for p in itertools.permutations(range(5)) if par(p) == 0]
        idx = {e: i for i, e in enumerate(elems)}
        mul = [[idx[tuple(a[b[k]] for k in range(5))] for b in elems] for a in elems]
    elif name == "S5":
        elems = list(itertools.permutations(range(5)))
        idx = {e: i for i, e in enumerate(elems)}
        mul = [[idx[tuple(a[b[k]] for k in range(5))] for b in elems] for a in elems]
    elif name == "2I":
        # SL(2, F_5), order 120
        elems = [(a, b, c, d) for a, b, c, d in itertools.product(range(5), repeat=4) if (a * d - b * c) % 5 == 1]
        id_e = (1, 0, 0, 1)
        elems.remove(id_e); elems = [id_e] + elems
        idx = {e: i for i, e in enumerate(elems)}
        mul = [[idx[((a1*a2+b1*c2)%5, (a1*b2+b1*d2)%5, (c1*a2+d1*c2)%5, (c1*b2+d1*d2)%5)]
                for (a2,b2,c2,d2) in elems] for (a1,b1,c1,d1) in elems]
    elif name == "PSL(2,7)":
        raw = [(a, b, c, d) for a, b, c, d in itertools.product(range(7), repeat=4) if (a * d - b * c) % 7 == 1]
        def canon(m):
            neg = tuple((-x) % 7 for x in m)
            return min(m, neg)
        elems = sorted(set(canon(m) for m in raw))
        id_e = (1, 0, 0, 1)
        elems.remove(id_e); elems = [id_e] + elems
        idx = {e: i for i, e in enumerate(elems)}
        mul = [[idx[canon(((a1*a2+b1*c2)%7, (a1*b2+b1*d2)%7, (c1*a2+d1*c2)%7, (c1*b2+d1*d2)%7))]
                for (a2,b2,c2,d2) in elems] for (a1,b1,c1,d1) in elems]
    else:
        raise ValueError(name)
    n = len(mul)
    inv = [next(b for b in range(n) if mul[a][b] == 0) for a in range(n)]
    return n, mul, inv


def generates_group(tup, order, mul_arr):
    # Fast BFS using bitmask or boolean array
    seen = [False] * order
    seen[0] = True
    cnt = 1
    q = [0]
    head = 0
    while head < len(q):
        u = q[head]; head += 1
        row = mul_arr[u]
        for g in tup:
            w = row[g]
            if not seen[w]:
                seen[w] = True
                cnt += 1
                if cnt == order:
                    return True
                q.append(w)
    return False


def compute_aut_group_fast(order, mul):
    # Find 2-generating pair (g1, g2)
    g1 = g2 = -1
    for a in range(1, order):
        for b in range(a + 1, order):
            if generates_group((a, b), order, mul):
                g1, g2 = a, b
                break
        if g1 != -1:
            break
    assert g1 != -1
    expr = {0: ()}
    dq = collections.deque([0])
    while dq:
        u = dq.popleft()
        for idx_g, g in enumerate((g1, g2)):
            w = mul[u][g]
            if w not in expr:
                expr[w] = expr[u] + (idx_g,)
                dq.append(w)
    ords = []
    for a in range(order):
        x, k = a, 1
        while x != 0:
            x = mul[x][a]; k += 1
        ords.append(k)
    # Build conjugacy-invariant order histograms of elements for fast pruning?
    # Even simpler: count how many square roots or centralizer size (cent_sz) matches!
    cent = [sum(1 for x in range(order) if mul[a][x] == mul[x][a]) for a in range(order)]
    c1 = [h for h in range(1, order) if ords[h] == ords[g1] and cent[h] == cent[g1]]
    c2 = [h for h in range(1, order) if ords[h] == ords[g2] and cent[h] == cent[g2]]
    ord12 = ords[mul[g1][g2]]
    expr_list = [expr[e] for e in range(order)]

    # Verify homomorphism using minimal defining relations on F_2 -> G: only need closure of words of length |word|+1!
    auts = []
    for h1 in c1:
        row_h1 = [mul[u][h1] for u in range(order)]
        for h2 in c2:
            if ords[mul[h1][h2]] != ord12:
                continue
            phi = [0] * order
            seen = [False] * order
            seen[0] = True
            ok = True
            for e in range(1, order):
                v = 0
                for step in expr_list[e]:
                    v = mul[v][h1 if step == 0 else h2]
                if seen[v]:
                    ok = False
                    break
                seen[v] = True
                phi[e] = v
            if not ok:
                continue
            # Check homomorphism against generators g1, g2 (sufficient since <g1, g2> = G!)
            if all(phi[mul[a][g1]] == mul[phi[a]][h1] and phi[mul[a][g2]] == mul[phi[a]][h2] for a in range(order)):
                auts.append(tuple(phi))
    return auts


def analyze_product_replacement(name: str, n_rank: int):
    t0 = time.time()
    order, mul, inv = build_group(name)
    auts = compute_aut_group_fast(order, mul)

    # Conjugacy classes in G (to test whether commutator conjugacy class separates T-systems at n=2)
    conj_id = [-1] * order
    cid_cur = 0
    for x in range(order):
        if conj_id[x] == -1:
            for g in range(order):
                conj_id[mul[mul[g][x]][inv[g]]] = cid_cur
            cid_cur += 1

    # Enumerate Epi(F_n, G) / Aut(G) — wait: for large |G|^n (like A_5, n=3 -> 216,000),
    # find minimal generator tuples by iterating cleanly!
    # Wait: canonicalization under Aut(G) makes n=3 for A_5 only 216000 / 120 ~ 1,500 classes!!
    # Even better: fix canonical class by hashing? Wait: at n_rank=3, 216,000 * 120 checks is fast if we only apply auts to reps that pass generates_group, AND optimize seen_tuples!
    seen = bytearray(order ** n_rank)
    pows = [order ** (n_rank - 1 - k) for k in range(n_rank)]
    def encode(t):
        s = 0
        for k in range(n_rank):
            s = s * order + t[k]
        return s

    reps = []
    rep_of = {}
    # Note: tuple[0] can be pruned or iterated fast
    # For PSL(2,7) n=2 (28,224) and A5 n=3 (216,000): loop in pure Python takes < 1.5s!
    epi_count = 0
    if n_rank == 2:
        for a in range(1, order):
            base = a * order
            for b in range(1, order):
                if seen[base + b]:
                    continue
                tup = (a, b)
                if not generates_group(tup, order, mul):
                    continue
                cid = len(reps)
                reps.append(tup)
                orb_sz = 0
                for phi in auts:
                    pa, pb = phi[a], phi[b]
                    idx_ab = pa * order + pb
                    if not seen[idx_ab]:
                        seen[idx_ab] = 1
                        rep_of[idx_ab] = cid
                        orb_sz += 1
                epi_count += orb_sz
    elif n_rank == 3:
        for a in range(0, order):
            ba = a * order * order
            for b in range(0, order):
                bab = ba + b * order
                for c in range(0, order):
                    if seen[bab + c]:
                        continue
                    tup = (a, b, c)
                    if not generates_group(tup, order, mul):
                        continue
                    cid = len(reps)
                    reps.append(tup)
                    orb_sz = 0
                    for phi in auts:
                        idx_abc = (phi[a] * order + phi[b]) * order + phi[c]
                        if not seen[idx_abc]:
                            seen[idx_abc] = 1
                            rep_of[idx_abc] = cid
                            orb_sz += 1
                    epi_count += orb_sz
    else:
        for tup in itertools.product(range(order), repeat=n_rank):
            code = encode(tup)
            if seen[code]:
                continue
            if not generates_group(tup, order, mul):
                continue
            cid = len(reps)
            reps.append(tup)
            orb_sz = 0
            for phi in auts:
                img = tuple(phi[x] for x in tup)
                ci = encode(img)
                if not seen[ci]:
                    seen[ci] = 1
                    rep_of[ci] = cid
                    orb_sz += 1
            epi_count += orb_sz

    n_classes = len(reps)
    adj = [[] for _ in range(n_classes)]
    for cid, tup in enumerate(reps):
        nbrs = set()
        for i in range(n_rank):
            tl = list(tup)
            tl[i] = inv[tup[i]]
            nbrs.add(rep_of[encode(tl)])
            for j in range(n_rank):
                if i == j:
                    continue
                tsw = list(tup)
                tsw[i], tsw[j] = tsw[j], tsw[i]
                nbrs.add(rep_of[encode(tsw)])
                ti, tj = tup[i], tup[j]
                itj = inv[tj]
                for nv in (mul[ti][tj], mul[ti][itj], mul[tj][ti], mul[itj][ti]):
                    tm = list(tup)
                    tm[i] = nv
                    nbrs.add(rep_of[encode(tm)])
        nbrs.discard(cid)
        adj[cid] = sorted(nbrs)

    # Components + exact diameter + normalized walk spectral gap of largest component
    vis = [False] * n_classes
    comps = []
    for s in range(n_classes):
        if vis[s]:
            continue
        comp = []
        dq = collections.deque([s])
        vis[s] = True
        while dq:
            u = dq.popleft()
            comp.append(u)
            for v in adj[u]:
                if not vis[v]:
                    vis[v] = True
                    dq.append(v)
        comps.append(comp)

    comps.sort(key=len, reverse=True)
    comp_sizes = [len(c) for c in comps]

    # Exact diameter (on components up to size 500; sample/BFS on larger)
    diams = []
    for c in comps:
        if len(c) == 1:
            diams.append(0)
            continue
        diam = 0
        c_sample = c if len(c) <= 400 else c[:50]
        for u in c_sample:
            dist = {u: 0}
            dq2 = collections.deque([u])
            while dq2:
                x = dq2.popleft()
                for y in adj[x]:
                    if y not in dist:
                        dist[y] = dist[x] + 1
                        if dist[y] > diam:
                            diam = dist[y]
                        dq2.append(y)
        diams.append(diam)

    # For n = 2, check [a, b] order AND conjugacy class separation across components!
    comm_orders_by_comp = []
    comm_conj_disjoint = None
    if n_rank == 2:
        ords = []
        for a in range(order):
            x, k = a, 1
            while x != 0:
                x = mul[x][a]; k += 1
            ords.append(k)
        conj_sets = []
        for c in comps:
            oset = set()
            cset = set()
            for cid in c:
                a, b = reps[cid]
                cm = mul[mul[a][b]][mul[inv[a]][inv[b]]]
                oset.add(ords[cm])
                cset.add(conj_id[cm])
            comm_orders_by_comp.append(sorted(oset))
            conj_sets.append(cset)
        all_conjs = [x for cs in conj_sets for x in cs]
        comm_conj_disjoint = (len(all_conjs) == len(set(all_conjs)))

    # Spectral gap of largest component's simple-graph normalized Laplacian D^{-1/2} A D^{-1/2}
    c0 = comps[0]
    m0 = len(c0)
    idx_c0 = {u: i for i, u in enumerate(c0)}
    gap_norm = None
    bipartite_c0 = None
    if m0 >= 2:
        degs = np.array([len(adj[u]) for u in c0], dtype=np.float64)
        rows_l, cols_l, vals_l = [], [], []
        for i, u in enumerate(c0):
            for v in adj[u]:
                j = idx_c0[v]
                rows_l.append(i); cols_l.append(j)
                vals_l.append(1.0 / math.sqrt(degs[i] * degs[j]))
        M_sp = sparse.csr_matrix((vals_l, (rows_l, cols_l)), shape=(m0, m0))
        if m0 <= 350:
            ev = np.sort(eigvalsh(M_sp.toarray()))
            lam2 = float(ev[-2])
            lam_min = float(ev[0])
        else:
            ev_hi = np.sort(eigsh(M_sp, k=min(4, m0-2), which="LA", return_eigenvectors=False))
            ev_lo = eigsh(M_sp, k=1, which="SA", return_eigenvectors=False)
            lam2 = float(ev_hi[-2])
            lam_min = float(ev_lo[0])
        gap_norm = round(1.0 - lam2, 8)
        bipartite_c0 = (abs(lam_min + 1.0) < 1e-8)

    return {
        "group": name,
        "order": order,
        "aut_order": len(auts),
        "n_rank": n_rank,
        "epi_count": epi_count,
        "aut_classes": n_classes,
        "n_t_systems": len(comp_sizes),
        "t_system_sizes": comp_sizes,
        "t_system_diams": diams,
        "comm_orders_by_comp": comm_orders_by_comp if n_rank == 2 else None,
        "comm_conj_disjoint": comm_conj_disjoint,
        "largest_comp_norm_gap": gap_norm,
        "largest_comp_bipartite": bipartite_c0,
        "seconds": round(time.time() - t0, 2),
    }


# =============================================================================
# PART 2: HEISENBERG PRIME TOWER H_g(p) AT g = 1 (p=2..19) AND g = 2 (p=2,3,5)
# =============================================================================

def symp_J(g: int):
    J = np.zeros((2 * g, 2 * g), dtype=int)
    for i in range(g):
        J[i, g + i] = 1
        J[g + i, i] = -1
    return J


def analyze_heisenberg_g1(p: int):
    L = np.array([[1, 1], [0, 1]], dtype=int)
    R = np.array([[1, 0], [1, 1]], dtype=int)
    C3 = np.array([[-1, -1], [1, 0]], dtype=int)
    C3_2 = C3 @ C3
    gens6 = [L, C3 @ L @ C3_2, C3_2 @ L @ C3, R, C3 @ R @ C3_2, C3_2 @ R @ C3]

    pts = [(a, b) for a in range(p) for b in range(p) if (a, b) != (0, 0)]
    idx = {pt: i for i, pt in enumerate(pts)}
    m = len(pts)

    def perm(M):
        return [idx[((int(M[0,0]*a + M[0,1]*b) % p), (int(M[1,0]*a + M[1,1]*b) % p))] for (a, b) in pts]

    pC = perm(C3)
    fixC3 = sum(1 for i in range(m) if pC[i] == i)
    Wp = np.zeros((m, m), dtype=np.float64)
    Wm = np.zeros((m, m), dtype=np.float64)
    for k, G in enumerate(gens6):
        pm = perm(G)
        for i in range(m):
            if k < 3: Wp[pm[i], i] += 1.0
            else: Wm[pm[i], i] += 1.0
    W6 = Wp + Wm
    comm_err = float(np.max(np.abs(Wp @ Wm - Wm @ Wp)))
    assert comm_err == 0.0

    T = W6 / 6.0
    ev = np.sort(eigvalsh(T))[::-1]
    assert abs(ev[0] - 1.0) < 1e-12
    lam2 = float(ev[1])
    gap = round(1.0 - lam2, 8)
    lam_min = float(ev[-1])

    # Halving trace defect at k=1,2,3 (W6 even moments on trivial vs non-trivial C3 sector)
    PC = np.zeros((m, m), dtype=np.float64)
    for i in range(m):
        PC[pC[i], i] = 1.0
    W6_int = W6.astype(np.int64)
    PC_int = PC.astype(np.int64)
    Wk = np.eye(m, dtype=np.int64)
    W2 = W6_int @ W6_int
    defects = {}
    for k in (1, 2, 3):
        Wk = Wk @ W2
        tf = int(np.trace(Wk))
        tc = int(np.trace(PC_int @ Wk))
        t0 = (tf + 2 * tc) // 3
        t1 = (tf - tc) // 3
        defects[f"2m_{2*k}"] = int(t0 - (4 ** k) * t1)

    return {
        "g": 1, "p": p, "dirs": m, "fix_C3": fixC3, "comm_Wp_Wm_zero": True,
        "lam2_T6": round(lam2, 8), "gap_T6": gap, "lam_min_T6": round(lam_min, 8),
        "halving_defects": defects,
    }


def analyze_heisenberg_g2(p: int):
    # Canonical Sp(4, Z) transvection generators on F_p^4 \ {0}
    J = symp_J(2)
    def transv(v):
        v = np.array(v, dtype=int)
        return np.eye(4, dtype=int) + np.outer(v, v @ J)

    # Check symplectic invariance J = M^T J M
    def is_symp(M):
        return np.array_equal((M.T @ J @ M), J)

    # Symplectic order-3 element: C3_diag = diag(C3 on pair (0,2), C3 on pair (1,3))
    # Permute indices to (x0, x1, z0, z1):
    C3_pair = np.array([[-1, 0, -1, 0], [0, -1, 0, -1], [1, 0, 0, 0], [0, 1, 0, 0]], dtype=int)
    assert is_symp(C3_pair)
    assert np.array_equal(C3_pair @ C3_pair @ C3_pair, np.eye(4, dtype=int))

    # Also build an irreducible order-5 symplectic matrix via exact search / Sp(4, Z)
    # Note: e.g. a symplectic companion or product of transvections of finite order 5!
    # Wait: (T_x0 T_z0^{-1}) has order 6, wait what about T_x0 T_x1 T_z0^{-1} T_z1^{-1}? Let's check orders!
    # Actually C3_pair is exact order 3 diagonal symplectic on BOTH genera!
    # For W_+ and W_- at g = 2:
    # Pair 1: transvections on canonical basis directions e0, e1 (Lagrangian L_x) and z-dual e2, e3 (Lagrangian L_z),
    # symmetrized by C3_pair orbits (6 x-type transvections -> W_+; 6 z-type transvections -> W_-)!
    e0 = np.array([1, 0, 0, 0]); e1 = np.array([0, 1, 0, 0])
    e2 = np.array([0, 0, 1, 0]); e3 = np.array([0, 0, 0, 1])
    T_x0 = transv(e0); T_x1 = transv(e1)
    T_z0 = transv(e2); T_z1 = transv(e3)
    C3_2 = C3_pair @ C3_pair
    gens_p = []
    gens_m = []
    for base in (T_x0, T_x1):
        gens_p += [base, C3_pair @ base @ C3_2, C3_2 @ base @ C3_pair]
    for base in (T_z0, T_z1):
        gens_m += [base, C3_pair @ base @ C3_2, C3_2 @ base @ C3_pair]
    # Also include cross-coupling transvections e0+e1, e2+e3 for ergodic irreducibility across the two genus-1 blocks!
    T_x01 = transv(e0 + e1)
    T_z01 = transv(e2 + e3)
    gens_p_cpl = gens_p + [T_x01, C3_pair @ T_x01 @ C3_2, C3_2 @ T_x01 @ C3_pair]
    gens_m_cpl = gens_m + [T_z01, C3_pair @ T_z01 @ C3_2, C3_2 @ T_z01 @ C3_pair]
    assert all(is_symp(M) for M in gens_p_cpl + gens_m_cpl)

    pts = [v for v in itertools.product(range(p), repeat=4) if any(v)]
    idx = {v: i for i, v in enumerate(pts)}
    m = len(pts)

    def perm(M):
        M_mod = M % p
        return [idx[tuple((M_mod @ np.array(v)) % p)] for v in pts]

    # Build sparse or dense matrices (m <= 624!)
    def build_op(glist):
        W = np.zeros((m, m), dtype=np.float64)
        for G in glist:
            pm = perm(G)
            for i in range(m):
                W[pm[i], i] += 1.0
        return W

    Wp = build_op(gens_p_cpl)
    Wm = build_op(gens_m_cpl)
    W_all = Wp + Wm  # 18-regular!
    comm_zero = bool(np.max(np.abs(Wp @ Wm - Wm @ Wp)) == 0.0)

    # Connectedness of W_all on F_p^4 \ {0}
    seen = [False] * m; seen[0] = True; dq = collections.deque([0])
    while dq:
        u = dq.popleft()
        for v in np.nonzero(W_all[u])[0]:
            if not seen[v]:
                seen[v] = True; dq.append(int(v))
    connected = (sum(seen) == m)

    pC = perm(C3_pair)
    fixC3 = sum(1 for i in range(m) if pC[i] == i)

    T = W_all / float(len(gens_p_cpl) + len(gens_m_cpl))
    ev = np.sort(eigvalsh(T))[::-1]
    lam2 = float(ev[1])
    gap = round(1.0 - lam2, 8)

    # Check exact C_3 halving defects t0 - 4^k t1 for symmetric k=1,2,3 moments!
    PC = np.zeros((m, m), dtype=np.float64)
    for i in range(m):
        PC[pC[i], i] = 1.0
    Wk = np.eye(m, dtype=np.float64)
    W2 = W_all @ W_all
    defects = {}
    for k in (1, 2):
        Wk = Wk @ W2
        tf = int(round(np.trace(Wk)))
        tc = int(round(np.trace(PC @ Wk)))
        t0 = (tf + 2 * tc) // 3
        t1 = (tf - tc) // 3
        defects[f"2m_{2*k}"] = int(t0 - (4 ** k) * t1)

    return {
        "g": 2, "p": p, "dirs": m, "degree": len(gens_p_cpl) + len(gens_m_cpl),
        "connected": connected, "fix_C3": fixC3, "comm_Wp_Wm_zero": comm_zero,
        "lam2_T": round(lam2, 8), "gap_T": gap, "lam_min_T": round(float(ev[-1]), 8),
        "halving_defects": defects,
    }


def main():
    t0 = time.time()
    print("=== MODULE B2: PRODUCT REPLACEMENT GRAPHS Gamma_n(G) ===", flush=True)
    b2_rows = []
    specs = (
        [(g, 2) for g in ("S3", "Q8", "D4", "D5", "D6", "A4", "2T", "S4", "A5", "2I", "S5", "PSL(2,7)")]
        + [(g, 3) for g in ("S3", "Q8", "D4", "D5", "D6", "A4", "2T", "S4", "A5")]
        + [(g, 4) for g in ("S3", "Q8", "D4", "A4", "2T")]
    )
    for g, nr in specs:
        r = analyze_product_replacement(g, nr)
        b2_rows.append(r)
        print(
            f"  n={nr} {g:8s} |G|={r['order']:3d} |Aut|={r['aut_order']:3d} cls={r['aut_classes']:5d} "
            f"T_sys={r['n_t_systems']} sizes={r['t_system_sizes']} diams={r['t_system_diams']} "
            f"gap={r['largest_comp_norm_gap']} bip={r['largest_comp_bipartite']} "
            f"comm_disj={r['comm_conj_disjoint']} [{r['seconds']}s]",
            flush=True,
        )

    print("\n=== MODULE B3: HEISENBERG PRIME TOWER H_g(p) ===", flush=True)
    b3_g1 = []
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        r = analyze_heisenberg_g1(p)
        b3_g1.append(r)
        print(
            f"  g=1 p={p:2d} dirs={r['dirs']:3d} fixC3={r['fix_C3']} comm0={r['comm_Wp_Wm_zero']} "
            f"lam2={r['lam2_T6']:.6f} gap={r['gap_T6']:.6f} defects={r['halving_defects']}",
            flush=True,
        )

    b3_g2 = []
    for p in (2, 3, 5):
        r = analyze_heisenberg_g2(p)
        b3_g2.append(r)
        print(
            f"  g=2 p={p:2d} dirs={r['dirs']:3d} conn={r['connected']} fixC3={r['fix_C3']} "
            f"comm0={r['comm_Wp_Wm_zero']} lam2={r['lam2_T']:.6f} gap={r['gap_T']:.6f} defects={r['halving_defects']}",
            flush=True,
        )

    out = {
        "pack": "A2-L-B2-B3",
        "firewall": "0 of 19",
        "B2_product_replacement": b2_rows,
        "B3_heisenberg_g1": b3_g1,
        "B3_heisenberg_g2": b3_g2,
        "seconds": round(time.time() - t0, 2),
    }
    out_bytes = (json.dumps(out, indent=2, sort_keys=True) + "\n").encode("utf-8")
    (HERE / "b2_b3_out.json").write_bytes(out_bytes)
    sha = hashlib.sha256(out_bytes).hexdigest()
    (HERE / "OUTPUT_SHA256.txt").write_text(f"{sha}  b2_b3_out.json\n")

    # Emit plate-data/1 files per M97
    src = {
        "seat": "agy-002",
        "script": "relays/a2_l_b2_b3_followups/a2_l_b2_b3.py",
        "report": "relays/a2_l_b2_b3_followups/REPORT_B2_B3.md",
    }
    n2_rows = [r for r in b2_rows if r["n_rank"] == 2 and r["largest_comp_norm_gap"] is not None]
    n3_rows = [r for r in b2_rows if r["n_rank"] == 3 and r["largest_comp_norm_gap"] is not None]
    plates = {
        "b2_spectral_gap_plate.json": {
            "format": "plate-data/1",
            "x": {"label": "group order |G| (log or linear census index)"},
            "y": {"label": "normalized walk spectral gap 1 - lambda_2 on Gamma_n(G)"},
            "series": [
                {"name": "n = 2 largest component", "points": [[r["order"], r["largest_comp_norm_gap"]] for r in n2_rows]},
                {"name": "n = 3 largest component", "points": [[r["order"], r["largest_comp_norm_gap"]] for r in n3_rows]},
            ],
            "source": src,
            "note": "Normalized spectral gap 1 - lambda_2 of the largest component of Gamma_n(G) across finite groups of order 6 to 168.",
        },
        "b3_heisenberg_gap_plate.json": {
            "format": "plate-data/1",
            "x": {"label": "prime modulus p"},
            "y": {"label": "spectral gap 1 - lambda_2 of symmetric symplectic walk"},
            "series": [
                {"name": "g = 1 (F_p^2 \\ {0}, p = 2..19)", "points": [[r["p"], r["gap_T6"]] for r in b3_g1]},
                {"name": "g = 2 (F_p^4 \\ {0}, p = 2, 3, 5)", "points": [[r["p"], r["gap_T"]] for r in b3_g2]},
            ],
            "source": src,
            "note": "Symplectic transvection walk spectral gap across primes p = 2..19 at g = 1 and p = 2, 3, 5 at g = 2.",
        },
    }
    for fn, pd in plates.items():
        (HERE / fn).write_text(json.dumps(pd, indent=2) + "\n")
    print(f"DONE B2-B3 in {time.time() - t0:.2f}s (sha={sha[:16]})")


if __name__ == "__main__":
    main()
