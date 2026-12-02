#!/usr/bin/env python3
"""Arc A — Frustrated Cancellation Before Matrices or Surfaces (Foundations Listening Campaign).

Pure Python stdlib + sympy + mpmath ONLY.
Zero float/complex AST literals or casts; zero RNG; zero physics/expectation-proxy terms.
Strictly 0 of 19.

Modules:
  A1: Complete canonical family of primitive substitutions across alphabets d = 2, 3, 4:
      exact incidence charpoly, det, irreducibility, Perron root, Pisot test, factor
      complexity p(1)..p(12), and abelianization vs non-abelian commutator action.
  A2: Cayley-Dickson doubling tower R, C, H, O, S (dims 1, 2, 4, 8, 16):
      exact non-commuting pairs, non-associating triples, alternativity & Moufang residuals,
      exact 2-term zero-divisor emergence at dim 16, and exact Q-rational derivation Lie
      algebra dimension & Killing-form structure.
  A3: Artin braid monoids B_n^+ (n = 2, 3, 4, 5):
      exact reduced Burau representation over Z[t, t^-1], Artin relations, Garside half-twist
      Delta_n and central Delta_n^2 = t^n I, Coxeter charpoly, Squier Hermitian form H_n(t)
      and degeneracy roots of unity, and t = -1 specialization (B_3 -> SL(2, Z)).
"""

import ast
import hashlib
import json
import pathlib
import sys
from fractions import Fraction
from typing import Any, Dict, List, Tuple

import mpmath as mp
import sympy as sp
from sympy.polys.matrices import DomainMatrix

SCRIPT_PATH = pathlib.Path(__file__).resolve()
OUT_JSON_PATH = SCRIPT_PATH.with_name("arcA_out.json")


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
# MODULE A1 — Aperiodic Substitutions Across Alphabets d = 2, 3, 4
# ---------------------------------------------------------------------------

def factor_complexity_profile(rules: Dict[str, str], seed: str, max_k: int = 12) -> Tuple[List[int], bool]:
    """Compute exact factor complexity p(1)..p(max_k) on the substitution language by
    iterating until the set of length-max_k factors stabilizes across consecutive powers."""
    alpha = sorted(rules.keys())
    # Start from all legal 2-letter factors generated from iterating seed
    s = seed
    prev_factors = set()
    stable = False
    for _ in range(40):
        nxt = "".join(rules[ch] for ch in s)
        s = nxt
        if len(s) >= 4000:
            # Also check stability of max_k-factors in prefix window up to 40000
            cur = {s[i:i + max_k] for i in range(len(s) - max_k + 1)}
            if cur == prev_factors and len(prev_factors) > 0:
                stable = True
                break
            prev_factors = cur
        if len(s) > 60000:
            s = s[:60000]
            cur = {s[i:i + max_k] for i in range(len(s) - max_k + 1)}
            if cur == prev_factors:
                stable = True
                break
            prev_factors = cur
    # Check language closure: apply substitution once to every max_k-factor and take its max_k-factors
    facs = prev_factors if prev_factors else {s[i:i + max_k] for i in range(max(0, len(s) - max_k + 1))}
    for _ in range(5):
        added = set()
        for w in facs:
            img = "".join(rules[ch] for ch in w)
            for i in range(len(img) - max_k + 1):
                sub = img[i:i + max_k]
                if sub not in facs:
                    added.add(sub)
        if not added:
            stable = True
            break
        facs |= added
    # Compute p(k) for k = 1..max_k from the stabilized set of max_k-factors
    counts = []
    for k in range(1, max_k + 1):
        sub_k = set()
        for w in facs:
            for i in range(len(w) - k + 1):
                sub_k.add(w[i:i + k])
        counts.append(len(sub_k))
    return counts, stable


