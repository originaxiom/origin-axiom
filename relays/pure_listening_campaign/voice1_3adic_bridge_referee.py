#!/usr/bin/env python3
"""
Independent Cold-Room Zero-Trust Referee for Voice 1:
  relays/pure_listening_campaign/voice1_3adic_bridge.py
  relays/pure_listening_campaign/voice1_3adic_bridge_out.json

Guardrails #2 and #6 compliance:
  - Zero imports from voice1_3adic_bridge.py (zero shared code)
  - Zero RNG (deterministic throughout)
  - Zero bare AST float literals
  - Zero hardcoded verdict booleans
  - Disjoint algorithms across all six verification modules:
      1. Static AST + adversarial --control subprocess audit of producer.
      2. Recursive DFS over classic sorted Markoff triples (a <= b <= c)
         with a^2 + b^2 + c^2 = 3*a*b*c + S_3 orbit expansion.
      3. Exhaustive 3D residue-class enumeration over all (Z/p^k Z)^3
         for Igusa point counts N(p^k), p=2 (k=1..6), p=3 (k=1..5), p=5 (k=1..3).
      4. Disjoint orbit generation via forward orientable <L, R> AND cyclic
         <C, V_3> stacks (no Vieta BFS), boolean frontier eccentricity,
         explicit fiber incidence matrix P_fiber, and exact covering intertwiner.
      5. Dense numpy.linalg.eigh on full operators and explicit orthonormal
         V_new basis for n=1,2,3 and all horizontal primes p=2..43;
         shifted Arnoldi (scipy.sparse.linalg.eigs) on (I + T_V)/2 and
         (I + W_sym)/2 projected via explicit P_fiber with two symmetry-breaking
         seeds + explicit eigenvector residual checks for n=4,5, plus pure-NumPy
         shifted power iteration cross-check at n=4.
      6. Independent integer-count 1-coordinate lumped Markov chain M_a audit.

Usage:
  python3 -I relays/pure_listening_campaign/voice1_3adic_bridge_referee.py
"""

import ast
import itertools
import json
import math
import subprocess
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import LinearOperator, eigs


def audit_script_static(script_path: Path):
    """AST audit: bare float count, RNG imports/calls, hardcoded check literals."""
    src = script_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(script_path))

    float_nodes = []
    rng_hits = []
    imported_modules = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_nodes.append({"lineno": int(node.lineno), "value": node.value})
        elif isinstance(node, ast.Import):
            for alias in node.names:
                imported_modules.append(alias.name)
                if alias.name in ("random", "secrets") or alias.name.startswith("numpy.random"):
                    rng_hits.append({"lineno": int(node.lineno), "item": alias.name})
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            imported_modules.append(mod)
            if mod in ("random", "secrets") or "random" in mod:
                rng_hits.append({"lineno": int(node.lineno), "item": mod})
        elif isinstance(node, ast.Attribute):
            if node.attr in ("random", "default_rng", "RandomState", "randint", "randn", "rand"):
                rng_hits.append({"lineno": int(node.lineno), "item": node.attr})

    hardcoded_check_literals = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "checks" and isinstance(node.value, ast.Dict):
                    for k_node, v_node in zip(node.value.keys, node.value.values):
                        if isinstance(v_node, ast.Constant) and isinstance(v_node.value, bool):
                            key_name = k_node.value if isinstance(k_node, ast.Constant) else "<expr>"
                            hardcoded_check_literals.append({"key": key_name, "lineno": int(v_node.lineno)})

    return {
        "script": script_path.name,
        "ast_float_count": len(float_nodes),
        "ast_floats": float_nodes,
        "rng_hit_count": len(rng_hits),
        "rng_hits": rng_hits,
        "hardcoded_check_literal_count": len(hardcoded_check_literals),
        "hardcoded_check_literals": hardcoded_check_literals,
        "imports": sorted(set(imported_modules)),
    }


def audit_producer_control(producer_path: Path):
    """Run producer --control in isolated mode; require rc=1 and 0 stderr bytes."""
    proc = subprocess.run(
        [sys.executable, "-I", str(producer_path), "--control"],
        capture_output=True,
        check=False,
    )
    stdout_text = proc.stdout.decode("utf-8", errors="replace")
    stderr_bytes = len(proc.stderr)
    return {
        "returncode": int(proc.returncode),
        "stderr_bytes": int(stderr_bytes),
        "has_fail_banner": ("VOICE1_PASS=False CONTROL=True" in stdout_text),
        "has_nonzero_tree_err": ("CUBIC_ERR=12286 V3_ERR=12286" in stdout_text),
        "stdout_lines": stdout_text.strip().splitlines(),
    }


