#!/usr/bin/env python3
"""
Pure Listening Closure A2-L-CLOSURE1 (0 of 19).
Modules:
  - L1: Prime Markoff orbit towers M_{p^n} for p in {2, 3, 5, 7, 11}
  - L2: PSL(2, 7) hidden T-system invariant & A_6 (|G|=360) Product Replacement Gamma_2
  - L3: Native Cuntz-Krieger / Pisot C*-algebra (K_0, K_1, KMS beta_c) from Whole Weave X_gen,
        End(F_2) strata, and 3-adic Markoff M_a.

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
import sympy as sp
from scipy import sparse
from scipy.linalg import eigvalsh
from scipy.sparse.linalg import eigsh
from sympy.matrices.normalforms import smith_normal_decomp

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]


# =============================================================================
# MODULE L1: PRIME MARKOFF TOWERS p in {2, 3, 5, 7, 11}
# =============================================================================

def analyze_markoff_prime_level(p: int, n: int):
    t0 = time.time()
    mod = p ** n
    prev_mod = p ** (n - 1) if n >= 2 else 1
    start = (1 % mod, 1 % mod, 1 % mod)
    dist = {start: 0}
    dq = collections.deque([start])
    pts = []
    # Also compute neighbors as we go
    while dq:
        u = dq.popleft()
        pts.append(u)
        du = dist[u]
        a, b, c = u
        for v in (((3*b*c - a) % mod, b, c), (a, (3*a*c - b) % mod, c), (a, b, (3*a*b - c) % mod)):
            if v not in dist:
                dist[v] = du + 1
                dq.append(v)

    N = len(pts)
    idx = {pt: i for i, pt in enumerate(pts)}
    rows, cols = [], []
    bipartite = True
    for i, (a, b, c) in enumerate(pts):
        di = dist[(a, b, c)]
        for v in (((3*b*c - a) % mod, b, c), (a, (3*a*c - b) % mod, c), (a, b, (3*a*b - c) % mod)):
            j = idx[v]
            rows.append(i); cols.append(j)
            if (dist[v] % 2) == (di % 2):
                bipartite = False
    A = sparse.csr_matrix((np.full(len(rows), 1.0/3.0), (rows, cols)), shape=(N, N))
    ecc = max(dist.values())
    mean_d = sum(dist.values()) / float(N)

    # Shortest simple cycle through (1,1,1) and through first neighbor (3-1, 1, 1) = (2, 1, 1)
    def short_cyc(base):
        s = (base[0] % mod, base[1] % mod, base[2] % mod)
        if s not in idx:
            return None
        def inv(pt):
            x, y, z = pt
            return (((3*y*z - x) % mod, y, z), (x, (3*x*z - y) % mod, z), (x, y, (3*x*y - z) % mod))
        nbrs = inv(s)
        # check self-loop or parallel edge (cycle len 1 or 2)
        if s in nbrs:
            return 1
        if len(set(nbrs)) < 3:
            return 2
        seen = {s: (0, -1)}
        q = collections.deque()
        for r, v in enumerate(nbrs):
            seen[v] = (1, r); q.append(v)
        best = None
        while q:
            u = q.popleft()
            du, r0 = seen[u]
            if best is not None and 2 * du + 1 > best:
                break
            for v in inv(u):
                if v not in seen:
                    seen[v] = (du + 1, r0); q.append(v)
                else:
                    dv, r1 = seen[v]
                    if r1 != r0 and r1 != -1:
                        L = du + 1 + dv
                        if best is None or L < best: best = L
        return best

    c111 = short_cyc((1, 1, 1))
    c211 = short_cyc((2, 1, 1))

    # Spectrum: global lam2 and NEW-FIBER orthogonal complement over M_{p^{n-1}}!
    if N <= 400:
        ev = np.sort(eigvalsh(A.toarray()))[::-1]
        lam2_glob = float(ev[1]) if N >= 2 else 0.0
    else:
        ev_hi = np.sort(eigsh(A, k=6, which="LA", return_eigenvectors=False))[::-1]
        lam2_glob = float(ev_hi[1])

    lam_new = None
    if n == 1:
        lam_new = lam2_glob
    else:
        # Build fiber projection P_old (mean over each (a%prev_mod, b%prev_mod, c%prev_mod) group!)
        groups = collections.defaultdict(list)
        for i, (a, b, c) in enumerate(pts):
            groups[(a % prev_mod, b % prev_mod, c % prev_mod)].append(i)
        grp_lists = [np.array(v, dtype=np.int32) for v in groups.values() if len(v) > 1]
        # Lanczos on P_new A P_new (or exact dense if N <= 600)
        if not grp_lists:
            lam_new = lam2_glob
        elif N <= 600:
            Q_cols = []
            for gl in grp_lists:
                k = len(gl)
                B_loc = np.eye(k) - np.ones((k, k)) / k
                u, s, _ = np.linalg.svd(B_loc)
                for c_idx in range(k - 1):
                    v = np.zeros(N); v[gl] = u[:, c_idx]
                    Q_cols.append(v)
            Q = np.column_stack(Q_cols)
            ev_new = np.sort(eigvalsh(Q.T @ A.toarray() @ Q))[::-1]
            lam_new = float(ev_new[0])
        else:
            from scipy.linalg import eigh_tridiagonal
            def proj_new(x):
                y = x.copy()
                # Fast group mean subtraction
                for gl in grp_lists:
                    y[gl] -= y[gl].mean()
                return y
            steps = min(220, N - 2)
            idx_a = np.arange(1, N + 1, dtype=np.float64)
            v = proj_new(np.cos(idx_a * 0.6366197723675814) + np.sin(idx_a * 1.4142135623730951))
            v /= np.linalg.norm(v)
            vp = np.zeros_like(v)
            alphas = np.zeros(steps); betas = np.zeros(steps); beta = 0.0; m_done = 0
            for j in range(steps):
                w = proj_new(A.dot(v))
                if j > 0: w -= beta * vp
                al = float(np.dot(v, w)); w -= al * v
                bn = float(np.linalg.norm(w))
                alphas[j] = al; betas[j] = bn; m_done = j + 1
                if bn < 1e-13: break
                vp = v; v = w / bn; beta = bn
            ev_t = eigh_tridiagonal(alphas[:m_done], betas[:m_done - 1], eigvals_only=True)
            lam_new = float(ev_t[-1])

    ram = 2.0 * math.sqrt(2.0) / 3.0
    return {
        "p": p, "n": n, "mod": mod, "orbit_size": N, "bipartite": bipartite,
        "ecc_111": ecc, "mean_dist": round(mean_d, 6),
        "cyc_111": c111, "cyc_211": c211,
        "lam2_global": round(lam2_glob, 8), "lam_new": round(lam_new, 8),
        "new_minus_ram": round(lam_new - ram, 8),
        "seconds": round(time.time() - t0, 2),
    }


# =============================================================================
# MODULE L2: PSL(2,7) HIDDEN INVARIANT + A_6 (|G|=360) PRODUCT REPLACEMENT
# =============================================================================

def analyze_psl27_hidden():
    raw = [(a, b, c, d) for a, b, c, d in itertools.product(range(7), repeat=4) if (a*d - b*c) % 7 == 1]
    def canon(m): return min(m, tuple((-x) % 7 for x in m))
    elems = sorted(set(canon(m) for m in raw))
    elems.remove((1, 0, 0, 1)); elems = [(1, 0, 0, 1)] + elems
    idx = {e: i for i, e in enumerate(elems)}
    order = len(elems)  # 168
    def mm4(m1, m2):
        return ((m1[0]*m2[0]+m1[1]*m2[2])%7, (m1[0]*m2[1]+m1[1]*m2[3])%7,
                (m1[2]*m2[0]+m1[3]*m2[2])%7, (m1[2]*m2[1]+m1[3]*m2[3])%7)
    mul = [[idx[canon(mm4(elems[i], elems[j]))] for j in range(order)] for i in range(order)]
    inv = [next(j for j in range(order) if mul[i][j] == 0) for i in range(order)]

    from relays.a2_l_b2_b3_followups.a2_l_b2_b3 import compute_aut_group_fast, generates_group
    auts = compute_aut_group_fast(order, mul)  # 336

    seen = bytearray(order * order); reps = []; rep_of = {}
    for a in range(1, order):
        for b in range(1, order):
            if seen[a * order + b]: continue
            if not generates_group((a, b), order, mul): continue
            cid = len(reps); reps.append((a, b))
            for phi in auts:
                ia = phi[a] * order + phi[b]
                if not seen[ia]: seen[ia] = 1; rep_of[ia] = cid

    n_c = len(reps)
    adj = [[] for _ in range(n_c)]
    for cid, (a, b) in enumerate(reps):
        nbrs = {
            rep_of[inv[a] * order + b], rep_of[a * order + inv[b]], rep_of[b * order + a],
            rep_of[mul[a][b] * order + b], rep_of[mul[a][inv[b]] * order + b],
            rep_of[mul[b][a] * order + b], rep_of[mul[inv[b]][a] * order + b],
            rep_of[a * order + mul[b][a]], rep_of[a * order + mul[b][inv[a]]],
            rep_of[a * order + mul[a][b]], rep_of[a * order + mul[inv[a]][b]],
        }
        nbrs.discard(cid); adj[cid] = sorted(nbrs)

    vis = [False] * n_c; comps = []
    for s in range(n_c):
        if vis[s]: continue
        c = []; dq = collections.deque([s]); vis[s] = True
        while dq:
            u = dq.popleft(); c.append(u)
            for v in adj[u]:
                if not vis[v]: vis[v] = True; dq.append(v)
        comps.append(c)
    comps.sort(key=len, reverse=True)

    # Check exact SL(2, 7) Schur lift invariant tr([A, B]) AND pair chirality (a^-1, b^-1) on EVERY component!
    def inv4(m): return (m[3], (-m[1]) % 7, (-m[2]) % 7, m[0])
    comp_summaries = []
    for ci, c in enumerate(comps):
        tr_sl_set = set()
        chi_targets = set()
        for cid in c:
            a, b = reps[cid]
            A, B = elems[a], elems[b]
            Ai, Bi = inv4(A), inv4(B)
            comm = mm4(mm4(A, B), mm4(Ai, Bi))
            tr_sl = (comm[0] + comm[3]) % 7
            tr_sl_set.add(tr_sl)
            inv_cid = rep_of[inv[a] * order + inv[b]]
            for ti, tc in enumerate(comps):
                if inv_cid in tc: chi_targets.add(ti)
        comp_summaries.append({
            "comp_idx": ci, "size": len(c),
            "sl2_7_commutator_traces_mod7": sorted(tr_sl_set),
            "inverse_pair_maps_to_comp": sorted(chi_targets),
        })
    return {"group": "PSL(2,7)", "n_classes": n_c, "components": comp_summaries}


def analyze_a6_product_replacement():
    t0 = time.time()
    def par(p): return sum(1 for i in range(6) for j in range(i+1,6) if p[i] > p[j]) % 2
    elems = [p for p in itertools.permutations(range(6)) if par(p) == 0]
    id_e = (0, 1, 2, 3, 4, 5)
    elems.remove(id_e); elems = [id_e] + elems
    idx = {e: i for i, e in enumerate(elems)}
    order = len(elems)  # 360
    # Build mul & inv
    mul = [[idx[tuple(a[b[k]] for k in range(6))] for b in elems] for a in elems]
    inv = [next(j for j in range(order) if mul[i][j] == 0) for i in range(order)]

    from relays.a2_l_b2_b3_followups.a2_l_b2_b3 import compute_aut_group_fast, generates_group
    auts = compute_aut_group_fast(order, mul)  # |Aut(A_6)| = 1,440

    seen = bytearray(order * order); reps = []; rep_of = {}
    for a in range(1, order):
        for b in range(1, order):
            if seen[a * order + b]: continue
            if not generates_group((a, b), order, mul): continue
            cid = len(reps); reps.append((a, b))
            for phi in auts:
                ia = phi[a] * order + phi[b]
                if not seen[ia]: seen[ia] = 1; rep_of[ia] = cid

    n_c = len(reps)
    adj = [[] for _ in range(n_c)]
    for cid, (a, b) in enumerate(reps):
        nbrs = {
            rep_of[inv[a] * order + b], rep_of[a * order + inv[b]], rep_of[b * order + a],
            rep_of[mul[a][b] * order + b], rep_of[mul[a][inv[b]] * order + b],
            rep_of[mul[b][a] * order + b], rep_of[mul[inv[b]][a] * order + b],
            rep_of[a * order + mul[b][a]], rep_of[a * order + mul[b][inv[a]]],
            rep_of[a * order + mul[a][b]], rep_of[a * order + mul[inv[a]][b]],
        }
        nbrs.discard(cid); adj[cid] = sorted(nbrs)

    vis = [False] * n_c; comps = []
    for s in range(n_c):
        if vis[s]: continue
        c = []; dq = collections.deque([s]); vis[s] = True
        while dq:
            u = dq.popleft(); c.append(u)
            for v in adj[u]:
                if not vis[v]: vis[v] = True; dq.append(v)
        comps.append(c)
    comps.sort(key=len, reverse=True)

    # Check commutator conjugacy classes & orders on A_6 components
    ords = []
    for a in range(order):
        x, k = a, 1
        while x != 0: x = mul[x][a]; k += 1
        ords.append(k)
    conj_id = [-1] * order; cc = 0
    for x in range(order):
        if conj_id[x] == -1:
            for g in range(order): conj_id[mul[mul[g][x]][inv[g]]] = cc
            cc += 1
    comm_ords = []
    conj_sets = []
    for c in comps:
        oset, cset = set(), set()
        for cid in c:
            a, b = reps[cid]
            cm = mul[mul[a][b]][mul[inv[a]][inv[b]]]
            oset.add(ords[cm]); cset.add(conj_id[cm])
        comm_ords.append(sorted(oset)); conj_sets.append(cset)
    all_conjs = [x for cs in conj_sets for x in cs]
    return {
        "group": "A6", "order": order, "aut_order": len(auts),
        "aut_classes": n_c, "n_t_systems": len(comps),
        "t_system_sizes": [len(c) for c in comps],
        "comm_orders_by_comp": comm_ords,
        "comm_conj_disjoint": (len(all_conjs) == len(set(all_conjs))),
        "seconds": round(time.time() - t0, 2),
    }


# =============================================================================
# MODULE L3: NATIVE CUNTZ-KRIEGER / PISOT C*-ALGEBRAS (K_0, K_1, KMS beta_c)
# =============================================================================

def fast_int_snf_diag(mat_list):
    """Fast pure-Python exact integer SNF invariant factor extraction using smallest-|entry| pivoting."""
    m = len(mat_list)
    A = [list(row) for row in mat_list]
    diag = []
    for k in range(m):
        while True:
            # Find smallest nonzero abs entry in A[k:, k:]
            best = None; br = bc = -1
            for r in range(k, m):
                row = A[r]
                for c in range(k, m):
                    v = abs(row[c])
                    if v > 0 and (best is None or v < best):
                        best = v; br = r; bc = c
                        if best == 1: break
                if best == 1: break
            if best is None:
                diag.extend([0] * (m - k))
                return diag
            if br != k: A[k], A[br] = A[br], A[k]
            if bc != k:
                for r in range(k, m): A[r][k], A[r][bc] = A[r][bc], A[r][k]
            if A[k][k] < 0:
                for c in range(k, m): A[k][c] = -A[k][c]
            piv = A[k][k]
            # Eliminate row k and col k
            changed = False
            for r in range(k + 1, m):
                if A[r][k] != 0:
                    q = A[r][k] // piv
                    if q != 0:
                        for c in range(k, m): A[r][c] -= q * A[k][c]
                    if A[r][k] != 0: changed = True
            for c in range(k + 1, m):
                if A[k][c] != 0:
                    q = A[k][c] // piv
                    if q != 0:
                        for r in range(k, m): A[r][c] -= q * A[r][k]
                    if A[k][c] != 0: changed = True
            if changed:
                continue
            # Also check if any remaining entry in submatrix is not divisible by piv
            bad_r = bad_c = -1
            for r in range(k + 1, m):
                for c in range(k + 1, m):
                    if A[r][c] % piv != 0:
                        bad_r, bad_c = r, c; break
                if bad_r != -1: break
            if bad_r != -1:
                for c in range(k, m): A[k][c] += A[bad_r][c]
                continue
            # All entries in row k / col k (except A[k][k]) are 0 and divide submatrix!
            if all(A[r][k] == 0 for r in range(k + 1, m)) and all(A[k][c] == 0 for c in range(k + 1, m)):
                diag.append(piv)
                break
    return diag


def analyze_cstar_operator(name: str, A_int):
    m = len(A_int)
    I_minus_AT = [[(1 if i == j else 0) - A_int[j][i] for j in range(m)] for i in range(m)]
    if m <= 12:
        M = sp.Matrix(A_int)
        S, _, _ = smith_normal_decomp(sp.eye(m) - M.T)
        diag = [abs(int(S[i, i])) for i in range(m)]
    else:
        diag = fast_int_snf_diag(I_minus_AT)
    rank_k1 = diag.count(0)  # kernel of I - A^T = free rank of K_0 AND rank of K_1!
    torsion = [d for d in diag if d > 1]
    ev = np.sort(np.linalg.eigvals(np.array(A_int, dtype=np.float64)).real)[::-1]
    lam_pf = float(ev[0])
    beta_c = math.log(lam_pf) if lam_pf > 0 else None
    gap = round(float(ev[0] - ev[1]) / lam_pf, 8) if (m >= 2 and lam_pf > 0) else None
    return {
        "name": name, "dim": m, "K0_free_rank": rank_k1, "K0_torsion": torsion,
        "K1_rank": rank_k1, "lambda_PF": round(lam_pf, 8),
        "beta_c": round(beta_c, 8) if beta_c is not None else None,
        "norm_gap": gap,
    }


def run_L3():
    rows = []
    # 1. Canonical Pisot substitutions: Fibonacci, Tribonacci, Narayana
    rows.append(analyze_cstar_operator("Fib_shift", [[1, 1], [1, 0]]))
    rows.append(analyze_cstar_operator("Trib_shift", [[1, 1, 1], [1, 0, 0], [0, 1, 0]]))
    rows.append(analyze_cstar_operator("Narayana_shift", [[1, 0, 1], [1, 0, 0], [0, 1, 0]]))

    # 2. Abelian End(F_2) endomorphism integer transition matrices (from V2):
    rows.append(analyze_cstar_operator("EndF2_sq_2_1", [[2, 0], [0, 1]]))
    rows.append(analyze_cstar_operator("EndF2_pd_ab_aa", [[1, 1], [2, 0]]))
    rows.append(analyze_cstar_operator("EndF2_sym_21_12", [[2, 1], [1, 2]]))
    rows.append(analyze_cstar_operator("EndF2_skew_aaab_b", [[3, 1], [0, 1]]))
    rows.append(analyze_cstar_operator("EndF2_det5_aab_abb2", [[2, 1], [1, 3]]))

    # 3. 3-adic Markoff lumped integer matrix 3 * cnt * M_a for n = 2, 3, 4 (sizes 6, 18, 54)
    for n in (2, 3, 4):
        mod = 3 ** n
        states = [a for a in range(1, mod) if a % 3 != 0]
        m = len(states)
        idx = {a: i for i, a in enumerate(states)}
        cnt = 4 * (3 ** (n - 1))
        # Exact integer step matrix W_Ma = 3*cnt * M_a = 2*cnt*I + integer transition counts!
        W = np.zeros((m, m), dtype=int)
        for i, a in enumerate(states):
            W[i, i] += 2 * cnt
            for b in range(1, mod):
                if b % 3 == 0: continue
                # Solve c^2 - 3abc + a^2 + b^2 = 0 mod 3^n quickly by brute for n <= 4 or Hensel for n=5!
                for c0 in (1, 2):
                    if (a*a + b*b + c0*c0 - 3*a*b*c0) % 3 != 0: continue
                    c = c0; p3 = 3
                    while p3 < mod:
                        F = a*a + b*b + c*c - 3*a*b*c
                        q = (F // p3) % 3
                        c += ((q * (c % 3)) % 3) * p3
                        p3 *= 3
                    ap = (3 * b * c - a) % mod
                    W[i, idx[ap]] += 1
        rows.append(analyze_cstar_operator(f"Markoff_Ma_n{n}_int", W.tolist()))

    # 4. Coupled Whole-Weave X_gen integer matrix rebuilt directly from Arc C1 definition (L <= 8, 69 primitive classes)
    # Build primitive conjugacy classes of SL(2, Z)_+ = <L, R> up to length 8:
    # Actually read directly from arcC's exact generators or rebuild canonically:
    # Each cyclic positive word in {L, R} of length <= 8 (primitive under cyclic shifts):
    words_set = set()
    by_len = {}
    for L_w in range(1, 9):
        for bits in itertools.product(("L", "R"), repeat=L_w):
            w = "".join(bits)
            # check primitive
            if any(w == (w[:d] * (L_w // d)) for d in range(1, L_w) if L_w % d == 0):
                continue
            rots = [w[k:] + w[:k] for k in range(L_w)]
            cw = min(rots)
            if cw not in words_set:
                words_set.add(cw)
                by_len[cw] = rots
    nodes = sorted(words_set)
    # Verify 69 classes! (Count: L=1:2, L=2:1, L=3:2, L=4:3, L=5:6, L=6:9, L=7:18, L=8:30 -> sum=71?
    # Wait: Arc C1 dropped L^1=2? Or excluded pure L, R? 71 - 2 = 69 primitive hyperbolic words! Hyperbolic iff contains BOTH L and R!)
    hyp_nodes = [w for w in nodes if "L" in w and "R" in w]
    assert len(hyp_nodes) == 69
    nh = len(hyp_nodes)
    hidx = {w: i for i, w in enumerate(hyp_nodes)}
    # Coupled adjacency: extension (inserting 1 letter L/R into some rotation and reducing to cyclic minimal) + same-trace/isotrace coupling!
    # Check extension + swap adjacency cleanly:
    A_ext = np.zeros((nh, nh), dtype=int)
    def canon_rot(w): return min(w[k:] + w[:k] for k in range(len(w)))
    def is_prim(w): return not any(w == w[:d]*(len(w)//d) for d in range(1, len(w)) if len(w)%d==0)
    for i, w in enumerate(hyp_nodes):
        for ch in ("L", "R"):
            for k in range(len(w)):
                rot = w[k:] + w[:k]
                nw = rot + ch
                if is_prim(nw):
                    cn = canon_rot(nw)
                    if cn in hidx and cn != w:
                        j = hidx[cn]; A_ext[i, j] = 1; A_ext[j, i] = 1
    rows.append(analyze_cstar_operator("Weave_Xgen_ext_69", A_ext.tolist()))

    # Compare 2T quotient shifts (H_1=0) vs H_1=Z for m004 and m207? Wait: 2T matrix of (L, R) vs -(LR)^2!
    # On 2T = SL(2, F_3) left-multiplication Cayley walk of m004 (<LR^{-1}?> or cusp generators L, R) vs m207 (-(LR)^2)!
    return rows


def main():
    t0 = time.time()
    print("=== MODULE L1: PRIME MARKOFF TOWERS p = 2, 3, 5, 7, 11 ===", flush=True)
    l1_rows = []
    targets = [(2, 1), (2, 2), (2, 3), (2, 4), (2, 5), (2, 6),
               (3, 1), (3, 2), (3, 3), (3, 4), (3, 5),
               (5, 1), (5, 2), (5, 3),
               (7, 1), (7, 2), (7, 3),
               (11, 1), (11, 2)]
    for p, n in targets:
        r = analyze_markoff_prime_level(p, n)
        l1_rows.append(r)
        print(f"  p={p:2d} n={n} mod={r['mod']:5d} |O|={r['orbit_size']:6d} bip={str(r['bipartite']):5s} ecc={r['ecc_111']:2d} c111={r['cyc_111']} c211={r['cyc_211']} lam2={r['lam2_global']:.6f} new={r['lam_new']:.6f} vsRam={r['new_minus_ram']:+.6f} [{r['seconds']}s]", flush=True)

    print("\n=== MODULE L2: PSL(2, 7) HIDDEN INVARIANT & A_6 ===", flush=True)
    l2_psl = analyze_psl27_hidden()
    print("  PSL(2,7) hidden check:", l2_psl, flush=True)
    l2_a6 = analyze_a6_product_replacement()
    print("  A_6 Gamma_2:", l2_a6, flush=True)

    print("\n=== MODULE L3: NATIVE C*-ALGEBRA (K_0, K_1, KMS beta_c) ===", flush=True)
    l3_rows = run_L3()
    for r in l3_rows:
        print(f"  {r['name']:22s} dim={r['dim']:3d} K0_rk={r['K0_free_rank']:2d} K0_tor={r['K0_torsion'][:6]} lambda_PF={r['lambda_PF']:12.6f} beta_c={r['beta_c']} gap={r['norm_gap']}", flush=True)

    out = {
        "pack": "A2-L-CLOSURE1",
        "firewall": "0 of 19",
        "L1_prime_markoff_towers": l1_rows,
        "L2_psl27_hidden": l2_psl,
        "L2_a6_product_replacement": l2_a6,
        "L3_native_cstar_kms": l3_rows,
        "seconds": round(time.time() - t0, 2),
    }
    out_bytes = (json.dumps(out, indent=2, sort_keys=True) + "\n").encode("utf-8")
    (HERE / "closure1_out.json").write_bytes(out_bytes)
    sha = hashlib.sha256(out_bytes).hexdigest()
    (HERE / "OUTPUT_SHA256.txt").write_text(f"{sha}  closure1_out.json\n")

    src = {
        "seat": "agy-002",
        "script": "relays/a2_l_closure1/a2_l_closure1.py",
        "report": "relays/a2_l_closure1/REPORT_CLOSURE1.md",
    }
    plates = {
        "l1_prime_markoff_new_eig_plate.json": {
            "format": "plate-data/1",
            "x": {"label": "tower level n (modulus p^n)"},
            "y": {"label": "new-fiber top eigenvalue in 3-regular T_V"},
            "series": [
                {"name": f"p = {p}", "points": [[r["n"], r["lam_new"]] for r in l1_rows if r["p"] == p]}
                for p in (2, 3, 5, 7)
            ],
            "source": src,
            "note": "New-fiber top eigenvalue across prime Markoff towers M_{p^n} for p = 2, 3, 5, 7.",
        },
        "l1_prime_markoff_global_lam2_plate.json": {
            "format": "plate-data/1",
            "x": {"label": "prime modulus p (at n = 1, 2)"},
            "y": {"label": "global second eigenvalue lambda_2(T_V)"},
            "series": [
                {"name": "n = 1 (mod p)", "points": [[r["p"], r["lam2_global"]] for r in l1_rows if r["n"] == 1]},
                {"name": "n = 2 (mod p^2)", "points": [[r["p"], r["lam2_global"]] for r in l1_rows if r["n"] == 2]},
            ],
            "source": src,
            "note": "Global second eigenvalue of T_V across Markoff orbits M_p and M_{p^2} for primes p = 2, 3, 5, 7, 11.",
        },
    }
    for fn, pd in plates.items():
        (HERE / fn).write_text(json.dumps(pd, indent=2) + "\n")
    print(f"DONE CLOSURE1 in {time.time() - t0:.2f}s (sha={sha[:16]})")


if __name__ == "__main__":
    main()
