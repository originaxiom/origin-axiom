#!/usr/bin/env python3
"""Independent Cold-Room Zero-Trust Referee for Arc G (arcG_out.json).

Reads ONLY CHARTER.md (offline context) and arcG_out.json; does NOT import or
reference the producer script. Uses strictly disjoint mathematical methods:

  G1 (K_0 Dimension Groups, Exact Algebraic Eigenproblems & KMS Exponents):
    - Constructs incidence matrices M from explicit word morphisms on {0..d-1}.
    - Independently computes K_0 rational rank, localization primes, and exact
      abelian-group summand structure via BOTH Smith Normal Form of M^k and
      exact Fitting ideals (gcds of r x r minors) of M^k for k = 1..2d.
    - Computes exact minimal polynomial of lambda_PF via exact rational
      factorization of det(x I - M) and exact Sturm real-root isolation.
    - Solves (M - lambda_PF I) v = 0 and (M^T - lambda_PF I) u = 0 via
      high-precision mpmath LU linear solves (NOT power iteration), AND
      cross-checks against an exact rational Kronecker-product nullspace in
      Q[x] / (p_min(x)).
    - Proves exact infinitesimal rank BOTH via rank(M^d) - deg(p_min) AND by
      explicitly constructing the rational trace matrix T_tau on im(M^d) and
      computing nullity(T_tau | im(M^d)) together with explicit infinitesimal
      basis vectors w with |u^T w| < 10^-50.
    - Applies deterministic nontrivial adversarial unimodular conjugations
      M -> U M U^{-1} (det U = +1 and det U = -1, zero RNG) and verifies strict
      invariance of det, SNF(M^k), K_0 rank, loc_primes, minpoly, lambda_PF,
      beta_c = ln(lambda_PF), and infinitesimal rank.

  G2 (Sublattice Counting a_n(m), Dirichlet Series Z_{GL_n}(beta) & Residues):
    - Computes a_n(m) via THREE completely disjoint methods:
        (A) Pure finite-abelian-group brute-force enumeration of ALL subgroups
            of (Z/mZ)^n of order m (dual to index-m sublattices of Z^n, with
            explicit primal orthogonal-complement verification), for n = 1,2,3
            up to m = 12 and n = 4 up to m = 6.
        (B) Exact sublattice-slice q-Pascal recursion
            a_n(p^k) = a_n(p^{k-1}) + p^k a_{n-1}(p^k) multiplied over prime
            factorizations.
        (C) Exact Gaussian q-binomial [n + k - 1 choose k]_p multiplied over
            prime factorizations.
    - Verifies exact coprime multiplicativity for all r*s <= 60 and exact
      formal power-series local Euler factors in Z[T] mod T^9 for p in {2,3,5,7}.
    - Independently verifies Z_{GL_n}(beta) = prod_{j=0}^{n-1} zeta(beta - j)
      at BOTH beta = n + 6 (M = 60 and M = 120) AND out-of-sample beta = n + 4
      (M = 60, 200, 1000).
    - Independently verifies simple pole locations {1..n}, critical pole
      beta_c = n, and exact residues prod_{m=2}^n zeta(m) via BOTH exact zeta
      products AND symmetric real-axis Laurent extraction at n +/- 10^-20.

Pure stdlib + sympy + mpmath only. Zero float/complex AST literals. Zero RNG.
"""

from __future__ import annotations

import ast
import hashlib
import itertools
import json
from pathlib import Path
import sys

import mpmath as mp
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

mp.mp.dps = 60

TOL_50 = mp.mpf(1) / (mp.mpf(10) ** 50)
TOL_40 = mp.mpf(1) / (mp.mpf(10) ** 40)
TOL_35 = mp.mpf(1) / (mp.mpf(10) ** 35)
TOL_12 = mp.mpf(1) / (mp.mpf(10) ** 12)
TOL_11 = mp.mpf(1) / (mp.mpf(10) ** 11)
TOL_9 = mp.mpf(1) / (mp.mpf(10) ** 9)
TOL_8 = mp.mpf(1) / (mp.mpf(10) ** 8)
TOL_5 = mp.mpf(1) / (mp.mpf(10) ** 5)

ALLOWED_IMPORTS = frozenset({
    "__future__",
    "ast",
    "hashlib",
    "itertools",
    "json",
    "mpmath",
    "pathlib",
    "sympy",
    "sys",
})

DISALLOWED_CASTS = frozenset({"float", "complex"})


class AuditLedger:
    """Tracks every independent check, failure, and precision note."""

    def __init__(self) -> None:
        self.passed = 0
        self.failed = 0
        self.failures: list[str] = []
        self.notes: list[str] = []

    def check(self, cond: bool, label: str, detail: str = "") -> None:
        if cond:
            self.passed += 1
        else:
            self.failed += 1
            msg = f"{label}: {detail}" if detail else label
            self.failures.append(msg)

    def note(self, text: str) -> None:
        self.notes.append(text)


def audit_self_ast(script_path: Path, ledger: AuditLedger) -> str:
    """Verify AST hygiene of this referee script itself and return SHA-256."""
    raw_bytes = script_path.read_bytes()
    sha256_hex = hashlib.sha256(raw_bytes).hexdigest()
    tree = ast.parse(raw_bytes.decode("utf-8"))

    float_lits = 0
    complex_lits = 0
    bad_casts = 0
    bad_imports: list[str] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                float_lits += 1
            elif isinstance(node.value, complex):
                complex_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in DISALLOWED_CASTS:
                bad_casts += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_IMPORTS:
                    bad_imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                if root not in ALLOWED_IMPORTS:
                    bad_imports.append(node.module)

    ledger.check(float_lits == 0, "self_ast.zero_float_literals", f"found={float_lits}")
    ledger.check(complex_lits == 0, "self_ast.zero_complex_literals", f"found={complex_lits}")
    ledger.check(bad_casts == 0, "self_ast.zero_float_complex_casts", f"found={bad_casts}")
    ledger.check(len(bad_imports) == 0, "self_ast.strict_import_whitelist", f"found={bad_imports}")
    return sha256_hex


# ---------------------------------------------------------------------------
# G1: Substitution morphisms, SNF & Fitting ideals, exact eigenproblems
# ---------------------------------------------------------------------------