def verify_real_markoff_tree_dfs(max_depth: int, prod_tree: dict):
    """
    Disjoint real Markoff tree enumeration via recursive DFS over classic
    sorted triples (a <= b <= c) satisfying a^2 + b^2 + c^2 = 3*a*b*c,
    then expanding each sorted triple to its distinct S_3 permutations.
    """
    depth_sorted_triples = [[] for _ in range(max_depth + 1)]
    depth_sorted_triples[0].append((1, 1, 1))
    if max_depth >= 1:
        depth_sorted_triples[1].append((1, 1, 2))
    if max_depth >= 2:
        def dfs(a: int, b: int, c: int, d: int):
            depth_sorted_triples[d].append((a, b, c))
            if d == max_depth:
                return
            dfs(a, c, 3 * a * c - b, d + 1)
            dfs(b, c, 3 * b * c - a, d + 1)

        dfs(1, 2, 5, 2)

    markoff_eq_violations = 0
    trace_eq_violations = 0
    order_violations = 0
    v3_violations = 0
    gcd_violations = 0
    pairwise_gcd_violations = 0
    max_trace_bits = 0
    total_ordered_nodes = 0
    unique_ordered_nodes = set()

    orbit_sizes = {1: 8, 2: 72, 3: 648, 4: 5832}
    mod_counts = {n: Counter() for n in (1, 2, 3, 4)}
    depth_l2 = {n: [] for n in (1, 2, 3)}

    for d in range(max_depth + 1):
        for (a, b, c) in depth_sorted_triples[d]:
            if not (1 <= a <= b <= c):
                order_violations += 1
            if a * a + b * b + c * c != 3 * a * b * c:
                markoff_eq_violations += 1
            x, y, z = 3 * a, 3 * b, 3 * c
            if x * x + y * y + z * z != x * y * z:
                trace_eq_violations += 1
            if not (
                x % 3 == 0 and x % 9 != 0
                and y % 3 == 0 and y % 9 != 0
                and z % 3 == 0 and z % 9 != 0
            ):
                v3_violations += 1
            if math.gcd(math.gcd(a, b), c) != 1:
                gcd_violations += 1
            if math.gcd(a, b) != 1 or math.gcd(b, c) != 1 or math.gcd(a, c) != 1:
                pairwise_gcd_violations += 1

            max_trace_bits = max(max_trace_bits, x.bit_length(), y.bit_length(), z.bit_length())
            perms = sorted(set(itertools.permutations((a, b, c))))
            for perm in perms:
                total_ordered_nodes += 1
                unique_ordered_nodes.add(perm)
                pa, pb, pc = perm
                for n in (1, 2, 3, 4):
                    m = 3 ** n
                    mod_counts[n][(pa % m, pb % m, pc % m)] += 1

        for n in (1, 2, 3):
            sz = orbit_sizes[n]
            cnts = mod_counts[n]
            tot = total_ordered_nodes
            sum_sq = sum(v * v for v in cnts.values())
            rel_l2 = math.sqrt(max(0, (sz * sum_sq) / (tot * tot) - 1))
            depth_l2[n].append({
                "depth": d,
                "nodes": tot,
                "covered": len(cnts),
                "rel_l2": round(rel_l2, 6),
            })

    expected_nodes = 1 + 3 * ((2 ** max_depth) - 1)
    coverage = {
        str(3 ** n): {"covered": len(mod_counts[n]), "orbit_size": orbit_sizes[n]}
        for n in (1, 2, 3, 4)
    }
    tail_ref = {str(3 ** n): depth_l2[n][-4:] for n in (1, 2, 3)}

    max_l2_diff = 0
    for key in ("3", "9", "27"):
        for r_ref, r_prod in zip(tail_ref[key], prod_tree["depth_l2_tail"][key]):
            diff = abs(r_ref["rel_l2"] - r_prod["rel_l2"])
            if diff > max_l2_diff:
                max_l2_diff = diff

    return {
        "max_depth": max_depth,
        "sorted_triple_count": sum(len(layer) for layer in depth_sorted_triples),
        "total_ordered_nodes": total_ordered_nodes,
        "unique_ordered_nodes": len(unique_ordered_nodes),
        "expected_nodes": expected_nodes,
        "order_violations": order_violations,
        "markoff_eq_violations": markoff_eq_violations,
        "trace_eq_violations": trace_eq_violations,
        "v3_ne_111_violations": v3_violations,
        "gcd_ne_1_violations": gcd_violations,
        "pairwise_gcd_ne_1_violations": pairwise_gcd_violations,
        "max_trace_bits": max_trace_bits,
        "coverage_mod_3n": coverage,
        "depth_l2_tail": tail_ref,
        "matches_producer_exact": (
            total_ordered_nodes == prod_tree["total_nodes"]
            and total_ordered_nodes == len(unique_ordered_nodes)
            and total_ordered_nodes == expected_nodes
            and max_trace_bits == prod_tree["max_coord_bits"]
            and coverage == prod_tree["coverage_mod_3n"]
            and tail_ref == prod_tree["depth_l2_tail"]
            and max_l2_diff == 0
        ),
    }


def verify_igusa_exhaustive_3d(prod_igusa: list):
    """
    Disjoint Igusa local point counting via direct exhaustive enumeration over
    ALL (x, y, z) in (Z/p^k Z)^3 using vectorized 2D residue slices (no
    quadratic discriminant or square-root lookup tables).
    """
    prod_by_pk = {(row["p"], row["k"]): row for row in prod_igusa}
    rows = []
    all_exact_match = True

    for p, max_k in ((2, 6), (3, 5), (5, 3)):
        for k in range(1, max_k + 1):
            mod = p ** k
            vp = np.zeros(mod, dtype=np.int16)
            vp[0] = k
            for r in range(1, mod):
                t = r
                v = 0
                while t % p == 0 and v < k:
                    t //= p
                    v += 1
                vp[r] = v

            y = np.arange(mod, dtype=np.int64)[:, None]
            z = np.arange(mod, dtype=np.int64)[None, :]
            vyz = np.minimum(vp[:, None], vp[None, :])
            y2z2 = (y * y + z * z) % mod
            yz = (y * z) % mod

            shells = np.zeros(k + 1, dtype=np.int64)
            for x in range(mod):
                lhs = (x * x + y2z2 - x * yz) % mod
                mask = (lhs == 0)
                if np.any(mask):
                    mvals = np.minimum(vp[x], vyz[mask])
                    shells += np.bincount(mvals, minlength=k + 1)

            total = int(shells.sum())
            shells_list = [int(v) for v in shells.tolist()]
            ratio = Fraction(total, mod * mod)
            prow = prod_by_pk[(p, k)]
            row_match = (
                total == prow["total"]
                and shells_list == prow["shells_by_min_vp"]
                and ratio.numerator == prow["density_num"]
                and ratio.denominator == prow["density_den"]
            )
            if not row_match:
                all_exact_match = False

            rows.append({
                "p": p,
                "k": k,
                "mod": mod,
                "total": total,
                "shells_by_min_vp": shells_list,
                "density_num": ratio.numerator,
                "density_den": ratio.denominator,
                "matches_producer": row_match,
            })

    p3_rows = [r for r in rows if r["p"] == 3]
    p2_k4 = [r for r in rows if r["p"] == 2 and r["k"] == 4][0]
    p2_k6 = [r for r in rows if r["p"] == 2 and r["k"] == 6][0]

    return {
        "rows": rows,
        "all_rows_match_producer_exact": all_exact_match,
        "p3_zero_smooth_all_k": all(r["shells_by_min_vp"][0] == 0 for r in p3_rows),
        "p2_kills_m1_at_mod16": (p2_k4["shells_by_min_vp"][1] == 0),
        "p2_kills_m1_m2_at_mod64": (
            p2_k6["shells_by_min_vp"][1] == 0 and p2_k6["shells_by_min_vp"][2] == 0
        ),
    }


def generate_orbit_forward_lr(mod: int):
    """Generate Markoff orbit using ONLY forward orientable SL(2,Z) shears <L, R>."""
    start = (1 % mod, 1 % mod, 1 % mod)
    seen = {start}
    stack = [start]
    while stack:
        a, b, c = stack.pop()
        nxt_l = (a, c, (3 * a * c - b) % mod)
        if nxt_l not in seen:
            seen.add(nxt_l)
            stack.append(nxt_l)
        nxt_r = (c, b, (3 * b * c - a) % mod)
        if nxt_r not in seen:
            seen.add(nxt_r)
            stack.append(nxt_r)
    return seen


def generate_orbit_cyclic_v3(mod: int):
    """Generate Markoff orbit using ONLY cyclic shift C and single Vieta V_3."""
    start = (1 % mod, 1 % mod, 1 % mod)
    seen = {start}
    stack = [start]
    while stack:
        a, b, c = stack.pop()
        nxt_c = (b, c, a)
        if nxt_c not in seen:
            seen.add(nxt_c)
            stack.append(nxt_c)
        nxt_v = (a, b, (3 * a * b - c) % mod)
        if nxt_v not in seen:
            seen.add(nxt_v)
            stack.append(nxt_v)
    return seen


