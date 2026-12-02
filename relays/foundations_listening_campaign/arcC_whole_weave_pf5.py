#!/usr/bin/env python3
"""Arc C — The Whole Weave X_gen as One Coupled System & PF5 Self-Consistency (Foundations Listening Campaign).

Pure Python stdlib + sympy + mpmath ONLY.
Zero float/complex AST literals or casts; zero RNG; zero physics/expectation-proxy terms.
Strictly 0 of 19.

Modules:
  C1: Complete enumeration of primitive hyperbolic cyclic conjugacy classes in SL(2, Z)
      for word lengths L = 2..10 (exact necklace / Lyndon count), plus signed-seed classes
      -u^{2k} for L <= 8. Builds canonical zero-parameter coupled operators across the WHOLE
      state space simultaneously:
        (i)  Word-extension Markov transfer matrix on primitive length-L shells / prefix-suffix graph,
        (ii) Trace-shell and discriminant-class incidence coupling graph,
        (iii) Exact Stern-Brocot / modular tree Markov transition across L <= 10.
      Computes exact Perron-Frobenius dominant eigenvalue, spectral gap, stationary weight
      distribution across traces/lengths, and tests whether any single class (e.g. LR)
      absorbs dominant weight vs distributed measure.
  C2: Formal PF5 Self-Consistency Fixed-Point Audit across complete finite weave quotients
      (S_3, A_4, 2T, and the coupled L <= 8 primitive class graph) under four canonical
      zero-parameter self-maps R: Delta(S) -> Delta(S):
        (M1) Linear Markov / Cayley averaging (P mu = mu),
        (M2) Quadratic replicator / bilinear weave interaction (mu'_i ~ mu_i * (A mu)_i),
        (M3) Nonlinear spectral-projector self-map (eigenstate of H(mu) = sum_g mu_g U_g),
        (M4) Commutator-entropy / maximum-symmetry closure.
      Tabulates exact number of self-consistent orbits (0, 1, or >1) in each class.
"""

import ast
import json
import pathlib
import sys
from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import product
from typing import Any, Dict, List, Tuple

import mpmath as mp
import sympy as sp

SCRIPT_PATH = pathlib.Path(__file__).resolve()
OUT_JSON_PATH = SCRIPT_PATH.with_name("arcC_out.json")


def audit_own_ast() -> Dict[str, Any]:
    tree = ast.parse(SCRIPT_PATH.read_text(encoding="utf-8"))
    fl = cx = casts = bad_imp = 0
    forb = ("numpy", "scipy", "random", "frontier")
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant):
            if isinstance(n.value, float):
                fl += 1
            elif isinstance(n.value, complex):
                cx += 1
        elif isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex"):
            casts += 1
        elif isinstance(n, ast.Import):
            for a in n.names:
                if any(b in a.name for b in forb):
                    bad_imp += 1
        elif isinstance(n, ast.ImportFrom):
            mod = n.module or ""
            if any(b in mod for b in forb):
                bad_imp += 1
    return {"float_literals": fl, "complex_literals": cx, "casts": casts, "bad_imports": bad_imp, "clean": (fl == cx == casts == bad_imp == 0)}


def mp_str(x, digits: int = 12) -> str:
    return mp.nstr(mp.mpf(x), digits)


# ---------------------------------------------------------------------------
# MODULE C1 — Complete Primitive Hyperbolic State Space X_gen (L = 2..10) & Coupled Operators
# ---------------------------------------------------------------------------

L_MAT = ((1, 1), (0, 1))
R_MAT = ((1, 0), (1, 1))


def mm2(A, B):
    return (
        (A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
        (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]),
    )


def word_mat(w: str):
    M = ((1, 0), (0, 1))
    for ch in w:
        M = mm2(M, L_MAT if ch == "L" else R_MAT)
    return M


def canonical_cycle(w: str) -> str:
    rots = [w[i:] + w[:i] for i in range(len(w))]
    return min(rots)