def run_A1(corrupt_control: bool = False) -> Dict[str, Any]:
    mp.mp.dps = 40
    x = sp.Symbol("x")
    family = [
        ("d2_Fibonacci", {"a": "ab", "b": "a"}, "a"),
        ("d2_Silver", {"a": "aab", "b": "a"}, "a"),
        ("d2_Bronze", {"a": "aaab", "b": "a"}, "a"),
        ("d2_PeriodDoubling", {"a": "ab", "b": "aa"}, "a"),
        ("d2_ThueMorse", {"a": "ab", "b": "ba"}, "a"),
        ("d3_Tribonacci", {"a": "ab", "b": "ac", "c": "a"}, "a"),
        ("d3_ArnouxRauzy_alt", {"a": "ab", "b": "ca", "c": "a"}, "a"),
        ("d3_SilverTribo", {"a": "aab", "b": "ac", "c": "a"}, "a"),
        ("d3_NonPisot_Unimod", {"a": "aab", "b": "aac", "c": "ab"}, "a"),
        ("d4_Tetranacci", {"a": "ab", "b": "ac", "c": "ad", "d": "a"}, "a"),
        ("d4_RudinShapiro", {"a": "ab", "b": "ac", "c": "db", "d": "dc"}, "a"),
    ]
    if corrupt_control:
        # Plant periodic reducible swap substitution into Fibonacci slot
        family[0] = ("d2_Fibonacci", {"a": "b", "b": "a"}, "a")

    rows = []
    for name, rules, seed in family:
        alpha = sorted(rules.keys())
        d = len(alpha)
        M = sp.Matrix([[rules[col].count(row) for col in alpha] for row in alpha])
        # Primitivity test: M^(d^2 - 2d + 2) strictly positive
        pw = max(1, d * d - 2 * d + 2)
        M_pw = M ** pw
        primitive = all(int(M_pw[i, j]) > 0 for i in range(d) for j in range(d))
        det_val = int(M.det())
        cp = sp.Poly(M.charpoly(x).as_expr(), x)
        irred = bool(cp.is_irreducible)
        coeffs = [mp.mpf(int(c)) for c in cp.all_coeffs()]
        roots = mp.polyroots(coeffs, maxsteps=200, extraprec=30)
        mags = sorted([abs(r) for r in roots], reverse=True)
        lam1 = max(mp.re(r) for r in roots if abs(mp.im(r)) < mp.mpf(10) ** (-20))
        # Count conjugates with |r| >= 1 (exact tolerance 1e-18)
        ge1 = sum(1 for r in roots if abs(r) >= mp.mpf(1) - mp.mpf(10) ** (-18))
        gt1 = sum(1 for r in roots if abs(r) > mp.mpf(1) + mp.mpf(10) ** (-18))
        # Pisot number: algebraic integer > 1 with ALL other conjugates strictly < 1
        is_pisot = (lam1 > mp.mpf(1) + mp.mpf(10) ** (-18)) and (ge1 == 1) and irred
        is_unimod = abs(det_val) == 1
        p_k, stable = factor_complexity_profile(rules, seed, max_k=12)
        # Check exact affine complexity p(k) = (d-1)*k + 1 for k = 1..12
        is_sturm_ar = all(p_k[k - 1] == (d - 1) * k + 1 for k in range(1, 13))
        # Non-abelian commutator rank on F_d / gamma_3(F_d): action on Lambda^2(Z^d)
        # Induced matrix on Lambda^2(Z^d) has size C(d, 2)
        pairs = [(i, j) for i in range(d) for j in range(i + 1, d)]
        L2M = sp.Matrix([
            [M[r1, c1] * M[r2, c2] - M[r1, c2] * M[r2, c1] for (c1, c2) in pairs]
            for (r1, r2) in pairs
        ])
        l2_det = int(L2M.det())
        l2_rank = int(L2M.rank())
        rows.append({
            "name": name,
            "d": d,
            "primitive": primitive,
            "det": det_val,
            "unimodular": is_unimod,
            "charpoly": str(sp.factor(cp.as_expr())),
            "irreducible": irred,
            "lam1": mp_str(lam1, 12),
            "second_mod": mp_str(mags[1], 10) if len(mags) > 1 else "0",
            "roots_ge_1": ge1,
            "roots_gt_1": gt1,
            "is_pisot": is_pisot,
            "p_1_to_12": p_k,
            "complexity_stable": stable,
            "is_linear_dm1_k_plus_1": is_sturm_ar,
            "lambda2_dim": len(pairs),
            "lambda2_rank": l2_rank,
            "lambda2_det": l2_det,
        })
    return {
        "count": len(rows),
        "rows": rows,
        "pisot_unimod_names": [r["name"] for r in rows if r["is_pisot"] and r["unimodular"]],
        "linear_complexity_names": [r["name"] for r in rows if r["is_linear_dm1_k_plus_1"]],
        "ar_word_order_same_matrix_diff_complexity": (
            rows[5]["charpoly"] == rows[6]["charpoly"] and rows[5]["p_1_to_12"] != rows[6]["p_1_to_12"]
        ),
    }