# Canonical word morphisms sigma: {0..d-1} -> tuple of letters in {0..d-1}
SUBSTITUTION_MORPHISMS: list[tuple[str, int, tuple[tuple[int, ...], ...]]] = [
    ("d2_Fibonacci", 2, ((0, 1), (0,))),
    ("d2_Silver", 2, ((0, 0, 1), (0,))),
    ("d2_Bronze", 2, ((0, 0, 0, 1), (0,))),
    ("d2_PeriodDoubling", 2, ((0, 1), (0, 0))),
    ("d2_ThueMorse", 2, ((0, 1), (1, 0))),
    ("d3_Tribonacci", 3, ((0, 1), (0, 2), (0,))),
    ("d3_SilverTribo", 3, ((0, 0, 1), (0, 2), (0,))),
    ("d4_Tetranacci", 4, ((0, 1), (0, 2), (0, 3), (0,))),
    ("d4_RudinShapiro", 4, ((0, 1), (0, 2), (3, 1), (3, 2))),
]


def incidence_from_morphism(d: int, rules: tuple[tuple[int, ...], ...]) -> sp.Matrix:
    """Build d x d incidence matrix M with M[i, j] = count of letter i in sigma(j)."""
    rows = [[0 for _ in range(d)] for _ in range(d)]
    for j, word in enumerate(rules):
        for letter in word:
            rows[letter][j] += 1
    return sp.Matrix(rows)


def check_primitivity(M: sp.Matrix) -> int:
    """Return smallest k <= d^2 - 2d + 2 such that M^k has all strictly positive entries, else 0."""
    d = M.rows
    wielandt = d * d - 2 * d + 2
    P = M
    for k in range(1, wielandt + 1):
        if all(int(P[i, j]) > 0 for i in range(d) for j in range(d)):
            return k
        P = P * M
    return 0