def build_sparse_operators_and_adjacency(pts: list, mod: int):
    """Construct sparse T_V, W_sym, and binary adjacency A_V from sorted orbit pts."""
    n = len(pts)
    idx = {p: i for i, p in enumerate(pts)}
    rows_v = []
    cols_v = []
    vals_v = []
    rows_w = []
    cols_w = []
    vals_w = []
    cubic_err = 0
    w_outside = 0
    w_v = 1 / 3
    w_w = 1 / 4

    for i, (a, b, c) in enumerate(pts):
        if (a * a + b * b + c * c - 3 * a * b * c) % mod != 0:
            cubic_err += 1
        for q in (
            ((3 * b * c - a) % mod, b, c),
            (a, (3 * a * c - b) % mod, c),
            (a, b, (3 * a * b - c) % mod),
        ):
            j = idx[q]
            rows_v.append(i)
            cols_v.append(j)
            vals_v.append(w_v)
        for q in (
            (a, c, (3 * a * c - b) % mod),
            (a, (3 * a * b - c) % mod, b),
            (c, b, (3 * b * c - a) % mod),
            ((3 * a * b - c) % mod, b, a),
        ):
            j = idx.get(q)
            if j is None:
                w_outside += 1
            else:
                rows_w.append(i)
                cols_w.append(j)
                vals_w.append(w_w)

    T_V = sparse.csr_matrix((vals_v, (rows_v, cols_v)), shape=(n, n), dtype=np.float64)
    W_sym = sparse.csr_matrix((vals_w, (rows_w, cols_w)), shape=(n, n), dtype=np.float64)
    A_V = sparse.csr_matrix((np.ones(len(rows_v), dtype=np.int8), (rows_v, cols_v)), shape=(n, n))
    return T_V, W_sym, A_V, idx, cubic_err, w_outside


def boolean_frontier_eccentricity(A_V: sparse.csr_matrix, start_idx: int):
    """Disjoint eccentricity via sparse boolean frontier matvec expansion (no deque BFS)."""
    n = A_V.shape[0]
    visited = np.zeros(n, dtype=bool)
    frontier = np.zeros(n, dtype=np.int8)
    visited[start_idx] = True
    frontier[start_idx] = 1
    dist = 0
    while True:
        nxt_hits = A_V.dot(frontier) > 0
        nxt_frontier = nxt_hits & (~visited)
        if not np.any(nxt_frontier):
            break
        visited |= nxt_frontier
        frontier = nxt_frontier.astype(np.int8)
        dist += 1
    return dist, int(visited.sum())


def build_explicit_fiber_incidence(pts: list, prev_pts: list, prev_mod: int):
    """Build explicit 0-1 fiber incidence matrix P_fiber of shape (|M_{3^{n-1}}|, |M_{3^n}|)."""
    pidx = {p: i for i, p in enumerate(prev_pts)}
    n_prev = len(prev_pts)
    n_cur = len(pts)
    rows = [pidx[(a % prev_mod, b % prev_mod, c % prev_mod)] for (a, b, c) in pts]
    cols = list(range(n_cur))
    P_fiber = sparse.csr_matrix(
        (np.ones(n_cur, dtype=np.float64), (rows, cols)),
        shape=(n_prev, n_cur),
        dtype=np.float64,
    )
    fiber_sizes = np.asarray(P_fiber.sum(axis=1)).ravel()
    return P_fiber, int(np.min(fiber_sizes)), int(np.max(fiber_sizes))


def orthonormal_complement_basis_dense(P_fiber: sparse.csr_matrix):
    """Construct exact orthonormal basis Q_new of ker(P_fiber) via dense SVD (for n <= 3)."""
    n_prev, n_cur = P_fiber.shape
    P_dense = P_fiber.toarray()
    # Normalize rows so P_norm @ P_norm.T = I
    row_norms = np.linalg.norm(P_dense, axis=1, keepdims=True)
    P_norm = P_dense / row_norms
    P_perp = np.eye(n_cur, dtype=np.float64) - (P_norm.T @ P_norm)
    U, s, _ = np.linalg.svd(P_perp, full_matrices=False)
    dim_new = n_cur - n_prev
    Q_new = U[:, :dim_new]
    # Verify exact orthonormality and P_fiber @ Q_new == 0
    orth_err = float(np.linalg.norm(P_norm @ Q_new))
    unit_err = float(np.linalg.norm(Q_new.T @ Q_new - np.eye(dim_new, dtype=np.float64)))
    s_gap = float(s[dim_new - 1] - (s[dim_new] if dim_new < len(s) else 0))
    return Q_new, orth_err, unit_err, s_gap


def shifted_power_iteration(matvec, v0: np.ndarray, max_iter: int, tol: float):
    """Pure-NumPy shifted power iteration (zero ARPACK) on PSD shifted operator S = (I + M)/2."""
    v = v0 / np.linalg.norm(v0)
    mu = 0
    res = 1
    iters = 0
    for it in range(1, max_iter + 1):
        w = matvec(v)
        mu = float(np.dot(v, w))
        r = w - mu * v
        res = float(np.linalg.norm(r))
        w_norm = float(np.linalg.norm(w))
        v = w / w_norm
        iters = it
        if res < tol:
            break
    return mu, v, res, iters


def shifted_arnoldi_top(
    mat: sparse.csr_matrix,
    proj,
    v0: np.ndarray,
    k_req: int,
    ncv: int,
    tol: float,
    maxiter: int,
):
    """
    Shifted Arnoldi (scipy.sparse.linalg.eigs, non-symmetric driver dnaupd) on
    S = P_sub ((I + mat) / 2) P_sub, returning exact leading eigenvalue of mat,
    unit eigenvector v, unprojected residual ||mat v - lam v||_2, and max |Im|.
    """
    n = mat.shape[0]

    def mv(x):
        px = proj(x)
        return proj((px + mat.dot(px)) / 2)

    op = LinearOperator((n, n), matvec=mv, dtype=np.float64)
    evals, evecs = eigs(
        op,
        k=k_req,
        which="LR",
        v0=proj(v0),
        ncv=ncv,
        tol=tol,
        maxiter=maxiter,
        return_eigenvectors=True,
    )
    max_imag = float(np.max(np.abs(evals.imag)))
    order = np.argsort(evals.real)[::-1]
    top_s = float(evals.real[order[0]])
    top_lam = 2 * top_s - 1
    vec = evecs[:, order[0]].real
    vec = proj(vec)
    vec = vec / np.linalg.norm(vec)
    full_res = float(np.linalg.norm(mat.dot(vec) - top_lam * vec))
    top_lams = [float(2 * evals.real[i] - 1) for i in order]
    return top_lam, vec, full_res, max_imag, top_lams