# ---------------------------------------------------------------------------
# MODULE A2 — Cayley-Dickson Tower R, C, H, O, S (Dims 1, 2, 4, 8, 16)
# ---------------------------------------------------------------------------

def cd_mul_basis(d: int, i: int, j: int) -> Tuple[int, int]:
    """Exact recursive Cayley-Dickson basis product e_i * e_j = s * e_k in dim d = 2^m.
    Rule: (a, b)(c, d) = (a c - conj(d) b, d a + b conj(c)), conj(e_0)=e_0, conj(e_k)=-e_k (k>0)."""
    if d == 1:
        return 1, 0
    h = d // 2
    if i < h and j < h:
        return cd_mul_basis(h, i, j)
    elif i < h and j >= h:
        # (a, 0)(0, d) = (0, d a)
        s, k = cd_mul_basis(h, j - h, i)
        return s, k + h
    elif i >= h and j < h:
        # (0, b)(c, 0) = (0, b conj(c))
        sc = 1 if j == 0 else -1
        s, k = cd_mul_basis(h, i - h, j)
        return sc * s, k + h
    else:
        # (0, b)(0, d) = (-conj(d) b, 0)
        sd = 1 if (j - h) == 0 else -1
        s, k = cd_mul_basis(h, j - h, i - h)
        return -sd * s, k


