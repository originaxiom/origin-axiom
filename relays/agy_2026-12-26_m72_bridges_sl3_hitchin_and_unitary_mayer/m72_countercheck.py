#!/usr/bin/env python3
r"""
Disjoint Zero-Trust Countercheck for M72+ Bridges 1 & 2 (Fronts A, B, and C).

Strictly independent of all three producers:
- ZERO imports from frontA, frontB, or frontC.
- ZERO sympy, ZERO mpmath, ZERO scipy (pure Python stdlib + NumPy only).
- Closed key-set validation on every nested JSON object, strict no-JSON-bool scan,
  hardened JSON/numeric parsers (catching OverflowError and raw decode errors).
- Disjoint mathematical engines:
  * Front A: exact Python-integer sl_3(Z)/SL(3,Z) checks + fresh-seed complex checks +
    finite-difference Lie-algebra Jacobian rank engine + direct pure-NumPy SU(3) witness checks
    (unitarity, det=1, alg_span_dim=9, H^2 conjugacy, chiral Delta_w6) + fresh-seed Haar U(3).
  * Front B: Chevalley-Lusztig elementary-matrix factorization (E_1, E_2, H, S) + fresh-seed
    6D unipotent locus check + exact open-hole recomputation + power-iteration & SVD-nullspace
    dual-domain SL(3, R) McShane recomputation across all 7 Hitchin points + fresh-seed Haar U(3).
  * Front C: pure-NumPy complex128 Chebyshev Gauss-Lobatto collocation on [0, 2] with closed-form
    analytic power-series Euler-Maclaurin tail (ZERO mpmath, ZERO Taylor disk, ZERO Hurwitz zeta)
    independently reproducing all 3 PSL(2, Z) Maass benchmarks, Riemann rho_1/2, all 6 Cauchy
    argument-principle winding counts, all 13 critical-line strip zeros, all 3 V_2/V_1 simple
    oldform cancellations, and fresh-seed Mezzadri Haar basis-scrambling (< 1e-12).
"""

import cmath
import json
import math
import pathlib
import sys
import numpy as np

BASE_DIR = pathlib.Path(__file__).resolve().parent
JSON_A = BASE_DIR / "frontA_results.json"
JSON_B = BASE_DIR / "frontB_results.json"
JSON_C = BASE_DIR / "frontC_results.json"
OUT_JSON = BASE_DIR / "m72_countercheck_results.json"


def load_json_safe(path):
    try:
        raw = path.read_text(encoding="utf-8")
        obj = json.loads(raw)
        if not isinstance(obj, dict):
            return None, f"{path.name}: top-level JSON is not a dict"
        return obj, None
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError, RecursionError) as exc:
        return None, f"{path.name}: failed to load JSON ({type(exc).__name__})"


def is_exact_int(v):
    return type(v) is int


def is_exact_num(v):
    if type(v) not in (int, float):
        return False
    try:
        fv = float(v)
    except OverflowError:
        return False
    return math.isfinite(fv)


def scan_no_bools(obj, prefix, errs):
    stack = [(obj, prefix)]
    while stack:
        cur, pfx = stack.pop()
        if type(cur) is bool:
            errs.append(f"{pfx}: forbidden JSON boolean")
        elif isinstance(cur, dict):
            for k, v in cur.items():
                stack.append((v, f"{pfx}.{k}"))
        elif isinstance(cur, list):
            for idx, v in enumerate(cur):
                stack.append((v, f"{pfx}[{idx}]"))


def check_closed_keys(d, expected, label, errs):
    if not isinstance(d, dict):
        errs.append(f"{label}: expected dict")
        return False
    actual = set(d.keys())
    if actual != expected:
        errs.append(f"{label}: key mismatch (missing={sorted(expected - actual)}, extra={sorted(actual - expected)})")
        return False
    return True


def check_num_bound(val, lo, hi, label, errs):
    if not is_exact_num(val):
        errs.append(f"{label}: non-numeric or non-finite")
        return None
    fv = float(val)
    if fv < lo or fv > hi:
        errs.append(f"{label}: value {fv} outside [{lo}, {hi}]")
    return fv


def check_num_close(val, ref, tol, label, errs):
    if not is_exact_num(val):
        errs.append(f"{label}: non-numeric or non-finite")
        return
    fv = float(val)
    rf = float(ref)
    if abs(fv) > 1e100 or abs(rf) > 1e100 or abs(fv - rf) > tol:
        errs.append(f"{label}: {val} != {ref} (tol={tol})")


def check_int_eq(val, ref, label, errs):
    if not is_exact_int(val) or val != ref:
        errs.append(f"{label}: expected exact int {ref}, got {val!r}")


def haar_u_mezzadri(rng, n):
    z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(2.0)
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    return q * (d / np.abs(d))[None, :]


def haar_su3(rng):
    u = haar_u_mezzadri(rng, 3)
    return u / (np.linalg.det(u) ** (1.0 / 3.0))


def parse_3x3_ri(ri, label, errs):
    if not isinstance(ri, list) or len(ri) != 3:
        errs.append(f"{label}: expected 3 rows")
        return None
    mat = np.zeros((3, 3), dtype=complex)
    for i in range(3):
        row = ri[i]
        if not isinstance(row, list) or len(row) != 3:
            errs.append(f"{label}[{i}]: expected 3 cols")
            return None
        for j in range(3):
            cell = row[j]
            if not isinstance(cell, list) or len(cell) != 2:
                errs.append(f"{label}[{i}][{j}]: expected [re, im]")
                return None
            if not (is_exact_num(cell[0]) and is_exact_num(cell[1])):
                errs.append(f"{label}[{i}][{j}]: non-finite entry")
                return None
            mat[i, j] = complex(float(cell[0]), float(cell[1]))
    return mat


def delta_w6_np(a, b):
    return complex(np.trace(a @ a @ b @ (a @ b - b @ a) @ b))


def apply_word_pair(hw, a, b):
    ca, cb = a, b
    for ch in hw:
        if ch == "L":
            ca, cb = ca, ca @ cb
        elif ch == "F":
            ca, cb = ca @ cb, ca
        else:
            raise ValueError(f"bad letter {ch}")
    return ca, cb


def alg_span_dim_np(a, b):
    words = [
        np.eye(3, dtype=complex), a, b, a @ a, a @ b, b @ a, b @ b,
        a @ a @ b, a @ b @ b, a @ b @ a, b @ a @ b, a @ a @ b @ b, a @ b @ a @ b,
    ]
    sv = np.linalg.svd(np.column_stack([w.ravel() for w in words]), compute_uv=False)
    return int(np.sum(sv > 1e-6))


# ==============================================================================
# DISJOINT FRONT A COUNTERCHECK
# ==============================================================================

