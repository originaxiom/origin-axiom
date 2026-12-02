#!/usr/bin/env python3
"""Cold-Room Zero-Trust Independent Referee for Arc C (C1 + C2).

Independent mathematical verification using disjoint algorithms:
- C1: Exact Mobius-inversion counts + Duval FKM Lyndon enumeration for L = 2..10,
  SL(2, Z) trace and S_3 = SL(2, F_2) parity cross-check, exact signed-seed
  traces via matrix powers and Chebyshev recurrences, exact H_1 torsion via
  det(M - I).
- C1 Graphs (L <= 8, 69 vertices): Exact cyclic insertion/deletion dual check
  (194 edges) and extension + swap + isotrace union (258 edges); exact BFS
  connectivity and bipartiteness proof (J_sgn A J_sgn = -A explaining exact
  zero spectral gap and exact bipartite power-iteration residual 187/26772)
  vs explicit 3-cycle non-bipartiteness witness; TWO disjoint spectral engines
  (1) mpmath.eigsy on an adversarially permuted graph (deterministic coprime
  stride bijection) verified against exact integer/rational trace moments
  tr(A^k) (k=1..4) and tr(S^2), and (2) pure Lanczos tridiagonalization +
  Sturm-sequence bisection + shifted inverse iteration (lu_solve) certified
  by direct residual ||M u - lam u||_inf < 10^-30.
- C2: Exact symbolic subset-uniform replicator fixed-point enumeration and
  stability on all six graphs via BOTH full SymPy tangent-space Jacobian
  differentiation and the block decomposition (A_S|_{1_S^perp} + external
  invasion rates), discrete-vs-continuous equivalence, permutation invariance,
  and symbolic parameter-c bifurcation theorem on K_n(c).
- C2 S_3 Subgroups: Independent dihedral presentation <r, s | r^3=s^2=(sr)^2=1>,
  exhaustive subgroup search across all 2^6 subsets, exact rational regular
  representation projectors P_H, spectral-projector fixed-point verification
  via ker(P_H - I), stabilizer-averaging self-consistency, group-convolution
  idempotence, conjugacy-orbit partition, adversarial rational-orthogonal
  basis-scrambling invariance, and non-subgroup falsification countercheck.

Dependencies: Python stdlib + sympy + mpmath ONLY.
Zero float/complex AST literals, zero float/complex casts, zero RNG.
"""

from __future__ import annotations

import ast
import hashlib
import json
import sys
from collections import Counter, defaultdict, deque
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import sympy as sp


# ---------------------------------------------------------------------------
# Precision & Exact Numeric Helpers (Zero Float/Complex Literals or Casts)
# ---------------------------------------------------------------------------

MP_DPS = 35
mp.mp.dps = MP_DPS


def mpf_pow10(exp_int: int) -> mp.mpf:
    """Return 10**exp_int as an mpmath.mpf without float literals."""
    return mp.power(mp.mpf(10), exp_int)


def mpf_frac(num: int, den: int) -> mp.mpf:
    """Return exact rational num/den as an mpmath.mpf."""
    return mp.mpf(num) / mp.mpf(den)


def mpf_from_str(text: str) -> mp.mpf:
    """Parse decimal string directly into mpmath.mpf."""
    return mp.mpf(text)


# ---------------------------------------------------------------------------
# AST Hygiene Self-Audit (Zero Float/Complex Literals, Zero Casts, Zero RNG)
# ---------------------------------------------------------------------------

DISALLOWED_MODULES = frozenset({
    "numpy",
    "scipy",
    "random",
    "secrets",
    "networkx",
    "torch",
    "jax",
    "tensorflow",
    "sklearn",
    "pandas",
    "arcC_whole_weave_pf5",
})


def audit_script_ast(script_path: Path) -> dict[str, int | bool]:
    """Inspect AST of a Python source file for numeric-literal and import hygiene."""
    source = script_path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(script_path))
    float_literals = 0
    complex_literals = 0
    casts = 0
    bad_imports = 0

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                float_literals += 1
            elif isinstance(node.value, complex):
                complex_literals += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
                casts += 1
            elif isinstance(node.func, ast.Attribute) and node.func.attr in ("float", "complex"):
                casts += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in DISALLOWED_MODULES:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                if root in DISALLOWED_MODULES:
                    bad_imports += 1

    clean = (float_literals == 0 and complex_literals == 0 and casts == 0 and bad_imports == 0)
    return {
        "float_literals": float_literals,
        "complex_literals": complex_literals,
        "casts": casts,
        "bad_imports": bad_imports,
        "clean": clean,
    }


# ---------------------------------------------------------------------------
# Check Ledger
# ---------------------------------------------------------------------------

class RefereeLedger:
    """Collects independent check outcomes and discrepancies."""

    def __init__(self) -> None:
        self.passed = 0
        self.failed = 0
        self.records: list[tuple[str, bool, str]] = []

    def check(self, name: str, ok: bool, detail: str = "") -> None:
        if ok:
            self.passed += 1
        else:
            self.failed += 1
        self.records.append((name, bool(ok), detail))

    @property
    def total(self) -> int:
        return self.passed + self.failed

    @property
    def all_passed(self) -> bool:
        return self.failed == 0


# ---------------------------------------------------------------------------
# Section C1: Lyndon Enumeration, Mobius Inversion, SL(2, Z) & S_3 Parity
# ---------------------------------------------------------------------------