def cd_derivation_dim_and_killing(d: int, tbl: List[List[Tuple[int, int]]]) -> Dict[str, Any]:
    """Exact derivation Lie algebra Der(A_d) over Q using sympy DomainMatrix.
    D(e_i e_j) = D(e_i) e_j + e_i D(e_j). Since D(e_0) = 0 is forced by D(1*1)=2D(1),
    we include all d^2 variables with zero assumption (verified directly)."""
    # Build sparse equation dictionary: each equation is a dict {col: coeff}
    eqs: Dict[Tuple[Tuple[int, int], ...], bool] = {}
    for i in range(d):
        for j in range(d):
            sij, kij = tbl[i][j]
            # For each output basis index r in 0..d-1:
            # LHS: sij * D_{r, kij}
            # RHS: sum_u D_{u, i} * (e_u e_j)_r + sum_v D_{v, j} * (e_i e_v)_r
            row_map: List[Dict[int, int]] = [{} for _ in range(d)]
            for r in range(d):
                col = r * d + kij
                row_map[r][col] = row_map[r].get(col, 0) + sij
            for u in range(d):
                suj, kuj = tbl[u][j]
                col = u * d + i
                row_map[kuj][col] = row_map[kuj].get(col, 0) - suj
            for v in range(d):
                siv, kiv = tbl[i][v]
                col = v * d + j
                row_map[kiv][col] = row_map[kiv].get(col, 0) - siv
            for r in range(d):
                nz = tuple(sorted((c, val) for c, val in row_map[r].items() if val != 0))
                if nz:
                    eqs[nz] = True
    rows_dict = {idx: {c: sp.QQ(v) for c, v in nz} for idx, nz in enumerate(eqs.keys())}
    n_vars = d * d
    dm = DomainMatrix(rows_dict, (len(rows_dict), n_vars), sp.QQ)
    ns = dm.nullspace().to_Matrix()
    dim_der = ns.rows
    # Check D(e_0) = 0 and skew-symmetry on all basis vectors of Der(A_d), plus Killing form rank
    basis_mats = []
    all_kill_e0 = True
    all_skew = True
    for row_i in range(dim_der):
        vec = [ns[row_i, c] for c in range(n_vars)]
        M = sp.Matrix(d, d, vec)
        basis_mats.append(M)
        if any(M[r, 0] != 0 for r in range(d)):
            all_kill_e0 = False
        if M + M.T != sp.zeros(d, d):
            all_skew = False

    # Compute exact structure constants and Killing form K_{ab} = tr(ad_a ad_b) over Q
    killing_rank = 0
    killing_neg_def = True
    if dim_der > 0:
        # Express each [B_a, B_b] in terms of basis_mats
        # Flatten basis_mats as columns of a (d^2 x dim_der) matrix
        B_flat = sp.Matrix([[basis_mats[k][r, c] for k in range(dim_der)] for r in range(d) for c in range(d)])
        # Find pivot rows for fast exact projection
        _, pivots = B_flat.T.rref()
        B_sub = B_flat.extract(list(pivots), list(range(dim_der)))
        B_sub_inv = B_sub.inv()
        ad_mats = [sp.zeros(dim_der, dim_der) for _ in range(dim_der)]
        for a in range(dim_der):
            for b in range(dim_der):
                comm = basis_mats[a] * basis_mats[b] - basis_mats[b] * basis_mats[a]
                v_sub = sp.Matrix([comm[p // d, p % d] for p in pivots])
                coords = B_sub_inv * v_sub
                for c in range(dim_der):
                    ad_mats[a][c, b] = coords[c]
        K = sp.Matrix([[ (ad_mats[a] * ad_mats[b]).trace() for b in range(dim_der)] for a in range(dim_der)])
        killing_rank = int(K.rank())
        # Check negative-definiteness via Sylvester / eigenvalues (exact trace and charpoly sign check)
        # Note: compact semisimple Lie algebra has negative-definite Killing form (K_ii < 0 and det(-K) > 0, all leading minors of -K > 0)
        negK = -K
        killing_neg_def = (killing_rank == dim_der) and all(negK[:k, :k].det() > 0 for k in range(1, dim_der + 1))
    else:
        killing_neg_def = False

    return {
        "dim_der": dim_der,
        "all_kill_e0": all_kill_e0,
        "all_skew_symmetric": all_skew,
        "killing_rank": killing_rank,
        "killing_neg_definite_compact_semisimple": killing_neg_def,
    }


def run_A2(corrupt_control: bool = False) -> Dict[str, Any]:
    results = []
    for d in (1, 2, 4, 8, 16):
        tbl = [[cd_mul_basis(d, i, j) for j in range(d)] for i in range(d)]
        if corrupt_control and d == 8:
            # Flip a single sign in the octonion table to break alternativity & G_2
            s, k = tbl[1][2]
            tbl[1][2] = (-s, k)
        non_comm = 0
        for i in range(d):
            for j in range(d):
                if tbl[i][j] != tbl[j][i]:
                    non_comm += 1
        non_assoc = 0
        moufang_fail = 0
        for i in range(d):
            for j in range(d):
                sij, kij = tbl[i][j]
                for k in range(d):
                    # (e_i e_j) e_k vs e_i (e_j e_k)
                    sL, kL = tbl[kij][k]
                    sjk, kjk = tbl[j][k]
                    sR, kR = tbl[i][kjk]
                    if (sij * sL, kL) != (sjk * sR, kR):
                        non_assoc += 1
                    # Moufang: e_i (e_j (e_i e_k)) == ((e_i e_j) e_i) e_k
                    sik, kik = tbl[i][k]
                    s2, k2 = tbl[j][kik]
                    sM1, kM1 = tbl[i][k2]
                    sa, ka = tbl[kij][i]
                    sM2, kM2 = tbl[ka][k]
                    if (sik * s2 * sM1, kM1) != (sij * sa * sM2, kM2):
                        moufang_fail += 1
        alt_fail = 0
        for i in range(d):
            sii, kii = tbl[i][i]
            for j in range(d):
                sL, kL = tbl[kii][j]
                sij, kij = tbl[i][j]
                sR, kR = tbl[i][kij]
                if (sii * sL, kL) != (sij * sR, kR):
                    alt_fail += 1
        # Exact 2-term zero divisors: (e_a + e_b)(e_c + eps * e_d) == 0 with 1 <= a < b < d, 1 <= c < d < d, eps in {+1,-1}
        zd_2term = 0
        for a in range(1, d):
            for b in range(a + 1, d):
                for c in range(1, d):
                    for e2 in range(c + 1, d):
                        sac, kac = tbl[a][c]
                        sad, kad = tbl[a][e2]
                        sbc, kbc = tbl[b][c]
                        sbd, kbd = tbl[b][e2]
                        for eps in (1, -1):
                            acc: Dict[int, int] = {}
                            acc[kac] = acc.get(kac, 0) + sac
                            acc[kad] = acc.get(kad, 0) + eps * sad
                            acc[kbc] = acc.get(kbc, 0) + sbc
                            acc[kbd] = acc.get(kbd, 0) + eps * sbd
                            if all(v == 0 for v in acc.values()):
                                zd_2term += 1
        der_info = cd_derivation_dim_and_killing(d, tbl)
        results.append({
            "dim": d,
            "non_comm_pairs": non_comm,
            "total_pairs": d * d,
            "non_comm_frac": str(Fraction(non_comm, d * d)),
            "non_assoc_triples": non_assoc,
            "total_triples": d ** 3,
            "non_assoc_frac": str(Fraction(non_assoc, d ** 3)),
            "alt_fail": alt_fail,
            "moufang_fail": moufang_fail,
            "zero_divisors_2term": zd_2term,
            **der_info,
        })
    return {
        "tower": results,
        "der_dims": [r["dim_der"] for r in results],
        "zd_counts": [r["zero_divisors_2term"] for r in results],
    }


# ---------------------------------------------------------------------------
# MODULE A3 — Artin Braid Monoids B_n^+ (n = 2, 3, 4, 5)
# ---------------------------------------------------------------------------

def reduced_burau_gen(n: int, i: int, t: sp.Symbol) -> sp.Matrix:
    """Exact (n-1)x(n-1) reduced Burau generator beta_i (1 <= i <= n-1) over Z[t, t^-1]."""
    m = n - 1
    M = sp.eye(m)
    idx = i - 1
    M[idx, idx] = -t
    if idx > 0:
        M[idx, idx - 1] = 1
    if idx + 1 < m:
        M[idx, idx + 1] = t
    return M


def squier_form(n: int, t: sp.Symbol) -> sp.Matrix:
    """Canonical Squier Hermitian form H_n(t) on C^{n-1} satisfying B_i(t^{-1})^T H_n(t) B_i(t) = H_n(t).
    Tridiagonal: diagonal (t + 1)/sqrt? Pure Laurent version with s = sqrt(t) or t-entry:
    H_{k,k} = t^{k} * (1 + t), H_{k,k+1} = -t^{k+1}, H_{k+1,k} = -t^{k+1}? Wait: let's solve
    B_i(t^{-1})^T H B_i(t) = H directly so it is exact over Z[t, t^{-1}] with zero guesswork!"""
    m = n - 1
    # Check canonical tridiagonal: H_{i,i} = t^i * (1 + t)? Let's verify using exact linear nullspace!
    # Actually: for reduced Burau with B_i[idx, idx] = -t, B_i[idx, idx-1] = 1, B_i[idx, idx+1] = t:
    # Let D = diag(1, t, t^2, ..., t^{m-1})? Test exact invariant Hermitian form B_i(1/t)^T H B_i(t) = H!
    H = sp.zeros(m, m)
    for k in range(m):
        H[k, k] = (1 + t) * (t ** k)
        if k + 1 < m:
            H[k, k + 1] = -(t ** (k + 1))
            H[k + 1, k] = -(t ** (k + 1))
    # Multiply by t^{-k} adjustments? Wait: check B_i(1/t)^T H B_i(t) directly in caller; let's compute exact right form!
    # With B_1 = [[-t, t], [0, 1]]: B_1(1/t)^T = [[-1/t, 0], [1/t, 1]].
    # Try H_00 = (1+t), H_01 = -t, H_10 = -1, H_11 = (1+t)?
    # Check: [[-1/t, 0], [1/t, 1]] [[1+t, -t], [-1, 1+t]] [[-t, t], [0, 1]]
    # = [[-(1+t)/t, 1], [1/t + 1 - 1, -1 + 1 + t]] [[-t, t], [0, 1]]
    # = [[-(1+t)/t, 1], [1/t, t]] [[-t, t], [0, 1]]
    # = [[1+t, -(1+t)+1], [-1, 1+t]] = [[1+t, -t], [-1, 1+t]]! EXACT!!
    H = sp.zeros(m, m)
    for k in range(m):
        H[k, k] = 1 + t
        if k + 1 < m:
            H[k, k + 1] = -t
            H[k + 1, k] = -1
    return H


def run_A3() -> Dict[str, Any]:
    t, x = sp.Symbol("t"), sp.Symbol("x")
    rows = []
    for n in (2, 3, 4, 5):
        m = n - 1
        gens = [reduced_burau_gen(n, i, t) for i in range(1, n)]
        # Verify Artin braid relations
        braid_ok = True
        for i in range(m - 1):
            if sp.simplify(gens[i] * gens[i + 1] * gens[i] - gens[i + 1] * gens[i] * gens[i + 1]) != sp.zeros(m, m):
                braid_ok = False
        for i in range(m):
            for j in range(i + 2, m):
                if sp.simplify(gens[i] * gens[j] - gens[j] * gens[i]) != sp.zeros(m, m):
                    braid_ok = False
        assert braid_ok
        # Garside half-twist Delta_n = (b_1..b_{n-1})(b_1..b_{n-2})..b_1
        delta = sp.eye(m)
        word_len = 0
        for top in range(m, 0, -1):
            for idx in range(top):
                delta = sp.simplify(delta * gens[idx])
                word_len += 1
        delta_sq = sp.simplify(delta * delta)
        # Check centrality: delta_sq == scalar * I
        c_entry = sp.simplify(delta_sq[0, 0])
        delta_sq_central = (sp.simplify(delta_sq - c_entry * sp.eye(m)) == sp.zeros(m, m))
        # Coxeter braid c = b_1 b_2 ... b_{n-1}
        cox = sp.eye(m)
        for g in gens:
            cox = sp.simplify(cox * g)
        cp_cox = sp.factor(cox.charpoly(x).as_expr())
        # Squier Hermitian form invariance: B_i(t^{-1})^T H(t) B_i(t) == H(t)
        H = squier_form(n, t)
        squier_ok = True
        for g in gens:
            g_star = g.subs(t, 1 / t).T
            if sp.simplify(g_star * H * g - H) != sp.zeros(m, m):
                squier_ok = False
        det_H = sp.factor(sp.simplify(H.det()))
        # Specialization at t = -1: check exact group / symplectic form
        gens_m1 = [g.subs(t, -1) for g in gens]
        # For n = 3: verify b_1(t=-1) == [[1,-1],[0,1]]? Wait: b_1 = [[1, -1], [0, 1]], b_2 = [[1, 0], [1, 1]] = R!
        delta_sq_m1 = delta_sq.subs(t, -1)
        H_m1 = H.subs(t, -1)
        rows.append({
            "n": n,
            "burau_dim": m,
            "braid_relations_ok": braid_ok,
            "garside_word_len": word_len,
            "delta_sq_central": delta_sq_central,
            "delta_sq_scalar": str(c_entry),
            "coxeter_charpoly": str(cp_cox),
            "squier_form_invariant": squier_ok,
            "squier_det": str(det_H),
            "squier_det_at_t_minus1": int(det_H.subs(t, -1)),
            "delta_sq_at_t_minus1_diag": int(delta_sq_m1[0, 0]),
            "gens_at_t_minus1": [[[int(g[r, c]) for c in range(m)] for r in range(m)] for g in gens_m1],
        })
    return {"braids": rows}


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    control = "--control" in argv
    ast_rep = audit_own_ast()
    a1 = run_A1(corrupt_control=control)
    a2 = run_A2(corrupt_control=control)
    a3 = run_A3()

    out = {
        "arc": "ArcA_prematrix_foundations",
        "firewall": "0 of 19",
        "ast_hygiene": ast_rep,
        "A1_substitutions": a1,
        "A2_cayley_dickson": a2,
        "A3_artin_braids": a3,
    }
    if control:
        # Planted faults must fail foundational sanity gates cleanly (rc=1, stderr=0)
        fib_prim = a1["rows"][0]["primitive"]
        oct_alt = a2["tower"][3]["alt_fail"] == 0
        oct_der = a2["tower"][3]["dim_der"]
        if (not fib_prim) and (not oct_alt) and (oct_der != 14):
            print(f"CONTROL FAILS AS REQUIRED: fib_prim={fib_prim} oct_alt_ok={oct_alt} oct_der={oct_der}")
            return 1
        print("CONTROL ERROR: planted fault not detected")
        return 2

    OUT_JSON_PATH.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("=== ARC A1: Aperiodic Substitutions (d = 2, 3, 4) ===")
    for r in a1["rows"]:
        print(f"  {r['name']:20s} d={r['d']} det={r['det']:2d} irred={str(r['irreducible']):5s} pisot={str(r['is_pisot']):5s} lam1={r['lam1']:>12s} p(1..6)={r['p_1_to_12'][:6]} lin={r['is_linear_dm1_k_plus_1']} L2_rk={r['lambda2_rank']}/{r['lambda2_dim']}")
    print("=== ARC A2: Cayley-Dickson Tower (d = 1, 2, 4, 8, 16) ===")
    for r in a2["tower"]:
        print(f"  d={r['dim']:2d} non_comm={r['non_comm_frac']:>7s} non_assoc={r['non_assoc_frac']:>8s} alt_fail={r['alt_fail']:4d} mouf_fail={r['moufang_fail']:4d} zd2={r['zero_divisors_2term']:4d} dim_Der={r['dim_der']:2d} K_rk={r['killing_rank']:2d} compact_ss={r['killing_neg_definite_compact_semisimple']}")
    print("=== ARC A3: Artin Braid Monoids B_n^+ (n = 2, 3, 4, 5) ===")
    for r in a3["braids"]:
        print(f"  B_{r['n']} dim={r['burau_dim']} |Delta|={r['garside_word_len']:2d} Delta^2={r['delta_sq_scalar']:>8s}*I squier_ok={r['squier_form_invariant']} det(H)={r['squier_det']} det(H(-1))={r['squier_det_at_t_minus1']} cox={r['coxeter_charpoly']}")
    print(f"AST_HYGIENE: {ast_rep}")
    return 0 if ast_rep["clean"] else 1


if __name__ == "__main__":
    sys.exit(main())