def int_mat_mul(x, y):
    return [[sum(x[i][k] * y[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def int_mat_tr(x):
    return x[0][0] + x[1][1] + x[2][2]


def int_det3(m):
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def int_adj3(m):
    out = [[0, 0, 0] for _ in range(3)]
    for i in range(3):
        rs = [r for r in range(3) if r != i]
        for j in range(3):
            cs = [c for c in range(3) if c != j]
            sgn = 1 if (i + j) % 2 == 0 else -1
            out[j][i] = sgn * (m[rs[0]][cs[0]] * m[rs[1]][cs[1]] - m[rs[0]][cs[1]] * m[rs[1]][cs[0]])
    return out


def disjoint_fd_jac_rank(n, dim_g, mats, word_list):
    # Completely disjoint central finite-difference Jacobian in Hermitian traceless coordinates
    basis = []
    for i in range(n):
        for j in range(i + 1, n):
            e1 = np.zeros((n, n), dtype=complex)
            e1[i, j] = 1.0
            e1[j, i] = 1.0
            e2 = np.zeros((n, n), dtype=complex)
            e2[i, j] = -1j
            e2[j, i] = 1j
            basis.extend([e1, e2])
    for i in range(n - 1):
        ed = np.zeros((n, n), dtype=complex)
        ed[i, i] = 1.0
        ed[i + 1, i + 1] = -1.0
        basis.append(ed)
    k_use = len(mats)
    eps = 1e-6

    def eval_all(ms):
        vals = []
        for w in word_list:
            cur = np.eye(n, dtype=complex)
            for idx in w:
                cur = cur @ ms[idx]
            tr = complex(np.trace(cur))
            vals.append(tr.real)
            vals.append(tr.imag)
        return np.array(vals, dtype=float)

    cols = []
    for m_idx in range(k_use):
        for b_idx in range(dim_g):
            m_plus = list(mats)
            m_minus = list(mats)
            m_plus[m_idx] = mats[m_idx] + eps * basis[b_idx]
            m_minus[m_idx] = mats[m_idx] - eps * basis[b_idx]
            cols.append((eval_all(m_plus) - eval_all(m_minus)) / (2.0 * eps))
    jac = np.column_stack(cols)
    sv = np.linalg.svd(jac, compute_uv=False)
    return int(np.sum(sv > 1e-5))


def check_frontA(errs):
    data, err = load_json_safe(JSON_A)
    if err:
        errs.append(err)
        return
    scan_no_bools(data, "frontA", errs)
    top_keys = {
        "front",
        "part_a1_symbolic_and_k_history",
        "part_a2_weyl_max_and_fix_H2",
        "part_a3_su3_invariant_hypersurfaces",
        "part_a4_haar_diffs",
        "score",
    }
    if not check_closed_keys(data, top_keys, "frontA", errs):
        return
    if data["score"] != "0 of 19":
        errs.append(f"frontA.score != '0 of 19': {data['score']!r}")
    if not isinstance(data["front"], str) or not data["front"].strip():
        errs.append("frontA.front empty")

    # Part A1
    pa1 = data["part_a1_symbolic_and_k_history"]
    a1_keys = {
        "symbolic_sl3_conservation_law_holds",
        "symbolic_M3_delta_w6_eq_minus_det_commutator_holds",
        "symbolic_M3_det_I_minus_C_identity_holds",
        "su3_cusp_lock_max_err",
        "su3_3count_sum_rule_max_err",
        "k_history_moduli_tables",
    }
    if check_closed_keys(pa1, a1_keys, "frontA.a1", errs):
        check_int_eq(pa1["symbolic_sl3_conservation_law_holds"], 1, "frontA.a1.sl3_law", errs)
        check_int_eq(pa1["symbolic_M3_delta_w6_eq_minus_det_commutator_holds"], 1, "frontA.a1.w6_det", errs)
        check_int_eq(pa1["symbolic_M3_det_I_minus_C_identity_holds"], 1, "frontA.a1.cusp_det", errs)
        check_num_bound(pa1["su3_cusp_lock_max_err"], 0.0, 1e-12, "frontA.a1.cusp_err", errs)
        check_num_bound(pa1["su3_3count_sum_rule_max_err"], 0.0, 1e-12, "frontA.a1.sl3_err", errs)

        # Disjoint exact integer checks of BOTH identities (ZERO sympy!)
        rng_a = np.random.default_rng(77122601)
        for t_idx in range(12):
            raw_a = rng_a.integers(-4, 5, size=(3, 3)).tolist()
            raw_b = rng_a.integers(-4, 5, size=(3, 3)).tolist()
            raw_a[2][2] = -(raw_a[0][0] + raw_a[1][1])
            raw_b[2][2] = -(raw_b[0][0] + raw_b[1][1])
            ab = int_mat_mul(raw_a, raw_b)
            ba = int_mat_mul(raw_b, raw_a)
            # Clear denominator 6: 6D = 3(AB+BA) - 2 tr(AB) I, 2F = AB - BA
            # 6 Tr(D^2) - 2 Tr(F^2) == Tr(A^2) Tr(B^2)  <=>  Tr((6D)^2) - 3 Tr((2F)^2) == 6 Tr(A^2) Tr(B^2)
            tr_ab = int_mat_tr(ab)
            d6 = [[3 * (ab[i][j] + ba[i][j]) - (2 * tr_ab if i == j else 0) for j in range(3)] for i in range(3)]
            f2 = [[ab[i][j] - ba[i][j] for j in range(3)] for i in range(3)]
            lhs_int = int_mat_tr(int_mat_mul(d6, d6)) - 3 * int_mat_tr(int_mat_mul(f2, f2))
            rhs_int = 6 * int_mat_tr(int_mat_mul(raw_a, raw_a)) * int_mat_tr(int_mat_mul(raw_b, raw_b))
            if lhs_int != rhs_int:
                errs.append(f"frontA.a1 disjoint int sl_3 law failed at trial {t_idx}")

            # Exact SL(3, Z) unipotent product pair with det = 1
            u_a = [[1, int(rng_a.integers(-3, 4)), 0], [0, 1, int(rng_a.integers(-3, 4))], [0, 0, 1]]
            l_a = [[1, 0, 0], [int(rng_a.integers(-3, 4)), 1, 0], [int(rng_a.integers(-3, 4)), 0, 1]]
            ma = int_mat_mul(u_a, l_a)
            u_b = [[1, 0, int(rng_a.integers(-3, 4))], [0, 1, int(rng_a.integers(-3, 4))], [0, 0, 1]]
            l_b = [[1, 0, 0], [int(rng_a.integers(-3, 4)), 1, 0], [0, int(rng_a.integers(-3, 4)), 1]]
            mb = int_mat_mul(l_b, u_b)
            if int_det3(ma) != 1 or int_det3(mb) != 1:
                errs.append("frontA.a1 internal SL(3,Z) det != 1")
            ma2 = int_mat_mul(ma, ma)
            ab_z = int_mat_mul(ma, mb)
            ba_z = int_mat_mul(mb, ma)
            comm_z = [[ab_z[i][j] - ba_z[i][j] for j in range(3)] for i in range(3)]
            d6_z = int_mat_tr(int_mat_mul(int_mat_mul(int_mat_mul(ma2, mb), comm_z), mb))
            neg_det_z = -int_det3(comm_z)
            cz = int_mat_mul(ab_z, int_mat_mul(int_adj3(ma), int_adj3(mb)))
            cusp_z = int_mat_tr(int_adj3(cz)) - int_mat_tr(cz)
            if d6_z != neg_det_z or d6_z != cusp_z:
                errs.append(f"frontA.a1 disjoint int SL(3,Z) cusp lock failed at trial {t_idx}")

        # Disjoint finite-difference k-history moduli table check
        kt = pa1["k_history_moduli_tables"]
        if check_closed_keys(kt, {"SU_2", "SU_3"}, "frontA.a1.k_tables", errs):
            for n, dim_g, rk_g, k_max, key in ((2, 3, 1, 4, "SU_2"), (3, 8, 2, 6, "SU_3")):
                recs = kt[key]
                if not isinstance(recs, list) or len(recs) != k_max:
                    errs.append(f"frontA.a1.{key}: expected {k_max} rows")
                    continue
                mats = []
                for _ in range(k_max):
                    x = rng_a.normal(size=(n, n)) + 1j * rng_a.normal(size=(n, n))
                    h = 0.5 * (x + x.conj().T)
                    h -= (np.trace(h) / n) * np.eye(n)
                    mats.append(h)
                row_keys = {
                    "k_histories",
                    "moduli_real_dim",
                    "rank_1_matrix_traces",
                    "rank_le_2_matrix_traces",
                    "rank_le_3_matrix_traces",
                }
                for idx, rec in enumerate(recs):
                    k_use = idx + 1
                    if not check_closed_keys(rec, row_keys, f"frontA.a1.{key}[{idx}]", errs):
                        continue
                    exp_dim = rk_g if k_use == 1 else (k_use - 1) * dim_g
                    w1 = [(i, i) for i in range(k_use)] + ([(i, i, i) for i in range(k_use)] if n == 3 else [])
                    w2 = list(w1)
                    for i in range(k_use):
                        for j in range(i + 1, k_use):
                            w2 += [(i, j), (i, i, j), (i, j, j), (i, i, j, j), (i, j, i, j), (i, i, j, i, j, j)]
                    w3 = list(w2)
                    for i in range(k_use):
                        for j in range(i + 1, k_use):
                            for l_idx in range(j + 1, k_use):
                                w3 += [(i, j, l_idx), (i, l_idx, j)]
                    r1 = disjoint_fd_jac_rank(n, dim_g, mats[:k_use], w1)
                    r2 = disjoint_fd_jac_rank(n, dim_g, mats[:k_use], w2)
                    r3 = disjoint_fd_jac_rank(n, dim_g, mats[:k_use], w3)
                    check_int_eq(rec["k_histories"], k_use, f"frontA.a1.{key}[{idx}].k", errs)
                    check_int_eq(rec["moduli_real_dim"], exp_dim, f"frontA.a1.{key}[{idx}].dim", errs)
                    check_int_eq(rec["rank_1_matrix_traces"], r1, f"frontA.a1.{key}[{idx}].r1", errs)
                    check_int_eq(rec["rank_le_2_matrix_traces"], r2, f"frontA.a1.{key}[{idx}].r2", errs)
                    check_int_eq(rec["rank_le_3_matrix_traces"], r3, f"frontA.a1.{key}[{idx}].r3", errs)

    # Part A2: Weyl clock-shift + direct witness checks of all 3 Fix(H^2) SU(3) matrices
    pa2 = data["part_a2_weyl_max_and_fix_H2"]
    lf2_witness = None
    if check_closed_keys(pa2, {"weyl_clock_shift_global_max", "irreducible_chiral_fix_H2_in_SU3"}, "frontA.a2", errs):
        wm = pa2["weyl_clock_shift_global_max"]
        wm_keys = {
            "exact_3_sqrt_3",
            "weyl_delta_w6_im",
            "weyl_alg_span_dim",
            "weyl_F2_conjugacy_err",
            "weyl_F2_commutator_err",
            "weyl_F1_sign_flip_err",
            "weyl_F2_preserve_err",
        }
        om = cmath.exp(2j * math.pi / 3.0)
        a_w = np.diag([1.0, om, om * om])
        b_w = np.array([[0.0, 1.0, 0.0], [0.0, 0.0, 1.0], [1.0, 0.0, 0.0]], dtype=complex)
        dw_ref = delta_w6_np(a_w, b_w)
        if check_closed_keys(wm, wm_keys, "frontA.a2.weyl", errs):
            check_num_close(wm["exact_3_sqrt_3"], 3.0 * math.sqrt(3.0), 1e-9, "frontA.a2.3sqrt3", errs)
            check_num_close(wm["weyl_delta_w6_im"], dw_ref.imag, 1e-9, "frontA.a2.weyl_im", errs)
            if is_exact_num(wm["exact_3_sqrt_3"]) and is_exact_num(wm["weyl_delta_w6_im"]):
                check_num_close(wm["weyl_delta_w6_im"], float(wm["exact_3_sqrt_3"]), 1e-12, "frontA.a2.weyl_im_internal", errs)
            check_int_eq(wm["weyl_alg_span_dim"], 9, "frontA.a2.weyl_alg_dim", errs)
            check_num_bound(wm["weyl_F2_conjugacy_err"], 0.0, 1e-12, "frontA.a2.weyl_conj", errs)
            check_num_bound(wm["weyl_F2_commutator_err"], 0.0, 1e-12, "frontA.a2.weyl_comm", errs)
            check_num_bound(wm["weyl_F1_sign_flip_err"], 0.0, 1e-12, "frontA.a2.weyl_f1", errs)
            check_num_bound(wm["weyl_F2_preserve_err"], 0.0, 1e-12, "frontA.a2.weyl_f2", errs)
            # Independent explicit monomial intertwiner check for F^2(A_w, B_w)
            a2_w, b2_w = apply_word_pair("FF", a_w, b_w)
            a1_w, b1_w = apply_word_pair("F", a_w, b_w)
            if abs(delta_w6_np(a1_w, b1_w) + dw_ref) > 1e-12 or abs(delta_w6_np(a2_w, b2_w) - dw_ref) > 1e-12:
                errs.append("frontA.a2 disjoint Weyl F^1/F^2 delta check failed")
            # Explicit Weyl clock-shift commutation check: A_w B_w = om^2 B_w A_w preserved by F^2
            if np.max(np.abs(a_w @ b_w - om.conjugate() * b_w @ a_w)) > 1e-12:
                errs.append("frontA.a2 disjoint Weyl base commutation relation failed")
            if np.max(np.abs(a2_w @ b2_w - om.conjugate() * b2_w @ a2_w)) > 1e-12:
                errs.append("frontA.a2 disjoint Weyl F^2 commutation relation failed")
            if np.max(np.abs(a2_w @ a2_w @ a2_w - np.eye(3))) > 1e-12 or np.max(np.abs(b2_w @ b2_w @ b2_w - np.eye(3))) > 1e-12:
                errs.append("frontA.a2 disjoint Weyl F^2 order-3 check failed")

        recs = pa2["irreducible_chiral_fix_H2_in_SU3"]
        exp_runs = [("F^2", "FF"), ("(LF)^2", "LFLF"), ("(LLF)^2", "LLFLLF")]
        if not isinstance(recs, list) or len(recs) != 3:
            errs.append("frontA.a2.fix_H2: expected 3 records")
        else:
            rkeys = {
                "run_label",
                "H2_word",
                "n_trials",
                "n_irreducible_chiral_hits",
                "max_abs_delta_w6",
                "best_hit_max_conj_err",
                "witness_A_ri",
                "witness_B_ri",
                "witness_G_ri",
            }
            for idx, (lbl, hw) in enumerate(exp_runs):
                rec = recs[idx]
                if not check_closed_keys(rec, rkeys, f"frontA.a2.fix[{idx}]", errs):
                    continue
                if rec["run_label"] != lbl or rec["H2_word"] != hw:
                    errs.append(f"frontA.a2.fix[{idx}]: wrong label/word")
                check_int_eq(rec["n_trials"], 18, f"frontA.a2.fix[{idx}].n_trials", errs)
                if not is_exact_int(rec["n_irreducible_chiral_hits"]) or rec["n_irreducible_chiral_hits"] < 1 or rec["n_irreducible_chiral_hits"] > 18:
                    errs.append(f"frontA.a2.fix[{idx}].hits out of range")
                check_num_bound(rec["best_hit_max_conj_err"], 0.0, 1e-11, f"frontA.a2.fix[{idx}].conj_err", errs)
                am = parse_3x3_ri(rec["witness_A_ri"], f"frontA.a2.fix[{idx}].A", errs)
                bm = parse_3x3_ri(rec["witness_B_ri"], f"frontA.a2.fix[{idx}].B", errs)
                gm = parse_3x3_ri(rec["witness_G_ri"], f"frontA.a2.fix[{idx}].G", errs)
                if am is not None and bm is not None and gm is not None:
                    all_unitary = True
                    for nm, um in (("A", am), ("B", bm), ("G", gm)):
                        if float(np.max(np.abs(um))) > 1.0 + 1e-9:
                            errs.append(f"frontA.a2.fix[{idx}].{nm} entry magnitude > 1")
                            all_unitary = False
                            continue
                        if np.max(np.abs(um.conj().T @ um - np.eye(3))) > 1e-11:
                            errs.append(f"frontA.a2.fix[{idx}].{nm} not unitary")
                            all_unitary = False
                        if abs(np.linalg.det(um) - 1.0) > 1e-11:
                            errs.append(f"frontA.a2.fix[{idx}].{nm} det != 1")
                            all_unitary = False
                    if all_unitary:
                        a2, b2 = apply_word_pair(hw, am, bm)
                        r1 = gm @ am @ gm.conj().T - a2
                        r2 = gm @ bm @ gm.conj().T - b2
                        c_err = float(max(np.max(np.abs(r1)), np.max(np.abs(r2))))
                        ri_err = float(max(
                            np.max(np.abs(r1.real)),
                            np.max(np.abs(r1.imag)),
                            np.max(np.abs(r2.real)),
                            np.max(np.abs(r2.imag)),
                        ))
                        if c_err > 1e-11:
                            errs.append(f"frontA.a2.fix[{idx}] witness conjugacy err={c_err:.2e}")
                        check_num_close(rec["best_hit_max_conj_err"], ri_err, 1e-13, f"frontA.a2.fix[{idx}].err_match", errs)
                        if alg_span_dim_np(am, bm) != 9:
                            errs.append(f"frontA.a2.fix[{idx}] witness not irreducible (alg_dim != 9)")
                        dw_val = abs(delta_w6_np(am, bm))
                        if dw_val <= 1e-3:
                            errs.append(f"frontA.a2.fix[{idx}] witness not chiral (|d6|={dw_val:.2e})")
                        check_num_close(rec["max_abs_delta_w6"], dw_val, 1e-7, f"frontA.a2.fix[{idx}].d6_match", errs)
                        if lbl == "(LF)^2":
                            lf2_witness = (am, bm)

    # Part A3: fresh-seed SL(2, Z) chiral level sets
    pa3 = data["part_a3_su3_invariant_hypersurfaces"]
    a3_keys = {
        "n_haar_samples",
        "sl2z_level_set_max_err",
        "odd_swap_reflection_max_err",
        "sample_max_abs_delta_w6",
        "sample_within_3sqrt3_bound",
    }
    if check_closed_keys(pa3, a3_keys, "frontA.a3", errs):
        check_int_eq(pa3["n_haar_samples"], 12000, "frontA.a3.n_samp", errs)
        check_num_bound(pa3["sl2z_level_set_max_err"], 0.0, 1e-12, "frontA.a3.sl2z_err", errs)
        check_num_bound(pa3["odd_swap_reflection_max_err"], 0.0, 1e-12, "frontA.a3.odd_err", errs)
        check_num_bound(pa3["sample_max_abs_delta_w6"], 3.0, 3.0 * math.sqrt(3.0) + 1e-12, "frontA.a3.max_d6", errs)
        check_int_eq(pa3["sample_within_3sqrt3_bound"], 1, "frontA.a3.within_bound", errs)
        rng_a3 = np.random.default_rng(77122602)
        as_m = np.array([haar_su3(rng_a3) for _ in range(2500)])
        bs_m = np.array([haar_su3(rng_a3) for _ in range(2500)])
        d0 = (-np.linalg.det(as_m @ bs_m - bs_m @ as_m)).imag
        d_l = (-np.linalg.det(as_m @ (as_m @ bs_m) - (as_m @ bs_m) @ as_m)).imag
        d_r = (-np.linalg.det((as_m @ bs_m) @ bs_m - bs_m @ (as_m @ bs_m))).imag
        d_p = (-np.linalg.det(bs_m @ as_m - as_m @ bs_m)).imag
        if float(max(np.max(np.abs(d_l - d0)), np.max(np.abs(d_r - d0)))) > 1e-12:
            errs.append("frontA.a3 disjoint SL(2,Z) conservation check failed")
        if float(np.max(np.abs(d_p + d0))) > 1e-12:
            errs.append("frontA.a3 disjoint odd-swap flip check failed")
        if float(np.max(np.abs(d0))) > 3.0 * math.sqrt(3.0) + 1e-12:
            errs.append("frontA.a3 disjoint bound > 3*sqrt(3)")

    # Part A4: fresh-seed Mezzadri Haar check
    pa4 = data["part_a4_haar_diffs"]
    a4_keys = {
        "Weyl_delta_w6_tr_U3",
        "LF2_witness_W_tr_U3",
        "LF2_witness_W_sv_U3",
        "sl3_D_sym_sv_U3",
        "sl3_F_anti_sv_U3",
    }
    cc_haar = {}
    if check_closed_keys(pa4, a4_keys, "frontA.a4", errs):
        for k in a4_keys:
            check_num_bound(pa4[k], 0.0, 1e-12, f"frontA.a4.{k}", errs)
        if lf2_witness is not None:
            rng_h = np.random.default_rng(77122603)
            u3 = haar_u_mezzadri(rng_h, 3)
            al, bl = lf2_witness
            als, bls = u3 @ al @ u3.conj().T, u3 @ bl @ u3.conj().T
            wl = al @ al @ bl @ (al @ bl - bl @ al) @ bl
            wls = als @ als @ bls @ (als @ bls - bls @ als) @ bls
            if np.max(np.abs(wl - wls)) <= 1e-3:
                errs.append("frontA.a4 disjoint W operator unexpectedly scalar")
            d_tr = float(abs(np.trace(wl) - np.trace(wls)))
            d_sv = float(np.max(np.abs(np.linalg.svd(wl, compute_uv=False) - np.linalg.svd(wls, compute_uv=False))))
            cc_haar["frontA_W_tr_U3"] = d_tr
            cc_haar["frontA_W_sv_U3"] = d_sv
            if d_tr > 1e-12:
                errs.append("frontA.a4 disjoint Haar trace diff > 1e-12")
            if d_sv > 1e-12:
                errs.append("frontA.a4 disjoint Haar sv diff > 1e-12")
    return cc_haar


# ==============================================================================
# DISJOINT FRONT B COUNTERCHECK (Chevalley-Lusztig + Power Iteration + SVD Cusp)
# ==============================================================================

def build_fg_lusztig(a1, a2, b1, b2, c1, c2, t1, t2):
    # Disjoint Chevalley-Lusztig elementary-matrix factorization (E_1, E_2, Cartan H, Weyl S)
    s_w = np.array([[0.0, 0.0, 1.0], [0.0, -1.0, 0.0], [1.0, 0.0, 0.0]], dtype=float)

    def e1(u):
        return np.array([[1.0, u, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]], dtype=float)

    def e2(u):
        return np.array([[1.0, 0.0, 0.0], [0.0, 1.0, u], [0.0, 0.0, 1.0]], dtype=float)

    def cartan(d0, d1, d2):
        m = np.diag([d0, d1, d2])
        return m / np.cbrt(d0 * d1 * d2)

    def v_lus(t):
        return s_w @ cartan(t, 1.0, 1.0) @ e1(1.0 / t) @ e2(1.0) @ e1(1.0)

    def edge_lus(x, y):
        return cartan(x, 1.0, 1.0 / y) @ s_w

    v1 = v_lus(t1)
    v2 = v_lus(t2)
    am = v1 @ edge_lus(c2, c1) @ np.linalg.inv(v2) @ edge_lus(a1, a2)
    bm = np.linalg.inv(v1) @ edge_lus(b2, b1) @ v2 @ edge_lus(a1, a2)
    return am / np.cbrt(np.linalg.det(am)), bm / np.cbrt(np.linalg.det(bm))


def eval_word_real(w, a, b):
    cur = np.eye(3, dtype=float)
    for ch in w:
        cur = cur @ (a if ch == "a" else b)
    return cur


def eval_word_inv_real(w, ai, bi):
    cur = np.eye(3, dtype=float)
    for ch in reversed(w):
        cur = cur @ (ai if ch == "a" else bi)
    return cur


def power_iter_top_vec_and_val(m):
    # Disjoint normalized power iteration (ZERO np.linalg.eig!)
    ms = m / np.max(np.abs(m))
    v = np.array([1.0, 0.7320508, 0.4142135], dtype=float)
    v /= np.linalg.norm(v)
    lam = 1.0
    for _ in range(160):
        nv = ms @ v
        nrm = float(np.linalg.norm(nv))
        if nrm == 0.0:
            break
        v_new = nv / nrm
        lam = float(np.dot(v_new, ms @ v_new))
        if np.linalg.norm(v_new - v) < 1e-14 or np.linalg.norm(v_new + v) < 1e-14:
            v = v_new
            break
        v = v_new
    return v, abs(lam) * float(np.max(np.abs(m)))


def root_lengths_power(w, a, b, ai, bi):
    _, lmax = power_iter_top_vec_and_val(eval_word_real(w, a, b))
    _, lmin_inv = power_iter_top_vec_and_val(eval_word_inv_real(w, ai, bi))
    lmin = 1.0 / lmin_inv
    lmid = 1.0 / (lmax * lmin)
    return math.log(lmax / lmin), math.log(lmax / lmid), math.log(lmid / lmin)


def mcshane_disjoint_power(a, b, max_depth=14):
    # Disjoint SVD-nullspace Jordan chain + power-iteration top eigenvector
    def cusp_basis_svd(c_mat):
        n_mat = c_mat - np.eye(3)
        n2 = n_mat @ n_mat
        _, _, vt = np.linalg.svd(n2)
        w = vt[0]
        p_mat = np.column_stack([n2 @ w, n_mat @ w, w])
        return np.linalg.inv(p_mat)

    def sl_coord(v, pi):
        u = pi @ v
        return float(u[1] / u[2])

    def gap_pow(x, y, pi):
        vp, _ = power_iter_top_vec_and_val(x)
        dp = (sl_coord(y @ vp, pi) - sl_coord(vp, pi)) % 1.0
        return min(dp, 1.0 - dp)

    ai, bi = np.linalg.inv(a), np.linalg.inv(b)
    pi1 = cusp_basis_svd(a @ b @ ai @ bi)
    pi2 = cusp_basis_svd(b @ ai @ bi @ a)
    sums = {(1, 0): 0.0, (0, 1): 0.0, (1, 1): 0.0}
    tm = {}
    for x0, y0, p0, h0, nm in ((a, b, pi1, (1, 0), "A"), (b, ai, pi2, (0, 1), "B")):
        g = gap_pow(x0, y0, p0)
        sums[h0] += g
        tm[nm] = g
    stack = [(a, (1, 0), b, (0, 1), pi1, 0), (b, (0, 1), ai, (1, 0), pi2, 0)]
    nc = 2
    while stack:
        x, hx, y, hy, pi, dep = stack.pop()
        if dep >= max_depth:
            continue
        z = x @ y
        if np.max(np.abs(z)) > 1e12:
            continue
        hz = ((hx[0] + hy[0]) % 2, (hx[1] + hy[1]) % 2)
        g = gap_pow(z, y, pi)
        sums[hz] += g
        nc += 1
        if g > 1e-11:
            stack.append((x, hx, y @ x, hz, pi, dep + 1))
            stack.append((z, hz, y, hy, pi, dep + 1))
    return sums, nc, tm


def check_frontB(errs):
    data, err = load_json_safe(JSON_B)
    if err:
        errs.append(err)
        return
    scan_no_bools(data, "frontB", errs)
    top_keys = {
        "front",
        "part_b1_b2_unipotent_locus_and_isospectrality",
        "part_b3_dual_domain_mcshane",
        "part_b4_haar_diffs",
        "score",
    }
    if not check_closed_keys(data, top_keys, "frontB", errs):
        return
    if data["score"] != "0 of 19":
        errs.append(f"frontB.score != '0 of 19': {data['score']!r}")
    if not isinstance(data["front"], str) or not data["front"].strip():
        errs.append("frontB.front empty")

    # Part B1-B2
    pb12 = data["part_b1_b2_unipotent_locus_and_isospectrality"]
    b12_keys = {
        "n_random_6D_unipotent_points",
        "n_regular_unipotent_rank2",
        "max_nilpotent_cube_norm",
        "max_abs_delta_w6_on_unipotent_locus",
        "max_w6_root_length_diff_on_unipotent_locus",
        "min_simple_curve_l1_l2_split_on_cubic_locus",
        "open_non_self_dual_hole_witnesses",
    }
    if check_closed_keys(pb12, b12_keys, "frontB.b12", errs):
        check_int_eq(pb12["n_random_6D_unipotent_points"], 12, "frontB.b12.n_pts", errs)
        check_int_eq(pb12["n_regular_unipotent_rank2"], 12, "frontB.b12.n_rk2", errs)
        check_num_bound(pb12["max_nilpotent_cube_norm"], 0.0, 1e-8, "frontB.b12.nil3", errs)
        check_num_bound(pb12["max_abs_delta_w6_on_unipotent_locus"], 0.0, 1e-9, "frontB.b12.d6_unip", errs)
        check_num_bound(pb12["max_w6_root_length_diff_on_unipotent_locus"], 0.0, 1e-12, "frontB.b12.w6_ldiff", errs)
        check_num_bound(pb12["min_simple_curve_l1_l2_split_on_cubic_locus"], 1e-4, 10.0, "frontB.b12.min_simple", errs)

        # Fresh-seed 15-point disjoint Lusztig check of 6D unipotent manifold
        rng_b = np.random.default_rng(77122611)
        for idx in range(15):
            a1, a2, b1, b2, c1 = np.exp(rng_b.uniform(-0.4, 0.4, size=5))
            c2 = 1.0 / (a1 * a2 * b1 * b2 * c1)
            t1 = math.exp(rng_b.uniform(0.15, 0.5))
            t2 = 1.0 / t1
            am, bm = build_fg_lusztig(a1, a2, b1, b2, c1, c2, t1, t2)
            ai, bi = np.linalg.inv(am), np.linalg.inv(bm)
            cm = am @ bm @ ai @ bi
            nm = cm - np.eye(3)
            if float(np.max(np.abs(nm @ nm @ nm))) > 1e-8 or int(np.linalg.matrix_rank(nm, tol=1e-5)) != 2:
                errs.append(f"frontB.b12 disjoint 6D unipotent check failed at {idx}")
            if abs(float(np.trace(am @ am @ bm @ (am @ bm - bm @ am) @ bm))) > 1e-9:
                errs.append(f"frontB.b12 disjoint Delta_w6 != 0 on unipotent point {idx}")
            _, l1f, l2f = root_lengths_power("aababb", am, bm, ai, bi)
            _, l1r, l2r = root_lengths_power("aabbab", am, bm, ai, bi)
            if max(abs(l1f - l1r), abs(l2f - l2r)) > 1e-11:
                errs.append(f"frontB.b12 disjoint unipotent w6 length diff > 1e-11 at {idx}")

        # Open-hole witness exact recomputation
        ow = pb12["open_non_self_dual_hole_witnesses"]
        if not isinstance(ow, list) or len(ow) != 3:
            errs.append("frontB.b12.open_witnesses: expected 3 rows")
        else:
            okeys = {
                "t1_open",
                "t2_open",
                "delta_w6",
                "tr_Cinv_minus_tr_C",
                "cusp_lock_abs_err",
                "w6_fwd_hilbert",
                "w6_rev_hilbert",
                "w6_fwd_l1",
                "w6_rev_l1",
                "w6_l1_split_abs",
            }
            for idx, t1_exp in enumerate((2.0, 4.0, 8.0)):
                row = ow[idx]
                if not check_closed_keys(row, okeys, f"frontB.b12.open[{idx}]", errs):
                    continue
                check_num_close(row["t1_open"], t1_exp, 1e-12, f"frontB.b12.open[{idx}].t1", errs)
                check_num_close(row["t2_open"], 1.0, 1e-12, f"frontB.b12.open[{idx}].t2", errs)
                am, bm = build_fg_lusztig(1.0, 1.0, 1.0, 1.0, 1.0, 1.0, t1_exp, 1.0)
                ai, bi = np.linalg.inv(am), np.linalg.inv(bm)
                cm = am @ bm @ ai @ bi
                d6 = float(np.trace(am @ am @ bm @ (am @ bm - bm @ am) @ bm))
                ca = float(np.trace(np.linalg.inv(cm)) - np.trace(cm))
                hf, l1f, _ = root_lengths_power("aababb", am, bm, ai, bi)
                hr, l1r, _ = root_lengths_power("aabbab", am, bm, ai, bi)
                check_num_close(row["delta_w6"], d6, 3e-8, f"frontB.b12.open[{idx}].d6", errs)
                check_num_close(row["tr_Cinv_minus_tr_C"], ca, 3e-8, f"frontB.b12.open[{idx}].ca", errs)
                if is_exact_num(row["delta_w6"]) and is_exact_num(row["tr_Cinv_minus_tr_C"]) and abs(float(row["delta_w6"])) < 1e6 and abs(float(row["tr_Cinv_minus_tr_C"])) < 1e6:
                    check_num_close(row["delta_w6"], float(row["tr_Cinv_minus_tr_C"]), 3e-8, f"frontB.b12.open[{idx}].cusp_lock_internal", errs)
                check_num_bound(row["cusp_lock_abs_err"], 0.0, 1e-9, f"frontB.b12.open[{idx}].lock_err", errs)
                check_num_close(row["w6_fwd_hilbert"], hf, 1e-6, f"frontB.b12.open[{idx}].hf", errs)
                check_num_close(row["w6_rev_hilbert"], hr, 1e-6, f"frontB.b12.open[{idx}].hr", errs)
                check_num_close(row["w6_fwd_l1"], l1f, 1e-6, f"frontB.b12.open[{idx}].l1f", errs)
                check_num_close(row["w6_rev_l1"], l1r, 1e-6, f"frontB.b12.open[{idx}].l1r", errs)
                check_num_close(row["w6_l1_split_abs"], abs(l1f - l1r), 1e-6, f"frontB.b12.open[{idx}].split", errs)
                if is_exact_num(row["w6_fwd_l1"]) and is_exact_num(row["w6_rev_l1"]) and abs(float(row["w6_fwd_l1"])) < 1e6 and abs(float(row["w6_rev_l1"])) < 1e6:
                    check_num_close(row["w6_l1_split_abs"], abs(float(row["w6_fwd_l1"]) - float(row["w6_rev_l1"])), 3e-8, f"frontB.b12.open[{idx}].split_internal", errs)

    # Part B3: Dual-Domain SL(3, R) Hitchin McShane recomputation via power iteration + SVD cusp
    pb3 = data["part_b3_dual_domain_mcshane"]
    b3_keys = {
        "v0_fuchsian_b2103_benchmark_err",
        "max_dual_domain_sum_err",
        "pure_cubic_ray_combined_third_max_err",
        "hitchin_points",
    }
    cubic_mixed = None
    if check_closed_keys(pb3, b3_keys, "frontB.b3", errs):
        check_num_bound(pb3["v0_fuchsian_b2103_benchmark_err"], 0.0, 1e-7, "frontB.b3.v0_bench", errs)
        check_num_bound(pb3["max_dual_domain_sum_err"], 0.0, 1e-6, "frontB.b3.max_sum_err", errs)
        check_num_bound(pb3["pure_cubic_ray_combined_third_max_err"], 0.0, 1e-6, "frontB.b3.cubic_third", errs)
        specs = [
            ("Fuchsian_V0_sym", (1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0)),
            ("Fuchsian_V0_stretched", (2.0, 2.0, 1.0, 1.0, 0.5, 0.5, 1.0, 1.0)),
            ("Pure_cubic_t1p5", (1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.5, 1.0 / 1.5)),
            ("Pure_cubic_t2p0", (1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 2.0, 0.5)),
            ("Pure_cubic_t3p0", (1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 3.0, 1.0 / 3.0)),
            ("Cubic_edge_asym", (2.0, 0.5, 1.0, 1.0, 0.5, 2.0, 1.0, 1.0)),
            ("Cubic_mixed_6D", (1.5, 0.8, 1.2, 0.9, 1.0 / 1.8, 1.0 / 0.72, 1.8, 1.0 / 1.8)),
        ]
        pts = pb3["hitchin_points"]
        if not isinstance(pts, list) or len(pts) != 7:
            errs.append("frontB.b3.hitchin_points: expected 7 rows")
        else:
            pkeys = {
                "label",
                "n_curves_Omega",
                "A_l1",
                "A_l2",
                "S_Omega",
                "S_Omega_dual",
                "S_total",
                "S_total_err",
                "chiral_bias_S_Om_minus_dual",
                "Omega_3kinds",
                "Omega_dual_3kinds",
                "combined_3kinds",
            }
            max_err_cc = 0.0
            max_err_json = 0.0
            pure_cubic_third_cc = 0.0
            v0_bench_cc = None
            for idx, (lbl, ps) in enumerate(specs):
                row = pts[idx]
                if not check_closed_keys(row, pkeys, f"frontB.b3.pt[{idx}]", errs):
                    continue
                if row["label"] != lbl:
                    errs.append(f"frontB.b3.pt[{idx}].label mismatch: {row['label']!r}")
                am, bm = build_fg_lusztig(*ps)
                ai, bi = np.linalg.inv(am), np.linalg.inv(bm)
                ad, bd = ai.T, bi.T
                if lbl == "Cubic_mixed_6D":
                    cubic_mixed = (am, bm)
                sp1, nc1, tm1 = mcshane_disjoint_power(am, bm, max_depth=14)
                sp2, _, _ = mcshane_disjoint_power(ad, bd, max_depth=14)
                s1 = sum(sp1.values())
                s2 = sum(sp2.values())
                tot = s1 + s2
                err_tot_cc = abs(tot - 1.0)
                max_err_cc = max(max_err_cc, err_tot_cc)
                _, l1a, l2a = root_lengths_power("a", am, bm, ai, bi)
                if not is_exact_int(row["n_curves_Omega"]) or abs(row["n_curves_Omega"] - nc1) > 10:
                    errs.append(f"frontB.b3.pt[{idx}].n_curves mismatch: {row['n_curves_Omega']} vs {nc1}")
                check_num_close(row["A_l1"], l1a, 1e-6, f"frontB.b3.pt[{idx}].A_l1", errs)
                check_num_close(row["A_l2"], l2a, 1e-6, f"frontB.b3.pt[{idx}].A_l2", errs)
                check_num_close(row["S_Omega"], s1, 1e-5, f"frontB.b3.pt[{idx}].S_Omega", errs)
                check_num_close(row["S_Omega_dual"], s2, 1e-5, f"frontB.b3.pt[{idx}].S_Omega_dual", errs)
                check_num_close(row["S_total"], tot, 1e-5, f"frontB.b3.pt[{idx}].S_total", errs)
                check_num_bound(row["S_total_err"], 0.0, 1e-6, f"frontB.b3.pt[{idx}].S_total_err", errs)
                tol_err = max(5e-12, 0.25 * err_tot_cc)
                check_num_close(row["S_total_err"], err_tot_cc, tol_err, f"frontB.b3.pt[{idx}].S_total_err_match", errs)
                if is_exact_num(row["S_total_err"]):
                    max_err_json = max(max_err_json, float(row["S_total_err"]))
                check_num_close(row["chiral_bias_S_Om_minus_dual"], s1 - s2, 1e-5, f"frontB.b3.pt[{idx}].bias", errs)
                comb_ref = [sp1[(1, 0)] + sp2[(1, 0)], sp1[(0, 1)] + sp2[(0, 1)], sp1[(1, 1)] + sp2[(1, 1)]]
                if lbl.startswith("Pure_cubic_"):
                    pure_cubic_third_cc = max(pure_cubic_third_cc, max(abs(v - 1.0 / 3.0) for v in comb_ref))
                parsed_3 = {}
                for key_k, ref_vec in (
                    ("Omega_3kinds", [sp1[(1, 0)], sp1[(0, 1)], sp1[(1, 1)]]),
                    ("Omega_dual_3kinds", [sp2[(1, 0)], sp2[(0, 1)], sp2[(1, 1)]]),
                    ("combined_3kinds", comb_ref),
                ):
                    arr = row[key_k]
                    if not isinstance(arr, list) or len(arr) != 3:
                        errs.append(f"frontB.b3.pt[{idx}].{key_k}: expected 3 floats")
                    else:
                        vals_ok = True
                        fvec = []
                        for j in range(3):
                            check_num_close(arr[j], ref_vec[j], 1e-5, f"frontB.b3.pt[{idx}].{key_k}[{j}]", errs)
                            if is_exact_num(arr[j]) and abs(float(arr[j])) < 1e6:
                                fvec.append(float(arr[j]))
                            else:
                                vals_ok = False
                        if vals_ok:
                            parsed_3[key_k] = fvec
                # Internal consistency checks on rounded 8-decimal sum/bias fields
                if is_exact_num(row["S_Omega"]) and is_exact_num(row["S_Omega_dual"]) and abs(float(row["S_Omega"])) < 1e6 and abs(float(row["S_Omega_dual"])) < 1e6:
                    s_om_j = float(row["S_Omega"])
                    s_omd_j = float(row["S_Omega_dual"])
                    check_num_close(row["S_total"], s_om_j + s_omd_j, 3e-8, f"frontB.b3.pt[{idx}].S_total_internal", errs)
                    check_num_close(row["chiral_bias_S_Om_minus_dual"], s_om_j - s_omd_j, 3e-8, f"frontB.b3.pt[{idx}].bias_internal", errs)
                    if is_exact_num(row["S_total"]) and abs(float(row["S_total"])) < 1e6:
                        check_num_close(row["S_total_err"], abs(float(row["S_total"]) - 1.0), 2e-8, f"frontB.b3.pt[{idx}].S_total_err_internal", errs)
                    if "Omega_3kinds" in parsed_3:
                        check_num_close(row["S_Omega"], sum(parsed_3["Omega_3kinds"]), 3e-8, f"frontB.b3.pt[{idx}].S_Omega_sum_internal", errs)
                    if "Omega_dual_3kinds" in parsed_3:
                        check_num_close(row["S_Omega_dual"], sum(parsed_3["Omega_dual_3kinds"]), 3e-8, f"frontB.b3.pt[{idx}].S_Omega_dual_sum_internal", errs)
                if "Omega_3kinds" in parsed_3 and "Omega_dual_3kinds" in parsed_3 and "combined_3kinds" in parsed_3:
                    for j in range(3):
                        check_num_close(
                            parsed_3["combined_3kinds"][j],
                            parsed_3["Omega_3kinds"][j] + parsed_3["Omega_dual_3kinds"][j],
                            3e-8,
                            f"frontB.b3.pt[{idx}].comb_internal[{j}]",
                            errs,
                        )
                if lbl == "Fuchsian_V0_sym":
                    ex_a = (3.0 - math.sqrt(5.0)) / 6.0
                    v0_bench_cc = max(abs(tm1["A"] - ex_a), abs(tm1["B"] - ex_a), abs(s1 - 0.5))
                    if abs(tm1["A"] - ex_a) > 1e-8 or abs(s1 - 0.5) > 1e-7:
                        errs.append("frontB.b3 disjoint V0 B2103 benchmark failed")
            check_num_close(pb3["max_dual_domain_sum_err"], max_err_cc, max(5e-12, 0.25 * max_err_cc), "frontB.b3.max_sum_err_cc", errs)
            check_num_close(pb3["max_dual_domain_sum_err"], max_err_json, 1e-12, "frontB.b3.max_sum_err_internal", errs)
            check_num_close(pb3["pure_cubic_ray_combined_third_max_err"], pure_cubic_third_cc, max(5e-12, 0.25 * pure_cubic_third_cc), "frontB.b3.cubic_third_cc", errs)
            if v0_bench_cc is not None:
                check_num_close(pb3["v0_fuchsian_b2103_benchmark_err"], v0_bench_cc, 5e-12, "frontB.b3.v0_bench_cc", errs)

    # Part B4: fresh-seed Mezzadri Haar check
    pb4 = data["part_b4_haar_diffs"]
    b4_keys = {
        "cubic_Hitchin_A_log_eig_U3",
        "cubic_Hitchin_A_sv_U3",
        "cubic_Hitchin_B_sv_U3",
        "cubic_Hitchin_cusp_N_sv_U3",
    }
    cc_haar = {}
    if check_closed_keys(pb4, b4_keys, "frontB.b4", errs):
        for k in b4_keys:
            check_num_bound(pb4[k], 0.0, 1e-12, f"frontB.b4.{k}", errs)
        if cubic_mixed is not None:
            rng_hb = np.random.default_rng(77122612)
            u3 = haar_u_mezzadri(rng_hb, 3)
            ac, bc = cubic_mixed
            acs = u3 @ ac.astype(complex) @ u3.conj().T
            nm = ac @ bc @ np.linalg.inv(ac) @ np.linalg.inv(bc) - np.eye(3)
            nms = u3 @ nm.astype(complex) @ u3.conj().T
            if np.max(np.abs(ac - acs)) <= 1e-3 or np.max(np.abs(nm - nms)) <= 1e-3:
                errs.append("frontB.b4 disjoint operator unexpectedly scalar")
            d_a = float(np.max(np.abs(np.linalg.svd(ac, compute_uv=False) - np.linalg.svd(acs, compute_uv=False))))
            d_n = float(np.max(np.abs(np.linalg.svd(nm, compute_uv=False) - np.linalg.svd(nms, compute_uv=False))))
            cc_haar["frontB_A_sv_U3"] = d_a
            cc_haar["frontB_N_sv_U3"] = d_n
            if d_a > 1e-12:
                errs.append("frontB.b4 disjoint Haar sv(A) diff > 1e-12")
            if d_n > 1e-12:
                errs.append("frontB.b4 disjoint Haar sv(N) diff > 1e-12")
    return cc_haar


# ==============================================================================
# DISJOINT FRONT C COUNTERCHECK (Pure-NumPy Chebyshev[0,2] + Analytic EM Tail)
# ==============================================================================

def build_cheb_cache(n_nodes=44, m_direct=240, p_max=12):
    j = np.arange(n_nodes)
    x = 1.0 + np.cos(math.pi * j / (n_nodes - 1))
    t_mat = np.cos(np.outer(j, j) * math.pi / (n_nodes - 1))
    t_inv = np.linalg.inv(t_mat)
    ns_odd = np.arange(1, m_direct + 1, 2, dtype=float)
    ns_even = np.arange(2, m_direct + 1, 2, dtype=float)
    y_odd = 1.0 / (ns_odd[:, None] + x[None, :])
    y_even = 1.0 / (ns_even[:, None] + x[None, :])
    ang_odd = np.arccos(y_odd - 1.0)
    ang_even = np.arccos(y_even - 1.0)
    cols = np.arange(n_nodes)[:, None, None]
    cos_odd = np.cos(cols * ang_odd[None, :, :])
    cos_even = np.cos(cols * ang_even[None, :, :])
    log_odd = np.log(ns_odd[:, None] + x[None, :])
    log_even = np.log(ns_even[:, None] + x[None, :])

    p_poly = np.zeros((n_nodes, p_max + 1), dtype=float)
    p_poly[0, 0] = 1.0
    if n_nodes > 1:
        p_poly[1, 0] = -1.0
        p_poly[1, 1] = 1.0
    for k in range(1, n_nodes - 1):
        p_poly[k + 1, 0] = -2.0 * p_poly[k, 0] - p_poly[k - 1, 0]
        for p in range(1, p_max + 1):
            p_poly[k + 1, p] = 2.0 * p_poly[k, p - 1] - 2.0 * p_poly[k, p] - p_poly[k - 1, p]

    q0 = m_direct // 2 + 1
    log_a_odd = np.log(2.0 * q0 - 1.0 + x)
    log_a_even = np.log(2.0 * q0 + x)
    m_even_2 = np.array([[-1.0, 0.0], [0.0, 1.0]], dtype=complex)
    m_odd_2 = np.array([[-0.5, -math.sqrt(3.0) / 2.0], [math.sqrt(3.0) / 2.0, -0.5]], dtype=complex)
    return {
        "n_nodes": n_nodes,
        "p_max": p_max,
        "t_inv": t_inv,
        "cos_odd": cos_odd,
        "cos_even": cos_even,
        "log_odd": log_odd,
        "log_even": log_even,
        "p_poly": p_poly,
        "log_a_odd": log_a_odd,
        "log_a_even": log_a_even,
        "m_even_2": m_even_2,
        "m_odd_2": m_odd_2,
    }


def eval_ops_cheb(s_c, cache):
    w_odd = np.exp(-2.0 * s_c * cache["log_odd"])
    w_even = np.exp(-2.0 * s_c * cache["log_even"])
    lo_raw = np.einsum("ij,kij->jk", w_odd, cache["cos_odd"])
    le_raw = np.einsum("ij,kij->jk", w_even, cache["cos_even"])

    n_nodes = cache["n_nodes"]
    p_max = cache["p_max"]
    for is_odd, log_a in ((True, cache["log_a_odd"]), (False, cache["log_a_even"])):
        sums_p = np.zeros((n_nodes, p_max + 1), dtype=complex)
        for p in range(p_max + 1):
            a = 2.0 * s_c + p
            t_int = 0.5 * np.exp((1.0 - a) * log_a) / (a - 1.0)
            t_0 = 0.5 * np.exp(-a * log_a)
            t_1 = (a / 6.0) * np.exp(-(a + 1.0) * log_a)
            p3 = a * (a + 1.0) * (a + 2.0)
            t_3 = -(p3 / 90.0) * np.exp(-(a + 3.0) * log_a)
            p5 = p3 * (a + 3.0) * (a + 4.0)
            t_5 = (p5 / 945.0) * np.exp(-(a + 5.0) * log_a)
            p7 = p5 * (a + 5.0) * (a + 6.0)
            t_7 = -(p7 / 9450.0) * np.exp(-(a + 7.0) * log_a)
            sums_p[:, p] = t_int + t_0 + t_1 + t_3 + t_5 + t_7
        tail = sums_p @ cache["p_poly"].T
        if is_odd:
            lo_raw = lo_raw + tail
        else:
            le_raw = le_raw + tail

    lo = lo_raw @ cache["t_inv"]
    le = le_raw @ cache["t_inv"]
    t1 = lo + le
    t2 = np.kron(cache["m_odd_2"], lo) + np.kron(cache["m_even_2"], le)
    ts = lo - le
    return t1, t2, ts


def eval_dets_cheb(s_c, cache):
    t1, t2, ts = eval_ops_cheb(s_c, cache)
    i1 = np.eye(t1.shape[0], dtype=complex)
    i2 = np.eye(t2.shape[0], dtype=complex)
    return {
        "V1_m": complex(np.linalg.det(i1 - t1)),
        "V1_p": complex(np.linalg.det(i1 + t1)),
        "V2_m": complex(np.linalg.det(i2 - t2)),
        "V2_p": complex(np.linalg.det(i2 + t2)),
        "Vs_m": complex(np.linalg.det(i1 - ts)),
        "Vs_p": complex(np.linalg.det(i1 + ts)),
    }


def polish_secant_cheb(key, s_guess, cache):
    s0 = s_guess - 0.004j
    s1 = s_guess + 0.004j
    f0 = eval_dets_cheb(s0, cache)[key]
    f1 = eval_dets_cheb(s1, cache)[key]
    for _ in range(16):
        if abs(f1) < 1e-12 and abs(s1 - s0) < 1e-12:
            return s1, f1
        if abs(f1 - f0) < 1e-30:
            break
        s2 = s1 - f1 * (s1 - s0) / (f1 - f0)
        if not (0.05 <= s2.real <= 5.0 and 0.05 <= abs(s2.imag) <= 30.0):
            break
        s0, f0 = s1, f1
        s1, f1 = s2, eval_dets_cheb(s2, cache)[key]
    return s1, f1


def zeta_euler_maclaurin(s_c, n_dir=120):
    # Pure-NumPy Euler-Maclaurin evaluation of Riemann zeta(s) on critical strip (ZERO mpmath)
    ns = np.arange(1, n_dir, dtype=float)
    acc = np.sum(np.exp(-s_c * np.log(ns)))
    log_n = math.log(float(n_dir))
    n_pow = cmath.exp(-s_c * log_n)
    t_int = cmath.exp((1.0 - s_c) * log_n) / (s_c - 1.0)
    t_0 = 0.5 * n_pow
    inv_n = 1.0 / float(n_dir)
    inv_n2 = inv_n * inv_n
    t_1 = (s_c / 12.0) * n_pow * inv_n
    p3 = s_c * (s_c + 1.0) * (s_c + 2.0)
    t_3 = -(p3 / 720.0) * n_pow * inv_n * inv_n2
    p5 = p3 * (s_c + 3.0) * (s_c + 4.0)
    t_5 = (p5 / 30240.0) * n_pow * inv_n * (inv_n2 ** 2)
    p7 = p5 * (s_c + 5.0) * (s_c + 6.0)
    t_7 = -(p7 / 1209600.0) * n_pow * inv_n * (inv_n2 ** 3)
    return complex(acc + t_int + t_0 + t_1 + t_3 + t_5 + t_7)


def compute_riemann_rho1_half():
    # Independently locate the first nontrivial zero rho_1 = 1/2 + i t_1 of zeta(s) via secant method
    s0 = 0.5 + 14.13j
    s1 = 0.5 + 14.14j
    f0 = zeta_euler_maclaurin(s0)
    f1 = zeta_euler_maclaurin(s1)
    for _ in range(18):
        if abs(f1) < 1e-13 and abs(s1 - s0) < 1e-14:
            break
        s2 = s1 - f1 * (s1 - s0) / (f1 - f0)
        s0, f0 = s1, f1
        s1, f1 = s2, zeta_euler_maclaurin(s2)
    return s1.imag / 2.0


def safe_sector_ts(zsec_obj, key):
    if not isinstance(zsec_obj, dict):
        return []
    zl = zsec_obj.get(key)
    if not isinstance(zl, list):
        return []
    out = []
    for item in zl:
        if isinstance(item, dict) and is_exact_num(item.get("s_im")):
            tv = float(item["s_im"])
            if 0.1 <= tv <= 10.0:
                out.append(tv)
    return out


def check_frontC(errs):
    data, err = load_json_safe(JSON_C)
    if err:
        errs.append(err)
        return
    scan_no_bools(data, "frontC", errs)
    top_keys = {
        "front",
        "part_c1_literature_benchmarks",
        "part_c2_c3_critical_line_and_winding",
        "part_c4_haar_diffs",
        "score",
    }
    if not check_closed_keys(data, top_keys, "frontC", errs):
        return
    if data["score"] != "0 of 19":
        errs.append(f"frontC.score != '0 of 19': {data['score']!r}")
    if not isinstance(data["front"], str) or not data["front"].strip():
        errs.append("frontC.front empty")

    cache = build_cheb_cache(n_nodes=44, m_direct=240, p_max=12)
    maass_ref = [
        ("PSL2Z_odd_1", "V1_p", 9.533695261353557),
        ("PSL2Z_odd_2", "V1_p", 12.1730083246796),
        ("PSL2Z_even_1", "V1_m", 13.779751351891),
    ]
    riemann_half = compute_riemann_rho1_half()

    # Part C1: Literature Benchmark Gate
    pc1 = data["part_c1_literature_benchmarks"]
    if check_closed_keys(pc1, {"taylor_basis_N", "psl2z_maass_benchmarks", "riemann_rho1_half_in_V1_m"}, "frontC.c1", errs):
        check_int_eq(pc1["taylor_basis_N"], 44, "frontC.c1.N", errs)
        brows = pc1["psl2z_maass_benchmarks"]
        if not isinstance(brows, list) or len(brows) != 3:
            errs.append("frontC.c1.maass: expected 3 rows")
        else:
            bkeys = {"label", "sector_det", "t_published", "s_re", "s_im", "t_abs_err", "re_minus_half_abs", "det_abs"}
            for idx, (lbl, sec, tref) in enumerate(maass_ref):
                row = brows[idx]
                if not check_closed_keys(row, bkeys, f"frontC.c1.maass[{idx}]", errs):
                    continue
                if row["label"] != lbl or row["sector_det"] != sec:
                    errs.append(f"frontC.c1.maass[{idx}]: wrong label/sector")
                check_num_close(row["t_published"], tref, 1e-11, f"frontC.c1.maass[{idx}].t_pub", errs)
                sr, fr = polish_secant_cheb(sec, 0.5 + 1j * tref, cache)
                if abs(sr.real - 0.5) > 1e-9 or abs(sr.imag - tref) > 1e-9 or abs(fr) > 1e-9:
                    errs.append(f"frontC.c1 disjoint Cheb Maass bench {lbl} failed")
                check_num_close(row["s_re"], sr.real, 1e-7, f"frontC.c1.maass[{idx}].s_re", errs)
                check_num_close(row["s_im"], sr.imag, 1e-7, f"frontC.c1.maass[{idx}].s_im", errs)
                check_num_bound(row["t_abs_err"], 0.0, 1e-7, f"frontC.c1.maass[{idx}].t_err", errs)
                check_num_bound(row["re_minus_half_abs"], 0.0, 1e-7, f"frontC.c1.maass[{idx}].re_err", errs)
                check_num_bound(row["det_abs"], 0.0, 1e-7, f"frontC.c1.maass[{idx}].det_abs", errs)
                if is_exact_num(row["s_im"]) and is_exact_num(row["t_published"]) and abs(float(row["s_im"])) < 1e6 and abs(float(row["t_published"])) < 1e6:
                    check_num_close(row["t_abs_err"], abs(float(row["s_im"]) - float(row["t_published"])), 2e-10, f"frontC.c1.maass[{idx}].t_err_internal", errs)
                if is_exact_num(row["s_re"]) and abs(float(row["s_re"])) < 1e6:
                    check_num_close(row["re_minus_half_abs"], abs(float(row["s_re"]) - 0.5), 2e-10, f"frontC.c1.maass[{idx}].re_err_internal", errs)

        rz = pc1["riemann_rho1_half_in_V1_m"]
        if check_closed_keys(rz, {"s_re", "s_im", "abs_err_from_rho1_half", "det_abs"}, "frontC.c1.riemann", errs):
            sr, fr = polish_secant_cheb("V1_m", 0.25 + 1j * riemann_half, cache)
            if abs(sr - (0.25 + 1j * riemann_half)) > 1e-8 or abs(fr) > 1e-8:
                errs.append("frontC.c1 disjoint Cheb Riemann rho_1/2 failed")
            check_num_close(rz["s_re"], sr.real, 1e-7, "frontC.c1.riemann.s_re", errs)
            check_num_close(rz["s_im"], sr.imag, 1e-7, "frontC.c1.riemann.s_im", errs)
            check_num_bound(rz["abs_err_from_rho1_half"], 0.0, 1e-11, "frontC.c1.riemann.err", errs)
            check_num_bound(rz["det_abs"], 0.0, 1e-7, "frontC.c1.riemann.det_abs", errs)
            if is_exact_num(rz["s_re"]) and is_exact_num(rz["s_im"]) and abs(float(rz["s_re"])) < 1e6 and abs(float(rz["s_im"])) < 1e6:
                check_num_close(
                    rz["abs_err_from_rho1_half"],
                    abs(complex(float(rz["s_re"]), float(rz["s_im"])) - (0.25 + 1j * riemann_half)),
                    2e-10,
                    "frontC.c1.riemann.err_internal",
                    errs,
                )

    # Part C2-C3: Disjoint Chebyshev Cauchy winding numbers + all 13 strip zeros + V2/V1 oldform cancellations
    pc23 = data["part_c2_c3_critical_line_and_winding"]
    c23_keys = {
        "strip_rectangle",
        "cauchy_winding_counts",
        "all_strip_zeros_strictly_on_critical_line",
        "total_strip_zeros_across_all_6_dets",
        "zeros_in_strip_by_sector",
        "v2_over_v1_oldform_cancellation",
        "ground_state_summary",
    }
    v2_ground_t = None
    if check_closed_keys(pc23, c23_keys, "frontC.c23", errs):
        rect = pc23["strip_rectangle"]
        if check_closed_keys(rect, {"re_lo", "re_hi", "im_lo", "im_hi"}, "frontC.c23.rect", errs):
            check_num_close(rect["re_lo"], 0.35, 1e-12, "frontC.c23.re_lo", errs)
            check_num_close(rect["re_hi"], 1.05, 1e-12, "frontC.c23.re_hi", errs)
            check_num_close(rect["im_lo"], 0.1, 1e-12, "frontC.c23.im_lo", errs)
            check_num_close(rect["im_hi"], 10.0, 1e-12, "frontC.c23.im_hi", errs)

        keys6 = ("V1_m", "V1_p", "V2_m", "V2_p", "Vs_m", "Vs_p")
        # Independent Chebyshev Cauchy argument-principle contour integral
        n_side = 48
        re_lo, re_hi, im_lo, im_hi = 0.35, 1.05, 0.1, 10.0
        contour = []
        contour.extend([complex(re_lo + (re_hi - re_lo) * i / n_side, im_lo) for i in range(n_side)])
        contour.extend([complex(re_hi, im_lo + (im_hi - im_lo) * i / n_side) for i in range(n_side)])
        contour.extend([complex(re_hi - (re_hi - re_lo) * i / n_side, im_hi) for i in range(n_side)])
        contour.extend([complex(re_lo, im_hi - (im_hi - im_lo) * i / n_side) for i in range(n_side)])
        vals_c = {k: [] for k in keys6}
        for p in contour:
            ds = eval_dets_cheb(p, cache)
            for k in keys6:
                vals_c[k].append(ds[k])

        cw = pc23["cauchy_winding_counts"]
        zsec = pc23["zeros_in_strip_by_sector"]
        tot_w = 0
        if check_closed_keys(cw, set(keys6), "frontC.c23.winding", errs) and check_closed_keys(zsec, set(keys6), "frontC.c23.zeros", errs):
            w_keys = {"winding_raw", "winding_int", "critical_line_zeros_found", "off_line_zeros_in_strip"}
            z_keys = {"s_re", "s_im", "laplacian_lambda", "re_minus_half_abs", "det_abs"}
            for k in keys6:
                vs = vals_c[k]
                w_cheb = sum(cmath.phase(vs[(i + 1) % len(vs)] / vs[i]) for i in range(len(vs))) / (2.0 * math.pi)
                w_int = int(round(w_cheb))
                if abs(w_cheb - w_int) > 1e-4:
                    errs.append(f"frontC.c23 disjoint Cheb winding {k} non-integer: {w_cheb}")
                tot_w += w_int
                if check_closed_keys(cw[k], w_keys, f"frontC.c23.w.{k}", errs):
                    check_num_close(cw[k]["winding_raw"], float(w_int), 1e-4, f"frontC.c23.w.{k}.raw", errs)
                    check_int_eq(cw[k]["winding_int"], w_int, f"frontC.c23.w.{k}.int", errs)
                    check_int_eq(cw[k]["critical_line_zeros_found"], w_int, f"frontC.c23.w.{k}.found", errs)
                    check_int_eq(cw[k]["off_line_zeros_in_strip"], 0, f"frontC.c23.w.{k}.offline", errs)
                zlist = zsec[k]
                if not isinstance(zlist, list) or len(zlist) != w_int:
                    errs.append(f"frontC.c23.zeros.{k}: expected {w_int} zeros, got {len(zlist) if isinstance(zlist, list) else 'non-list'}")
                else:
                    prev_t = 0.0
                    for zi, zrec in enumerate(zlist):
                        if not check_closed_keys(zrec, z_keys, f"frontC.c23.z.{k}[{zi}]", errs):
                            continue
                        if not (is_exact_num(zrec["s_re"]) and is_exact_num(zrec["s_im"])):
                            errs.append(f"frontC.c23.z.{k}[{zi}]: non-numeric coords")
                            continue
                        s_re_v = float(zrec["s_re"])
                        s_im_v = float(zrec["s_im"])
                        if not (re_lo <= s_re_v <= re_hi and im_lo <= s_im_v <= im_hi):
                            errs.append(f"frontC.c23.z.{k}[{zi}]: coords ({s_re_v}, {s_im_v}) outside strip rectangle")
                            continue
                        if s_im_v <= prev_t + 1e-3:
                            errs.append(f"frontC.c23.z.{k}[{zi}]: not strictly sorted / duplicate")
                        prev_t = max(prev_t, s_im_v)
                        s_rep = complex(s_re_v, s_im_v)
                        sr, fr = polish_secant_cheb(k, s_rep, cache)
                        if abs(sr.real - 0.5) > 1e-8 or abs(fr) > 1e-8:
                            errs.append(f"frontC.c23.z.{k}[{zi}]: Cheb root not on critical line")
                        check_num_close(zrec["s_re"], sr.real, 1e-7, f"frontC.c23.z.{k}[{zi}].s_re", errs)
                        check_num_close(zrec["s_im"], sr.imag, 1e-7, f"frontC.c23.z.{k}[{zi}].s_im", errs)
                        check_num_close(zrec["laplacian_lambda"], 0.25 + sr.imag * sr.imag, 1e-5, f"frontC.c23.z.{k}[{zi}].lam", errs)
                        check_num_close(zrec["laplacian_lambda"], 0.25 + s_im_v * s_im_v, 3e-8, f"frontC.c23.z.{k}[{zi}].lam_internal", errs)
                        check_num_bound(zrec["re_minus_half_abs"], 0.0, 1e-7, f"frontC.c23.z.{k}[{zi}].re_err", errs)
                        check_num_close(zrec["re_minus_half_abs"], abs(s_re_v - 0.5), 2e-10, f"frontC.c23.z.{k}[{zi}].re_err_internal", errs)
                        check_num_bound(zrec["det_abs"], 0.0, 1e-7, f"frontC.c23.z.{k}[{zi}].det_abs", errs)

        check_int_eq(pc23["all_strip_zeros_strictly_on_critical_line"], 1, "frontC.c23.all_on_line", errs)
        check_int_eq(pc23["total_strip_zeros_across_all_6_dets"], tot_w, "frontC.c23.total_zeros", errs)

        # V_2 / V_1 oldform cancellation recomputation (using high-order N=60 Chebyshev for t up to 13.78)
        cache_hi = build_cheb_cache(n_nodes=60, m_direct=360, p_max=14)
        ofc = pc23["v2_over_v1_oldform_cancellation"]
        of_specs = [
            ("Riemann_rho1_half", 0.25 + 1j * riemann_half, "V2_m", "V1_m"),
            ("PSL2Z_odd_1", 0.5 + 1j * maass_ref[0][2], "V2_p", "V1_p"),
            ("PSL2Z_even_1", 0.5 + 1j * maass_ref[2][2], "V2_m", "V1_m"),
        ]
        if not isinstance(ofc, list) or len(ofc) != 3:
            errs.append("frontC.c23.oldform: expected 3 rows")
        else:
            ofkeys = {"label", "ratio_at_eps1e5", "ratio_at_eps2e5", "rel_stability", "simple_cancellation_confirmed"}
            for idx, (lbl, s_pt, k2, k1) in enumerate(of_specs):
                row = ofc[idx]
                if not check_closed_keys(row, ofkeys, f"frontC.c23.of[{idx}]", errs):
                    continue
                if row["label"] != lbl:
                    errs.append(f"frontC.c23.of[{idx}].label mismatch")
                da = eval_dets_cheb(s_pt + 1e-5, cache_hi)
                db = eval_dets_cheb(s_pt + 2e-5, cache_hi)
                ra = abs(da[k2] / da[k1])
                rb = abs(db[k2] / db[k1])
                rel = abs(ra - rb) / ra
                check_num_close(row["ratio_at_eps1e5"], ra, 1e-4, f"frontC.c23.of[{idx}].ra", errs)
                check_num_close(row["ratio_at_eps2e5"], rb, 1e-4, f"frontC.c23.of[{idx}].rb", errs)
                check_num_bound(row["rel_stability"], 0.0, 1e-3, f"frontC.c23.of[{idx}].rel", errs)
                check_num_close(row["rel_stability"], rel, 1e-5, f"frontC.c23.of[{idx}].rel_match", errs)
                if is_exact_num(row["ratio_at_eps1e5"]) and is_exact_num(row["ratio_at_eps2e5"]):
                    ra_j = float(row["ratio_at_eps1e5"])
                    rb_j = float(row["ratio_at_eps2e5"])
                    if 0.0 < ra_j < 1e6 and abs(rb_j) < 1e6:
                        check_num_close(row["rel_stability"], abs(ra_j - rb_j) / ra_j, 5e-8, f"frontC.c23.of[{idx}].rel_internal", errs)
                check_int_eq(row["simple_cancellation_confirmed"], 1, f"frontC.c23.of[{idx}].ok", errs)

        # Ground state summary
        gs = pc23["ground_state_summary"]
        gs_keys = {
            "V1_odd_ground_t",
            "V2_new_odd_ground_t",
            "V2_new_even_ground_t",
            "Vsgn_odd_ground_t",
            "Vsgn_even_ground_t",
            "V2_new_ground_states_below_PSL2Z",
            "n_V2_new_odd_zeros_below_10",
            "n_V2_new_even_zeros_below_10",
        }
        if check_closed_keys(gs, gs_keys, "frontC.c23.ground", errs):
            v1p_ts = safe_sector_ts(zsec, "V1_p")
            v1m_ts = safe_sector_ts(zsec, "V1_m")
            v2p_new = [t_val for t_val in safe_sector_ts(zsec, "V2_p") if all(abs(t_val - t1) > 1e-3 for t1 in v1p_ts)]
            v2m_new = [t_val for t_val in safe_sector_ts(zsec, "V2_m") if all(abs(t_val - t1) > 1e-3 for t1 in v1m_ts)]
            vsp_ts = safe_sector_ts(zsec, "Vs_p")
            vsm_ts = safe_sector_ts(zsec, "Vs_m")
            if v1p_ts and v2p_new and v2m_new and vsp_ts and vsm_ts:
                check_num_close(gs["V1_odd_ground_t"], v1p_ts[0], 1e-12, "frontC.c23.gs.v1p", errs)
                check_num_close(gs["V2_new_odd_ground_t"], v2p_new[0], 1e-12, "frontC.c23.gs.v2p", errs)
                check_num_close(gs["V2_new_even_ground_t"], v2m_new[0], 1e-12, "frontC.c23.gs.v2m", errs)
                check_num_close(gs["Vsgn_odd_ground_t"], vsp_ts[0], 1e-12, "frontC.c23.gs.vsp", errs)
                check_num_close(gs["Vsgn_even_ground_t"], vsm_ts[0], 1e-12, "frontC.c23.gs.vsm", errs)
                check_int_eq(gs["V2_new_ground_states_below_PSL2Z"], 1, "frontC.c23.gs.below", errs)
                check_int_eq(gs["n_V2_new_odd_zeros_below_10"], len(v2p_new), "frontC.c23.gs.n_v2p", errs)
                check_int_eq(gs["n_V2_new_even_zeros_below_10"], len(v2m_new), "frontC.c23.gs.n_v2m", errs)
                v2_ground_t = float(v2p_new[0])
            else:
                errs.append("frontC.c23.ground: missing sector ground states")

    # Part C4: fresh-seed Mezzadri Haar check on Chebyshev T1, T2, Tsgn
    pc4 = data["part_c4_haar_diffs"]
    c4_keys = {"T1_crit_U36", "T2_crit_U72", "Tsgn_crit_U36"}
    cc_haar = {}
    if check_closed_keys(pc4, c4_keys, "frontC.c4", errs):
        for k in c4_keys:
            check_num_bound(pc4[k], 0.0, 1e-12, f"frontC.c4.{k}", errs)
        if v2_ground_t is not None and 0.1 < v2_ground_t < 10.0:
            rng_hc = np.random.default_rng(77122621)
            t1, t2, ts = eval_ops_cheb(0.5 + 1j * v2_ground_t, cache)
            for lbl, m in (("T1_cheb", t1), ("T2_cheb", t2), ("Tsgn_cheb", ts)):
                n = m.shape[0]
                u = haar_u_mezzadri(rng_hc, n)
                ms = u @ m @ u.conj().T
                if np.max(np.abs(m - ms)) <= 1e-3:
                    errs.append(f"frontC.c4 disjoint {lbl} unexpectedly scalar")
                d_sv = float(np.max(np.abs(np.linalg.svd(m, compute_uv=False) - np.linalg.svd(ms, compute_uv=False))))
                i_n = np.eye(n, dtype=complex)
                d_det = float(abs(np.linalg.det(i_n + m) - np.linalg.det(i_n + ms)))
                d_max = max(d_sv, d_det)
                cc_haar[f"frontC_{lbl}_U{n}"] = d_max
                if d_max > 1e-12:
                    errs.append(f"frontC.c4 disjoint Haar {lbl} diff > 1e-12 ({d_max:.2e})")
    return cc_haar


def main():
    errs = []
    ha = check_frontA(errs) or {}
    hb = check_frontB(errs) or {}
    hc = check_frontC(errs) or {}
    haar_all = {}
    haar_all.update(ha)
    haar_all.update(hb)
    haar_all.update(hc)
    report = {
        "countercheck_haar_diffs": haar_all,
        "discrepancy_count": len(errs),
        "discrepancies": errs,
        "score": "0 of 19",
    }
    text = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if len(errs) == 0:
        OUT_JSON.write_text(text, encoding="utf-8")
    print(text, end="")
    sys.exit(0 if len(errs) == 0 else 1)


if __name__ == "__main__":
    main()