def mobius_lyndon_count(length: int) -> int:
    """Exact number of binary aperiodic necklaces of length n >= 2 via Mobius inversion."""
    total = 0
    for d in sp.divisors(length):
        total += int(sp.mobius(d)) * (1 << (length // d))
    if total % length != 0:
        raise AssertionError(f"Mobius sum not divisible by {length}")
    return total // length


def duval_lyndon_binary(max_len: int) -> list[str]:
    """Generate all binary Lyndon words over {'L', 'R'} of length 2..max_len via Duval FKM."""
    result: list[str] = []
    # Alphabet mapped 0 -> 'L', 1 -> 'R'
    word = [-1]
    while word:
        word[-1] += 1
        m = len(word)
        if 2 <= m <= max_len:
            result.append("".join("L" if sym == 0 else "R" for sym in word))
        while len(word) < max_len:
            word.append(word[-m])
        while word and word[-1] == 1:
            word.pop()
    return result


def canonical_primitive_cyclic(s: str) -> str | None:
    """Return lexicographically minimal rotation iff s is primitive and contains L and R."""
    if "L" not in s or "R" not in s:
        return None
    n = len(s)
    rotations = [s[i:] + s[:i] for i in range(n)]
    if len(set(rotations)) < n:
        return None
    return min(rotations)


def mat2_mul(x: tuple[int, int, int, int], y: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    """Exact 2x2 integer matrix product."""
    return (
        x[0] * y[0] + x[1] * y[2],
        x[0] * y[1] + x[1] * y[3],
        x[2] * y[0] + x[3] * y[2],
        x[2] * y[1] + x[3] * y[3],
    )


def mat2_pow(m: tuple[int, int, int, int], exp: int) -> tuple[int, int, int, int]:
    """Exact 2x2 integer matrix power via binary exponentiation."""
    res = (1, 0, 0, 1)
    base = m
    e = exp
    while e > 0:
        if e & 1:
            res = mat2_mul(res, base)
        base = mat2_mul(base, base)
        e >>= 1
    return res


MAT_L = (1, 0, 1, 1)
MAT_R = (1, 1, 0, 1)


def word_sl2z(w: str) -> tuple[int, int, int, int]:
    """Exact SL(2, Z) matrix for binary word w in {L, R}*."""
    cur = (1, 0, 0, 1)
    for ch in w:
        cur = mat2_mul(cur, MAT_L if ch == "L" else MAT_R)
    return cur


def word_s3_order_parity(w: str) -> int:
    """Disjoint trace-parity check via projection SL(2, Z) -> SL(2, F_2) ~= S_3.

    In SL(2, F_2), an element has odd trace iff it has order 3 (a 3-cycle in S_3).
    Under the isomorphism L -> (0 1), R -> (1 2) in S_3, we compose permutations
    on {0, 1, 2} and return 1 if the resulting permutation is a 3-cycle, else 0.
    """
    perm = [0, 1, 2]
    for ch in w:
        if ch == "L":
            # Right-compose by transposition (0, 1)
            perm = [perm[1], perm[0], perm[2]]
        else:
            # Right-compose by transposition (1, 2)
            perm = [perm[0], perm[2], perm[1]]
    fixed = sum(1 for i in range(3) if perm[i] == i)
    return 1 if fixed == 0 else 0


def chebyshev_trace_even_power(tr_u: int, two_k: int) -> int:
    """Exact trace of M^{two_k} from tr(M) = tr_u via recurrence T_{m+1} = t*T_m - T_{m-1}."""
    # tr(M^0) = 2, tr(M^1) = tr_u, tr(M^{m+1}) = tr_u * tr(M^m) - tr(M^{m-1})
    prev2 = 2
    prev1 = tr_u
    for _ in range(2, two_k + 1):
        prev2, prev1 = prev1, tr_u * prev1 - prev2
    return prev1


# ---------------------------------------------------------------------------
# Section C1: Exact Graph Construction, Bipartiteness, Trace Moments,
#             Adversarial Relabeling, and Disjoint Spectral Engines
# ---------------------------------------------------------------------------

def build_weave_graphs_le8(words8: list[str], traces8: dict[str, int]) -> tuple[
    set[tuple[str, str]],
    set[tuple[str, str]],
    set[tuple[str, str]],
    set[tuple[str, str]],
]:
    """Independently build extension, swap, reversal, and isotrace edge sets on L <= 8."""
    wset = set(words8)

    # 1a. Single-letter cyclic insertion edges (length L -> L + 1)
    edges_insert: set[tuple[str, str]] = set()
    for w in words8:
        if len(w) < 8:
            n = len(w)
            for pos in range(n):
                rot = w[pos:] + w[:pos]
                for ch in ("L", "R"):
                    c = canonical_primitive_cyclic(rot + ch)
                    if c is not None and c in wset and c != w:
                        a, b = (w, c) if w < c else (c, w)
                        edges_insert.add((a, b))

    # 1b. Dual single-letter cyclic deletion edges (length L -> L - 1)
    edges_delete: set[tuple[str, str]] = set()
    for w in words8:
        if len(w) > 2:
            n = len(w)
            for pos in range(n):
                cand = w[:pos] + w[pos + 1 :]
                c = canonical_primitive_cyclic(cand)
                if c is not None and c in wset and c != w:
                    a, b = (w, c) if w < c else (c, w)
                    edges_delete.add((a, b))

    if edges_insert != edges_delete:
        raise AssertionError("Insertion and deletion graphs disagree")

    # 2. Swap (L <-> R) and reversal edges
    edges_swap: set[tuple[str, str]] = set()
    edges_rev: set[tuple[str, str]] = set()
    for w in words8:
        sw = canonical_primitive_cyclic("".join("R" if ch == "L" else "L" for ch in w))
        if sw is not None and sw != w:
            a, b = (w, sw) if w < sw else (sw, w)
            edges_swap.add((a, b))
        rv = canonical_primitive_cyclic(w[::-1])
        if rv is not None and rv != w:
            a, b = (w, rv) if w < rv else (rv, w)
            edges_rev.add((a, b))

    # 3. Isotrace edges (all distinct pairs sharing identical SL(2, Z) trace)
    by_trace: dict[int, list[str]] = defaultdict(list)
    for w in words8:
        by_trace[traces8[w]].append(w)
    edges_iso: set[tuple[str, str]] = set()
    for grp in by_trace.values():
        m = len(grp)
        for i in range(m):
            for j in range(i + 1, m):
                a, b = (grp[i], grp[j]) if grp[i] < grp[j] else (grp[j], grp[i])
                edges_iso.add((a, b))

    edges_full = edges_insert | edges_swap | edges_iso
    return edges_insert, edges_full, edges_swap, edges_rev


def bfs_connectivity_and_bipartition(
    nodes: list[str], edges: set[tuple[str, str]]
) -> tuple[bool, bool, dict[str, int], list[str] | None]:
    """Exact BFS checking connectivity and bipartiteness (returning odd-cycle witness if any)."""
    adj: dict[str, list[str]] = {u: [] for u in nodes}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    for u in nodes:
        adj[u].sort()

    part: dict[str, int] = {}
    parent: dict[str, str | None] = {}
    depth: dict[str, int] = {}
    odd_cycle: list[str] | None = None

    start = nodes[0]
    part[start] = 0
    parent[start] = None
    depth[start] = 0
    q: deque[str] = deque([start])

    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in part:
                part[v] = 1 - part[u]
                parent[v] = u
                depth[v] = depth[u] + 1
                q.append(v)
            elif part[v] == part[u] and odd_cycle is None:
                # Reconstruct explicit odd cycle via LCA
                path_u: list[str] = []
                path_v: list[str] = []
                cu: str | None = u
                cv: str | None = v
                while cu is not None and cv is not None and cu != cv:
                    if depth[cu] >= depth[cv]:
                        path_u.append(cu)
                        cu = parent[cu]
                    else:
                        path_v.append(cv)
                        cv = parent[cv]
                if cu is not None:
                    odd_cycle = path_u + [cu] + list(reversed(path_v))

    connected = len(part) == len(nodes)
    is_bipartite = odd_cycle is None and connected
    return connected, is_bipartite, part, odd_cycle


def exact_int_trace_powers(adj_int: list[list[int]]) -> tuple[int, int, int, int]:
    """Compute exact integer tr(A), tr(A^2), tr(A^3), tr(A^4) directly from adjacency list."""
    n = len(adj_int)
    # Build dense integer matrix A and A^2
    a2 = [[0] * n for _ in range(n)]
    tr1 = 0
    tr2 = 0
    for i in range(n):
        tr1 += adj_int[i][i]
        row_i = adj_int[i]
        nz_i = [k for k in range(n) if row_i[k]]
        tr2 += len(nz_i)
        for j in range(n):
            acc = 0
            row_j = adj_int[j]
            for k in nz_i:
                acc += row_j[k]
            a2[i][j] = acc

    # tr(A^3) = sum_{i,j} A^2_{i,j} * A_{j,i}
    tr3 = 0
    for i in range(n):
        row_i = adj_int[i]
        row2_i = a2[i]
        for j in range(n):
            if row_i[j]:
                tr3 += row2_i[j]

    # tr(A^4) = sum_{i,j} (A^2_{i,j})^2 since A^2 is symmetric
    tr4 = 0
    for i in range(n):
        row2_i = a2[i]
        for j in range(n):
            v = row2_i[j]
            tr4 += v * v

    return tr1, tr2, tr3, tr4


def build_deterministic_permutation(n: int, stride: int, offset: int) -> list[int]:
    """Deterministic coprime-stride bijection on {0..n-1} (zero RNG)."""
    if sp.gcd(stride, n) != 1:
        raise ValueError("stride must be coprime to n")
    perm = [(stride * i + offset) % n for i in range(n)]
    if sorted(perm) != list(range(n)):
        raise AssertionError("Not a bijection")
    return perm


def lanczos_tridiagonal_full(mat: mp.matrix) -> tuple[list[mp.mpf], list[mp.mpf]]:
    """Pure Lanczos tridiagonalization with full reorthogonalization (no eigsy).

    Uses a strictly positive deterministic asymmetric starting vector so that
    both Perron and all symmetry-sector eigenmodes have nonzero overlap.
    """
    n = mat.rows
    q_basis: list[list[mp.mpf]] = []
    # Deterministic asymmetric strictly positive vector
    v0 = [mp.mpf(1 + ((37 * i + 13) % 67)) for i in range(n)]
    norm0 = mp.sqrt(sum(x * x for x in v0))
    q_cur = [x / norm0 for x in v0]

    diag_vals: list[mp.mpf] = []
    off_vals: list[mp.mpf] = []
    q_prev = [mp.mpf(0)] * n
    beta_prev = mp.mpf(0)
    tol_break = mpf_pow10(-30)

    # Pre-extract sparse rows for speed
    sparse_rows: list[list[tuple[int, mp.mpf]]] = []
    for i in range(n):
        row_entries = []
        for j in range(n):
            val = mat[i, j]
            if val != 0:
                row_entries.append((j, val))
        sparse_rows.append(row_entries)

    for step in range(n):
        q_basis.append(q_cur)
        # w = M * q_cur
        w = [mp.mpf(0)] * n
        for i in range(n):
            acc = mp.mpf(0)
            for j, val in sparse_rows[i]:
                acc += val * q_cur[j]
            w[i] = acc

        if step > 0:
            for i in range(n):
                w[i] -= beta_prev * q_prev[i]

        diag_k = sum(q_cur[i] * w[i] for i in range(n))
        diag_vals.append(diag_k)
        for i in range(n):
            w[i] -= diag_k * q_cur[i]

        # Full two-pass modified Gram-Schmidt reorthogonalization
        for _ in range(2):
            for qj in q_basis:
                dot = sum(qj[i] * w[i] for i in range(n))
                for i in range(n):
                    w[i] -= dot * qj[i]

        beta_k = mp.sqrt(sum(x * x for x in w))
        if step == n - 1 or beta_k < tol_break:
            break
        off_vals.append(beta_k)
        q_prev = q_cur
        q_cur = [x / beta_k for x in w]
        beta_prev = beta_k

    return diag_vals, off_vals


def sturm_count_below(diag_vals: list[mp.mpf], off_vals: list[mp.mpf], x: mp.mpf) -> int:
    """Count eigenvalues of symmetric tridiagonal matrix strictly less than x.

    Uses rescaled characteristic-polynomial Sturm sequence to handle exact
    zeros and prevent overflow/underflow at arbitrary precision.
    """
    m = len(diag_vals)
    # p_{-1} = 1, p_0 = diag_0 - x
    p_prev = mp.mpf(1)
    p_cur = diag_vals[0] - x
    count = 1 if p_cur < 0 else 0
    hi = mpf_pow10(15)
    lo = mpf_pow10(-15)
    zero = mp.mpf(0)

    for k in range(1, m):
        b2 = off_vals[k - 1] * off_vals[k - 1]
        p_next = (diag_vals[k] - x) * p_cur - b2 * p_prev
        # Sign-change count across (p_cur, p_next); if p_cur == 0, p_next has opposite sign to p_prev
        if p_cur == zero:
            # p_cur = 0 => one sign change across the pair (p_prev, p_next) already occurred
            # Wait: count exact sign changes in sequence [1, p_0, ..., p_{m-1}] with zero omitted
            if (p_prev > zero and p_next < zero) or (p_prev < zero and p_next > zero):
                count += 1
        elif p_next != zero:
            if (p_cur > zero and p_next < zero) or (p_cur < zero and p_next > zero):
                count += 1
        p_prev, p_cur = p_cur, p_next
        scale = max(abs(p_prev), abs(p_cur))
        if scale > hi or (scale > zero and scale < lo):
            p_prev /= scale
            p_cur /= scale

    return count


def sturm_kth_eigenvalue(
    diag_vals: list[mp.mpf], off_vals: list[mp.mpf], rank_from_bottom: int
) -> mp.mpf:
    """Find the k-th smallest eigenvalue (0-indexed) via Sturm-sequence bisection."""
    m = len(diag_vals)
    # Gershgorin upper/lower bound
    bound = mp.mpf(0)
    for i in range(m):
        rad = abs(diag_vals[i])
        if i > 0:
            rad += abs(off_vals[i - 1])
        if i < m - 1:
            rad += abs(off_vals[i])
        if rad > bound:
            bound = rad
    lo = -bound - mp.mpf(1)
    hi = bound + mp.mpf(1)
    two = mp.mpf(2)
    target = rank_from_bottom + 1
    tol = mpf_pow10(-30)

    for _ in range(130):
        mid = (lo + hi) / two
        if sturm_count_below(diag_vals, off_vals, mid) >= target:
            hi = mid
        else:
            lo = mid
        if hi - lo < tol:
            break
    return (lo + hi) / two


def lu_forward_back_solve(
    p_mat: mp.matrix, l_mat: mp.matrix, u_mat: mp.matrix, rhs: list[mp.mpf]
) -> list[mp.mpf]:
    """Solve (P^T L U) x = rhs in O(n^2) given P A = L U from mp.lu(A)."""
    n = len(rhs)
    # Compute b = P * rhs (mp.lu returns P, L, U such that P * A = L * U)
    b = [mp.mpf(0)] * n
    for i in range(n):
        for j in range(n):
            if p_mat[i, j] != 0:
                b[i] = rhs[j]
                break
    # Forward substitution: L y = b (unit lower triangular)
    y = [mp.mpf(0)] * n
    for i in range(n):
        acc = b[i]
        for j in range(i):
            acc -= l_mat[i, j] * y[j]
        y[i] = acc / l_mat[i, i]
    # Back substitution: U x = y
    x = [mp.mpf(0)] * n
    for i in range(n - 1, -1, -1):
        acc = y[i]
        for j in range(i + 1, n):
            acc -= u_mat[i, j] * x[j]
        x[i] = acc / u_mat[i, i]
    return x


def shifted_inverse_eigenpair(
    mat: mp.matrix, approx_val: mp.mpf, init_vec: list[mp.mpf]
) -> tuple[mp.mpf, list[mp.mpf], mp.mpf]:
    """Polish an eigenpair via single-LU shifted inverse iteration and certify residual."""
    n = mat.rows
    shift = approx_val + mpf_pow10(-15)
    shifted = mat.copy()
    for i in range(n):
        shifted[i, i] -= shift

    p_mat, l_mat, u_mat = mp.lu(shifted)

    norm_init = mp.sqrt(sum(x * x for x in init_vec))
    v = [x / norm_init for x in init_vec]

    for _ in range(4):
        w = lu_forward_back_solve(p_mat, l_mat, u_mat, v)
        wnorm = mp.sqrt(sum(x * x for x in w))
        v = [x / wnorm for x in w]

    mv = [sum(mat[i, j] * v[j] for j in range(n)) for i in range(n)]
    lam = sum(v[i] * mv[i] for i in range(n))
    res = max(abs(mv[i] - lam * v[i]) for i in range(n))
    return lam, v, res


def spectral_audit_graph(
    name: str,
    words: list[str],
    traces: dict[str, int],
    edges: set[tuple[str, str]],
    is_bipartite: bool,
    part_map: dict[str, int],
    target_json: dict,
    ledger: RefereeLedger,
) -> dict[str, object]:
    """Full zero-trust dual-engine spectral audit on one 69-vertex graph."""
    n = len(words)
    w_to_idx = {w: i for i, w in enumerate(words)}
    deg = [0] * n
    adj_int = [[0] * n for _ in range(n)]
    for u, v in edges:
        iu, iv = w_to_idx[u], w_to_idx[v]
        adj_int[iu][iv] = 1
        adj_int[iv][iu] = 1
        deg[iu] += 1
        deg[iv] += 1

    n_edges = len(edges)
    two_e = 2 * n_edges

    # 1. Exact integer trace moments of A and exact rational tr(S^2)
    tr1, tr2, tr3, tr4 = exact_int_trace_powers(adj_int)
    ledger.check(f"{name}.exact_tr1_zero", tr1 == 0, f"tr(A)={tr1}")
    ledger.check(f"{name}.exact_tr2_2E", tr2 == two_e, f"tr(A^2)={tr2}, 2E={two_e}")
    if is_bipartite:
        ledger.check(f"{name}.bipartite_tr3_zero", tr3 == 0, f"tr(A^3)={tr3}")
    else:
        ledger.check(
            f"{name}.nonbipartite_tr3_pos",
            tr3 > 0 and tr3 % 6 == 0,
            f"tr(A^3)={tr3}, triangles={tr3 // 6}",
        )

    tr_s2_exact = Fraction(0, 1)
    for u, v in edges:
        iu, iv = w_to_idx[u], w_to_idx[v]
        tr_s2_exact += Fraction(2, deg[iu] * deg[iv])

    # 2. Exact algebraic bipartiteness sign-conjugation proof J_sgn A J_sgn = -A
    if is_bipartite:
        sgn = [1 if part_map[w] == 0 else -1 for w in words]
        anti_ok = all(
            sgn[i] * adj_int[i][j] * sgn[j] == -adj_int[i][j]
            for i in range(n)
            for j in range(n)
        )
        ledger.check(f"{name}.exact_Jsgn_A_Jsgn_eq_negA", anti_ok, "proves spec(A)=-spec(A)")

    # 3. Exact rational stationary walk distribution pi_i = deg(i) / (2E)
    pi_exact = [Fraction(deg[i], two_e) for i in range(n)]
    ledger.check(f"{name}.pi_sum_one", sum(pi_exact) == Fraction(1, 1))
    # Verify (pi^T P)_j = sum_i pi_i * (A_{ij} / deg_i) == pi_j in exact Fraction arithmetic
    max_exact_res = Fraction(0, 1)
    for j in range(n):
        lhs = Fraction(0, 1)
        for i in range(n):
            if adj_int[i][j]:
                lhs += pi_exact[i] * Fraction(1, deg[i])
        diff = abs(lhs - pi_exact[j])
        if diff > max_exact_res:
            max_exact_res = diff
    ledger.check(
        f"{name}.exact_rational_pi_stationary",
        max_exact_res == Fraction(0, 1),
        f"max |pi^T P - pi^T| = {max_exact_res}",
    )

    # 4. Build unpermuted matrices A, S and adversarially permuted A_perm, S_perm (Guardrail #3)
    perm = build_deterministic_permutation(n, stride=29, offset=17)
    inv_perm = [0] * n
    for old_i, new_i in enumerate(perm):
        inv_perm[new_i] = old_i

    A_mat = mp.zeros(n, n)
    S_mat = mp.zeros(n, n)
    A_perm = mp.zeros(n, n)
    S_perm = mp.zeros(n, n)
    inv_sqrt_deg = [mp.mpf(1) / mp.sqrt(mp.mpf(d)) for d in deg]

    for u, v in edges:
        iu, iv = w_to_idx[u], w_to_idx[v]
        pu, pv = perm[iu], perm[iv]
        A_mat[iu, iv] = mp.mpf(1)
        A_mat[iv, iu] = mp.mpf(1)
        A_perm[pu, pv] = mp.mpf(1)
        A_perm[pv, pu] = mp.mpf(1)
        sval = inv_sqrt_deg[iu] * inv_sqrt_deg[iv]
        S_mat[iu, iv] = sval
        S_mat[iv, iu] = sval
        S_perm[pu, pv] = sval
        S_perm[pv, pu] = sval

    # 5. Engine A: mpmath.eigsy on ADVERSARIALLY PERMUTED A_perm and S_perm
    a_vals_p, a_vecs_p = mp.eigsy(A_perm)
    s_vals_p, s_vecs_p = mp.eigsy(S_perm)

    # Trace-moment verification on Engine A eigenvalues
    tol_tr = mpf_pow10(-24)
    sum_a1 = sum(a_vals_p[i] for i in range(n))
    sum_a2 = sum(a_vals_p[i] ** 2 for i in range(n))
    sum_a3 = sum(a_vals_p[i] ** 3 for i in range(n))
    sum_a4 = sum(a_vals_p[i] ** 4 for i in range(n))
    sum_s2 = sum(s_vals_p[i] ** 2 for i in range(n))
    tr_s2_mp = mpf_frac(tr_s2_exact.numerator, tr_s2_exact.denominator)

    ledger.check(f"{name}.eigsy_trA1_match", abs(sum_a1 - mp.mpf(tr1)) < tol_tr)
    ledger.check(f"{name}.eigsy_trA2_match", abs(sum_a2 - mp.mpf(tr2)) < tol_tr)
    ledger.check(f"{name}.eigsy_trA3_match", abs(sum_a3 - mp.mpf(tr3)) < tol_tr)
    ledger.check(f"{name}.eigsy_trA4_match", abs(sum_a4 - mp.mpf(tr4)) < tol_tr)
    ledger.check(f"{name}.eigsy_trS2_match", abs(sum_s2 - tr_s2_mp) < tol_tr)

    # Map Perron eigenvector of A_perm back via inverse permutation
    pf_vec_raw = [abs(a_vecs_p[perm[i], n - 1]) for i in range(n)]
    pf_sum = sum(pf_vec_raw)
    pf_weights_A = [x / pf_sum for x in pf_vec_raw]

    # Map walk top eigenvector of S_perm back and verify exact D^{1/2} proportionality
    s_top_raw = [abs(s_vecs_p[perm[i], n - 1]) for i in range(n)]
    s_top_sq = [x * x for x in s_top_raw]
    pi_err_eigsy = max(
        abs(s_top_sq[i] - mpf_frac(pi_exact[i].numerator, pi_exact[i].denominator))
        for i in range(n)
    )
    ledger.check(
        f"{name}.eigsy_walk_top_matches_exact_pi",
        pi_err_eigsy < mpf_pow10(-25),
        f"max_err={mp.nstr(pi_err_eigsy, 6)}",
    )

    # 6. Engine B (Disjoint): Pure Lanczos + Sturm bisection + shifted inverse iteration on UNPERMUTED A, S
    a_diag, a_off = lanczos_tridiagonal_full(A_mat)
    m_a = len(a_diag)
    a_max_sturm = sturm_kth_eigenvalue(a_diag, a_off, m_a - 1)
    a_min_sturm = sturm_kth_eigenvalue(a_diag, a_off, 0)
    a_2nd_pos_sturm = sturm_kth_eigenvalue(a_diag, a_off, m_a - 2)
    a_lam2_signed = a_min_sturm if abs(a_min_sturm) >= abs(a_2nd_pos_sturm) else a_2nd_pos_sturm

    init_vec = [mp.mpf(1 + ((37 * i + 13) % 67)) for i in range(n)]
    lam1_inv, vec1_inv, res1_inv = shifted_inverse_eigenpair(A_mat, a_max_sturm, init_vec)
    lam2_inv, _, res2_inv = shifted_inverse_eigenpair(A_mat, a_lam2_signed, init_vec)

    pf_inv_raw = [abs(x) for x in vec1_inv]
    pf_inv_sum = sum(pf_inv_raw)
    pf_weights_B = [x / pf_inv_sum for x in pf_inv_raw]

    # Cross-check Engine A (permuted eigsy) vs Engine B (unpermuted Lanczos+Sturm+InvIter)
    a_mags_A = sorted([abs(a_vals_p[i]) for i in range(n)], reverse=True)
    tol_eng = mpf_pow10(-22)
    ledger.check(
        f"{name}.disjoint_adj_lam1_agree",
        abs(a_mags_A[0] - abs(lam1_inv)) < tol_eng and res1_inv < tol_eng,
        f"diff={mp.nstr(abs(a_mags_A[0] - abs(lam1_inv)), 6)}, res={mp.nstr(res1_inv, 6)}",
    )
    ledger.check(
        f"{name}.disjoint_adj_lam2_agree",
        abs(a_mags_A[1] - abs(lam2_inv)) < tol_eng and res2_inv < tol_eng,
        f"diff={mp.nstr(abs(a_mags_A[1] - abs(lam2_inv)), 6)}, res={mp.nstr(res2_inv, 6)}",
    )
    pf_vec_diff = max(abs(pf_weights_A[i] - pf_weights_B[i]) for i in range(n))
    ledger.check(
        f"{name}.disjoint_adj_perron_vec_perm_invariant",
        pf_vec_diff < tol_eng,
        f"max_diff={mp.nstr(pf_vec_diff, 6)}",
    )

    # Engine B on normalized walk operator S_mat
    s_diag, s_off = lanczos_tridiagonal_full(S_mat)
    m_s = len(s_diag)
    s_max_sturm = sturm_kth_eigenvalue(s_diag, s_off, m_s - 1)
    s_min_sturm = sturm_kth_eigenvalue(s_diag, s_off, 0)
    s_2nd_pos_sturm = sturm_kth_eigenvalue(s_diag, s_off, m_s - 2)
    s_lam2_signed = s_min_sturm if abs(s_min_sturm) >= abs(s_2nd_pos_sturm) else s_2nd_pos_sturm

    mu1_inv, _, s_res1 = shifted_inverse_eigenpair(S_mat, s_max_sturm, init_vec)
    mu2_inv, _, s_res2 = shifted_inverse_eigenpair(S_mat, s_lam2_signed, init_vec)

    s_mags_A = sorted([abs(s_vals_p[i]) for i in range(n)], reverse=True)
    ledger.check(
        f"{name}.disjoint_walk_lam1_eq_1",
        abs(s_mags_A[0] - mp.mpf(1)) < tol_eng
        and abs(mu1_inv - mp.mpf(1)) < tol_eng
        and s_res1 < tol_eng,
        f"mu1={mp.nstr(mu1_inv, 12)}",
    )
    ledger.check(
        f"{name}.disjoint_walk_lam2_agree",
        abs(s_mags_A[1] - abs(mu2_inv)) < tol_eng and s_res2 < tol_eng,
        f"diff={mp.nstr(abs(s_mags_A[1] - abs(mu2_inv)), 6)}, mu2={mp.nstr(mu2_inv, 12)}",
    )

    # 7. Compare every single field against target_json
    ledger.check(f"{name}.json_n_nodes", target_json["n_nodes"] == n, f"got {target_json['n_nodes']}")
    ledger.check(f"{name}.json_n_edges", target_json["n_edges"] == n_edges, f"got {target_json['n_edges']}")
    ledger.check(f"{name}.json_connected", target_json["connected"] is True)

    j_adj_lam1 = mpf_from_str(target_json["adj_lam1"])
    j_adj_lam2 = mpf_from_str(target_json["adj_lam2"])
    j_adj_gap = mpf_from_str(target_json["adj_gap"])
    tol_json = mpf_pow10(-9)

    ledger.check(
        f"{name}.json_adj_lam1",
        abs(j_adj_lam1 - a_mags_A[0]) / a_mags_A[0] < tol_json,
        f"json={target_json['adj_lam1']}, ref={mp.nstr(a_mags_A[0], 14)}",
    )
    ledger.check(
        f"{name}.json_adj_lam2",
        abs(j_adj_lam2 - a_mags_A[1]) / a_mags_A[1] < tol_json,
        f"json={target_json['adj_lam2']}, ref={mp.nstr(a_mags_A[1], 14)}",
    )
    if is_bipartite:
        ledger.check(
            f"{name}.json_adj_gap_zero_bipartite",
            abs(j_adj_gap) < mpf_pow10(-20) and abs(a_mags_A[0] - a_mags_A[1]) < mpf_pow10(-25),
            f"json={target_json['adj_gap']} (exact=0)",
        )
    else:
        exact_adj_gap = a_mags_A[0] - a_mags_A[1]
        ledger.check(
            f"{name}.json_adj_gap",
            abs(j_adj_gap - exact_adj_gap) / exact_adj_gap < tol_json,
            f"json={target_json['adj_gap']}, ref={mp.nstr(exact_adj_gap, 14)}",
        )

    # Walk eigenvalues and spectral gap
    j_w_lam1 = mpf_from_str(target_json["walk_lam1"])
    j_w_lam2 = mpf_from_str(target_json["walk_lam2"])
    j_w_gap = mpf_from_str(target_json["walk_spectral_gap"])
    ledger.check(f"{name}.json_walk_lam1", abs(j_w_lam1 - mp.mpf(1)) < tol_json)
    ledger.check(
        f"{name}.json_walk_lam2",
        abs(j_w_lam2 - s_mags_A[1]) < tol_json,
        f"json={target_json['walk_lam2']}, ref={mp.nstr(s_mags_A[1], 14)}",
    )
    if is_bipartite:
        ledger.check(
            f"{name}.json_walk_gap_zero_bipartite",
            abs(j_w_gap) < mpf_pow10(-20) and abs(s_vals_p[0] + mp.mpf(1)) < mpf_pow10(-25),
            f"json={target_json['walk_spectral_gap']} (exact=0, mu_min=-1)",
        )
        # Independently explain walk_pi_err_vs_deg = 187/26772 = 0.0069849096...
        n_part0 = sum(1 for w in words if part_map[w] == 0)
        n_part1 = n - n_part0
        max_deg = max(deg)
        exact_bipartite_osc = Fraction(abs(n_part0 - n_part1), n) * Fraction(max_deg, two_e)
        osc_mp = mpf_frac(exact_bipartite_osc.numerator, exact_bipartite_osc.denominator)
        j_pi_err = mpf_from_str(target_json["walk_pi_err_vs_deg"])
        ledger.check(
            f"{name}.json_bipartite_undamped_pi_oscillation_explained",
            abs(j_pi_err - osc_mp) / osc_mp < mpf_pow10(-6),
            f"json={target_json['walk_pi_err_vs_deg']}, exact={exact_bipartite_osc}={mp.nstr(osc_mp, 10)}",
        )
    else:
        exact_w_gap = mp.mpf(1) - s_mags_A[1]
        ledger.check(
            f"{name}.json_walk_gap",
            abs(j_w_gap - exact_w_gap) / exact_w_gap < tol_json,
            f"json={target_json['walk_spectral_gap']}, ref={mp.nstr(exact_w_gap, 14)}",
        )
        j_pi_err = mpf_from_str(target_json["walk_pi_err_vs_deg"])
        ledger.check(
            f"{name}.json_walk_pi_err_small",
            j_pi_err < mpf_pow10(-11),
            f"json={target_json['walk_pi_err_vs_deg']}",
        )

    # LR exact stationary weight, adjacency Perron weight, and ranks
    lr_idx = w_to_idx["LR"]
    lr_pi = pi_exact[lr_idx]
    lr_pi_str = f"{lr_pi.numerator}/{lr_pi.denominator}" if lr_pi.denominator != 1 else str(lr_pi.numerator)
    ledger.check(
        f"{name}.json_walk_LR_weight",
        target_json["walk_LR_weight"] == lr_pi_str,
        f"json={target_json['walk_LR_weight']}, ref={lr_pi_str}",
    )

    walk_lr_rank = 1 + sum(1 for d in deg if d > deg[lr_idx])
    ledger.check(
        f"{name}.json_walk_LR_rank",
        target_json["walk_LR_rank"] == walk_lr_rank,
        f"json={target_json['walk_LR_rank']}, ref={walk_lr_rank}",
    )

    lr_adj_w = pf_weights_A[lr_idx]
    j_lr_adj_w = mpf_from_str(target_json["adj_LR_weight"])
    ledger.check(
        f"{name}.json_adj_LR_weight",
        abs(j_lr_adj_w - lr_adj_w) / lr_adj_w < tol_json,
        f"json={target_json['adj_LR_weight']}, ref={mp.nstr(lr_adj_w, 14)}",
    )

    tie_tol = mpf_pow10(-20)
    adj_lr_rank = 1 + sum(1 for wv in pf_weights_A if wv > lr_adj_w + tie_tol)
    ledger.check(
        f"{name}.json_adj_LR_rank",
        target_json["adj_LR_rank"] == adj_lr_rank,
        f"json={target_json['adj_LR_rank']}, ref={adj_lr_rank}",
    )

    # Verify adj_top5 (respecting exact symmetry ties)
    sorted_adj_w = sorted(pf_weights_A, reverse=True)
    adj_top5_ok = len(target_json["adj_top5"]) == 5
    seen_adj: set[str] = set()
    for pos, entry in enumerate(target_json["adj_top5"]):
        w_str, tr_val, wgt_str = entry
        if w_str not in w_to_idx or w_str in seen_adj:
            adj_top5_ok = False
            break
        seen_adj.add(w_str)
        wi = w_to_idx[w_str]
        if traces[w_str] != tr_val:
            adj_top5_ok = False
            break
        if abs(pf_weights_A[wi] - sorted_adj_w[pos]) > tie_tol:
            adj_top5_ok = False
            break
        if abs(mpf_from_str(wgt_str) - pf_weights_A[wi]) / pf_weights_A[wi] > mpf_pow10(-7):
            adj_top5_ok = False
            break
    ledger.check(f"{name}.json_adj_top5", adj_top5_ok)

    # Verify walk_top5 (exact degrees, exact Fractions, respecting ties)
    sorted_degs = sorted(deg, reverse=True)
    walk_top5_ok = len(target_json["walk_top5"]) == 5
    seen_walk: set[str] = set()
    for pos, entry in enumerate(target_json["walk_top5"]):
        w_str, tr_val, d_val, frac_str = entry
        if w_str not in w_to_idx or w_str in seen_walk:
            walk_top5_ok = False
            break
        seen_walk.add(w_str)
        wi = w_to_idx[w_str]
        exp_frac = pi_exact[wi]
        exp_str = f"{exp_frac.numerator}/{exp_frac.denominator}"
        if traces[w_str] != tr_val or deg[wi] != d_val or d_val != sorted_degs[pos] or frac_str != exp_str:
            walk_top5_ok = False
            break
    ledger.check(f"{name}.json_walk_top5", walk_top5_ok)

    return {
        "n_edges": n_edges,
        "adj_lam1": mp.nstr(a_mags_A[0], 14),
        "adj_lam2": mp.nstr(a_mags_A[1], 14),
        "walk_lam2": mp.nstr(s_mags_A[1], 14),
        "walk_LR_rank": walk_lr_rank,
        "adj_LR_rank": adj_lr_rank,
    }


# ---------------------------------------------------------------------------
# Section C2a: Exact Symbolic Subset-Uniform Replicator Analysis
# ---------------------------------------------------------------------------

def replicator_exact_audit(
    label: str, mat_int: list[list[int]]
) -> dict[str, object]:
    """Enumerate all subset-uniform replicator fixed points and verify exact stability.

    Uses TWO independent symbolic stability derivations:
      (1) Full SymPy differentiation of continuous-time replicator ODE
          dp_i/dt = p_i * ((A p)_i - p^T A p) restricted to T Delta_n.
      (2) Direct block decomposition: eigenvalues of A_S / |S| on 1_S^perp
          combined with external invasion eigenvalues (A p_S)_j - p_S^T A p_S.
    Also independently differentiates the discrete-time map
    R(p)_i = p_i (A p)_i / (p^T A p) and verifies exact eigenvalue correspondence
    mu = 1 + lam_cont / f_bar and identical stability classification.
    """
    n = len(mat_int)
    A = sp.Matrix([[sp.Integer(v) for v in row] for row in mat_int])

    # Symbolic probability coordinates and vector fields
    p_syms = sp.symbols(" ".join(f"p_{i}" for i in range(n)))
    p_vec = sp.Matrix(p_syms)
    Ap = A * p_vec
    mean_f = (p_vec.T * Ap)[0, 0]

    F_cont = sp.Matrix([p_syms[i] * (Ap[i] - mean_f) for i in range(n)])
    J_cont_sym = F_cont.jacobian(p_vec)

    F_disc = sp.Matrix([p_syms[i] * Ap[i] / mean_f for i in range(n)])
    J_disc_sym = F_disc.jacobian(p_vec)

    # Exact integer basis B (n x (n-1)) for tangent space sum(delta_i) = 0: e_k - e_0
    B_cols = []
    for k in range(1, n):
        col = [sp.Integer(0)] * n
        col[0] = sp.Integer(-1)
        col[k] = sp.Integer(1)
        B_cols.append(col)
    B = sp.Matrix(B_cols).T  # n x (n-1)
    # Left inverse L_inv of B on sum(delta)=0 is simply rows 1..n-1 of delta!
    # Verify B_proj * B = I_{n-1}
    B_proj = sp.Matrix([[sp.Integer(1) if j == i + 1 else sp.Integer(0) for j in range(n)] for i in range(n - 1)])
    if B_proj * B != sp.eye(n - 1):
        raise AssertionError("Tangent projection basis failed")

    fps_by_size: dict[str, int] = {}
    stable_by_size: dict[str, int] = {}
    all_decompositions_match = True
    all_discrete_match = True

    for mask in range(1, 1 << n):
        subset = [i for i in range(n) if (mask >> i) & 1]
        k = len(subset)
        subs_map = {p_syms[i]: (sp.Rational(1, k) if i in subset else sp.Integer(0)) for i in range(n)}
        p_s = sp.Matrix([subs_map[p_syms[i]] for i in range(n)])
        f_vec = A * p_s
        f_bar = (p_s.T * f_vec)[0, 0]

        if f_bar <= 0:
            continue
        if any(f_vec[i] != f_bar for i in subset):
            continue

        # Exact fixed point confirmed; verify F_cont == 0 and F_disc == p_s
        if F_cont.subs(subs_map) != sp.zeros(n, 1) or F_disc.subs(subs_map) != p_s:
            raise AssertionError(f"Fixed point residual nonzero on {label}, subset={subset}")

        key = str(k)
        fps_by_size[key] = fps_by_size.get(key, 0) + 1

        # Method 1: Full symbolic tangent Jacobian of continuous-time ODE
        J_c = J_cont_sym.subs(subs_map)
        # Verify invariance of tangent space: sum of columns of J_c * B is zero
        JB = J_c * B
        for c_idx in range(n - 1):
            if sum(JB[r_idx, c_idx] for r_idx in range(n)) != 0:
                raise AssertionError("Tangent space not invariant under J_cont")
        M_cont = B_proj * JB
        eigs_cont = M_cont.eigenvals()

        # Method 2: Exact block decomposition (A_S|_{1_S^perp} / k) U {f_j - f_bar : j not in S}
        block_eigs: dict[sp.Expr, int] = {}
        # External invasion eigenvalues
        for j in range(n):
            if j not in subset:
                ev = sp.simplify(f_vec[j] - f_bar)
                block_eigs[ev] = block_eigs.get(ev, 0) + 1
        # Internal eigenvalues of A_S on 1_S^perp
        if k >= 2:
            A_S = sp.Matrix([[A[i, j] for j in subset] for i in subset])
            # Basis for 1_S^perp: e_r - e_0 for r = 1..k-1
            Bs = sp.Matrix(
                [
                    [sp.Integer(-1) if r == 0 else (sp.Integer(1) if r == c else sp.Integer(0)) for c in range(1, k)]
                    for r in range(k)
                ]
            )
            Bs_proj = sp.Matrix(
                [[sp.Integer(1) if j == i + 1 else sp.Integer(0) for j in range(k)] for i in range(k - 1)]
            )
            M_int = Bs_proj * (A_S * Bs) / sp.Integer(k)
            for ev, mult in M_int.eigenvals().items():
                ev_s = sp.simplify(ev)
                block_eigs[ev_s] = block_eigs.get(ev_s, 0) + mult

        eigs_cont_norm = {sp.simplify(ev): mult for ev, mult in eigs_cont.items()}
        if eigs_cont_norm != block_eigs:
            all_decompositions_match = False

        # Method 3: Exact discrete-time tangent Jacobian
        J_d = J_disc_sym.subs(subs_map)
        M_disc = B_proj * (J_d * B)
        eigs_disc = {sp.simplify(ev): mult for ev, mult in M_disc.eigenvals().items()}
        expected_disc = {sp.simplify(sp.Integer(1) + ev / f_bar): mult for ev, mult in eigs_cont_norm.items()}
        if eigs_disc != expected_disc:
            all_discrete_match = False

        is_stable_cont = all(ev.is_real and ev < 0 for ev in eigs_cont_norm)
        is_stable_disc = all(sp.Abs(ev) < 1 for ev in eigs_disc)
        if is_stable_cont != is_stable_disc:
            all_discrete_match = False

        if is_stable_cont:
            stable_by_size[key] = stable_by_size.get(key, 0) + 1

    return {
        "graph": label,
        "n_vertices": n,
        "fixed_points_by_support_size": fps_by_size,
        "stable_fixed_points_by_support_size": stable_by_size,
        "total_subset_fps": sum(fps_by_size.values()),
        "total_stable_fps": sum(stable_by_size.values()),
        "all_decompositions_match": all_decompositions_match,
        "all_discrete_match": all_discrete_match,
    }


def symbolic_kn_bifurcation_proof(ledger: RefereeLedger) -> None:
    """Prove exact symbolic bifurcation at c = 1 for A_c = c*I_n + (J_n - I_n), n = 2, 3, 4."""
    c = sp.Symbol("c", real=True)
    for n in (2, 3, 4):
        A_c = sp.Matrix([[c if i == j else sp.Integer(1) for j in range(n)] for i in range(n)])
        # Size-1 subset {0}: f_bar = c, external fitness = 1 -> invasion eig = 1 - c
        f_bar_1 = A_c[0, 0]
        ext_1 = sp.simplify(A_c[1, 0] - f_bar_1)
        # Full subset {0..n-1}: A_c on 1^perp has eigenvalue c - 1, scaled by 1/n -> (c - 1)/n
        B = sp.Matrix(
            [
                [sp.Integer(-1) if r == 0 else (sp.Integer(1) if r == col else sp.Integer(0)) for col in range(1, n)]
                for r in range(n)
            ]
        )
        B_proj = sp.Matrix(
            [[sp.Integer(1) if j == i + 1 else sp.Integer(0) for j in range(n)] for i in range(n - 1)]
        )
        M_full = sp.simplify(B_proj * (A_c * B) / sp.Integer(n))
        full_eigs = M_full.eigenvals()
        ok_1 = sp.simplify(ext_1 - (1 - c)) == 0
        ok_full = (
            len(full_eigs) == 1
            and all(
                sp.simplify(ev - (c - 1) / sp.Integer(n)) == 0 and mult == n - 1
                for ev, mult in full_eigs.items()
            )
        )
        ledger.check(
            f"C2.symbolic_K{n}_bifurcation_at_c_eq_1",
            ok_1 and ok_full,
            f"size1_ext={ext_1}, full_int={full_eigs}",
        )


# ---------------------------------------------------------------------------
# Section C2b: S_3 Dihedral Presentation & Exact PF5 Spectral Projectors
# ---------------------------------------------------------------------------

def s3_dihedral_mul(g1: tuple[int, int], g2: tuple[int, int]) -> tuple[int, int]:
    """Multiply elements (a, b) = s^a r^b in D_3 = <r, s | r^3 = s^2 = (sr)^2 = 1>."""
    a1, b1 = g1
    a2, b2 = g2
    a = (a1 + a2) % 2
    b = ((-b1 if a2 == 1 else b1) + b2) % 3
    return (a, b)


def s3_dihedral_inv(g: tuple[int, int]) -> tuple[int, int]:
    """Inverse of (a, b) = s^a r^b in D_3."""
    a, b = g
    if a == 1:
        return (1, b)  # every reflection has order 2
    return (0, (-b) % 3)


def build_rational_orthogonal_6x6() -> sp.Matrix:
    """Construct an exact deterministic rational orthogonal 6x6 matrix Q (Q^T Q = I_6)
    from Pythagorean Givens rotations (3/5, 4/5) and (5/13, 12/13) (zero floats, zero RNG).
    """
    def givens(n: int, i: int, j: int, c_val: sp.Rational, s_val: sp.Rational) -> sp.Matrix:
        G = sp.eye(n)
        G[i, i] = c_val
        G[j, j] = c_val
        G[i, j] = -s_val
        G[j, i] = s_val
        return G

    g1 = givens(6, 0, 1, sp.Rational(3, 5), sp.Rational(4, 5))
    g2 = givens(6, 2, 3, sp.Rational(5, 13), sp.Rational(12, 13))
    g3 = givens(6, 4, 5, sp.Rational(8, 17), sp.Rational(15, 17))
    g4 = givens(6, 1, 4, sp.Rational(3, 5), sp.Rational(4, 5))
    g5 = givens(6, 0, 3, sp.Rational(5, 13), sp.Rational(12, 13))
    g6 = givens(6, 2, 5, sp.Rational(3, 5), sp.Rational(4, 5))
    Q = g6 * g5 * g4 * g3 * g2 * g1
    if Q.T * Q != sp.eye(6):
        raise AssertionError("Rational orthogonal matrix failed unitarity")
    return Q


def audit_s3_pf5_projectors(target_c2: dict, ledger: RefereeLedger) -> None:
    """Independently build S_3 via dihedral presentation and verify all 6 PF5 projectors."""
    elems = [(a, b) for a in (0, 1) for b in (0, 1, 2)]
    idx = {g: i for i, g in enumerate(elems)}
    ident = (0, 0)
    r = (0, 1)
    s = (1, 0)

    # 1. Verify group axioms and dihedral presentation relations directly
    assoc_ok = all(
        s3_dihedral_mul(s3_dihedral_mul(x, y), z) == s3_dihedral_mul(x, s3_dihedral_mul(y, z))
        for x in elems
        for y in elems
        for z in elems
    )
    inv_ok = all(
        s3_dihedral_mul(g, s3_dihedral_inv(g)) == ident and s3_dihedral_mul(s3_dihedral_inv(g), g) == ident
        for g in elems
    )
    r3 = s3_dihedral_mul(s3_dihedral_mul(r, r), r)
    s2 = s3_dihedral_mul(s, s)
    sr = s3_dihedral_mul(s, r)
    sr2 = s3_dihedral_mul(sr, sr)
    rs = s3_dihedral_mul(r, s)
    pres_ok = (r3 == ident and s2 == ident and sr2 == ident and r != ident and s != ident and sr != rs)
    ledger.check("C2.s3_dihedral_axioms_and_presentation", assoc_ok and inv_ok and pres_ok)

    # 2. Construct exact 6x6 left regular representation rho(g)
    rho: dict[tuple[int, int], sp.Matrix] = {}
    for g in elems:
        M = sp.zeros(6, 6)
        for y in elems:
            x = s3_dihedral_mul(g, y)
            M[idx[x], idx[y]] = sp.Integer(1)
        rho[g] = M

    hom_ok = all(rho[s3_dihedral_mul(g1, g2)] == rho[g1] * rho[g2] for g1 in elems for g2 in elems)
    ledger.check("C2.s3_regular_rep_homomorphism", hom_ok)

    # 3. Exhaustively enumerate ALL subgroups among the 2^6 = 64 subsets
    subgroups: list[frozenset[tuple[int, int]]] = []
    for mask in range(1, 1 << 6):
        sub = frozenset(elems[i] for i in range(6) if (mask >> i) & 1)
        if ident not in sub:
            continue
        if all(s3_dihedral_mul(x, y) in sub for x in sub for y in sub):
            subgroups.append(sub)

    subgroups.sort(key=lambda h: (len(h), sorted(h)))
    ledger.check("C2.s3_subgroup_count_6", len(subgroups) == 6, f"count={len(subgroups)}")
    orders_found = sorted(len(h) for h in subgroups)
    ledger.check("C2.s3_subgroup_orders", orders_found == [1, 2, 2, 2, 3, 6], f"orders={orders_found}")

    # 4. Exact rational orthogonal basis-scrambling matrix Q (Guardrail #3)
    Q = build_rational_orthogonal_6x6()

    # 5. Verify all 6 subgroup spectral projectors P_H (and basis-scrambled Q P_H Q^T)
    projectors: list[sp.Matrix] = []
    scrambled_projectors: list[sp.Matrix] = []
    I6 = sp.eye(6)
    all_ortho = True
    all_spec_fp = True
    all_stab_fp = True
    all_conv_fp = True
    all_rank_trace = True
    all_scrambled_ok = True

    for H in subgroups:
        ord_h = len(H)
        P_H = sp.zeros(6, 6)
        for h in H:
            P_H += rho[h]
        P_H = P_H / sp.Integer(ord_h)
        projectors.append(P_H)

        # Orthogonal projector check: P^2 == P and P^T == P
        is_ortho = (P_H * P_H == P_H) and (P_H.T == P_H)
        if not is_ortho:
            all_ortho = False

        # Exact rank and trace equal [S_3 : H] = 6 / |H|
        exp_dim = 6 // ord_h
        if P_H.trace() != sp.Integer(exp_dim) or P_H.rank() != exp_dim:
            all_rank_trace = False

        # PF5 Characterization A: Orthogonal projector onto dominant eigenspace ker(P_H - I) equals P_H
        null_basis = (P_H - I6).nullspace()
        if len(null_basis) != exp_dim:
            all_spec_fp = False
        else:
            V = sp.Matrix.hstack(*null_basis)
            Pi_dom = V * (V.T * V).inv() * V.T
            if Pi_dom != P_H:
                all_spec_fp = False

        # PF5 Characterization B: Stabilizer-averaging closure
        stab = frozenset(g for g in elems if rho[g] * P_H == P_H)
        if stab != H:
            all_stab_fp = False
        else:
            P_stab = sp.zeros(6, 6)
            for g in stab:
                P_stab += rho[g]
            P_stab = P_stab / sp.Integer(len(stab))
            if P_stab != P_H:
                all_stab_fp = False

        # PF5 Characterization C: Exact group-convolution idempotence mu_H * mu_H == mu_H
        mu = {g: (sp.Rational(1, ord_h) if g in H else sp.Integer(0)) for g in elems}
        conv_ok = True
        for x in elems:
            val = sum(mu[y] * mu[s3_dihedral_mul(s3_dihedral_inv(y), x)] for y in elems)
            if val != mu[x] or mu[s3_dihedral_inv(x)] != mu[x]:
                conv_ok = False
                break
        if not conv_ok:
            all_conv_fp = False

        # Basis-scrambled projector Q P_H Q^T
        P_scr = Q * P_H * Q.T
        scrambled_projectors.append(P_scr)
        scr_null = (P_scr - I6).nullspace()
        V_scr = sp.Matrix.hstack(*scr_null)
        Pi_scr = V_scr * (V_scr.T * V_scr).inv() * V_scr.T
        if not (P_scr * P_scr == P_scr and P_scr.T == P_scr and Pi_scr == P_scr and P_scr.trace() == sp.Integer(exp_dim)):
            all_scrambled_ok = False

    ledger.check("C2.s3_all6_ortho_projectors", all_ortho)
    ledger.check("C2.s3_all6_rank_and_trace_exact", all_rank_trace)
    ledger.check("C2.s3_all6_spectral_projector_fp", all_spec_fp)
    ledger.check("C2.s3_all6_stabilizer_averaging_fp", all_stab_fp)
    ledger.check("C2.s3_all6_convolution_idempotent_fp", all_conv_fp)
    ledger.check("C2.s3_all6_rational_orthogonal_basis_invariant", all_scrambled_ok)

    # 6. Pairwise distinctness of all 6 projectors (unscrambled and scrambled)
    distinct_unscr = len({tuple(P) for P in projectors})
    distinct_scr = len({tuple(P) for P in scrambled_projectors})
    ledger.check("C2.s3_6_distinct_projectors", distinct_unscr == 6 and distinct_scr == 6)

    # 7. Conjugacy orbits on subgroups AND directly on projector matrices rho(g) P rho(g)^{-1}
    sub_orbits: set[frozenset[frozenset[tuple[int, int]]]] = set()
    for H in subgroups:
        orb = frozenset(
            frozenset(s3_dihedral_mul(s3_dihedral_mul(g, h), s3_dihedral_inv(g)) for h in H)
            for g in elems
        )
        sub_orbits.add(orb)

    proj_orbits: set[frozenset[tuple[sp.Expr, ...]]] = set()
    for P in projectors:
        orb_p = frozenset(tuple(rho[g] * P * rho[s3_dihedral_inv(g)]) for g in elems)
        proj_orbits.add(orb_p)

    # Also check conjugacy orbits under Q-scrambled representation Q rho(g) Q^T
    rho_scr = {g: Q * rho[g] * Q.T for g in elems}
    scr_orbits: set[frozenset[tuple[sp.Expr, ...]]] = set()
    for P_scr in scrambled_projectors:
        orb_s = frozenset(tuple(rho_scr[g] * P_scr * rho_scr[s3_dihedral_inv(g)]) for g in elems)
        scr_orbits.add(orb_s)

    orbit_sizes = sorted(len(o) for o in sub_orbits)
    ledger.check(
        "C2.s3_4_conjugacy_orbits",
        len(sub_orbits) == 4 and len(proj_orbits) == 4 and len(scr_orbits) == 4 and orbit_sizes == [1, 1, 1, 3],
        f"sub={len(sub_orbits)}, proj={len(proj_orbits)}, scr={len(scr_orbits)}, sizes={orbit_sizes}",
    )

    # 8. Non-subgroup falsification countercheck: symmetric subset K = {1, s, sr} is NOT a subgroup
    K_non = [ident, s, sr]
    P_non = (rho[ident] + rho[s] + rho[sr]) / sp.Integer(3)
    ledger.check(
        "C2.s3_nonsubgroup_rejected",
        P_non.T == P_non and P_non * P_non != P_non,
        "non-subgroup average is symmetric but not idempotent",
    )

    # 9. Compare every S_3 field against arcC_out.json
    ledger.check(
        "C2.json_s3_distinct_pf5_fps",
        target_c2["s3_distinct_pf5_fixed_points"] == 6,
        f"json={target_c2['s3_distinct_pf5_fixed_points']}",
    )
    ledger.check(
        "C2.json_s3_distinct_conjugacy_orbits",
        target_c2["s3_distinct_conjugacy_orbits_of_fps"] == 4,
        f"json={target_c2['s3_distinct_conjugacy_orbits_of_fps']}",
    )
    j_entries = target_c2["s3_subgroup_projector_fixed_points"]
    j_multiset = sorted((e["order"], e["is_ortho_projector"], e["is_pf5_fixed_point"]) for e in j_entries)
    ref_multiset = [(o, True, True) for o in [1, 2, 2, 2, 3, 6]]
    ledger.check(
        "C2.json_s3_projector_entries",
        j_multiset == ref_multiset,
        f"json={j_multiset}",
    )


# ---------------------------------------------------------------------------
# Main Referee Driver
# ---------------------------------------------------------------------------

def main() -> int:
    here = Path(__file__).resolve().parent
    self_path = Path(__file__).resolve()
    json_path = here / "arcC_out.json"
    data = json.loads(json_path.read_text(encoding="utf-8"))

    ledger = RefereeLedger()

    # 0. Self AST hygiene & top-level metadata checks
    self_ast = audit_script_ast(self_path)
    ledger.check("meta.referee_ast_clean", bool(self_ast["clean"]), str(self_ast))
    ledger.check("meta.json_arc_name", data.get("arc") == "ArcC_whole_weave_pf5")
    ledger.check("meta.json_firewall", data.get("firewall") == "0 of 19")
    j_ast = data.get("ast_hygiene", {})
    ledger.check(
        "meta.json_ast_hygiene",
        j_ast.get("clean") is True
        and j_ast.get("float_literals") == 0
        and j_ast.get("complex_literals") == 0
        and j_ast.get("casts") == 0
        and j_ast.get("bad_imports") == 0,
    )

    # ------------------------------------------------------------------
    # C1: Primitive cyclic binary words L = 2..10 & signed seeds L <= 8
    # ------------------------------------------------------------------
    c1 = data["C1_whole_weave_Xgen"]
    words10 = duval_lyndon_binary(10)

    # Verify every word is primitive, contains both L and R, and equals its minimal rotation
    prim_ok = all(canonical_primitive_cyclic(w) == w for w in words10)
    ledger.check("C1.duval_all_primitive_canonical", prim_ok and len(set(words10)) == len(words10))

    counts_duval = Counter(len(w) for w in words10)
    counts_mobius = {L: mobius_lyndon_count(L) for L in range(2, 11)}
    expected_seq = [1, 2, 3, 6, 9, 18, 30, 56, 99]
    ledger.check(
        "C1.mobius_eq_duval_counts_L2_to_10",
        [counts_duval[L] for L in range(2, 11)] == expected_seq
        and [counts_mobius[L] for L in range(2, 11)] == expected_seq,
        f"counts={[counts_duval[L] for L in range(2, 11)]}",
    )
    ledger.check(
        "C1.json_counts_by_length",
        all(c1["counts_by_length"][str(L)] == counts_mobius[L] for L in range(2, 11))
        and len(c1["counts_by_length"]) == 9,
    )
    ledger.check("C1.json_total_classes_L_le_10", c1["total_classes_L_le_10"] == 224 and len(words10) == 224)

    # SL(2, Z) traces & disjoint S_3 = SL(2, F_2) parity cross-check
    traces10: dict[str, int] = {}
    det_ok = True
    s3_parity_ok = True
    swap_rev_inv_ok = True
    for w in words10:
        mat = word_sl2z(w)
        det = mat[0] * mat[3] - mat[1] * mat[2]
        if det != 1:
            det_ok = False
        tr = mat[0] + mat[3]
        traces10[w] = tr
        if (tr & 1) != word_s3_order_parity(w):
            s3_parity_ok = False
        # Verify trace invariance under cyclic shift and reversal
        rot1 = w[1:] + w[0]
        m_rot = word_sl2z(rot1)
        m_rev = word_sl2z(w[::-1])
        if (m_rot[0] + m_rot[3]) != tr or (m_rev[0] + m_rev[3]) != tr:
            swap_rev_inv_ok = False

    odd_tr = sum(1 for tr in traces10.values() if tr % 2 == 1)
    even_tr = sum(1 for tr in traces10.values() if tr % 2 == 0)
    ledger.check("C1.sl2z_det1_and_cyclic_rev_trace_inv", det_ok and swap_rev_inv_ok)
    ledger.check("C1.disjoint_s3_trace_parity_exact", s3_parity_ok)
    ledger.check(
        "C1.json_odd_even_trace_counts",
        odd_tr == 98 and even_tr == 126
        and c1["odd_trace_count_L_le_10"] == odd_tr
        and c1["even_trace_count_L_le_10"] == even_tr,
        f"odd={odd_tr}, even={even_tr}",
    )

    # Signed seeds -u^{2k} up to total length 8
    words_u = sorted([w for w in words10 if len(w) <= 4], key=lambda w: (len(w), traces10[w], w))
    signed_seeds: list[dict[str, int | str]] = []
    cheb_ok = True
    h1_ok = True
    for u in words_u:
        lu = len(u)
        mu = word_sl2z(u)
        tu = traces10[u]
        k = 1
        while 2 * k * lu <= 8:
            mpow = mat2_pow(mu, 2 * k)
            ms = (-mpow[0], -mpow[1], -mpow[2], -mpow[3])
            tr_ms = ms[0] + ms[3]
            tr_cheb = -chebyshev_trace_even_power(tu, 2 * k)
            if tr_ms != tr_cheb:
                cheb_ok = False
            # H_1 torsion = |det(M_s - I_2)| computed directly from entries
            det_m_minus_i = (ms[0] - 1) * (ms[3] - 1) - ms[1] * ms[2]
            h1_tor = abs(det_m_minus_i)
            if h1_tor != abs(2 - tr_ms):
                h1_ok = False
            signed_seeds.append(
                {
                    "seed": f"-({u})^{2 * k}",
                    "total_len": 2 * k * lu,
                    "trace": tr_ms,
                    "h1_torsion": h1_tor,
                }
            )
            k += 1

    ledger.check("C1.signed_seeds_chebyshev_and_det_h1", cheb_ok and h1_ok)
    ledger.check(
        "C1.json_signed_seeds_count_7",
        len(signed_seeds) == 7 and c1["signed_seeds_L_le_8_count"] == 7,
        f"count={len(signed_seeds)}",
    )
    ledger.check(
        "C1.json_signed_seeds_first6",
        c1["signed_seeds_first6"] == signed_seeds[:6],
        f"matched {sum(1 for a, b in zip(c1['signed_seeds_first6'], signed_seeds[:6]) if a == b)}/6",
    )

    # ------------------------------------------------------------------
    # C1 Graphs (L <= 8, 69 vertices): extension (194) and full (258)
    # ------------------------------------------------------------------
    words8 = sorted([w for w in words10 if len(w) <= 8], key=lambda w: (len(w), w))
    traces8 = {w: traces10[w] for w in words8}
    ledger.check("C1.L_le_8_node_count_69", len(words8) == 69)

    edges_ext, edges_full, edges_swap, edges_rev = build_weave_graphs_le8(words8, traces8)
    ledger.check("C1.edge_counts_194_and_258", len(edges_ext) == 194 and len(edges_full) == 258)
    ledger.check(
        "C1.swap_and_rev_subsets_of_full",
        edges_swap.issubset(edges_full) and edges_rev.issubset(edges_full),
    )

    ext_conn, ext_bip, ext_part, ext_odd = bfs_connectivity_and_bipartition(words8, edges_ext)
    # Verify bipartition matches exact word-length parity mod 2
    len_parity_matches = all(
        (ext_part[w] == ext_part["LR"]) == (len(w) % 2 == 0) for w in words8
    )
    ledger.check(
        "C1.ext_connected_and_strictly_bipartite",
        ext_conn and ext_bip and ext_odd is None and len_parity_matches,
        f"even_nodes={sum(1 for w in words8 if len(w) % 2 == 0)}, odd_nodes={sum(1 for w in words8 if len(w) % 2 == 1)}",
    )

    full_conn, full_bip, full_part, full_odd = bfs_connectivity_and_bipartition(words8, edges_full)
    # Independently verify explicit odd-cycle witness is a valid closed odd cycle in edges_full
    odd_cycle_valid = False
    if full_odd is not None and len(full_odd) % 2 == 1 and len(full_odd) >= 3:
        m_cyc = len(full_odd)
        odd_cycle_valid = all(
            ((full_odd[i], full_odd[(i + 1) % m_cyc]) in edges_full)
            or ((full_odd[(i + 1) % m_cyc], full_odd[i]) in edges_full)
            for i in range(m_cyc)
        )
    ledger.check(
        "C1.full_connected_and_nonbipartite_with_witness",
        full_conn and (not full_bip) and odd_cycle_valid,
        f"odd_cycle={full_odd}",
    )

    ledger.check(
        "C1.json_ext_label",
        c1["coupled_extension_graph"]["label"] == "X_gen_L<=8_word_extension",
    )
    ledger.check(
        "C1.json_full_label",
        c1["coupled_full_graph"]["label"] == "X_gen_L<=8_extension_swap_isotrace",
    )

    spectral_audit_graph(
        "C1_ext",
        words8,
        traces8,
        edges_ext,
        True,
        ext_part,
        c1["coupled_extension_graph"],
        ledger,
    )
    spectral_audit_graph(
        "C1_full",
        words8,
        traces8,
        edges_full,
        False,
        full_part,
        c1["coupled_full_graph"],
        ledger,
    )

    # ------------------------------------------------------------------
    # C2a: Exact Symbolic Subset-Uniform Replicator Fixed Points
    # ------------------------------------------------------------------
    c2 = data["C2_pf5_self_consistency"]
    graph_specs: list[tuple[str, list[list[int]]]] = [
        ("K2_pure_mirror_swap", [[0, 1], [1, 0]]),
        ("K2_self_reinforced_FK16", [[2, 1], [1, 2]]),
        ("K3_three_parities_pure", [[0, 1, 1], [1, 0, 1], [1, 1, 0]]),
        ("K3_self_reinforced", [[2, 1, 1], [1, 2, 1], [1, 1, 2]]),
        ("C4_cycle", [[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0]]),
        ("K4_A4_orbit_pure", [[0, 1, 1, 1], [1, 0, 1, 1], [1, 1, 0, 1], [1, 1, 1, 0]]),
    ]

    j_rep_list = c2["replicator_fixed_points"]
    ledger.check("C2.json_replicator_graph_count_6", len(j_rep_list) == 6)

    for (g_label, g_mat), j_entry in zip(graph_specs, j_rep_list):
        res = replicator_exact_audit(g_label, g_mat)
        ledger.check(
            f"C2.{g_label}.symbolic_jacobian_eq_block_and_discrete",
            bool(res["all_decompositions_match"]) and bool(res["all_discrete_match"]),
        )
        # Permutation invariance check (Guardrail #3): cyclic vertex shift
        gn = len(g_mat)
        g_perm = [[g_mat[(i + 1) % gn][(j + 1) % gn] for j in range(gn)] for i in range(gn)]
        res_p = replicator_exact_audit(g_label + "_perm", g_perm)
        perm_same = (
            res["fixed_points_by_support_size"] == res_p["fixed_points_by_support_size"]
            and res["stable_fixed_points_by_support_size"] == res_p["stable_fixed_points_by_support_size"]
        )
        ledger.check(f"C2.{g_label}.vertex_permutation_invariant", perm_same)

        # Compare every field against arcC_out.json
        json_match = (
            j_entry["graph"] == res["graph"]
            and j_entry["n_vertices"] == res["n_vertices"]
            and j_entry["fixed_points_by_support_size"] == res["fixed_points_by_support_size"]
            and j_entry["stable_fixed_points_by_support_size"] == res["stable_fixed_points_by_support_size"]
            and j_entry["total_subset_fps"] == res["total_subset_fps"]
            and j_entry["total_stable_fps"] == res["total_stable_fps"]
        )
        ledger.check(
            f"C2.{g_label}.json_match",
            json_match,
            f"fps={res['total_subset_fps']}, stable={res['total_stable_fps']}",
        )

    # Symbolic parameter-c bifurcation theorem across all c != 1
    symbolic_kn_bifurcation_proof(ledger)

    # ------------------------------------------------------------------
    # C2b: S_3 Dihedral Subgroups & Exact PF5 Spectral Projectors
    # ------------------------------------------------------------------
    audit_s3_pf5_projectors(c2, ledger)

    # ------------------------------------------------------------------
    # Summary Output
    # ------------------------------------------------------------------
    sha256 = hashlib.sha256(self_path.read_bytes()).hexdigest()
    verdict = "PASS" if ledger.all_passed else "FAIL"
    print(f"REFEREE_ARC_C_SHA256: {sha256}")
    print(f"REFEREE_AST_HYGIENE: {json.dumps(self_ast, sort_keys=True)}")
    print(f"CHECKS_PASSED: {ledger.passed} / {ledger.total}")
    print(f"CHECKS_FAILED: {ledger.failed}")
    for cname, ok, detail in ledger.records:
        tag = "PASS" if ok else "FAIL"
        suffix = f" | {detail}" if detail else ""
        print(f"  [{tag}] {cname}{suffix}")
    print(f"VERDICT: {verdict}")
    return 0 if ledger.all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