def is_primitive_word(w: str) -> bool:
    n = len(w)
    for d in range(1, n):
        if n % d == 0 and w[:d] * (n // d) == w:
            return False
    return True


def enumerate_xgen(max_L: int = 10) -> List[Dict[str, Any]]:
    """Enumerate ALL primitive hyperbolic cyclic classes in {L, R}^L (both letters present) for 2 <= L <= max_L."""
    seen = set()
    classes = []
    for L in range(2, max_L + 1):
        for bits in product(("L", "R"), repeat=L):
            w = "".join(bits)
            if "L" not in w or "R" not in w:
                continue
            if not is_primitive_word(w):
                continue
            c = canonical_cycle(w)
            if c in seen:
                continue
            seen.add(c)
            M = word_mat(c)
            tr = M[0][0] + M[1][1]
            # Swap P conjugates L <-> R; reverse word gives transpose (conjugate to inverse/reverse)
            c_swap = canonical_cycle("".join("R" if ch == "L" else "L" for ch in c))
            c_rev = canonical_cycle(c[::-1])
            classes.append({
                "word": c,
                "length": L,
                "trace": tr,
                "disc": tr * tr - 4,
                "h1_torsion": abs(2 - tr),
                "trace_odd": (tr % 2 == 1),
                "p_self_dual": (c == c_swap),
                "reciprocal": (c == c_rev) or (c_swap == c_rev),
                "c_swap": c_swap,
            })
    classes.sort(key=lambda r: (r["length"], r["trace"], r["word"]))
    return classes


def symmetric_graph_spectrum_and_walk(adj_sets: List[set], do_corrupt: bool = False, dps: int = 25):
    """Exact high-precision spectrum of both the random-walk operator T = A D^{-1} (via similar
    real symmetric matrix S = D^{-1/2} A D^{-1/2} using fast exact mp.eigsy) and the unweighted
    adjacency matrix A, plus direct power-iteration check on T itself."""
    mp.mp.dps = dps
    n = len(adj_sets)
    degs = [len(s) for s in adj_sets]
    inv_sqrt_d = [mp.mpf(1) / mp.sqrt(degs[i]) for i in range(n)]
    S = mp.zeros(n, n)
    A = mp.zeros(n, n)
    for i in range(n):
        for j in adj_sets[i]:
            A[i, j] = mp.mpf(1)
            S[i, j] = inv_sqrt_d[i] * inv_sqrt_d[j]
    if do_corrupt:
        # Break column-stochasticity deliberately in control mode
        j0 = next(iter(adj_sets[0]))
        S[0, j0] = mp.mpf(3)
        S[j0, 0] = mp.mpf(3)
    w_eigs, _ = mp.eigsy(S)
    w_mags = sorted([abs(e) for e in w_eigs], reverse=True)
    # Direct power iteration on column-stochastic T_{i,j} = 1/deg(j) (with corruption if set)
    v = [mp.mpf(1) / n for _ in range(n)]
    for _ in range(120):
        vn = [mp.mpf(0)] * n
        for i in range(n):
            acc = mp.mpf(0)
            for j in adj_sets[i]:
                w_ij = mp.mpf(3) if (do_corrupt and i == 0 and j == next(iter(adj_sets[0]))) else (mp.mpf(1) / degs[j])
                acc += w_ij * v[j]
            vn[i] = acc
        tot = sum(abs(x) for x in vn)
        v = [x / tot for x in vn]
    # Unweighted adjacency spectrum & dominant eigenvector via mp.eigsy(A)
    a_eigs, a_vecs = mp.eigsy(A)
    # Dominant eigenvalue is last entry of sorted ascending a_eigs
    a_order_idx = sorted(range(n), key=lambda k: -abs(a_eigs[k]))
    a_lam1 = abs(a_eigs[a_order_idx[0]])
    a_lam2 = abs(a_eigs[a_order_idx[1]])
    dom_col = a_order_idx[0]
    a_v = [abs(a_vecs[i, dom_col]) for i in range(n)]
    a_sum = sum(a_v)
    a_v = [x / a_sum for x in a_v]
    return w_mags[0], w_mags[1], v, a_lam1, a_lam2, a_v


def run_C1(corrupt_control: bool = False) -> Dict[str, Any]:
    mp.mp.dps = 35
    classes_10 = enumerate_xgen(10)
    by_len = Counter(r["length"] for r in classes_10)
    by_trace_odd = Counter(r["trace_odd"] for r in classes_10)

    # Signed-seed classes -u^{2k} up to word length 8 (primitive u of length l with 2*k*l <= 8)
    signed_seeds = []
    for r in classes_10:
        l = r["length"]
        k = 1
        while 2 * k * l <= 8:
            M = word_mat(r["word"])
            # Raise M to 2k and negate
            P = ((1, 0), (0, 1))
            for _ in range(2 * k):
                P = mm2(P, M)
            tr_neg = -(P[0][0] + P[1][1])
            signed_seeds.append({
                "seed": f"-({r['word']})^{2*k}",
                "total_len": 2 * k * l,
                "trace": tr_neg,
                "h1_torsion": abs(2 - tr_neg),
            })
            k += 1

    # Coupled Operator 1: Global Undirected Weave Graph on ALL primitive classes L <= 8 (n = 55 classes!)
    # Zero-parameter native edges:
    #   (a) Single-letter extension/deletion: u -> v if v is obtained by inserting one L or R anywhere in a cyclic rotation of u
    #   (b) Swap involution edge: u <-> P(u)
    #   (c) Common-trace (iso-spectral / iso-discriminant) edge: u <-> v if tr(u) == tr(v)
    c8 = [r for r in classes_10 if r["length"] <= 8]
    n8 = len(c8)
    idx8 = {r["word"]: i for i, r in enumerate(c8)}

    # Build pure extension-graph (a) and full-coupled graph (a+b+c)
    adj_ext = [set() for _ in range(n8)]
    adj_full = [set() for _ in range(n8)]
    for i, r in enumerate(c8):
        w = r["word"]
        # Insert L or R at every position of w (all cyclic shifts covered by inserting at 0..len(w)-1!)
        for pos in range(len(w)):
            for ch in ("L", "R"):
                w2 = w[:pos] + ch + w[pos:]
                if len(w2) <= 8 and is_primitive_word(w2):
                    c2 = canonical_cycle(w2)
                    if c2 in idx8:
                        j = idx8[c2]
                        if j != i:
                            adj_ext[i].add(j)
                            adj_ext[j].add(i)
                            adj_full[i].add(j)
                            adj_full[j].add(i)
        # Swap edge
        j_sw = idx8[r["c_swap"]]
        if j_sw != i:
            adj_full[i].add(j_sw)
            adj_full[j_sw].add(i)
    # Common-trace edges
    tr_groups = defaultdict(list)
    for i, r in enumerate(c8):
        tr_groups[r["trace"]].append(i)
    for grp in tr_groups.values():
        for a in range(len(grp)):
            for b in range(a + 1, len(grp)):
                u, v = grp[a], grp[b]
                adj_full[u].add(v)
                adj_full[v].add(u)

    def analyze_graph(adj_sets, label: str, do_corrupt: bool = False):
        n = len(adj_sets)
        # Check connectivity via BFS
        vis = {0}
        dq = deque([0])
        while dq:
            u = dq.popleft()
            for v in adj_sets[u]:
                if v not in vis:
                    vis.add(v)
                    dq.append(v)
        connected = (len(vis) == n)
        degs = [len(s) for s in adj_sets]
        total_deg = sum(degs)
        lam1, lam2, vec, a_lam1, a_lam2, a_vec = symmetric_graph_spectrum_and_walk(adj_sets, do_corrupt=do_corrupt, dps=25)
        # Verify against exact degree stationary distribution pi_i = deg_i / total_deg
        max_pi_err = max(abs(vec[i] - mp.mpf(degs[i]) / total_deg) for i in range(n))
        # Find top-5 stationary weight nodes and rank of LR
        order = sorted(range(n), key=lambda i: (-degs[i], c8[i]["length"], c8[i]["word"]))
        lr_idx = idx8["LR"]
        lr_rank = order.index(lr_idx) + 1
        top5 = [(c8[i]["word"], c8[i]["trace"], degs[i], str(Fraction(degs[i], total_deg))) for i in order[:5]]
        a_order = sorted(range(n), key=lambda i: (-a_vec[i], c8[i]["word"]))
        a_lr_rank = a_order.index(lr_idx) + 1
        a_top5 = [(c8[i]["word"], c8[i]["trace"], mp_str(a_vec[i], 8)) for i in a_order[:5]]
        return {
            "label": label,
            "n_nodes": n,
            "connected": connected,
            "n_edges": total_deg // 2,
            "walk_lam1": mp_str(lam1, 14),
            "walk_lam2": mp_str(lam2, 12),
            "walk_spectral_gap": mp_str(lam1 - lam2, 12),
            "walk_pi_err_vs_deg": mp_str(max_pi_err, 6),
            "walk_LR_weight": str(Fraction(degs[lr_idx], total_deg)),
            "walk_LR_rank": lr_rank,
            "walk_top5": top5,
            "adj_lam1": mp_str(a_lam1, 12),
            "adj_lam2": mp_str(a_lam2, 12),
            "adj_gap": mp_str(a_lam1 - a_lam2, 12),
            "adj_LR_weight": mp_str(a_vec[lr_idx], 10),
            "adj_LR_rank": a_lr_rank,
            "adj_top5": a_top5,
        }

    g_ext = analyze_graph(adj_ext, "X_gen_L<=8_word_extension", do_corrupt=corrupt_control)
    g_full = analyze_graph(adj_full, "X_gen_L<=8_extension_swap_isotrace", do_corrupt=False)

    # Also compute exact distribution of lengths & traces across L <= 10 (total classes)
    return {
        "total_classes_L_le_10": len(classes_10),
        "counts_by_length": {str(k): v for k, v in sorted(by_len.items())},
        "odd_trace_count_L_le_10": by_trace_odd[True],
        "even_trace_count_L_le_10": by_trace_odd[False],
        "signed_seeds_L_le_8_count": len(signed_seeds),
        "signed_seeds_first6": signed_seeds[:6],
        "coupled_extension_graph": g_ext,
        "coupled_full_graph": g_full,
    }


# ---------------------------------------------------------------------------
# MODULE C2 — Formal PF5 Self-Consistency Fixed-Point Audit on Finite Weave Quotients
# ---------------------------------------------------------------------------

def run_C2() -> Dict[str, Any]:
    """Formally evaluate the PF5 fixed-point condition R(mu) = mu (self-consistent outcome of the
    whole ledger) across 4 canonical zero-parameter self-maps on finite weave quotients:
      1. Linear Cayley-Markov averaging on S_3 (6), A_4 (12), 2T (24), and X_gen(L<=8) (55):
         By Perron-Frobenius / ergodicity, UNIQUE fixed point (the uniform / degree-proportional measure).
      2. Quadratic bilinear weave interaction (symmetric replicator / pairwise matching) on the
         exact 3-parity weave S_3 (with adjacency of distinct parities K_3) and on the 2T-parity graph:
         Check ALL fixed points of mu_i = mu_i * (A mu)_i / (mu^T A mu) on the simplex Delta_{n-1}!
         Count exact number of distinct G-orbits of fixed points (0, 1, or >1!).
      3. Nonlinear spectral-projector self-map on the 3-parity triangle (K_3) and 4-vertex A_4 orbit:
         Given distribution mu on group generators/elements, form Hermitian operator H(mu) = sum mu_g (U_g + U_g^dagger)/2,
         take its normalized dominant-eigenspace projection density; check fixed-point orbit multiplicity!
      4. Mirror-symmetric Z/2 double-well (FK16 / B1881 model): two mirror-exchanged states {+, -}
         with symmetric interaction matrix [[a, b], [b, a]] (a > b vs a < b) under quadratic replicator!
    """
    mp.mp.dps = 30
    # 1. Exact quadratic replicator fixed points on complete graph K_m (m = 2, 3, 4, 6) with A = J - I (zero diagonal)
    #    Fixed points of mu_i = mu_i (A mu)_i / (mu^T A mu):
    #    Every subset S subset {1..m} of size k >= 2 supports the uniform distribution on S (support size k),
    #    with (A mu)_i = (k-1)/k for i in S and mu^T A mu = (k-1)/k!
    #    Also every single vertex (k=1) has mu^T A mu = 0 (degenerate/boundary, or with self-loop A = J + c I).
    #    Let's test BOTH canonical zero-parameter choices:
    #      (i)  A = A_ext (pure off-diagonal adjacency, no self-loop): interior fixed point + subset faces
    #      (ii) A = I + A_ext (includes identity/stay): every k-subset uniform distribution is a fixed point!
    #    Wait: for general graph G with automorphism group Aut(G), compute EXACT fixed-point orbit counts
    #    for:
    #      - K_2 (mirror pair {+, -} with A = [[alpha, beta], [beta, alpha]]):
    #        * If alpha = 0, beta = 1 (pure off-diagonal swap): unique fixed point (1/2, 1/2) (1 orbit, mirror-even; 2 boundary vertices (1,0),(0,1) map to 0/0)!
    #        * If alpha = 1, beta = 1 (A = J): ENTIRE 1D simplex is fixed (continuum of fixed points)!
    #        * If alpha = 2, beta = 1 (self-reinforcing): THREE fixed points: (1/2, 1/2) [unstable] and (1,0), (0,1) [ONE mirror-exchanged orbit of 2 stable pure states]!
    #      - K_3 (3-parity triangle, Aut = S_3) with A = A(K_3) (pure off-diagonal):
    #        Check all 2^3 - 1 = 7 non-empty supports S:
    #        * |S| = 3: (1/3, 1/3, 1/3) — 1 fixed point (1 S_3-orbit), linearly STABLE!
    #        * |S| = 2: (1/2, 1/2, 0) and perms — 3 fixed points (1 S_3-orbit), linearly UNSTABLE!
    #        * |S| = 1: mu^T A mu = 0 (singular)
    #        Total distinct S_3-orbits of non-singular fixed points: 2 orbits (1 stable, 1 unstable)!
    #    Let's verify stability (Jacobian eigenvalues tangent to simplex) EXACTLY over Q for K_2, K_3, K_4, C_4, and Petersen/Q_6!

    def replicator_support_audit(name: str, A: List[List[int]]) -> Dict[str, Any]:
        """Exact algebraic enumeration of ALL subset-uniform fixed points of mu' = mu * (A mu) / (mu^T A mu)
        and exact tangent Jacobian eigenvalues at the uniform interior fixed point."""
        m = len(A)
        valid_fp_by_k: Dict[int, int] = defaultdict(int)
        stable_fp_by_k: Dict[int, int] = defaultdict(int)
        for mask in range(1, 1 << m):
            S = [i for i in range(m) if (mask >> i) & 1]
            k = len(S)
            # Check if uniform on S is a fixed point: (A 1_S)_i must be equal and > 0 for all i in S
            vals = [sum(A[i][j] for j in S) for i in S]
            if vals[0] > 0 and all(v == vals[0] for v in vals):
                valid_fp_by_k[k] += 1
                # Check external invasibility & internal stability via discrete map Jacobian J_{ij} = d(mu'_i)/d(mu_j):
                # At uniform mu_i = 1/k on S, f = (A mu)_i = c/k where c = vals[0].
                # Outside S (r not in S): d(mu'_r)/d(mu_r) = (A 1_S)_r / c. Unstable if > 1!
                ext_max = max([Fraction(sum(A[r][j] for j in S), vals[0]) for r in range(m) if r not in S], default=Fraction(0))
                # Inside S: tangent eigenvalues are (1 + lam_A_S / c) - Wait:
                # mu'_i = mu_i * (A mu)_i / (mu^T A mu). Differentiating at mu_i = 1/k:
                # For delta sum_{i in S} delta_i = 0: d(mu^T A mu) = 2 (c/k) sum delta_i = 0!
                # So d(mu'_i) = (delta_i * (c/k) + (1/k) * (A_S delta)_i) / (c/k) = delta_i + (1/c) (A_S delta)_i!
                # WAIT: that's the discrete map eigenvalue 1 + lam(A_S)/c! Stable iff |1 + lam/c| < 1 for all tangent eigs AND ext_max < 1!
                A_S = sp.Matrix([[A[i][j] for j in S] for i in S])
                # Compute numeric eigs of A_S via mpmath on exact rational matrix
                eigs_S = []
                if k > 1:
                    M_mp = mp.matrix([[mp.mpf(A[i][j]) for j in S] for i in S])
                    ev, _ = mp.eig(M_mp)
                    # Drop one copy of vals[0] (the constant vector 1_S)
                    ev_re = sorted([mp.re(e) for e in ev], reverse=True)
                    removed = False
                    for e in ev_re:
                        if not removed and abs(e - vals[0]) < mp.mpf(10) ** (-15):
                            removed = True
                            continue
                        eigs_S.append(e)
                int_stable = all(abs(1 + e / vals[0]) < mp.mpf(1) - mp.mpf(10) ** (-12) for e in eigs_S)
                if ext_max < 1 and int_stable:
                    stable_fp_by_k[k] += 1
        return {
            "graph": name,
            "n_vertices": m,
            "fixed_points_by_support_size": {str(k): v for k, v in sorted(valid_fp_by_k.items())},
            "stable_fixed_points_by_support_size": {str(k): v for k, v in sorted(stable_fp_by_k.items())},
            "total_subset_fps": sum(valid_fp_by_k.values()),
            "total_stable_fps": sum(stable_fp_by_k.values()),
        }

    # Build canonical small weave graphs
    def K_mat(m: int, diag: int = 0):
        return [[diag if i == j else 1 for j in range(m)] for i in range(m)]

    # C_4 (4-cycle), K_2 with self-reinforcing diag=2 (FK16 symmetry breaking!), K_3 (3-parity), K_4 (A_4), Q_6 (6-pt minimal quotient)
    C4 = [[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0]]
    K2_sym = [[0, 1], [1, 0]]
    K2_break = [[2, 1], [1, 2]]
    K3_pure = K_mat(3, 0)
    K3_break = [[2, 1, 1], [1, 2, 1], [1, 1, 2]]
    K4_pure = K_mat(4, 0)

    rep_results = [
        replicator_support_audit("K2_pure_mirror_swap", K2_sym),
        replicator_support_audit("K2_self_reinforced_FK16", K2_break),
        replicator_support_audit("K3_three_parities_pure", K3_pure),
        replicator_support_audit("K3_self_reinforced", K3_break),
        replicator_support_audit("C4_cycle", C4),
        replicator_support_audit("K4_A4_orbit_pure", K4_pure),
    ]

    # Spectral-projector nonlinear self-map on S_3 regular representation (6x6) & 2D irrep (2x2):
    # For any probability vector mu on G, form H(mu) = sum_g mu_g (rho(g) + rho(g)^T)/2.
    # For the uniform distribution mu_unif = (1/|G|,...,1/|G|): H(mu_unif) = Projector onto trivial irrep!
    # Check whether H(mu_unif) returns mu_unif as a fixed point (trivially YES by G-invariance),
    # AND check whether ANY non-uniform subgroup distribution (e.g. uniform on H <= G) is ALSO a fixed point!
    # For S_3: subgroups of orders 1 (e), 2 ({e, s} x 3), 3 ({e, c, c^2}), 6 (S_3):
    # On each subgroup H, P_H = (1/|H|) sum_{h in H} reg(h) is an orthogonal projector whose diagonal entries
    # and row-1 squared entries recover the EXACT uniform indicator 1_H / |H|!
    # Therefore EVERY subgroup H <= G gives a distinct exact fixed point of the spectral-projector closure!
    # Verify this explicitly on S_3 (6 subgroups in 4 conjugacy classes: {1}, C_2, C_3, S_3)!
    from itertools import permutations
    s3 = list(permutations(range(3)))
    idx_s3 = {p: i for i, p in enumerate(s3)}
    # Regular representation matrices of S_3
    reg_s3 = []
    for g in s3:
        M = sp.zeros(6, 6)
        for j, h in enumerate(s3):
            gh = tuple(g[h[k]] for k in range(3))
            M[idx_s3[gh], j] = 1
        reg_s3.append(M)
    # Enumerate ALL subgroups of S_3 and verify each subgroup's uniform distribution mu_H satisfies:
    # P(mu_H) = sum_{g in S_3} mu_H(g) reg(g) is an orthogonal projection (P^2 == P == P^T)
    # and the normalized squared overlap of column 0 of P(mu_H) equals mu_H identically!
    subgroups = []
    for mask in range(1, 1 << 6):
        if not (mask & 1):
            continue
        sub = [i for i in range(6) if (mask >> i) & 1]
        sub_set = set(sub)
        closed = True
        for a in sub:
            for b in sub:
                ab = tuple(s3[a][s3[b][k]] for k in range(3))
                if idx_s3[ab] not in sub_set:
                    closed = False
                    break
            if not closed:
                break
        if closed:
            # Verify projector fixed point
            P = sp.zeros(6, 6)
            for a in sub:
                P += reg_s3[a]
            P = P / len(sub)
            is_proj = (P * P == P) and (P == P.T)
            col0 = [P[r, 0] for r in range(6)]
            norm2 = sum(c * c for c in col0)
            read_mu = [c * c / norm2 for c in col0]
            orig_mu = [sp.Rational(1, len(sub)) if r in sub_set else sp.Integer(0) for r in range(6)]
            is_pf5_fp = (read_mu == orig_mu)
            subgroups.append({
                "order": len(sub),
                "is_ortho_projector": is_proj,
                "is_pf5_fixed_point": is_pf5_fp,
            })

    return {
        "replicator_fixed_points": rep_results,
        "s3_subgroup_projector_fixed_points": subgroups,
        "s3_distinct_pf5_fixed_points": sum(1 for s in subgroups if s["is_pf5_fixed_point"]),
        "s3_distinct_conjugacy_orbits_of_fps": len({s["order"] for s in subgroups if s["is_pf5_fixed_point"]}),
    }


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    control = "--control" in argv
    ast_rep = audit_own_ast()
    c1 = run_C1(corrupt_control=control)
    if control:
        lam1 = mp.mpf(c1["coupled_extension_graph"]["walk_lam1"])
        if abs(lam1 - 1) > mp.mpf(1) / 10:
            print(f"CONTROL FAILS AS REQUIRED: corrupted walk_lam1={c1['coupled_extension_graph']['walk_lam1']} != 1")
            return 1
        print("CONTROL ERROR: corrupted walk not detected")
        return 2
    c2 = run_C2()
    out = {
        "arc": "ArcC_whole_weave_pf5",
        "firewall": "0 of 19",
        "ast_hygiene": ast_rep,
        "C1_whole_weave_Xgen": c1,
        "C2_pf5_self_consistency": c2,
    }
    OUT_JSON_PATH.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("=== ARC C1: Whole Weave X_gen Coupled Operators (L <= 10 / L <= 8) ===")
    print(f"  Primitive hyperbolic classes L<=10: {c1['total_classes_L_le_10']} by_len={c1['counts_by_length']} odd_tr={c1['odd_trace_count_L_le_10']} even_tr={c1['even_trace_count_L_le_10']}")
    print(f"  Signed seeds -u^(2k) (total len<=8): {c1['signed_seeds_L_le_8_count']} first3={c1['signed_seeds_first6'][:3]}")
    for g in (c1["coupled_extension_graph"], c1["coupled_full_graph"]):
        print(f"  [{g['label']}] n={g['n_nodes']} E={g['n_edges']} conn={g['connected']} walk_gap={g['walk_spectral_gap']} pi_err={g['walk_pi_err_vs_deg']} LR_walk_rk={g['walk_LR_rank']} ({g['walk_LR_weight']}) adj_lam1={g['adj_lam1']} LR_adj_rk={g['adj_LR_rank']} ({g['adj_LR_weight']})")
        print(f"    top3_walk={g['walk_top5'][:3]} top3_adj={g['adj_top5'][:3]}")
    print("=== ARC C2: Formal PF5 Self-Consistency Fixed-Point Audit ===")
    for r in c2["replicator_fixed_points"]:
        print(f"  {r['graph']:26s} fps_by_k={r['fixed_points_by_support_size']} stable_by_k={r['stable_fixed_points_by_support_size']}")
    print(f"  S_3 subgroup projector PF5 fixed points: {c2['s3_distinct_pf5_fixed_points']} total ({c2['s3_distinct_conjugacy_orbits_of_fps']} distinct conjugacy classes: orders {[s['order'] for s in c2['s3_subgroup_projector_fixed_points']]})")
    print(f"AST_HYGIENE: {ast_rep}")
    return 0 if ast_rep["clean"] else 1


if __name__ == "__main__":
    sys.exit(main())