def fitting_ideal_invariants(A: sp.Matrix) -> tuple[int, list[int], list[int]]:
    """Compute rank, Fitting ideal generators Delta_r(A), and invariant factors s_i(A)
    directly from exact gcds of all r x r minors of integer matrix A.
    """
    d = A.rows
    deltas: list[int] = []
    idx = list(range(d))
    for r in range(1, d + 1):
        g = 0
        for r_sel in itertools.combinations(idx, r):
            for c_sel in itertools.combinations(idx, r):
                sub = A.extract(list(r_sel), list(c_sel))
                det_val = abs(int(sub.det()))
                if det_val != 0:
                    g = det_val if g == 0 else int(sp.gcd(g, det_val))
        deltas.append(g)

    rk = 0
    for r, g in enumerate(deltas, start=1):
        if g > 0:
            rk = r

    inv_factors: list[int] = []
    prev = 1
    for i in range(d):
        if i < rk:
            g = deltas[i]
            assert g % prev == 0
            inv_factors.append(g // prev)
            prev = g
        else:
            inv_factors.append(0)
    return rk, deltas, inv_factors


def snf_diagonal_positive(A: sp.Matrix) -> list[int]:
    """Return nonnegative sorted Smith Normal Form diagonal of integer matrix A."""
    S = smith_normal_form(A)
    diag = [abs(int(S[i, i])) for i in range(A.rows)]
    nz = sorted(v for v in diag if v > 0)
    zs = [0 for v in diag if v == 0]
    return nz + zs


def analyze_k0_via_snf_and_fitting(
    M: sp.Matrix,
) -> dict[str, object]:
    """Independently compute K_0 rational rank, localization primes, and exact
    abelian-group summand decomposition via BOTH SNF(M^k) and Fitting ideals
    of M^k for k = 1..2d.
    """
    d = M.rows
    snf_seq: list[list[int]] = []
    fit_seq: list[list[int]] = []
    delta_top_seq: list[int] = []
    ranks: list[int] = []

    P = M
    for k in range(1, 2 * d + 1):
        snf_diag = snf_diagonal_positive(P)
        rk_fit, deltas_fit, inv_fit = fitting_ideal_invariants(P)
        snf_seq.append(snf_diag)
        fit_seq.append(inv_fit)
        ranks.append(rk_fit)
        delta_top_seq.append(deltas_fit[rk_fit - 1] if rk_fit > 0 else 0)
        P = P * M

    snf_fit_agree = all(snf_seq[i] == fit_seq[i] for i in range(len(snf_seq)))
    k0_q_rank = ranks[d - 1]
    rank_stabilized = all(r == k0_q_rank for r in ranks[d - 1 :])

    # For k >= d, Delta_r(M^{k+1}) / Delta_r(M^k) == |det(M | im(M^d))| is exact.
    ratios: list[int] = []
    exact_div = True
    for idx_k in range(d - 1, 2 * d - 1):
        d_cur = delta_top_seq[idx_k]
        d_nxt = delta_top_seq[idx_k + 1]
        if d_cur == 0 or d_nxt % d_cur != 0:
            exact_div = False
        else:
            ratios.append(d_nxt // d_cur)

    ratio_const = exact_div and len(ratios) > 0 and all(r == ratios[0] for r in ratios)
    eff_det_abs = ratios[0] if ratio_const else 0
    loc_primes = sorted(int(p) for p in sp.factorint(eff_det_abs).keys()) if eff_det_abs > 1 else []

    # Classify exact p-divisible summand rank vs unlocalized Z summand rank
    # by comparing invariant factors of M^d and M^{2d}.
    s_d = snf_seq[d - 1][:k0_q_rank]
    s_2d = snf_seq[2 * d - 1][:k0_q_rank]
    p_divisible_counts: dict[int, int] = {}
    for p in loc_primes:
        cnt = 0
        for a, b in zip(s_d, s_2d):
            va = sp.factorint(a).get(p, 0) if a > 1 else 0
            vb = sp.factorint(b).get(p, 0) if b > 1 else 0
            if vb > va:
                cnt += 1
        p_divisible_counts[p] = cnt

    unlocalized_z_rank = 0
    for a, b in zip(s_d, s_2d):
        if a == b:
            unlocalized_z_rank += 1

    return {
        "k0_q_rank": k0_q_rank,
        "snf_fit_agree": snf_fit_agree,
        "rank_stabilized": rank_stabilized,
        "ratio_const": ratio_const,
        "eff_det_abs": eff_det_abs,
        "loc_primes": loc_primes,
        "snf_at_d": snf_seq[d - 1],
        "snf_at_2d": snf_seq[2 * d - 1],
        "p_divisible_counts": p_divisible_counts,
        "unlocalized_z_rank": unlocalized_z_rank,
    }


def exact_minpoly_and_pf_root(
    M: sp.Matrix,
) -> tuple[sp.Poly, sp.Poly, mp.mpf, mp.mpf, int, bool, bool]:
    """Compute exact charpoly, exact rational factorization, exact minimal
    polynomial of lambda_PF via Sturm real-root isolation, 60-dps lambda_PF
    via Newton polish on p_min, polish residual, simplicity, strict spectral
    dominance, and Pisot status of p_min.
    """
    x = sp.Symbol("x")
    cp = sp.Poly(M.charpoly(x).as_expr(), x, domain="ZZ")
    _, factors = cp.factor_list()

    candidates: list[tuple[mp.mpf, sp.Poly, int]] = []
    for fac, mult in factors:
        fac_poly = sp.Poly(fac.as_expr(), x, domain="ZZ")
        for r in sp.real_roots(fac_poly):
            r_val = mp.mpf(str(r.evalf(65)))
            candidates.append((r_val, fac_poly, int(mult)))

    candidates.sort(key=lambda t: t[0], reverse=True)
    lam_init, p_min, mult_pf = candidates[0]

    coeffs_int = [int(c) for c in p_min.all_coeffs()]
    d_min = p_min.degree()
    dcoeffs_int = [coeffs_int[i] * (d_min - i) for i in range(d_min)]

    def eval_poly(cs: list[int], z: mp.mpf) -> mp.mpf:
        acc = mp.mpf(0)
        for c in cs:
            acc = acc * z + mp.mpf(c)
        return acc

    lam = lam_init
    for _ in range(12):
        fval = eval_poly(coeffs_int, lam)
        dfval = eval_poly(dcoeffs_int, lam)
        step = fval / dfval
        lam = lam - step
        if abs(step) < TOL_50:
            break

    polish_res = abs(eval_poly(coeffs_int, lam))

    all_roots_strictly_smaller = True
    for fac, _ in factors:
        fcs = [mp.mpf(int(c)) for c in sp.Poly(fac.as_expr(), x).all_coeffs()]
        if len(fcs) == 2:
            rts = [-fcs[1] / fcs[0]]
        else:
            rts = mp.polyroots(fcs, maxsteps=200, extraprec=40)
        for rt in rts:
            if abs(rt - lam) < TOL_35:
                continue
            if abs(rt) >= lam - TOL_12:
                all_roots_strictly_smaller = False

    min_fcs = [mp.mpf(c) for c in coeffs_int]
    if len(min_fcs) == 2:
        min_rts = [-min_fcs[1] / min_fcs[0]]
    else:
        min_rts = mp.polyroots(min_fcs, maxsteps=200, extraprec=40)
    is_pisot = lam > mp.mpf(1)
    for rt in min_rts:
        if abs(rt - lam) < TOL_35:
            continue
        if abs(rt) >= mp.mpf(1) - TOL_12:
            is_pisot = False

    return cp, p_min, lam, polish_res, mult_pf, all_roots_strictly_smaller, is_pisot


def solve_nullvec_mpmath_lu(A: mp.matrix) -> list[mp.mpf]:
    """Find the 1-D nullvector of singular d x d matrix A via mpmath LU solve
    (NOT power iteration). Selects the best-conditioned (d-1) x (d-1) minor
    so it works under arbitrary unimodular basis changes.
    """
    d = A.rows
    best_abs_det = mp.mpf(-1)
    best_rc = (d - 1, d - 1)
    for drop_r in range(d):
        for drop_c in range(d):
            sub = mp.matrix(d - 1, d - 1)
            ri = 0
            for i in range(d):
                if i == drop_r:
                    continue
                ci = 0
                for j in range(d):
                    if j == drop_c:
                        continue
                    sub[ri, ci] = A[i, j]
                    ci += 1
                ri += 1
            ad = abs(mp.det(sub))
            if ad > best_abs_det:
                best_abs_det = ad
                best_rc = (drop_r, drop_c)

    drop_r, drop_c = best_rc
    B = mp.matrix(d - 1, d - 1)
    rhs = mp.matrix(d - 1, 1)
    ri = 0
    for i in range(d):
        if i == drop_r:
            continue
        ci = 0
        for j in range(d):
            if j == drop_c:
                continue
            B[ri, ci] = A[i, j]
            ci += 1
        rhs[ri] = -A[i, drop_c]
        ri += 1

    sol = mp.lu_solve(B, rhs)
    vec: list[mp.mpf] = []
    si = 0
    for j in range(d):
        if j == drop_c:
            vec.append(mp.mpf(1))
        else:
            vec.append(sol[si])
            si += 1
    return vec


def residual_inf_norm(M: sp.Matrix, lam: mp.mpf, vec: list[mp.mpf], transpose: bool = False) -> mp.mpf:
    """Compute ||M vec - lam vec||_inf (or M^T if transpose=True)."""
    d = M.rows
    res = mp.mpf(0)
    for i in range(d):
        acc = mp.mpf(0)
        for j in range(d):
            entry = int(M[j, i]) if transpose else int(M[i, j])
            acc += mp.mpf(entry) * vec[j]
        diff = abs(acc - lam * vec[i])
        if diff > res:
            res = diff
    return res


def exact_number_field_trace_and_infinitesimals(
    M: sp.Matrix,
    p_min: sp.Poly,
    lam: mp.mpf,
) -> dict[str, object]:
    """Solve (M^T - lambda_PF I) u_alg = 0 EXACTLY in Q[x]/(p_min(x)) via the
    rational Kronecker-product system (M^T kron I_r - I_d kron C_p) w = 0.
    Returns exact trace matrix T_tau: Q^d -> Q^r, direct infinitesimal rank
    nullity(T_tau | im(M^d)), explicit basis of infinitesimals in im(M^d),
    and the evaluated left eigenvector u_from_alg.
    """
    d = M.rows
    r = p_min.degree()
    coeffs = [int(c) for c in p_min.all_coeffs()]
    assert coeffs[0] == 1

    C_p = sp.zeros(r, r)
    for i in range(r - 1):
        C_p[i + 1, i] = 1
    for i in range(r):
        C_p[i, r - 1] = -coeffs[r - i]

    A_kron = sp.kronecker_product(M.T, sp.eye(r)) - sp.kronecker_product(sp.eye(d), C_p)
    ns = A_kron.nullspace()
    ns_dim = len(ns)

    w0 = ns[0]
    U_alg = sp.Matrix(d, r, lambda i, a: w0[i * r + a])
    T_tau = U_alg.T

    equivariant = (T_tau * M == C_p * T_tau)

    lam_pows = [mp.mpf(1)]
    for _ in range(1, r):
        lam_pows.append(lam_pows[-1] * lam)
    u_eval: list[mp.mpf] = []
    for i in range(d):
        val = mp.mpf(0)
        for a in range(r):
            q_ij = sp.Rational(U_alg[i, a])
            val += (mp.mpf(int(q_ij.p)) / mp.mpf(int(q_ij.q))) * lam_pows[a]
        u_eval.append(val)

    Md = M ** d
    im_basis = Md.columnspace()
    k0_dim = len(im_basis)
    B_im = sp.Matrix.hstack(*im_basis)
    T_restricted = T_tau * B_im
    tau_image_dim = int(T_restricted.rank())
    inf_coeffs_basis = T_restricted.nullspace()
    inf_vectors = [B_im * c for c in inf_coeffs_basis]
    inf_rk_direct = len(inf_vectors)

    return {
        "ns_dim": ns_dim,
        "equivariant": equivariant,
        "u_eval": u_eval,
        "k0_dim": k0_dim,
        "tau_image_dim": tau_image_dim,
        "inf_rk_direct": inf_rk_direct,
        "inf_vectors": inf_vectors,
    }


def make_unimodular_matrices(d: int) -> list[tuple[str, sp.Matrix, sp.Matrix]]:
    """Deterministically construct two dense nontrivial unimodular matrices
    U in GL_d(Z) (one with det = +1, one with det = -1), with zero RNG.
    """
    def shear(i: int, j: int, c: int) -> sp.Matrix:
        E = sp.eye(d)
        E[i, j] = c
        return E

    def swap(i: int, j: int) -> sp.Matrix:
        P = sp.eye(d)
        P[i, i], P[j, j], P[i, j], P[j, i] = 0, 0, 1, 1
        return P

    def flip(i: int) -> sp.Matrix:
        F = sp.eye(d)
        F[i, i] = -1
        return F

    U_pos = sp.eye(d)
    for i in range(d):
        for j in range(d):
            if i != j:
                c = (i + 2 * j + 1) if (i + j) % 2 == 0 else -(i + j + 1)
                U_pos = U_pos * shear(i, j, c)
    U_pos_inv = U_pos.inv()
    assert int(U_pos.det()) == 1
    assert all(sp.Rational(U_pos_inv[i, j]).q == 1 for i in range(d) for j in range(d))
    assert U_pos * U_pos_inv == sp.eye(d)

    U_neg = swap(0, d - 1) * flip(0) * flip(d - 1)
    for i in range(d):
        j = (i + 1) % d
        U_neg = shear(j, i, 2 - i) * U_neg * shear(i, j, -(i + 2))
    if int(U_neg.det()) == 1:
        U_neg = U_neg * flip(0)
    U_neg_inv = U_neg.inv()
    assert int(U_neg.det()) == -1
    assert all(sp.Rational(U_neg_inv[i, j]).q == 1 for i in range(d) for j in range(d))
    assert U_neg * U_neg_inv == sp.eye(d)

    return [("det_pos_1", U_pos, U_pos_inv), ("det_neg_1", U_neg, U_neg_inv)]


EXPECTED_G1_KEYS = frozenset({
    "beta_c_kms",
    "d",
    "det",
    "infinitesimal_rank",
    "k0_q_rank",
    "k0_ring",
    "lam_alg_degree",
    "lam_pf",
    "left_eig_res",
    "loc_primes",
    "name",
    "right_eig_res",
    "u_left_trace",
    "v_right_freq",
})


def audit_g1(data: dict[str, object], ledger: AuditLedger) -> None:
    """Execute complete disjoint audit of G1_k0_dimension_groups."""
    g1 = data["G1_k0_dimension_groups"]
    systems = g1["k0_systems"]
    ledger.check(
        len(systems) == len(SUBSTITUTION_MORPHISMS),
        "G1.system_count",
        f"json={len(systems)} expected={len(SUBSTITUTION_MORPHISMS)}",
    )
    by_name = {item["name"]: item for item in systems}

    expected_inf_by_name = {
        "d2_Fibonacci": 0,
        "d2_Silver": 0,
        "d2_Bronze": 0,
        "d2_PeriodDoubling": 1,
        "d2_ThueMorse": 0,
        "d3_Tribonacci": 0,
        "d3_SilverTribo": 0,
        "d4_Tetranacci": 0,
        "d4_RudinShapiro": 2,
    }

    expected_snf_summands = {
        "d2_PeriodDoubling": ({2: 1}, 1),
        "d2_ThueMorse": ({2: 1}, 0),
        "d4_RudinShapiro": ({2: 3}, 0),
    }

    for name, d, rules in SUBSTITUTION_MORPHISMS:
        ledger.check(name in by_name, f"G1.{name}.present")
        if name not in by_name:
            continue
        item = by_name[name]
        ledger.check(
            frozenset(item.keys()) == EXPECTED_G1_KEYS,
            f"G1.{name}.exhaustive_key_set",
            f"diff={frozenset(item.keys()) ^ EXPECTED_G1_KEYS}",
        )
        M = incidence_from_morphism(d, rules)

        # 1. Dimension, primitivity, determinant
        ledger.check(item["d"] == d, f"G1.{name}.d")
        prim_k = check_primitivity(M)
        ledger.check(prim_k > 0, f"G1.{name}.primitive", f"k={prim_k}")
        det_exact = int(M.det())
        ledger.check(item["det"] == det_exact, f"G1.{name}.det", f"json={item['det']} ref={det_exact}")

        # 2. K_0 rank & localization primes via SNF and Fitting ideals of M^k
        k0_info = analyze_k0_via_snf_and_fitting(M)
        ledger.check(bool(k0_info["snf_fit_agree"]), f"G1.{name}.snf_equals_fitting_ideals")
        ledger.check(bool(k0_info["rank_stabilized"]), f"G1.{name}.k0_rank_stabilized")
        ledger.check(bool(k0_info["ratio_const"]), f"G1.{name}.fitting_top_ratio_constant")
        k0_q_rank = int(k0_info["k0_q_rank"])
        loc_primes = list(k0_info["loc_primes"])
        ledger.check(
            item["k0_q_rank"] == k0_q_rank,
            f"G1.{name}.k0_q_rank",
            f"json={item['k0_q_rank']} ref={k0_q_rank}",
        )
        ledger.check(
            item["loc_primes"] == loc_primes,
            f"G1.{name}.loc_primes",
            f"json={item['loc_primes']} ref={loc_primes}",
        )

        if abs(det_exact) == 1:
            expected_ring = f"Z^{d} (unimodular)"
        elif det_exact != 0:
            prod_p = 1
            for p in loc_primes:
                prod_p *= p
            expected_ring = f"Z^{d}[1/{prod_p}]"
        else:
            expected_ring = f"rank-{k0_q_rank} direct limit (primes {loc_primes})"
        ledger.check(
            item["k0_ring"] == expected_ring,
            f"G1.{name}.k0_ring_ambient_module",
            f"json={item['k0_ring']!r} ref={expected_ring!r}",
        )

        # Verify exact SNF p-divisible vs unlocalized Z-summand ranks
        if name in expected_snf_summands:
            exp_p_div, exp_unloc = expected_snf_summands[name]
            ledger.check(
                dict(k0_info["p_divisible_counts"]) == exp_p_div
                and int(k0_info["unlocalized_z_rank"]) == exp_unloc,
                f"G1.{name}.snf_exact_summand_decomposition",
                f"p_div={k0_info['p_divisible_counts']} unloc={k0_info['unlocalized_z_rank']}",
            )
            if det_exact != 0 and exp_unloc > 0:
                ledger.note(
                    f"G1.{name} SNF abelian-group precision note: SNF(M^d)={k0_info['snf_at_d']}, "
                    f"SNF(M^(2d))={k0_info['snf_at_2d']} => p-divisible summands={k0_info['p_divisible_counts']}, "
                    f"unlocalized Z-summand rank={exp_unloc}; exact abelian direct limit is "
                    f"Z[1/2] (+) Z (proper subgroup of ambient k0_ring='{item['k0_ring']}')."
                )

        # 3. Exact minimal polynomial via rational factorization & Sturm isolation
        cp, p_min, lam_pf, polish_res, mult_pf, dom_ok, is_pisot = exact_minpoly_and_pf_root(M)
        alg_deg = int(p_min.degree())
        ledger.check(polish_res < TOL_50, f"G1.{name}.minpoly_root_residual", f"res={mp.nstr(polish_res, 6)}")
        ledger.check(mult_pf == 1, f"G1.{name}.pf_simple_eigenvalue", f"mult={mult_pf}")
        ledger.check(dom_ok, f"G1.{name}.pf_strict_spectral_dominance")
        ledger.check(
            item["lam_alg_degree"] == alg_deg,
            f"G1.{name}.lam_alg_degree",
            f"json={item['lam_alg_degree']} ref={alg_deg}",
        )
        if abs(det_exact) == 1:
            ledger.check(is_pisot, f"G1.{name}.unimodular_is_pisot")

        # 4. Exact lambda_PF and critical KMS exponent beta_c = ln(lambda_PF)
        beta_c = mp.log(lam_pf)
        lam_json = mp.mpf(item["lam_pf"])
        beta_json = mp.mpf(item["beta_c_kms"])
        ledger.check(
            abs(lam_json - lam_pf) / lam_pf < TOL_12,
            f"G1.{name}.lam_pf",
            f"json={item['lam_pf']} ref={mp.nstr(lam_pf, 16)}",
        )
        ledger.check(
            abs(beta_json - beta_c) / beta_c < TOL_12,
            f"G1.{name}.beta_c_kms",
            f"json={item['beta_c_kms']} ref={mp.nstr(beta_c, 16)}",
        )

        # 5. Exact right & left Perron eigenvectors via mpmath LU solve (NOT power iteration)
        A_right = mp.matrix(
            [[mp.mpf(int(M[i, j])) - (lam_pf if i == j else mp.mpf(0)) for j in range(d)] for i in range(d)]
        )
        v_raw = solve_nullvec_mpmath_lu(A_right)
        v_sum = mp.fsum(v_raw)
        v_vec = [x / v_sum for x in v_raw]

        u_raw = solve_nullvec_mpmath_lu(A_right.T)
        u_sum = mp.fsum(u_raw)
        u_vec = [x / u_sum for x in u_raw]

        ledger.check(all(x > mp.mpf(0) for x in v_vec), f"G1.{name}.v_right_strictly_positive")
        ledger.check(all(x > mp.mpf(0) for x in u_vec), f"G1.{name}.u_left_strictly_positive")

        v_res = residual_inf_norm(M, lam_pf, v_vec, transpose=False)
        u_res = residual_inf_norm(M, lam_pf, u_vec, transpose=True)
        ledger.check(v_res < TOL_50, f"G1.{name}.lu_right_eig_residual", f"res={mp.nstr(v_res, 6)}")
        ledger.check(u_res < TOL_50, f"G1.{name}.lu_left_eig_residual", f"res={mp.nstr(u_res, 6)}")

        u_json = [mp.mpf(s) for s in item["u_left_trace"]]
        v_json = [mp.mpf(s) for s in item["v_right_freq"]]
        ledger.check(len(u_json) == d and len(v_json) == d, f"G1.{name}.eigenvector_lengths")
        u_err = max(abs(a - b) for a, b in zip(u_json, u_vec))
        v_err = max(abs(a - b) for a, b in zip(v_json, v_vec))
        ledger.check(u_err < TOL_9, f"G1.{name}.u_left_trace_match", f"max_diff={mp.nstr(u_err, 6)}")
        ledger.check(v_err < TOL_9, f"G1.{name}.v_right_freq_match", f"max_diff={mp.nstr(v_err, 6)}")
        ledger.check(
            mp.mpf(item["left_eig_res"]) < TOL_35,
            f"G1.{name}.json_left_eig_res_small",
            f"val={item['left_eig_res']}",
        )
        ledger.check(
            mp.mpf(item["right_eig_res"]) < TOL_35,
            f"G1.{name}.json_right_eig_res_small",
            f"val={item['right_eig_res']}",
        )
        u_json_res = residual_inf_norm(M, lam_json, u_json, transpose=True)
        v_json_res = residual_inf_norm(M, lam_json, v_json, transpose=False)
        ledger.check(u_json_res < TOL_8, f"G1.{name}.json_u_direct_plug_in", f"res={mp.nstr(u_json_res, 6)}")
        ledger.check(v_json_res < TOL_8, f"G1.{name}.json_v_direct_plug_in", f"res={mp.nstr(v_json_res, 6)}")

        # 6. Exact number-field trace matrix & direct infinitesimal rank proof
        nf = exact_number_field_trace_and_infinitesimals(M, p_min, lam_pf)
        ledger.check(int(nf["ns_dim"]) == alg_deg, f"G1.{name}.kronecker_nullspace_dim_equals_alg_deg")
        ledger.check(bool(nf["equivariant"]), f"G1.{name}.trace_matrix_equivariant")
        u_alg_raw = list(nf["u_eval"])
        u_alg_sum = mp.fsum(u_alg_raw)
        u_alg_norm = [x / u_alg_sum for x in u_alg_raw]
        alg_vs_lu = max(abs(a - b) for a, b in zip(u_alg_norm, u_vec))
        ledger.check(
            alg_vs_lu < TOL_50,
            f"G1.{name}.exact_number_field_matches_lu_left_vec",
            f"diff={mp.nstr(alg_vs_lu, 6)}",
        )
        ledger.check(int(nf["k0_dim"]) == k0_q_rank, f"G1.{name}.im_Md_dim_matches_snf_rank")
        ledger.check(int(nf["tau_image_dim"]) == alg_deg, f"G1.{name}.tau_image_dim_equals_alg_deg")

        inf_rk_formula = k0_q_rank - alg_deg
        inf_rk_direct = int(nf["inf_rk_direct"])
        ledger.check(
            inf_rk_direct == inf_rk_formula == item["infinitesimal_rank"] == expected_inf_by_name[name],
            f"G1.{name}.infinitesimal_rank",
            f"direct={inf_rk_direct} formula={inf_rk_formula} json={item['infinitesimal_rank']}",
        )
        Md = M ** d
        for idx_w, w in enumerate(list(nf["inf_vectors"])):
            dot_u = mp.fsum(
                u_vec[i] * (mp.mpf(int(sp.Rational(w[i]).p)) / mp.mpf(int(sp.Rational(w[i]).q)))
                for i in range(d)
            )
            nonzero_stable = any(Md * w)
            ledger.check(
                abs(dot_u) < TOL_50 and nonzero_stable,
                f"G1.{name}.infinitesimal_basis_vec_{idx_w}",
                f"u.w={mp.nstr(dot_u, 6)} stable_nonzero={nonzero_stable}",
            )

        # 7. Adversarial unimodular basis change M -> U M U^{-1} (Guardrail #3, zero RNG)
        for u_tag, U, U_inv in make_unimodular_matrices(d):
            M_conj = U * M * U_inv
            is_int_mat = all(sp.Rational(M_conj[i, j]).q == 1 for i in range(d) for j in range(d))
            M_conj_int = sp.Matrix(d, d, lambda i, j: int(M_conj[i, j]))
            k0_c = analyze_k0_via_snf_and_fitting(M_conj_int)
            cp_c, p_min_c, lam_c, pol_c, mult_c, _, _ = exact_minpoly_and_pf_root(M_conj_int)
            beta_c_conj = mp.log(lam_c)
            nf_c = exact_number_field_trace_and_infinitesimals(M_conj_int, p_min_c, lam_c)

            A_c = mp.matrix(
                [
                    [mp.mpf(int(M_conj_int[i, j])) - (lam_c if i == j else mp.mpf(0)) for j in range(d)]
                    for i in range(d)
                ]
            )
            v_c = solve_nullvec_mpmath_lu(A_c)
            u_c = solve_nullvec_mpmath_lu(A_c.T)

            Uv = [mp.fsum(mp.mpf(int(U[i, j])) * v_vec[j] for j in range(d)) for i in range(d)]
            UinvT_u = [mp.fsum(mp.mpf(int(U_inv[j, i])) * u_vec[j] for j in range(d)) for i in range(d)]

            k_v = max(range(d), key=lambda i: abs(Uv[i]))
            k_u = max(range(d), key=lambda i: abs(UinvT_u[i]))
            scale_v = v_c[k_v] / Uv[k_v]
            scale_u = u_c[k_u] / UinvT_u[k_u]
            cov_v_err = max(abs(v_c[i] - scale_v * Uv[i]) for i in range(d))
            cov_u_err = max(abs(u_c[i] - scale_u * UinvT_u[i]) for i in range(d))

            invariance_ok = (
                is_int_mat
                and int(M_conj_int.det()) == det_exact
                and k0_c["snf_fit_agree"]
                and k0_c["k0_q_rank"] == k0_q_rank
                and k0_c["loc_primes"] == loc_primes
                and k0_c["snf_at_d"] == k0_info["snf_at_d"]
                and k0_c["snf_at_2d"] == k0_info["snf_at_2d"]
                and cp_c == cp
                and p_min_c == p_min
                and pol_c < TOL_50
                and mult_c == 1
                and abs(lam_c - lam_pf) < TOL_50
                and abs(beta_c_conj - beta_c) < TOL_50
                and int(nf_c["inf_rk_direct"]) == inf_rk_direct
                and cov_v_err < TOL_40
                and cov_u_err < TOL_40
            )
            ledger.check(
                invariance_ok,
                f"G1.{name}.adversarial_unimodular_{u_tag}",
                f"k0_rk={k0_c['k0_q_rank']} inf_rk={nf_c['inf_rk_direct']} "
                f"d_beta={mp.nstr(abs(beta_c_conj - beta_c), 4)} "
                f"cov_v={mp.nstr(cov_v_err, 4)} cov_u={mp.nstr(cov_u_err, 4)}",
            )


# ---------------------------------------------------------------------------
# G2: Disjoint sublattice counting, Euler product, out-of-sample Z & residues
# ---------------------------------------------------------------------------

def enumerate_sublattices_finite_group(n: int, m: int, verify_primal_duality: bool = False) -> int:
    """Method A (Disjoint pure group theory):
    Brute-force enumerate ALL subgroups K <= (Z/mZ)^n of exact order m by
    prime-index subgroup ascent. By Pontryagin duality of (Z/mZ)^n, these are
    in exact bijection with index-m sublattices L <= Z^n via
        L / m Z^n = K^perp = { v in (Z/mZ)^n : w . v == 0 (mod m) for all w in K }.
    Uses ZERO Hermite normal form, ZERO divisor sums, ZERO q-binomials.
    """
    if m == 1:
        return 1

    fac = sp.factorint(m)
    prime_steps: list[int] = []
    for p in sorted(fac):
        prime_steps.extend([int(p)] * int(fac[p]))

    zero = (0,) * n
    elems: list[tuple[int, ...]] = [()]
    for _ in range(n):
        elems = [e + (c,) for e in elems for c in range(m)]

    cur_subgroups: set[frozenset[tuple[int, ...]]] = {frozenset([zero])}
    for p in prime_steps:
        next_subgroups: set[frozenset[tuple[int, ...]]] = set()
        for H in cur_subgroups:
            seen = set(H)
            for g in elems:
                if g in seen:
                    continue
                pg = tuple((p * x) % m for x in g)
                if pg not in H:
                    continue
                new_H = set(H)
                cur = g
                for _ in range(1, p):
                    for h in H:
                        new_H.add(tuple((h[i] + cur[i]) % m for i in range(n)))
                    cur = tuple((cur[i] + g[i]) % m for i in range(n))
                seen.update(new_H)
                next_subgroups.add(frozenset(new_H))
        cur_subgroups = next_subgroups

    if verify_primal_duality:
        primal_lattices: set[frozenset[tuple[int, ...]]] = set()
        expected_primal_order = m ** (n - 1)
        for K in cur_subgroups:
            L_mod_m = frozenset(
                v for v in elems if all(sum(w[i] * v[i] for i in range(n)) % m == 0 for w in K)
            )
            assert len(L_mod_m) == expected_primal_order
            primal_lattices.add(L_mod_m)
        assert len(primal_lattices) == len(cur_subgroups)

    return len(cur_subgroups)


def a_n_prime_power_q_pascal(n: int, p: int, k: int) -> int:
    """Method B (Exact geometric sublattice-slice q-Pascal recursion):
    a_1(p^k) = 1, a_n(1) = 1, and a_n(p^k) = a_n(p^{k-1}) + p^k * a_{n-1}(p^k).
    """
    dp = [1 for _ in range(k + 1)]
    for _dim in range(2, n + 1):
        nxt = [1 for _ in range(k + 1)]
        p_pow = 1
        for j in range(1, k + 1):
            p_pow *= p
            nxt[j] = nxt[j - 1] + p_pow * dp[j]
        dp = nxt
    return dp[k]


def a_n_prime_power_q_binomial(n: int, p: int, k: int) -> int:
    """Method C (Exact Gaussian q-binomial [n + k - 1 choose k]_p):
    prod_{i=1}^k (p^{n + i - 1} - 1) / prod_{i=1}^k (p^i - 1).
    """
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= (p ** (n + i - 1) - 1)
        den *= (p ** i - 1)
    assert num % den == 0
    return num // den


def a_n_from_prime_factorization(n: int, m: int, pk_fn) -> int:
    """Multiply exact prime-power sublattice counts across prime factorization of m."""
    if m == 1:
        return 1
    res = 1
    for p, k in sp.factorint(m).items():
        res *= pk_fn(n, int(p), int(k))
    return res


def dirichlet_partial_sum(n: int, beta: int, m_max: int, a_cache: list[int]) -> mp.mpf:
    """Compute sum_{m=1}^{m_max} a_n(m) / m^beta using exact integer powers m^beta."""
    terms = [mp.mpf(a_cache[m]) / mp.mpf(m ** beta) for m in range(1, m_max + 1)]
    return mp.fsum(terms)


def zeta_product_exact(n: int, beta: mp.mpf) -> mp.mpf:
    """Compute prod_{j=0}^{n-1} zeta(beta - j)."""
    acc = mp.mpf(1)
    for j in range(n):
        acc *= mp.zeta(beta - mp.mpf(j))
    return acc


EXPECTED_G2_KEYS = frozenset({
    "Z_dirichlet_60",
    "Z_zeta_product",
    "a_n_m1_to_12",
    "all_poles",
    "beta_c_critical_pole",
    "beta_test",
    "hnf_explicit_match_1_to_12",
    "multiplicative_coprime_le_60",
    "n",
    "prime_local_euler_exact",
    "rel_diff_60",
    "residue_at_beta_c",
})

EXPECTED_TOP_KEYS = frozenset({
    "G1_k0_dimension_groups",
    "G2_gln_kms_phase_transitions",
    "arc",
    "ast_hygiene",
    "firewall",
})


def audit_g2(data: dict[str, object], ledger: AuditLedger) -> None:
    """Execute complete disjoint audit of the GL_n sublattice Dirichlet series section."""
    g2 = data["G2_gln_kms_phase_transitions"]
    systems = g2["gl_n_kms_systems"]
    ledger.check(len(systems) == 4, "G2.system_count", f"json={len(systems)} expected=4")
    by_n = {int(item["n"]): item for item in systems}

    m_max_eval = 1000

    for n in (1, 2, 3, 4):
        ledger.check(n in by_n, f"G2.n{n}.present")
        if n not in by_n:
            continue
        item = by_n[n]
        ledger.check(
            frozenset(item.keys()) == EXPECTED_G2_KEYS,
            f"G2.n{n}.exhaustive_key_set",
            f"diff={frozenset(item.keys()) ^ EXPECTED_G2_KEYS}",
        )

        a_pascal = [0] + [a_n_from_prime_factorization(n, m, a_n_prime_power_q_pascal) for m in range(1, m_max_eval + 1)]
        a_qbinom = [0] + [a_n_from_prime_factorization(n, m, a_n_prime_power_q_binomial) for m in range(1, m_max_eval + 1)]
        ledger.check(
            a_pascal == a_qbinom,
            f"G2.n{n}.q_pascal_equals_q_binomial_1_to_{m_max_eval}",
        )

        enum_limit = 12 if n <= 3 else 6
        primal_verify_limit = 6 if n == 2 else (4 if n == 3 else (12 if n == 1 else 3))
        enum_seq = [
            enumerate_sublattices_finite_group(n, m, verify_primal_duality=(m <= primal_verify_limit))
            for m in range(1, enum_limit + 1)
        ]
        ledger.check(
            enum_seq == a_pascal[1 : enum_limit + 1],
            f"G2.n{n}.pure_group_enum_matches_recursion_1_to_{enum_limit}",
            f"enum={enum_seq} rec={a_pascal[1:enum_limit + 1]}",
        )

        ledger.check(
            item["a_n_m1_to_12"] == a_pascal[1:13],
            f"G2.n{n}.a_n_m1_to_12_exact_match",
            f"json={item['a_n_m1_to_12']} ref={a_pascal[1:13]}",
        )
        ledger.check(item["hnf_explicit_match_1_to_12"] is True, f"G2.n{n}.hnf_flag_true")

        mult_ok = True
        for r in range(1, 61):
            for s in range(1, 60 // r + 1):
                if int(sp.gcd(r, s)) == 1:
                    if a_pascal[r * s] != a_pascal[r] * a_pascal[s]:
                        mult_ok = False
        ledger.check(
            mult_ok and (item["multiplicative_coprime_le_60"] is True),
            f"G2.n{n}.multiplicative_coprime_le_60",
        )

        T = sp.Symbol("T")
        euler_exact_ok = True
        K_deg = 8
        for p in (2, 3, 5, 7):
            series_poly = sum(a_n_prime_power_q_pascal(n, p, k) * (T ** k) for k in range(K_deg + 1))
            denom_poly = sp.Integer(1)
            for j in range(n):
                denom_poly *= (1 - (p ** j) * T)
            prod_poly = sp.Poly(sp.expand(series_poly * denom_poly), T, domain="ZZ")
            for k in range(K_deg + 1):
                expected_coeff = 1 if k == 0 else 0
                if int(prod_poly.nth(k)) != expected_coeff:
                    euler_exact_ok = False
        ledger.check(
            euler_exact_ok and (item["prime_local_euler_exact"] is True),
            f"G2.n{n}.local_euler_factor_exact_Z_T_mod_T9",
        )

        # In-sample inverse exponent beta = n + 6
        beta_in = n + 6
        ledger.check(item["beta_test"] == beta_in, f"G2.n{n}.beta_test_is_n_plus_6")
        Z_dir_60 = dirichlet_partial_sum(n, beta_in, 60, a_pascal)
        Z_dir_120 = dirichlet_partial_sum(n, beta_in, 120, a_pascal)
        Z_prod_in = zeta_product_exact(n, mp.mpf(beta_in))
        rel_60 = abs(Z_dir_60 - Z_prod_in) / Z_prod_in
        rel_120 = abs(Z_dir_120 - Z_prod_in) / Z_prod_in

        ledger.check(
            abs(mp.mpf(item["Z_dirichlet_60"]) - Z_dir_60) / Z_dir_60 < TOL_12,
            f"G2.n{n}.Z_dirichlet_60_match",
            f"json={item['Z_dirichlet_60']} ref={mp.nstr(Z_dir_60, 16)}",
        )
        ledger.check(
            abs(mp.mpf(item["Z_zeta_product"]) - Z_prod_in) / Z_prod_in < TOL_12,
            f"G2.n{n}.Z_zeta_product_match",
            f"json={item['Z_zeta_product']} ref={mp.nstr(Z_prod_in, 16)}",
        )
        ledger.check(
            abs(mp.mpf(item["rel_diff_60"]) - rel_60) / rel_60 < TOL_5,
            f"G2.n{n}.rel_diff_60_match",
            f"json={item['rel_diff_60']} ref={mp.nstr(rel_60, 8)}",
        )
        ledger.check(
            rel_120 < rel_60 / mp.mpf(30),
            f"G2.n{n}.beta_n_plus_6_tail_shrinks_60_to_120",
            f"rel_60={mp.nstr(rel_60, 6)} rel_120={mp.nstr(rel_120, 6)}",
        )

        # OUT-OF-SAMPLE inverse exponent beta = n + 4 (M = 60, 200, 1000)
        beta_oos = n + 4
        Z_oos_60 = dirichlet_partial_sum(n, beta_oos, 60, a_pascal)
        Z_oos_200 = dirichlet_partial_sum(n, beta_oos, 200, a_pascal)
        Z_oos_1000 = dirichlet_partial_sum(n, beta_oos, 1000, a_pascal)
        Z_prod_oos = zeta_product_exact(n, mp.mpf(beta_oos))

        rel_oos_60 = abs(Z_oos_60 - Z_prod_oos) / Z_prod_oos
        rel_oos_200 = abs(Z_oos_200 - Z_prod_oos) / Z_prod_oos
        rel_oos_1000 = abs(Z_oos_1000 - Z_prod_oos) / Z_prod_oos

        ledger.check(
            rel_oos_1000 < TOL_11 and rel_oos_1000 < rel_oos_200 < rel_oos_60,
            f"G2.n{n}.out_of_sample_beta_n_plus_4_convergence",
            f"rel60={mp.nstr(rel_oos_60, 5)} rel200={mp.nstr(rel_oos_200, 5)} "
            f"rel1000={mp.nstr(rel_oos_1000, 5)}",
        )

        # Exact simple poles {1..n}, critical pole beta_c = n, and TWO disjoint residue checks
        expected_poles = list(range(1, n + 1))
        ledger.check(item["all_poles"] == expected_poles, f"G2.n{n}.all_poles")
        ledger.check(item["beta_c_critical_pole"] == n, f"G2.n{n}.beta_c_critical_pole")

        res_exact = mp.mpf(1)
        for m in range(2, n + 1):
            res_exact *= mp.zeta(mp.mpf(m))

        eps = mp.mpf(1) / (mp.mpf(10) ** 20)
        res_laurent = (
            eps * zeta_product_exact(n, mp.mpf(n) + eps)
            - eps * zeta_product_exact(n, mp.mpf(n) - eps)
        ) / mp.mpf(2)
        ledger.check(
            abs(res_laurent - res_exact) < TOL_35,
            f"G2.n{n}.residue_laurent_matches_zeta_product",
            f"diff={mp.nstr(abs(res_laurent - res_exact), 6)}",
        )
        ledger.check(
            abs(mp.mpf(item["residue_at_beta_c"]) - res_exact) / res_exact < TOL_9,
            f"G2.n{n}.residue_at_beta_c_match",
            f"json={item['residue_at_beta_c']} ref={mp.nstr(res_exact, 14)}",
        )

        if n == 2:
            pi2_6 = (mp.pi ** 2) / mp.mpf(6)
            ledger.check(abs(res_exact - pi2_6) < TOL_50, "G2.n2.residue_equals_pi2_over_6")
        elif n == 4:
            closed_n4 = (mp.pi ** 6) * mp.zeta(mp.mpf(3)) / mp.mpf(540)
            ledger.check(abs(res_exact - closed_n4) < TOL_50, "G2.n4.residue_equals_pi6_zeta3_over_540")


def main() -> int:
    here = Path(__file__).resolve()
    arc_json_path = here.parent / "arcG_out.json"

    ledger = AuditLedger()
    sha256_hex = audit_self_ast(here, ledger)

    data = json.loads(arc_json_path.read_text(encoding="utf-8"))

    ledger.check(
        frozenset(data.keys()) == EXPECTED_TOP_KEYS,
        "meta.exhaustive_top_level_keys",
        f"diff={frozenset(data.keys()) ^ EXPECTED_TOP_KEYS}",
    )
    ledger.check(data.get("arc") == "ArcG_cstar_ktheory_kms", "meta.arc_name")
    ledger.check(data.get("firewall") == "0 of 19", "meta.firewall_0_of_19")
    hyg = data.get("ast_hygiene", {})
    ledger.check(
        hyg.get("clean") is True
        and hyg.get("float_literals") == 0
        and hyg.get("complex_literals") == 0
        and hyg.get("casts") == 0
        and hyg.get("bad_imports") == 0,
        "meta.reported_ast_hygiene_clean",
        f"hyg={hyg}",
    )

    audit_g1(data, ledger)
    audit_g2(data, ledger)

    verdict = "PASS" if ledger.failed == 0 else "FAIL"
    print(f"SCRIPT: {here}")
    print(f"SHA256: {sha256_hex}")
    print(f"CHECKS_PASSED: {ledger.passed}")
    print(f"CHECKS_FAILED: {ledger.failed}")
    print(f"TOTAL_CHECKS: {ledger.passed + ledger.failed}")
    if ledger.notes:
        print("PRECISION_NOTES:")
        for note in ledger.notes:
            print(f"  - {note}")
    if ledger.failures:
        print("FAILURES:")
        for fail in ledger.failures:
            print(f"  - {fail}")
    print(f"VERDICT: {verdict}")
    return 0 if ledger.failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