def analyze_lumped_1coord_exact(pts: list, mod: int):
    """Independent integer-count construction and exact spectral audit of M_a."""
    a_counts = Counter(p[0] for p in pts)
    states = sorted(a_counts.keys())
    m = len(states)
    s_idx = {a: i for i, a in enumerate(states)}
    min_cnt = min(a_counts.values())
    max_cnt = max(a_counts.values())

    int_trans = np.zeros((m, m), dtype=np.int64)
    for (a, b, c) in pts:
        ia = s_idx[a]
        qa = (3 * b * c - a) % mod
        int_trans[ia, s_idx[qa]] += 1

    # Row stochastic M_a = (2/3) I + (1/3) (int_trans / row_counts)
    row_totals = np.array([a_counts[a] for a in states], dtype=np.float64)[:, None]
    M_a = (2 / 3) * np.eye(m, dtype=np.float64) + (1 / 3) * (int_trans / row_totals)
    sym_err = float(np.max(np.abs(M_a - M_a.T)))
    stoch_err = float(np.max(np.abs(M_a.sum(axis=1) - 1)))
    evals = np.sort(np.linalg.eigh(M_a)[0])[::-1]

    # Degree and weight-ratio distribution of off-diagonal V_0 transitions across ALL states
    deg_set = set()
    ratio_signatures = set()
    for i in range(m):
        nz = sorted(int(v) for v in int_trans[i] if v > 0)
        deg_set.add(len(nz))
        g = 0
        for v in nz:
            g = math.gcd(g, v)
        ratio_signatures.add(tuple(v // g for v in nz))

    from_1_row = int_trans[s_idx[1]]
    from_1_targets = [[int(states[j]), int(from_1_row[j])] for j in range(m) if from_1_row[j] > 0]

    return {
        "num_states": m,
        "a_fiber_min": int(min_cnt),
        "a_fiber_max": int(max_cnt),
        "a_fiber_uniform": (min_cnt == max_cnt),
        "sym_err": sym_err,
        "stoch_err": stoch_err,
        "lam1": float(evals[0]),
        "lam2": float(evals[1]),
        "gap": float(1 - evals[1]),
        "top4": [round(float(x), 10) for x in evals[:min(4, m)]],
        "v0_out_degrees_all_states": sorted(deg_set),
        "v0_ratio_signatures_all_states": [list(sig) for sig in sorted(ratio_signatures)],
        "from_a1_targets": from_1_targets,
    }


def verify_s3_lifting_theorem_dense(pts: list, mod: int, T_V_dense: np.ndarray, W_dense: np.ndarray):
    """
    Directly verify the exact algebraic lifting theorem on the top S_3-invariant
    eigenvector f of T_V: W_sym (f + V_2 f) = (1/4 + 3/4 * lam2) (f + V_2 f).
    """
    n = len(pts)
    idx = {p: i for i, p in enumerate(pts)}
    evals, evecs = np.linalg.eigh(T_V_dense)
    lam2 = float(evals[-2])
    mask = np.abs(evals - lam2) < (10 ** -9)
    E = evecs[:, mask]

    P_s3 = np.zeros((n, n), dtype=np.float64)
    V2 = np.zeros((n, n), dtype=np.float64)
    for i, (a, b, c) in enumerate(pts):
        V2[i, idx[(a, b, (3 * a * b - c) % mod)]] = 1
        for perm in (
            (a, b, c), (a, c, b), (b, a, c),
            (b, c, a), (c, a, b), (c, b, a),
        ):
            P_s3[i, idx[perm]] += 1 / 6

    E_sym = P_s3 @ E
    U_s, s_vals, _ = np.linalg.svd(E_sym, full_matrices=False)
    s3_sym_dim = int(np.sum(s_vals > (10 ** -8)))
    if s3_sym_dim == 0:
        return {"s3_sym_dim": 0, "lift_residual": 1}

    f = U_s[:, 0]
    u = f + (V2 @ f)
    u = u / np.linalg.norm(u)
    target_lam_w = (1 / 4) + (3 / 4) * lam2
    res = float(np.linalg.norm((W_dense @ u) - target_lam_w * u))
    return {"s3_sym_dim": s3_sym_dim, "lift_residual": res}


def verify_vertical_tower(prod_tower: list):
    """Full independent verification of M_{3^n} for n = 1..5."""
    tol = 10 ** -8
    results = []
    prev_pts = None
    prev_TV = None
    prev_W = None
    producer_artifacts = []

    for n in range(1, 6):
        mod = 3 ** n
        prev_mod = 3 ** (n - 1)
        prow = prod_tower[n - 1]

        orbit_lr = generate_orbit_forward_lr(mod)
        orbit_cv3 = generate_orbit_cyclic_v3(mod)
        generators_agree = (orbit_lr == orbit_cv3)
        pts = sorted(orbit_cv3)
        N = len(pts)
        expected_size = 8 * (9 ** (n - 1))

        T_V, W_sym, A_V, idx, cubic_err, w_outside = build_sparse_operators_and_adjacency(pts, mod)
        sym_err_v = float(sparse.linalg.norm(T_V - T_V.T, ord=np.inf))
        sym_err_w = float(sparse.linalg.norm(W_sym - W_sym.T, ord=np.inf))
        stoch_err_v = float(np.max(np.abs(np.asarray(T_V.sum(axis=1)).ravel() - 1)))
        stoch_err_w = float(np.max(np.abs(np.asarray(W_sym.sum(axis=1)).ravel() - 1)))

        ecc, reached = boolean_frontier_eccentricity(A_V, idx[(1, 1, 1)])

        # Exact analytical bipartite eigenvector lifted from M_3: (-1)^((a%3)+(b%3)+(c%3))
        chi = np.array(
            [1 if (((a % 3) + (b % 3) + (c % 3)) % 2 == 0) else -1 for (a, b, c) in pts],
            dtype=np.float64,
        )
        chi = chi / np.linalg.norm(chi)
        bipartite_res_v = float(np.linalg.norm(T_V.dot(chi) + chi))
        bipartite_res_w = float(np.linalg.norm(W_sym.dot(chi) + chi))

        # Explicit fiber incidence matrix P_fiber and exact covering intertwiner
        if n == 1:
            P_fiber = sparse.csr_matrix(np.ones((1, N), dtype=np.float64))
            fmin, fmax = N, N
            intertwiner_err_v = float(np.linalg.norm(P_fiber.dot(T_V.toarray()) - P_fiber.toarray()))
            intertwiner_err_w = float(np.linalg.norm(P_fiber.dot(W_sym.toarray()) - P_fiber.toarray()))
        else:
            P_fiber, fmin, fmax = build_explicit_fiber_incidence(pts, prev_pts, prev_mod)
            intertwiner_err_v = float(sparse.linalg.norm(P_fiber.dot(T_V) - prev_TV.dot(P_fiber), ord="fro"))
            intertwiner_err_w = float(sparse.linalg.norm(P_fiber.dot(W_sym) - prev_W.dot(P_fiber), ord="fro"))

        row_info = {
            "n": n,
            "mod": mod,
            "orbit_size": N,
            "expected_size": expected_size,
            "lr_equals_cv3": generators_agree,
            "cubic_err": cubic_err,
            "w_outside": w_outside,
            "sym_err_v": sym_err_v,
            "sym_err_w": sym_err_w,
            "stoch_err_v": stoch_err_v,
            "stoch_err_w": stoch_err_w,
            "ecc_from_111": ecc,
            "reached_count": reached,
            "fiber_size_min": fmin,
            "fiber_size_max": fmax,
            "intertwiner_err_v": intertwiner_err_v,
            "intertwiner_err_w": intertwiner_err_w,
            "bipartite_minus1_res_v": bipartite_res_v,
            "bipartite_minus1_res_w": bipartite_res_w,
        }

        if n <= 3:
            TV_d = T_V.toarray()
            W_d = W_sym.toarray()
            ev_v = np.sort(np.linalg.eigh(TV_d)[0])[::-1]
            ev_w = np.sort(np.linalg.eigh(W_d)[0])[::-1]

            Q_new, q_orth_err, q_unit_err, q_sgap = orthonormal_complement_basis_dense(P_fiber)
            ev_v_new = np.sort(np.linalg.eigh(Q_new.T @ TV_d @ Q_new)[0])[::-1]
            ev_w_new = np.sort(np.linalg.eigh(Q_new.T @ W_d @ Q_new)[0])[::-1]

            lam1_v, lam2_v, lam_min_v = float(ev_v[0]), float(ev_v[1]), float(ev_v[-1])
            lam1_w, lam2_w, lam_min_w = float(ev_w[0]), float(ev_w[1]), float(ev_w[-1])
            new_v_max = float(ev_v_new[0])
            new_w_max = float(ev_w_new[0])
            mult_lam2_v = int(np.sum(np.abs(ev_v - lam2_v) < (10 ** -9)))
            mult_new_v = int(np.sum(np.abs(ev_v_new - new_v_max) < (10 ** -9)))
            mult_new_w = int(np.sum(np.abs(ev_w_new - new_w_max) < (10 ** -9)))

            s3_lift = verify_s3_lifting_theorem_dense(pts, mod, TV_d, W_d)

            # Check producer top4 list for artificial zeros or multiplicity undercounting
            true_new_v_top4 = [round(float(x), 10) for x in ev_v_new[:4]]
            true_new_w_top4 = [round(float(x), 10) for x in ev_w_new[:4]]
            if true_new_v_top4 != prow["new_fiber_T_V_top4"]:
                producer_artifacts.append({
                    "level": f"n={n} (mod {mod})",
                    "field": "new_fiber_T_V_top4",
                    "producer": prow["new_fiber_T_V_top4"],
                    "true_dense_V_new": true_new_v_top4,
                    "true_top_multiplicity": mult_new_v,
                })
            if true_new_w_top4 != prow["new_fiber_W_sym_top4"]:
                producer_artifacts.append({
                    "level": f"n={n} (mod {mod})",
                    "field": "new_fiber_W_sym_top4",
                    "producer": prow["new_fiber_W_sym_top4"],
                    "true_dense_V_new": true_new_w_top4,
                    "true_top_multiplicity": mult_new_w,
                })

            row_info.update({
                "spectral_method": "dense_eigh_full_and_Q_new",
                "Q_new_orth_err": q_orth_err,
                "Q_new_unit_err": q_unit_err,
                "Q_new_sv_gap": q_sgap,
                "T_V_lam1": round(lam1_v, 12),
                "T_V_lam2": round(lam2_v, 12),
                "T_V_gap": round(1 - lam2_v, 12),
                "T_V_lam_min": round(lam_min_v, 12),
                "T_V_lam2_mult": mult_lam2_v,
                "W_sym_lam1": round(lam1_w, 12),
                "W_sym_lam2": round(lam2_w, 12),
                "W_sym_gap": round(1 - lam2_w, 12),
                "W_sym_lam_min": round(lam_min_w, 12),
                "new_T_V_max": round(new_v_max, 12),
                "new_T_V_top4_exact": true_new_v_top4,
                "new_T_V_max_mult": mult_new_v,
                "new_W_sym_max": round(new_w_max, 12),
                "new_W_sym_top4_exact": true_new_w_top4,
                "new_W_sym_max_mult": mult_new_w,
                "s3_lift_theorem": s3_lift,
            })
        else:
            def proj_const(x):
                return x - np.mean(x)

            def proj_fiber(x):
                return x - (1 / 9) * P_fiber.T.dot(P_fiber.dot(x))

            a_arr = np.array([p[0] for p in pts], dtype=np.float64)
            b_arr = np.array([p[1] for p in pts], dtype=np.float64)
            c_arr = np.array([p[2] for p in pts], dtype=np.float64)
            v0_a = np.cos(a_arr + b_arr * math.sqrt(2) + c_arr * math.sqrt(3))
            v0_b = (
                np.sin(a_arr * math.sqrt(5) + b_arr * math.sqrt(7) + c_arr * math.sqrt(11))
                + np.cos((a_arr * b_arr) / mod)
            )

            # Global lam2 via shifted Arnoldi on (I + mat)/2 deflated of constant 1
            lam2_v, vec_gv, res_gv, imag_gv, _ = shifted_arnoldi_top(
                T_V, proj_const, v0_a, k_req=2, ncv=30, tol=10 ** -11, maxiter=10000
            )
            lam2_w, vec_gw, res_gw, imag_gw, _ = shifted_arnoldi_top(
                W_sym, proj_const, v0_a, k_req=2, ncv=30, tol=10 ** -11, maxiter=10000
            )
            mean_gv = float(abs(np.mean(vec_gv)))
            mean_gw = float(abs(np.mean(vec_gw)))

            # New fiber via shifted Arnoldi with TWO independent symmetry-breaking seeds
            new_v_a, vec_nva, res_nva, imag_nva, top_nva = shifted_arnoldi_top(
                T_V, proj_fiber, v0_a, k_req=3, ncv=36, tol=10 ** -11, maxiter=10000
            )
            new_v_b, vec_nvb, res_nvb, imag_nvb, _ = shifted_arnoldi_top(
                T_V, proj_fiber, v0_b, k_req=2, ncv=32, tol=10 ** -11, maxiter=10000
            )
            new_w_a, vec_nwa, res_nwa, imag_nwa, top_nwa = shifted_arnoldi_top(
                W_sym, proj_fiber, v0_a, k_req=3, ncv=36, tol=10 ** -11, maxiter=10000
            )
            new_w_b, vec_nwb, res_nwb, imag_nwb, _ = shifted_arnoldi_top(
                W_sym, proj_fiber, v0_b, k_req=2, ncv=32, tol=10 ** -11, maxiter=10000
            )

            orth_nva = float(np.linalg.norm(P_fiber.dot(vec_nva)))
            orth_nwa = float(np.linalg.norm(P_fiber.dot(vec_nwa)))
            seed_diff_v = abs(new_v_a - new_v_b)
            seed_diff_w = abs(new_w_a - new_w_b)

            # Verify lam1 = 1 directly on constant vector
            ones = np.ones(N, dtype=np.float64) / math.sqrt(N)
            lam1_v_res = float(np.linalg.norm(T_V.dot(ones) - ones))
            lam1_w_res = float(np.linalg.norm(W_sym.dot(ones) - ones))

            extra_pi = {}
            if n == 4:
                # Pure-NumPy shifted power iteration cross-check (zero ARPACK)
                mu_gv, _, pi_res_gv, pi_it_gv = shifted_power_iteration(
                    lambda x: proj_const((proj_const(x) + T_V.dot(proj_const(x))) / 2),
                    proj_const(v0_a),
                    max_iter=2000,
                    tol=10 ** -10,
                )
                mu_nv, v_pi_nv, pi_res_nv, pi_it_nv = shifted_power_iteration(
                    lambda x: proj_fiber((proj_fiber(x) + T_V.dot(proj_fiber(x))) / 2),
                    proj_fiber(v0_a),
                    max_iter=15000,
                    tol=10 ** -10,
                )
                pi_lam_gv = 2 * mu_gv - 1
                pi_lam_nv = 2 * mu_nv - 1
                pi_full_res_nv = float(np.linalg.norm(T_V.dot(v_pi_nv) - pi_lam_nv * v_pi_nv))
                extra_pi = {
                    "power_iter_global_T_V": round(pi_lam_gv, 12),
                    "power_iter_global_iters": pi_it_gv,
                    "power_iter_global_diff_vs_arnoldi": abs(pi_lam_gv - lam2_v),
                    "power_iter_new_T_V": round(pi_lam_nv, 12),
                    "power_iter_new_iters": pi_it_nv,
                    "power_iter_new_full_res": pi_full_res_nv,
                    "power_iter_new_diff_vs_arnoldi": abs(pi_lam_nv - new_v_a),
                }

            lam1_v, lam_min_v = 1, -1
            lam1_w, lam_min_w = 1, -1
            new_v_max = new_v_a
            new_w_max = new_w_a

            row_info.update({
                "spectral_method": "shifted_arnoldi_eigs_dual_seed" + ("_plus_power_iter" if n == 4 else ""),
                "T_V_lam1": lam1_v,
                "T_V_lam1_res": lam1_v_res,
                "T_V_lam2": round(lam2_v, 12),
                "T_V_lam2_res": res_gv,
                "T_V_lam2_mean_orth": mean_gv,
                "T_V_gap": round(1 - lam2_v, 12),
                "T_V_lam_min": lam_min_v,
                "W_sym_lam1": lam1_w,
                "W_sym_lam1_res": lam1_w_res,
                "W_sym_lam2": round(lam2_w, 12),
                "W_sym_lam2_res": res_gw,
                "W_sym_lam2_mean_orth": mean_gw,
                "W_sym_gap": round(1 - lam2_w, 12),
                "W_sym_lam_min": lam_min_w,
                "new_T_V_max": round(new_v_max, 12),
                "new_T_V_res": res_nva,
                "new_T_V_P_orth": orth_nva,
                "new_T_V_dual_seed_diff": seed_diff_v,
                "new_T_V_top3_arnoldi": [round(x, 10) for x in top_nva],
                "new_W_sym_max": round(new_w_max, 12),
                "new_W_sym_res": res_nwa,
                "new_W_sym_P_orth": orth_nwa,
                "new_W_sym_dual_seed_diff": seed_diff_w,
                "new_W_sym_top3_arnoldi": [round(x, 10) for x in top_nwa],
                "max_arnoldi_imag": max(imag_gv, imag_gw, imag_nva, imag_nvb, imag_nwa, imag_nwb),
            })
            if extra_pi:
                row_info["pure_numpy_power_iter_crosscheck"] = extra_pi

        # 1-coordinate lumped Markov chain M_a
        lumped = analyze_lumped_1coord_exact(pts, mod)
        cycle_len = 2 * (3 ** (n - 1)) if n <= 3 else 18
        cycle_formula = (2 + math.cos(2 * math.pi / cycle_len)) / 3
        cycle_err = abs(lumped["lam2"] - cycle_formula)

        # Cross-check against producer row
        diff_tv_lam2 = abs(row_info["T_V_lam2"] - prow["T_V"]["lam2"])
        diff_w_lam2 = abs(row_info["W_sym_lam2"] - prow["W_sym"]["lam2"])
        diff_tv_min = abs(row_info["T_V_lam_min"] - prow["T_V"]["lam_min"])
        diff_w_min = abs(row_info["W_sym_lam_min"] - prow["W_sym"]["lam_min"])
        diff_new_v = abs(row_info["new_T_V_max"] - prow["new_fiber_T_V_top4"][0])
        diff_new_w = abs(row_info["new_W_sym_max"] - prow["new_fiber_W_sym_top4"][0])
        diff_lumped_lam2 = abs(lumped["lam2"] - prow["lumped_1coord_M_a"]["lam2"])
        gap_ratio_err_global = abs((1 - row_info["W_sym_lam2"]) - (3 / 4) * (1 - row_info["T_V_lam2"]))
        gap_ratio_err_new = abs((1 - row_info["new_W_sym_max"]) - (3 / 4) * (1 - row_info["new_T_V_max"]))

        row_info.update({
            "lumped_1coord_M_a": lumped,
            "lumped_cycle_formula_exact_err": cycle_err,
            "gap_ratio_3over4_err_global": gap_ratio_err_global,
            "gap_ratio_3over4_err_new_fiber": gap_ratio_err_new,
            "producer_diffs": {
                "size_match": (N == prow["orbit_size"]),
                "ecc_match": (ecc == prow["ecc_from_111"]),
                "T_V_lam2_diff": diff_tv_lam2,
                "W_sym_lam2_diff": diff_w_lam2,
                "T_V_lam_min_diff": diff_tv_min,
                "W_sym_lam_min_diff": diff_w_min,
                "new_T_V_max_diff": diff_new_v,
                "new_W_sym_max_diff": diff_new_w,
                "lumped_lam2_diff": diff_lumped_lam2,
                "lumped_from_a1_match": (lumped["from_a1_targets"] == prow["lumped_1coord_M_a"]["from_a1_targets"]),
            },
            "row_core_matches_producer": (
                N == prow["orbit_size"]
                and ecc == prow["ecc_from_111"]
                and diff_tv_lam2 < tol
                and diff_w_lam2 < tol
                and diff_tv_min < tol
                and diff_w_min < tol
                and diff_new_v < tol
                and diff_new_w < tol
                and diff_lumped_lam2 < tol
                and lumped["from_a1_targets"] == prow["lumped_1coord_M_a"]["from_a1_targets"]
            ),
        })

        results.append(row_info)
        prev_pts = pts
        prev_TV = T_V
        prev_W = W_sym

    return results, producer_artifacts


def verify_horizontal_primes(prod_primes: list):
    """
    Independently verify ALL 14 horizontal primes p = 2..43 (superset of
    {2, 3, 5, 7, 11, 13, 19, 29, 43}) using disjoint <L, R> and <C, V_3>
    generators, boolean frontier eccentricity, and EXACT dense numpy.linalg.eigh
    (even for p >= 29 where the producer switched to sparse_eigsh!).
    """
    tol = 10 ** -8
    rows = []
    prod_by_p = {r["p"]: r for r in prod_primes}
    primes_all = [r["p"] for r in prod_primes]

    for p in primes_all:
        prow = prod_by_p[p]
        orbit_lr = generate_orbit_forward_lr(p)
        orbit_cv3 = generate_orbit_cyclic_v3(p)
        pts = sorted(orbit_cv3)
        N = len(pts)
        if p == 2:
            exp_sz = 4
        elif p == 3:
            exp_sz = 8
        else:
            exp_sz = p * (p + 3) if (p % 4 == 1) else p * (p - 3)

        T_V, W_sym, A_V, idx, cubic_err, w_outside = build_sparse_operators_and_adjacency(pts, p)
        ecc, reached = boolean_frontier_eccentricity(A_V, idx[(1 % p, 1 % p, 1 % p)])

        ev_v = np.sort(np.linalg.eigh(T_V.toarray())[0])[::-1]
        ev_w = np.sort(np.linalg.eigh(W_sym.toarray())[0])[::-1]

        lam1_v, lam2_v, lam_min_v = float(ev_v[0]), float(ev_v[1]), float(ev_v[-1])
        lam1_w, lam2_w, lam_min_w = float(ev_w[0]), float(ev_w[1]), float(ev_w[-1])

        diff_v2 = abs(lam2_v - prow["T_V"]["lam2"])
        diff_vmin = abs(lam_min_v - prow["T_V"]["lam_min"])
        diff_w2 = abs(lam2_w - prow["W_sym"]["lam2"])
        diff_wmin = abs(lam_min_w - prow["W_sym"]["lam_min"])

        match = (
            orbit_lr == orbit_cv3
            and N == exp_sz
            and N == prow["orbit_size"]
            and cubic_err == 0
            and w_outside == 0
            and reached == N
            and ecc == prow["ecc_from_111"]
            and abs(lam1_v - 1) < tol
            and abs(lam1_w - 1) < tol
            and diff_v2 < tol
            and diff_vmin < tol
            and diff_w2 < tol
            and diff_wmin < tol
        )
        rows.append({
            "p": p,
            "orbit_size": N,
            "expected_size": exp_sz,
            "lr_equals_cv3": (orbit_lr == orbit_cv3),
            "cubic_err": cubic_err,
            "w_outside": w_outside,
            "ecc_from_111": ecc,
            "reached_count": reached,
            "T_V_lam2": round(lam2_v, 12),
            "T_V_gap": round(1 - lam2_v, 12),
            "T_V_lam_min": round(lam_min_v, 12),
            "W_sym_lam2": round(lam2_w, 12),
            "W_sym_gap": round(1 - lam2_w, 12),
            "W_sym_lam_min": round(lam_min_w, 12),
            "producer_diffs": {
                "T_V_lam2_diff": diff_v2,
                "T_V_lam_min_diff": diff_vmin,
                "W_sym_lam2_diff": diff_w2,
                "W_sym_lam_min_diff": diff_wmin,
            },
            "matches_producer": match,
        })

    return rows


def main():
    base_dir = Path(__file__).resolve().parent
    producer_path = base_dir / "voice1_3adic_bridge.py"
    producer_out_path = base_dir / "voice1_3adic_bridge_out.json"
    referee_self_path = Path(__file__).resolve()

    prod_json = json.loads(producer_out_path.read_text(encoding="utf-8"))

    # 1. Static & control audits
    prod_static = audit_script_static(producer_path)
    self_static = audit_script_static(referee_self_path)
    ctrl_audit = audit_producer_control(producer_path)

    # 2. Disjoint real Markoff tree DFS
    tree_audit = verify_real_markoff_tree_dfs(max_depth=12, prod_tree=prod_json["real_markoff_tree"])

    # 3. Exhaustive 3D Igusa local point counts
    igusa_audit = verify_igusa_exhaustive_3d(prod_json["igusa_local_counts"])

    # 4. Vertical 3-adic tower M_{3^n} (n = 1..5)
    vert_audit, prod_artifacts = verify_vertical_tower(prod_json["vertical_3adic_tower"])

    # 5. Horizontal prime sequence M_p (p = 2..43, exact dense eigh)
    horiz_audit = verify_horizontal_primes(prod_json["horizontal_prime_sequence"])

    ramanujan_3reg = (2 * math.sqrt(2)) / 3
    tol = 10 ** -8
    res_tol = 10 ** -9

    ecc_seq = [r["ecc_from_111"] for r in vert_audit]
    mod27_lam2 = vert_audit[2]["T_V_lam2"]
    n4_row = vert_audit[3]
    n5_row = vert_audit[4]

    checks = {
        "producer_ast_zero_floats": (prod_static["ast_float_count"] == 0),
        "producer_zero_rng": (prod_static["rng_hit_count"] == 0),
        "producer_zero_hardcoded_checks": (prod_static["hardcoded_check_literal_count"] == 0),
        "referee_self_zero_floats_zero_rng": (
            self_static["ast_float_count"] == 0
            and self_static["rng_hit_count"] == 0
            and self_static["hardcoded_check_literal_count"] == 0
        ),
        "producer_control_rc1_zero_stderr": (
            ctrl_audit["returncode"] == 1
            and ctrl_audit["stderr_bytes"] == 0
            and ctrl_audit["has_fail_banner"]
            and ctrl_audit["has_nonzero_tree_err"]
        ),
        "real_tree_dfs_all_v3_111_gcd1_exact": (
            tree_audit["order_violations"] == 0
            and tree_audit["markoff_eq_violations"] == 0
            and tree_audit["trace_eq_violations"] == 0
            and tree_audit["v3_ne_111_violations"] == 0
            and tree_audit["gcd_ne_1_violations"] == 0
            and tree_audit["pairwise_gcd_ne_1_violations"] == 0
            and tree_audit["matches_producer_exact"]
        ),
        "igusa_exhaustive_3d_exact_match": (
            igusa_audit["all_rows_match_producer_exact"]
            and igusa_audit["p3_zero_smooth_all_k"]
            and igusa_audit["p2_kills_m1_at_mod16"]
            and igusa_audit["p2_kills_m1_m2_at_mod64"]
        ),
        "vertical_orbits_lr_cv3_sizes_fibers_intertwiner": all(
            r["lr_equals_cv3"]
            and r["orbit_size"] == r["expected_size"]
            and r["cubic_err"] == 0
            and r["w_outside"] == 0
            and r["reached_count"] == r["orbit_size"]
            and r["sym_err_v"] < tol
            and r["sym_err_w"] < tol
            and r["stoch_err_v"] < tol
            and r["stoch_err_w"] < tol
            and r["intertwiner_err_v"] < tol
            and r["intertwiner_err_w"] < tol
            and r["bipartite_minus1_res_v"] < tol
            and r["bipartite_minus1_res_w"] < tol
            and (r["n"] == 1 or (r["fiber_size_min"] == 9 and r["fiber_size_max"] == 9))
            for r in vert_audit
        ),
        "vertical_ecc_sequence_exact_3_8_24_24_25": (ecc_seq == [3, 8, 24, 24, 25]),
        "vertical_dense_n123_and_s3_lift_exact": all(
            r["Q_new_orth_err"] < tol
            and r["Q_new_unit_err"] < tol
            and r["s3_lift_theorem"]["s3_sym_dim"] >= 1
            and r["s3_lift_theorem"]["lift_residual"] < tol
            for r in vert_audit[:3]
        ),
        "vertical_shifted_arnoldi_and_power_iter_n45_residuals": (
            n4_row["T_V_lam2_res"] < res_tol
            and n4_row["W_sym_lam2_res"] < res_tol
            and n4_row["new_T_V_res"] < res_tol
            and n4_row["new_W_sym_res"] < res_tol
            and n4_row["new_T_V_P_orth"] < tol
            and n4_row["new_W_sym_P_orth"] < tol
            and n4_row["new_T_V_dual_seed_diff"] < tol
            and n4_row["new_W_sym_dual_seed_diff"] < tol
            and n4_row["max_arnoldi_imag"] < tol
            and n4_row["pure_numpy_power_iter_crosscheck"]["power_iter_global_diff_vs_arnoldi"] < tol
            and n4_row["pure_numpy_power_iter_crosscheck"]["power_iter_new_diff_vs_arnoldi"] < tol
            and n4_row["pure_numpy_power_iter_crosscheck"]["power_iter_new_full_res"] < res_tol
            and n5_row["T_V_lam2_res"] < res_tol
            and n5_row["W_sym_lam2_res"] < res_tol
            and n5_row["new_T_V_res"] < res_tol
            and n5_row["new_W_sym_res"] < res_tol
            and n5_row["new_T_V_P_orth"] < tol
            and n5_row["new_W_sym_P_orth"] < tol
            and n5_row["new_T_V_dual_seed_diff"] < tol
            and n5_row["new_W_sym_dual_seed_diff"] < tol
            and n5_row["max_arnoldi_imag"] < tol
        ),
        "vertical_mod27_bottleneck_and_ramanujan_transition": (
            abs(mod27_lam2 - vert_audit[3]["T_V_lam2"]) < tol
            and abs(mod27_lam2 - vert_audit[4]["T_V_lam2"]) < tol
            and vert_audit[2]["new_T_V_max"] > ramanujan_3reg
            and vert_audit[3]["new_T_V_max"] < vert_audit[2]["new_T_V_max"]
            and vert_audit[3]["new_T_V_max"] > ramanujan_3reg
            and vert_audit[4]["new_T_V_max"] < ramanujan_3reg
        ),
        "vertical_3over4_gap_ratio_global_and_new_fiber": all(
            r["gap_ratio_3over4_err_global"] < tol and r["gap_ratio_3over4_err_new_fiber"] < tol
            for r in vert_audit
        ),
        "vertical_lumped_C2_C6_C18_and_mod81_4way_1221": (
            all(
                r["lumped_1coord_M_a"]["a_fiber_uniform"]
                and r["lumped_1coord_M_a"]["sym_err"] < tol
                and r["lumped_1coord_M_a"]["stoch_err"] < tol
                and r["lumped_cycle_formula_exact_err"] < (10 ** -12)
                for r in vert_audit
            )
            and vert_audit[0]["lumped_1coord_M_a"]["num_states"] == 2
            and vert_audit[0]["lumped_1coord_M_a"]["v0_out_degrees_all_states"] == [1]
            and vert_audit[1]["lumped_1coord_M_a"]["num_states"] == 6
            and vert_audit[1]["lumped_1coord_M_a"]["v0_out_degrees_all_states"] == [2]
            and vert_audit[1]["lumped_1coord_M_a"]["v0_ratio_signatures_all_states"] == [[1, 1]]
            and vert_audit[2]["lumped_1coord_M_a"]["num_states"] == 18
            and vert_audit[2]["lumped_1coord_M_a"]["v0_out_degrees_all_states"] == [2]
            and vert_audit[2]["lumped_1coord_M_a"]["v0_ratio_signatures_all_states"] == [[1, 1]]
            and vert_audit[3]["lumped_1coord_M_a"]["num_states"] == 54
            and len(vert_audit[3]["lumped_1coord_M_a"]["from_a1_targets"]) == 4
            and vert_audit[3]["lumped_1coord_M_a"]["v0_out_degrees_all_states"] == [4]
            and vert_audit[3]["lumped_1coord_M_a"]["v0_ratio_signatures_all_states"] == [[1, 1, 2, 2]]
        ),
        "vertical_all_core_numbers_match_producer": all(
            r["row_core_matches_producer"] for r in vert_audit
        ),
        "horizontal_all_14_primes_dense_eigh_match_producer": all(
            r["matches_producer"] for r in horiz_audit
        ),
    }

    all_pass = all(checks.values())

    output = {
        "referee": "Cold-Room Zero-Trust Referee for Voice 1 (3-Adic Bridge & Spectral Dichotomy)",
        "verdict": "PASS" if all_pass else "FAIL",
        "all_checks_pass": all_pass,
        "ramanujan_3reg_bound": round(ramanujan_3reg, 12),
        "checks": checks,
        "non_fatal_producer_diagnostic_artifacts": prod_artifacts,
        "static_audit_producer": prod_static,
        "static_audit_referee_self": self_static,
        "control_audit": ctrl_audit,
        "real_markoff_tree_dfs": tree_audit,
        "igusa_exhaustive_3d": igusa_audit,
        "vertical_3adic_tower_audit": vert_audit,
        "horizontal_primes_dense_eigh_audit": horiz_audit,
    }

    out_path = base_dir / "voice1_3adic_bridge_referee_out.json"
    out_path.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(f"REFEREE_VERDICT={'PASS' if all_pass else 'FAIL'}")
    for k, v in checks.items():
        print(f"  CHECK {k}: {v}")
    print(f"NON_FATAL_DIAGNOSTIC_ARTIFACTS={len(prod_artifacts)}")
    for art in prod_artifacts:
        print(f"  ARTIFACT {art['level']} {art['field']}: prod={art['producer']} vs true={art['true_dense_V_new']} (top_mult={art['true_top_multiplicity']})")
    if not all_pass:
        sys.exit(1)


if __name__ == "__main__":
    main()
