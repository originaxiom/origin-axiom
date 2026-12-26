#!/usr/bin/env python3
r"""
Disjoint Zero-Trust Countercheck (M71 Suite — Fronts 1, 2, 3).

ZERO shared imports with producers; ZERO SymPy imports; ZERO mpmath imports.
Uses independent algorithms across all three fronts:
- Front 1: Bitmask integer word enumeration (no itertools.product), exact Python-int SL(3, Z) +
  50 fresh-seed complex M_3(C) numerical checks of all 4 Procesi-Sibirskii degree-6/7 identities,
  disjoint Cayley-transform & block-symplectic generators for classical matrix groups, independent
  SL/SU {L, P}-covariance & 17-run odd-swap check, and fresh-seed Mezzadri Haar U(3) check.
- Front 2: Hyperbolic cosh/acosh Markoff BFS & complex acosh Bowditch sums (disjoint from producer
  algebraic sqrt formulas), completely disjoint Chebyshev-on-[0, 2] Gauss-Lobatto + Euler-Maclaurin
  Mayer transfer operator (zero Taylor disk, zero mpmath, zero Hurwitz zeta), disjoint 50,000-term
  periodic-orbit trace sum, and fresh-seed Mezzadri Haar checks on T1, T2, Tsgn.
- Front 3: Pure NumPy float64 structure-constant tensors for all 5 Kac-Shchepochkina exceptions
  {E(1,6), E(3,6), E(3,8), E(4,4), E(5,10)}, direct tensor super-Jacobi (< 1e-13), NumPy SVD ranks
  & kernels of g_{0,even} on even translations, NumPy SVD Cartan-Tanaka prolongations g_1 (18, 18, 40),
  direct SVD-basis Cartan weights for E(3,6)/E(3,8), and fresh-seed Mezzadri Haar U(18) checks.
- Strict schema validation: closed key sets on every dict, 0 JSON bools anywhere, strict exact-int
  vs finite-float separation, and 0 unhandled exceptions / 0 stderr bytes on hostile JSON mutations.
"""

import cmath
from collections import Counter
import json
import math
import pathlib
import sys
import numpy as np
from scipy.optimize import brentq

BASE_DIR = pathlib.Path(__file__).resolve().parent
F1_JSON = BASE_DIR / "front1_results.json"
F2_JSON = BASE_DIR / "front2_results.json"
F3_JSON = BASE_DIR / "front3_results.json"
OUT_JSON = BASE_DIR / "m71_countercheck_results.json"
GKW_REF = -0.3036630028987326586


def haar_u_mezzadri(rng, n):
    z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(2.0)
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    ph = d / np.abs(d)
    return q * ph[None, :]


# ---------------------------------------------------------------------------
# Strict defensive validators (zero unhandled exceptions on hostile mutations)
# ---------------------------------------------------------------------------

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


def check_no_bools(obj, path, errs):
    if isinstance(obj, bool):
        errs.append(f"{path}: JSON bool prohibited ({obj!r})")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            check_no_bools(v, f"{path}.{k}", errs)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            check_no_bools(v, f"{path}[{i}]", errs)


def check_dict_keys(obj, expected_keys, path, errs):
    if not isinstance(obj, dict):
        errs.append(f"{path}: expected dict, got {type(obj).__name__}")
        return False
    got = set(obj.keys())
    exp = set(expected_keys)
    if got != exp:
        missing = sorted(exp - got)
        extra = sorted(got - exp)
        errs.append(f"{path}: key mismatch missing={missing} extra={extra}")
        return False
    return True


def check_int(d, k, expected, path, errs):
    v = d.get(k)
    if not is_exact_int(v) or v != expected:
        errs.append(f"{path}.{k}: expected exact int {expected!r}, got {v!r} ({type(v).__name__})")


def check_str(d, k, expected, path, errs):
    v = d.get(k)
    if not isinstance(v, str) or v != expected:
        errs.append(f"{path}.{k}: expected str {expected!r}, got {v!r}")


def check_float_close(d, k, expected, tol, path, errs):
    v = d.get(k)
    if not is_exact_num(v) or abs(float(v) - float(expected)) > tol:
        errs.append(f"{path}.{k}: expected {expected} +/- {tol}, got {v!r}")


def check_float_bound(d, k, hi, path, errs):
    v = d.get(k)
    if not is_exact_num(v) or float(v) < 0.0 or float(v) > hi:
        errs.append(f"{path}.{k}: expected finite float in [0, {hi}], got {v!r}")


def check_int_list(d, k, expected, path, errs):
    v = d.get(k)
    if not isinstance(v, list) or len(v) != len(expected):
        errs.append(f"{path}.{k}: expected int list len {len(expected)}, got {v!r}")
        return
    for i, (gv, ev) in enumerate(zip(v, expected)):
        if not is_exact_int(gv) or gv != ev:
            errs.append(f"{path}.{k}[{i}]: expected exact int {ev}, got {gv!r}")


def check_str_list(d, k, expected, path, errs):
    v = d.get(k)
    if not isinstance(v, list) or len(v) != len(expected):
        errs.append(f"{path}.{k}: expected str list len {len(expected)}, got {v!r}")
        return
    for i, (gv, ev) in enumerate(zip(v, expected)):
        if not isinstance(gv, str) or gv != ev:
            errs.append(f"{path}.{k}[{i}]: expected str {ev!r}, got {gv!r}")


def load_json_safe(path, label, errs):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        errs.append(f"{label}: failed to load JSON ({type(exc).__name__})")
        return None
    if not isinstance(data, dict):
        errs.append(f"{label}: root must be dict, got {type(data).__name__}")
        return None
    check_no_bools(data, label, errs)
    return data


# ---------------------------------------------------------------------------
# Front 1 Disjoint Recomputation (bitmask rings, exact Z & 50 C tests, Cayley)
# ---------------------------------------------------------------------------

def mask_to_word(mask, n):
    return "".join("b" if ((mask >> (n - 1 - i)) & 1) else "a" for i in range(n))


def rot_min_mask(mask, n):
    full = (1 << n) - 1
    best = mask
    cur = mask
    for _ in range(n - 1):
        cur = ((cur << 1) & full) | (cur >> (n - 1))
        if cur < best:
            best = cur
    return best


def rev_mask(mask, n):
    out = 0
    for i in range(n):
        if (mask >> i) & 1:
            out |= 1 << (n - 1 - i)
    return out


def is_prim_mask(mask, n):
    for d in range(1, n):
        if n % d == 0:
            pat = mask & ((1 << d) - 1)
            rebuilt = 0
            for _ in range(n // d):
                rebuilt = (rebuilt << d) | pat
            if rebuilt == mask:
                return False
    return True


def eval_mat_word(word, a_mat, b_mat):
    out = np.eye(a_mat.shape[0], dtype=a_mat.dtype)
    for ch in word:
        out = out @ (a_mat if ch == "a" else b_mat)
    return out


def mat3_mul_int(x, y):
    return [[sum(x[i][k] * y[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def mat3_sub_int(x, y):
    return [[x[i][j] - y[i][j] for j in range(3)] for i in range(3)]


def mat3_det_int(m):
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def mat3_tr_int(m):
    return m[0][0] + m[1][1] + m[2][2]


def eval_word_int3(word, a_mat, b_mat):
    cur = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    for ch in word:
        cur = mat3_mul_int(cur, a_mat if ch == "a" else b_mat)
    return cur


def disjoint_pair(rng, dim, fam):
    """Disjoint matrix generators using Cayley transforms for SO/SU and block symplectic factors."""
    if fam == "GL_C":
        return (
            rng.uniform(-2.0, 2.0, size=(dim, dim)) + 1j * rng.uniform(-2.0, 2.0, size=(dim, dim)),
            rng.uniform(-2.0, 2.0, size=(dim, dim)) + 1j * rng.uniform(-2.0, 2.0, size=(dim, dim)),
        )
    if fam == "SL_R":
        out = []
        for _ in range(2):
            m = rng.uniform(-2.0, 2.0, size=(dim, dim))
            if np.linalg.det(m) < 0:
                m[:, 0] *= -1.0
            m /= abs(np.linalg.det(m)) ** (1.0 / dim)
            out.append(m)
        return out[0], out[1]
    if fam == "SL_C":
        out = []
        for _ in range(2):
            m = rng.uniform(-2.0, 2.0, size=(dim, dim)) + 1j * rng.uniform(-2.0, 2.0, size=(dim, dim))
            m /= np.linalg.det(m) ** (1.0 / dim)
            out.append(m)
        return out[0], out[1]
    if fam == "Herm_C":
        out = []
        for _ in range(2):
            x = rng.uniform(-2.0, 2.0, size=(dim, dim)) + 1j * rng.uniform(-2.0, 2.0, size=(dim, dim))
            out.append(x + x.conj().T)
        return out[0], out[1]
    if fam == "SU_n":
        # Cayley transform U = (I + i H)(I - i H)^{-1} of traceless Hermitian H, then normalize det=1
        out = []
        eye_d = np.eye(dim, dtype=complex)
        for _ in range(2):
            x = rng.uniform(-1.0, 1.0, size=(dim, dim)) + 1j * rng.uniform(-1.0, 1.0, size=(dim, dim))
            h = 0.5 * (x + x.conj().T)
            h -= (np.trace(h) / dim) * eye_d
            u = (eye_d + 1j * h) @ np.linalg.inv(eye_d - 1j * h)
            u /= np.linalg.det(u) ** (1.0 / dim)
            out.append(u)
        return out[0], out[1]
    if fam == "SO_R":
        # Cayley transform O = (I - K)(I + K)^{-1} of real skew-symmetric K (exact det=+1!)
        out = []
        eye_d = np.eye(dim, dtype=float)
        for _ in range(2):
            x = rng.uniform(-1.0, 1.0, size=(dim, dim))
            k = 0.5 * (x - x.T)
            o = (eye_d - k) @ np.linalg.inv(eye_d + k)
            out.append(o)
        return out[0], out[1]
    if fam == "Sp_C":
        # Exact symplectic product [[I, S1], [0, I]] @ [[I, 0], [S2, I]] @ [[I, S3], [0, I]]
        m = dim // 2
        eye_m = np.eye(m, dtype=complex)
        z_m = np.zeros((m, m), dtype=complex)
        j_mat = np.block([[z_m, eye_m], [-eye_m, z_m]])
        out = []
        for _ in range(2):
            mats = []
            for _ in range(3):
                r = rng.uniform(-0.8, 0.8, size=(m, m)) + 1j * rng.uniform(-0.8, 0.8, size=(m, m))
                mats.append(0.5 * (r + r.T))
            u1 = np.block([[eye_m, mats[0]], [z_m, eye_m]])
            l1 = np.block([[eye_m, z_m], [mats[1], eye_m]])
            u2 = np.block([[eye_m, mats[2]], [z_m, eye_m]])
            g = u1 @ l1 @ u2
            assert np.max(np.abs(g.T @ j_mat @ g - j_mat)) < 1e-12
            out.append(g)
        return out[0], out[1]
    raise ValueError(fam)


def check_front1(p1, errs):
    root_keys = [
        "front",
        "part_1a_ring_and_seed_census",
        "part_1b_symbolic_and_dimension_thresholds",
        "part_1c_lp_covariance_and_17_runs",
        "part_1d_haar_diffs",
        "score",
    ]
    if not check_dict_keys(p1, root_keys, "front1", errs):
        return {}
    check_str(p1, "score", "0 of 19", "front1", errs)
    if not isinstance(p1.get("front"), str) or not p1["front"]:
        errs.append("front1.front: expected non-empty str")

    # 1A: Disjoint bitmask enumeration for n=1..12
    p1a = p1["part_1a_ring_and_seed_census"]
    k1a = [
        "max_length", "total_primitive_rings", "total_palindromic_rings", "total_chiral_pairs",
        "total_seeds", "total_chiral_seed_pairs", "minimal_chiral_length", "minimal_chiral_pair",
        "minimal_chiral_homology_mod2", "by_length",
    ]
    chiral_by_len = {}
    if check_dict_keys(p1a, k1a, "front1.1a", errs):
        by_len_exp = []
        t_prim = t_pal = t_cp = t_sd = t_csp = 0
        for n in range(1, 13):
            prims = []
            seen = set()
            for m in range(1 << n):
                if not is_prim_mask(m, n):
                    continue
                cm = rot_min_mask(m, n)
                if cm not in seen:
                    seen.add(cm)
                    prims.append(cm)
            pals = [cm for cm in prims if rot_min_mask(rev_mask(cm, n), n) == cm]
            chirs = [cm for cm in prims if rot_min_mask(rev_mask(cm, n), n) != cm]
            chiral_by_len[n] = [mask_to_word(cm, n) for cm in chirs]
            seeds = []
            c_seeds = []
            for cm in prims:
                w = mask_to_word(cm, n)
                is_sd = (n == 1) or ("aa" in (w + w) and "bb" in (w + w))
                if is_sd:
                    seeds.append(cm)
                    if rot_min_mask(rev_mask(cm, n), n) != cm:
                        c_seeds.append(cm)
            cp = len(chirs) // 2
            csp = len(c_seeds) // 2
            t_prim += len(prims)
            t_pal += len(pals)
            t_cp += cp
            t_sd += len(seeds)
            t_csp += csp
            by_len_exp.append((n, len(prims), len(pals), cp, len(seeds), csp))

        check_int(p1a, "max_length", 12, "front1.1a", errs)
        check_int(p1a, "total_primitive_rings", t_prim, "front1.1a", errs)
        check_int(p1a, "total_palindromic_rings", t_pal, "front1.1a", errs)
        check_int(p1a, "total_chiral_pairs", t_cp, "front1.1a", errs)
        check_int(p1a, "total_seeds", t_sd, "front1.1a", errs)
        check_int(p1a, "total_chiral_seed_pairs", t_csp, "front1.1a", errs)
        min_n = min(r[0] for r in by_len_exp if r[3] > 0)
        min_pair = sorted(chiral_by_len[min_n])
        check_int(p1a, "minimal_chiral_length", min_n, "front1.1a", errs)
        check_str_list(p1a, "minimal_chiral_pair", min_pair, "front1.1a", errs)
        check_int_list(p1a, "minimal_chiral_homology_mod2", [min_pair[0].count("a") % 2, min_pair[0].count("b") % 2], "front1.1a", errs)
        bl = p1a["by_length"]
        if not isinstance(bl, list) or len(bl) != 12:
            errs.append("front1.1a.by_length: expected list len 12")
        else:
            row_keys = ["length", "primitive_rings", "palindromic_rings", "chiral_pairs", "seeds_total", "chiral_seed_pairs"]
            for i, (row, exp) in enumerate(zip(bl, by_len_exp)):
                if check_dict_keys(row, row_keys, f"front1.1a.by_length[{i}]", errs):
                    for col, ev in zip(row_keys, exp):
                        check_int(row, col, ev, f"front1.1a.by_length[{i}]", errs)

    # 1B: Disjoint exact Python-int + 50 fresh-seed complex M_3 identities + Cayley/symplectic thresholds
    rng = np.random.default_rng(900101)
    # 10 exact integer M_3(Z) tests (0 rounding error!)
    id_int_ok = [1, 1, 1, 1]
    for _ in range(10):
        ai = [[int(v) for v in row] for row in rng.integers(-4, 5, size=(3, 3))]
        bi = [[int(v) for v in row] for row in rng.integers(-4, 5, size=(3, 3))]
        ci = mat3_sub_int(mat3_mul_int(ai, bi), mat3_mul_int(bi, ai))
        d6i = mat3_tr_int(mat3_sub_int(eval_word_int3("aababb", ai, bi), eval_word_int3("aabbab", ai, bi)))
        c3i = mat3_tr_int(mat3_mul_int(mat3_mul_int(ci, ci), ci))
        d7ai = mat3_tr_int(mat3_sub_int(eval_word_int3("aaababb", ai, bi), eval_word_int3("aaabbab", ai, bi)))
        d7bi = mat3_tr_int(mat3_sub_int(eval_word_int3("aababbb", ai, bi), eval_word_int3("aabbbab", ai, bi)))
        if d6i != -mat3_det_int(ci):
            id_int_ok[0] = 0
        if c3i != 3 * mat3_det_int(ci):
            id_int_ok[1] = 0
        if d7ai != mat3_tr_int(ai) * d6i:
            id_int_ok[2] = 0
        if d7bi != mat3_tr_int(bi) * d6i:
            id_int_ok[3] = 0
    # 50 fresh-seed complex M_3(C) checks
    max_id_c = [0.0, 0.0, 0.0, 0.0]
    for _ in range(50):
        ac, bc = disjoint_pair(rng, 3, "GL_C")
        cc = ac @ bc - bc @ ac
        d6c = np.trace(eval_mat_word("aababb", ac, bc) - eval_mat_word("aabbab", ac, bc))
        max_id_c[0] = max(max_id_c[0], abs(d6c + np.linalg.det(cc)))
        max_id_c[1] = max(max_id_c[1], abs(np.trace(cc @ cc @ cc) - 3.0 * np.linalg.det(cc)))
        d7ac = np.trace(eval_mat_word("aaababb", ac, bc) - eval_mat_word("aaabbab", ac, bc))
        d7bc = np.trace(eval_mat_word("aababbb", ac, bc) - eval_mat_word("aabbbab", ac, bc))
        max_id_c[2] = max(max_id_c[2], abs(d7ac - np.trace(ac) * d6c))
        max_id_c[3] = max(max_id_c[3], abs(d7bc - np.trace(bc) * d6c))
    id_ok = [int(id_int_ok[i] == 1 and max_id_c[i] < 1e-10) for i in range(4)]

    # Words len <= 5 check via bitmasks
    len5_ok = 1
    for dim in (3, 4):
        m1, m2 = disjoint_pair(rng, dim, "GL_C")
        for ln in range(1, 6):
            for mask in range(1 << ln):
                w = mask_to_word(mask, ln)
                if abs(np.trace(eval_mat_word(w, m1, m2) - eval_mat_word(w[::-1], m1, m2))) > 1e-10:
                    len5_ok = 0

    pairs_6_8 = []
    if chiral_by_len:
        for ln in (6, 7, 8):
            seen_p = set()
            for w in chiral_by_len[ln]:
                wr = min(w[::-1][i:] + w[::-1][:i] for i in range(ln))
                key = min(w, wr)
                if key not in seen_p:
                    seen_p.add(key)
                    pairs_6_8.append((w, wr))

    p1b = p1["part_1b_symbolic_and_dimension_thresholds"]
    k1b = [
        "symbolic_M3_delta_w6_eq_minus_det_comm",
        "symbolic_M3_tr_comm_cube_eq_3_det_comm",
        "symbolic_M3_delta_aaababb_eq_trA_delta_w6",
        "symbolic_M3_delta_aababbb_eq_trB_delta_w6",
        "all_words_len_le_5_identically_palindromic_in_GL3_GL4",
        "n_chiral_pairs_len6_to_8_tested",
        "matrix_group_thresholds",
    ]
    if check_dict_keys(p1b, k1b, "front1.1b", errs):
        check_int(p1b, "symbolic_M3_delta_w6_eq_minus_det_comm", id_ok[0], "front1.1b", errs)
        check_int(p1b, "symbolic_M3_tr_comm_cube_eq_3_det_comm", id_ok[1], "front1.1b", errs)
        check_int(p1b, "symbolic_M3_delta_aaababb_eq_trA_delta_w6", id_ok[2], "front1.1b", errs)
        check_int(p1b, "symbolic_M3_delta_aababbb_eq_trB_delta_w6", id_ok[3], "front1.1b", errs)
        check_int(p1b, "all_words_len_le_5_identically_palindromic_in_GL3_GL4", len5_ok, "front1.1b", errs)
        check_int(p1b, "n_chiral_pairs_len6_to_8_tested", len(pairs_6_8), "front1.1b", errs)

        mgt = p1b["matrix_group_thresholds"]
        fam_specs = [
            ("GL_C", [1, 2, 3, 4, 5]),
            ("SL_R", [1, 2, 3, 4, 5]),
            ("Herm_C", [1, 2, 3, 4, 5]),
            ("SU_n", [1, 2, 3, 4, 5]),
            ("SO_R", [2, 3, 4, 5, 6]),
            ("Sp_C", [2, 4, 6]),
        ]
        if check_dict_keys(mgt, [f for f, _ in fam_specs], "front1.1b.matrix_group_thresholds", errs):
            for fam, dims in fam_specs:
                fd = mgt[fam]
                if not check_dict_keys(fd, ["first_visible_dim", "dims_tested"], f"front1.1b.{fam}", errs):
                    continue
                dt = fd["dims_tested"]
                if not isinstance(dt, list) or len(dt) != len(dims):
                    errs.append(f"front1.1b.{fam}.dims_tested: wrong len")
                    continue
                first_v = 0
                for idx, (dim, row) in enumerate(zip(dims, dt)):
                    mx6 = mx6_re = mx6_im = mx_all = 0.0
                    for _ in range(6):
                        m1, m2 = disjoint_pair(rng, dim, fam)
                        v6 = np.trace(eval_mat_word("aababb", m1, m2) - eval_mat_word("aabbab", m1, m2))
                        mx6 = max(mx6, abs(v6))
                        mx6_re = max(mx6_re, abs(v6.real))
                        mx6_im = max(mx6_im, abs(v6.imag))
                        for w, wr in pairs_6_8:
                            vw = np.trace(eval_mat_word(w, m1, m2) - eval_mat_word(wr, m1, m2))
                            mx_all = max(mx_all, abs(vw))
                    vis6 = int(mx6 > 1e-6)
                    vis_all = int(mx_all > 1e-6)
                    pim = int(vis6 == 1 and mx6_re < 1e-10 and mx6_im > 1e-6)
                    if vis6 == 1 and first_v == 0:
                        first_v = dim
                    rpath = f"front1.1b.{fam}.dims_tested[{idx}]"
                    if check_dict_keys(row, ["dim", "visible_w6", "visible_len6_to_8", "pure_imaginary_w6"], rpath, errs):
                        check_int(row, "dim", dim, rpath, errs)
                        check_int(row, "visible_w6", vis6, rpath, errs)
                        check_int(row, "visible_len6_to_8", vis_all, rpath, errs)
                        check_int(row, "pure_imaginary_w6", pim, rpath, errs)
                check_int(fd, "first_visible_dim", first_v, f"front1.1b.{fam}", errs)

    # 1C: Independent SL/SU {L, P}-covariance & 17-run odd-swap flip/restore
    p1c = p1["part_1c_lp_covariance_and_17_runs"]
    k1c = [
        "covariance_by_group",
        "su3_17_odd_runs_total",
        "su3_17_odd_runs_flip_after_1_round",
        "su3_17_odd_runs_restore_after_2_rounds",
        "su3_17_run_records",
    ]
    if check_dict_keys(p1c, k1c, "front1.1c", errs):
        cbg = p1c["covariance_by_group"]
        if check_dict_keys(cbg, ["SL_C", "SU_n"], "front1.1c.covariance_by_group", errs):
            for fam in ("SL_C", "SU_n"):
                gd = cbg[fam]
                if not check_dict_keys(gd, ["covariant_dims", "pure_imaginary_dims", "by_dim"], f"front1.1c.{fam}", errs):
                    continue
                bd = gd["by_dim"]
                if not isinstance(bd, list) or len(bd) != 4:
                    errs.append(f"front1.1c.{fam}.by_dim: expected len 4")
                    continue
                exp_cov = []
                exp_pim = []
                for idx, (dim, row) in enumerate(zip((2, 3, 4, 5), bd)):
                    n_nz = 0
                    err_l = err_p = err_re = 0.0
                    for _ in range(6):
                        m1, m2 = disjoint_pair(rng, dim, fam)
                        d0 = np.trace(eval_mat_word("aababb", m1, m2) - eval_mat_word("aabbab", m1, m2))
                        if abs(d0) > 1e-8:
                            n_nz += 1
                            dl = np.trace(eval_mat_word("aababb", m1, m1 @ m2) - eval_mat_word("aabbab", m1, m1 @ m2))
                            dp = np.trace(eval_mat_word("aababb", m2, m1) - eval_mat_word("aabbab", m2, m1))
                            err_l = max(err_l, abs(dl / d0 - 1.0))
                            err_p = max(err_p, abs(dp / d0 + 1.0))
                            err_re = max(err_re, abs(d0.real) / abs(d0))
                    iv = int(n_nz > 0)
                    il = int(iv == 1 and err_l < 1e-11)
                    ip = int(iv == 1 and err_p < 1e-11)
                    ipi = int(iv == 1 and err_re < 1e-11)
                    if il and ip:
                        exp_cov.append(dim)
                    if ipi:
                        exp_pim.append(dim)
                    rpath = f"front1.1c.{fam}.by_dim[{idx}]"
                    if check_dict_keys(row, ["dim", "visible", "L_preserves_delta", "P_flips_delta", "pure_imaginary"], rpath, errs):
                        check_int(row, "dim", dim, rpath, errs)
                        check_int(row, "visible", iv, rpath, errs)
                        check_int(row, "L_preserves_delta", il, rpath, errs)
                        check_int(row, "P_flips_delta", ip, rpath, errs)
                        check_int(row, "pure_imaginary", ipi, rpath, errs)
                check_int_list(gd, "covariant_dims", exp_cov, f"front1.1c.{fam}", errs)
                check_int_list(gd, "pure_imaginary_dims", exp_pim, f"front1.1c.{fam}", errs)

        # Enumerate all 17 odd runs independently and test on fresh SU(3) pair
        seen_r = set()
        exp_runs = []
        for sz in range(1, 7):
            for mask in range(1 << sz):
                w = "".join("F" if ((mask >> (sz - 1 - i)) & 1) else "L" for i in range(sz))
                if w.count("F") % 2 == 0:
                    continue
                eq = [w[i:] + w[:i] for i in range(sz)]
                eq += [s[::-1] for s in eq]
                c = min(eq)
                if c not in seen_r:
                    seen_r.add(c)
                    exp_runs.append((sz, max(eq)))
        exp_runs.extend([(7, "LLLLFFF"), (9, "LLFLLFLLF")])
        a3, b3 = disjoint_pair(rng, 3, "SU_n")
        d0_3 = np.trace(eval_mat_word("aababb", a3, b3) - eval_mat_word("aabbab", a3, b3))
        n_f1 = n_r2 = 0
        exp_run_recs = []
        for sz, hw in exp_runs:
            ca, cb = a3.copy(), b3.copy()
            for ch in hw:
                ca, cb = (ca, ca @ cb) if ch == "L" else (ca @ cb, ca)
            d1 = np.trace(eval_mat_word("aababb", ca, cb) - eval_mat_word("aabbab", ca, cb))
            for ch in hw:
                ca, cb = (ca, ca @ cb) if ch == "L" else (ca @ cb, ca)
            d2 = np.trace(eval_mat_word("aababb", ca, cb) - eval_mat_word("aabbab", ca, cb))
            fl1 = int(abs(d1 / d0_3 + 1.0) < 1e-11)
            re2 = int(abs(d2 / d0_3 - 1.0) < 1e-11)
            n_f1 += fl1
            n_r2 += re2
            exp_run_recs.append((sz, hw, fl1, re2))
        check_int(p1c, "su3_17_odd_runs_total", len(exp_runs), "front1.1c", errs)
        check_int(p1c, "su3_17_odd_runs_flip_after_1_round", n_f1, "front1.1c", errs)
        check_int(p1c, "su3_17_odd_runs_restore_after_2_rounds", n_r2, "front1.1c", errs)
        rr = p1c["su3_17_run_records"]
        if not isinstance(rr, list) or len(rr) != len(exp_run_recs):
            errs.append("front1.1c.su3_17_run_records: wrong len")
        else:
            for idx, (row, (sz, hw, fl1, re2)) in enumerate(zip(rr, exp_run_recs)):
                rpath = f"front1.1c.run[{idx}]"
                if check_dict_keys(row, ["size", "H_word", "odd_round_flips_sign", "two_rounds_restore"], rpath, errs):
                    check_int(row, "size", sz, rpath, errs)
                    check_str(row, "H_word", hw, rpath, errs)
                    check_int(row, "odd_round_flips_sign", fl1, rpath, errs)
                    check_int(row, "two_rounds_restore", re2, rpath, errs)

    # 1D: Producer Haar fields + fresh-seed countercheck Haar U(3)
    p1d = p1["part_1d_haar_diffs"]
    if check_dict_keys(p1d, ["SU3_det_comm_U3", "SU3_tr_delta_w6_U3", "SU3_sv_delta_w6_op_U3"], "front1.1d", errs):
        for k in ("SU3_det_comm_U3", "SU3_tr_delta_w6_U3", "SU3_sv_delta_w6_op_U3"):
            check_float_bound(p1d, k, 1e-12, "front1.1d", errs)

    a3h, b3h = disjoint_pair(rng, 3, "SU_n")
    u3 = haar_u_mezzadri(rng, 3)
    a3s = u3 @ a3h @ u3.conj().T
    b3s = u3 @ b3h @ u3.conj().T
    w_op = eval_mat_word("aababb", a3h, b3h) - eval_mat_word("aabbab", a3h, b3h)
    ws_op = eval_mat_word("aababb", a3s, b3s) - eval_mat_word("aabbab", a3s, b3s)
    assert np.max(np.abs(w_op - ws_op)) > 1e-3
    h1_det = float(abs(np.linalg.det(a3h @ b3h - b3h @ a3h) - np.linalg.det(a3s @ b3s - b3s @ a3s)))
    h1_sv = float(np.max(np.abs(np.linalg.svd(w_op, compute_uv=False) - np.linalg.svd(ws_op, compute_uv=False))))
    assert max(h1_det, h1_sv) < 1e-12
    return {"front1_haar_det_U3": h1_det, "front1_haar_sv_U3": h1_sv}


# ---------------------------------------------------------------------------
# Front 2 Disjoint Recomputation (hyperbolic acosh BFS + Chebyshev[0, 2])
# ---------------------------------------------------------------------------

def mcshane_hyp_acosh(a, b, c):
    """Disjoint Markoff BFS using hyperbolic geodesic length ell = 2*acosh(tr/2)."""
    s_tot = a * a + b * b + c * c
    x, y, z = s_tot / (b * c), s_tot / (c * a), s_tot / (a * b)

    def sh_hyp(tr):
        ell = 2.0 * math.acosh(0.5 * tr)
        return 2.0 / (1.0 + math.exp(ell))

    cur = [(x, (1, 0)), (y, (0, 1)), (z, (1, 1))]
    while True:
        chg = False
        for i in range(3):
            j, k = (i + 1) % 3, (i + 2) % 3
            tn = cur[j][0] * cur[k][0] - cur[i][0]
            if tn < cur[i][0] - 1e-12:
                hj, hk = cur[j][1], cur[k][1]
                cur[i] = (tn, ((hj[0] + hk[0]) % 2, (hj[1] + hk[1]) % 2))
                chg = True
                break
        if not chg:
            break

    sums = {(1, 0): 0.0, (0, 1): 0.0, (1, 1): 0.0}
    for tv, hv in cur:
        sums[hv] += sh_hyp(tv)
    queue = [
        (cur[1], cur[2], cur[0], 0),
        (cur[2], cur[0], cur[1], 0),
        (cur[0], cur[1], cur[2], 0),
    ]
    nc = 3
    head = 0
    while head < len(queue):
        (ta, ha), (tb, hb), (tc, _), dep = queue[head]
        head += 1
        tn = ta * tb - tc
        if tn > 1e7 or dep >= 60:
            continue
        hn = ((ha[0] + hb[0]) % 2, (ha[1] + hb[1]) % 2)
        sh = sh_hyp(tn)
        sums[hn] += sh
        nc += 1
        if sh > 1e-12:
            queue.append(((ta, ha), (tn, hn), (tb, hb), dep + 1))
            queue.append(((tn, hn), (tb, hb), (ta, ha), dep + 1))
    return (x, y, z), sums, nc


def h_bow_acosh(tr):
    ell = 2.0 * cmath.acosh(0.5 * tr)
    if ell.real < 0:
        ell = -ell
    return 1.0 / (1.0 + cmath.exp(ell))


def subtree_h_acosh(av, ah, bv, bh, ov):
    sums = {(1, 0): 0j, (0, 1): 0j, (1, 1): 0j}
    queue = [(av, ah, bv, bh, ov, 0)]
    head = 0
    while head < len(queue):
        a, ha, b, hb, o, dep = queue[head]
        head += 1
        c = a * b - o
        if dep >= 15 or abs(c) > 1e7:
            continue
        hc = ((ha[0] + hb[0]) % 2, (ha[1] + hb[1]) % 2)
        sh = h_bow_acosh(c)
        sums[hc] += sh
        if abs(sh) > 1e-13:
            queue.append((a, ha, c, hc, b, dep + 1))
            queue.append((c, hc, b, hb, a, dep + 1))
    return sums


def mayer_cheb02_ops(s_val, n_nodes=32, m_direct=240):
    """Completely disjoint Gauss-Lobatto Chebyshev collocation on [0, 2] + Gauss-Legendre Euler-Maclaurin tail
    (zero Taylor disk, zero mpmath, zero Hurwitz zeta)."""
    j = np.arange(n_nodes)
    u = np.cos(math.pi * j / (n_nodes - 1))
    x = 1.0 + u
    t_mat = np.cos(np.outer(j, j) * math.pi / (n_nodes - 1))
    t_inv = np.linalg.inv(t_mat)
    # Vectorized direct sum over odd and even n in 1..m_direct before a single @ t_inv
    ns_odd = np.arange(1, m_direct + 1, 2, dtype=float)
    ns_even = np.arange(2, m_direct + 1, 2, dtype=float)

    def sum_nodes(n_arr):
        y = 1.0 / (n_arr[:, None] + x[None, :])        # (K, N)
        w = y ** (2.0 * s_val)                         # (K, N)
        ang = np.arccos(y - 1.0)                       # (K, N)
        # Sum_k w[k, i] * cos(m * ang[k, i]) -> (N, N)
        acc = np.zeros((n_nodes, n_nodes), dtype=float)
        for col in range(n_nodes):
            acc[:, col] = np.sum(w * np.cos(col * ang), axis=0)
        return acc

    lo_raw = sum_nodes(ns_odd)
    le_raw = sum_nodes(ns_even)

    q0 = m_direct // 2 + 1
    gl_xi, gl_wi = np.polynomial.legendre.leggauss(24)

    def eval_raw(t_scalar):
        y = 1.0 / (t_scalar + x)
        w = y ** (2.0 * s_val)
        ty = np.cos(np.outer(np.arccos(y - 1.0), j))
        return w[:, None] * ty

    # Singularity-free change of variables for int_{q0}^inf eval_raw(2q + shift) dq:
    # For s >= 0.75: q = 1/u^2 (dq = -2/u^3 du) gives exact polynomial u^(4s-3) at all quarter-integer s.
    # For 0.5 < s < 0.75: q = t^(-2/(2s-1)) removes the v^(2s-2) singularity completely (C^4+ at s~0.70).
    if s_val >= 0.75:
        u_max = q0 ** (-0.5)
        u_pts = 0.5 * u_max * (gl_xi + 1.0)
        u_wts = 0.5 * u_max * gl_wi
        q_pts = 1.0 / (u_pts * u_pts)
        q_wts = u_wts * (2.0 / (u_pts ** 3))
    else:
        alpha = 2.0 / (2.0 * s_val - 1.0)
        t_max = q0 ** (-1.0 / alpha)
        t_pts = 0.5 * t_max * (gl_xi + 1.0)
        t_wts = 0.5 * t_max * gl_wi
        q_pts = t_pts ** (-alpha)
        q_wts = t_wts * alpha * (t_pts ** (-alpha - 1.0))

    for shift in (-1.0, 0.0):
        int_m = np.zeros((n_nodes, n_nodes), dtype=float)
        for qp, qw in zip(q_pts, q_wts):
            int_m += qw * eval_raw(2.0 * qp + shift)
        g0 = eval_raw(2.0 * q0 + shift)
        h = 1e-3
        gp = (eval_raw(2.0 * (q0 + h) + shift) - eval_raw(2.0 * (q0 - h) + shift)) / (2.0 * h)
        tail_mat = int_m + 0.5 * g0 - (1.0 / 12.0) * gp
        if shift < 0.0:
            lo_raw = lo_raw + tail_mat
        else:
            le_raw = le_raw + tail_mat
    return lo_raw @ t_inv, le_raw @ t_inv


def check_front2(p2, errs):
    root_keys = ["front", "part_2a_mcshane_and_bowditch_3kinds", "part_2b_mayer_monoid_transfer_s3", "part_2c_haar_diffs", "score"]
    if not check_dict_keys(p2, root_keys, "front2", errs):
        return {}
    check_str(p2, "score", "0 of 19", "front2", errs)
    if not isinstance(p2.get("front"), str) or not p2["front"]:
        errs.append("front2.front: expected non-empty str")

    # 2A: Disjoint hyperbolic acosh Markoff BFS + Bowditch sums
    p2a = p2["part_2a_mcshane_and_bowditch_3kinds"]
    if check_dict_keys(p2a, ["real_mcshane_3kinds", "bowditch_F_single_tick", "bowditch_LF_double_add"], "front2.2a", errs):
        phi = (1.0 + math.sqrt(5.0)) / 2.0
        specs = [
            ("symmetric_1_1_1", (1.0, 1.0, 1.0)),
            ("dehn_flip_control_1_1_2", (1.0, 1.0, 2.0)),
            ("symmetric_2plus1_1_1_3", (1.0, 1.0, 3.0)),
            ("golden_1_phi_phi2", (1.0, phi, phi * phi)),
            ("asymmetric_1_2_3", (1.0, 2.0, 3.0)),
        ]
        rm = p2a["real_mcshane_3kinds"]
        if not isinstance(rm, list) or len(rm) != len(specs):
            errs.append("front2.2a.real_mcshane_3kinds: wrong len")
        else:
            rkeys = ["label", "markoff_triple", "n_curves", "total_share", "W_10", "W_01", "W_11", "max_over_min_ratio", "shannon_entropy_3kinds"]
            for idx, (row, (lbl, (a, b, c))) in enumerate(zip(rm, specs)):
                rpath = f"front2.2a.real[{idx}]"
                if not check_dict_keys(row, rkeys, rpath, errs):
                    continue
                (x, y, z), sums, nc = mcshane_hyp_acosh(a, b, c)
                ws = [sums[(1, 0)], sums[(0, 1)], sums[(1, 1)]]
                tot = sum(ws)
                ent = -sum(w * math.log(w) for w in ws if w > 0)
                check_str(row, "label", lbl, rpath, errs)
                mt = row["markoff_triple"]
                if not isinstance(mt, list) or len(mt) != 3:
                    errs.append(f"{rpath}.markoff_triple: expected len 3")
                else:
                    for j, ev in enumerate((x, y, z)):
                        if not is_exact_num(mt[j]) or abs(float(mt[j]) - ev) > 1e-6:
                            errs.append(f"{rpath}.markoff_triple[{j}]: expected {ev}, got {mt[j]!r}")
                check_int(row, "n_curves", nc, rpath, errs)
                check_float_close(row, "total_share", tot, 1e-6, rpath, errs)
                check_float_close(row, "W_10", ws[0], 1e-6, rpath, errs)
                check_float_close(row, "W_01", ws[1], 1e-6, rpath, errs)
                check_float_close(row, "W_11", ws[2], 1e-6, rpath, errs)
                check_float_close(row, "max_over_min_ratio", max(ws) / min(ws), 1e-6, rpath, errs)
                check_float_close(row, "shannon_entropy_3kinds", ent, 1e-6, rpath, errs)

        # Bowditch F = a via acosh (evaluating BOTH Round 0 and Round 1 subtrees directly!)
        w = (3.0 + 1j * math.sqrt(3.0)) / 2.0
        wb = w.conjugate()
        sub0 = subtree_h_acosh(w, (1, 0), w, (1, 1), wb)
        sub1 = subtree_h_acosh(wb, (0, 1), wb, (1, 0), w)
        cyc = {(1, 0): (0, 1), (0, 1): (1, 1), (1, 1): (1, 0)}
        r0 = {(1, 0): h_bow_acosh(w) + sub0[(1, 0)], (0, 1): sub0[(0, 1)], (1, 1): sub0[(1, 1)]}
        r1_direct = {(1, 0): sub1[(1, 0)], (0, 1): h_bow_acosh(wb) + sub1[(0, 1)], (1, 1): sub1[(1, 1)]}
        r1_sym_err = max(abs(r1_direct[cyc[k]] - r0[k].conjugate()) for k in r0)
        assert r1_sym_err < 1e-10
        rounds = [r0, r1_direct]
        for _ in range(4):
            prev = rounds[-1]
            rounds.append({cyc[k]: prev[k].conjugate() for k in prev})

        def acc_r(m):
            out = {(1, 0): 0j, (0, 1): 0j, (1, 1): 0j}
            for j in range(m):
                for k in out:
                    out[k] += rounds[j][k]
            return out

        a1, a2, a3, a6 = acc_r(1), acc_r(2), acc_r(3), acc_r(6)
        mags1 = sorted([abs(a1[k]) for k in a1], reverse=True)
        shift_inv_computed = int(
            r1_sym_err < 1e-10
            and all(
                max(
                    abs(a - b)
                    for a, b in zip(mags1, sorted([abs(rounds[j][k]) for k in rounds[j]], reverse=True))
                ) < 1e-10
                for j in range(6)
            )
        )
        bf = p2a["bowditch_F_single_tick"]
        bf_keys = [
            "round1_total_im", "exact_minus_1_over_2sqrt3", "round1_total_abs_err",
            "round1_kind_magnitudes_sorted", "round1_magnitude_ratios_to_smallest",
            "round1_magnitudes_shift_invariant_over_6_rounds", "round2_total_abs",
            "round2_kind_abs", "round2_individual_kinds_cancel", "round3_total_im",
            "round3_max_kind_re_abs", "round3_all_kinds_purely_imaginary",
            "round6_max_kind_abs", "round6_all_kinds_cancel",
        ]
        if check_dict_keys(bf, bf_keys, "front2.2a.bowditch_F", errs):
            exp_im = -1.0 / (2.0 * math.sqrt(3.0))
            check_float_close(bf, "round1_total_im", sum(a1.values()).imag, 1e-6, "front2.2a.bowditch_F", errs)
            check_float_close(bf, "exact_minus_1_over_2sqrt3", exp_im, 1e-8, "front2.2a.bowditch_F", errs)
            check_float_bound(bf, "round1_total_abs_err", 1e-6, "front2.2a.bowditch_F", errs)
            for list_key, exp_vals in (
                ("round1_kind_magnitudes_sorted", mags1),
                ("round1_magnitude_ratios_to_smallest", [v / mags1[-1] for v in mags1]),
                ("round2_kind_abs", [abs(a2[k]) for k in ((1, 0), (0, 1), (1, 1))]),
            ):
                lv = bf[list_key]
                if not isinstance(lv, list) or len(lv) != 3:
                    errs.append(f"front2.2a.bowditch_F.{list_key}: expected len 3")
                else:
                    for j, ev in enumerate(exp_vals):
                        if not is_exact_num(lv[j]) or abs(float(lv[j]) - ev) > 1e-5:
                            errs.append(f"front2.2a.bowditch_F.{list_key}[{j}]: expected {ev}, got {lv[j]!r}")
            check_int(bf, "round1_magnitudes_shift_invariant_over_6_rounds", shift_inv_computed, "front2.2a.bowditch_F", errs)
            check_float_bound(bf, "round2_total_abs", 1e-6, "front2.2a.bowditch_F", errs)
            check_int(bf, "round2_individual_kinds_cancel", int(all(abs(a2[k]) < 1e-5 for k in a2)), "front2.2a.bowditch_F", errs)
            check_float_close(bf, "round3_total_im", sum(a3.values()).imag, 1e-6, "front2.2a.bowditch_F", errs)
            check_float_bound(bf, "round3_max_kind_re_abs", 1e-6, "front2.2a.bowditch_F", errs)
            check_int(bf, "round3_all_kinds_purely_imaginary", int(all(abs(a3[k].real) < 1e-6 for k in a3)), "front2.2a.bowditch_F", errs)
            check_float_bound(bf, "round6_max_kind_abs", 1e-6, "front2.2a.bowditch_F", errs)
            check_int(bf, "round6_all_kinds_cancel", int(all(abs(a6[k]) < 1e-6 for k in a6)), "front2.2a.bowditch_F", errs)

        # Bowditch LF = aa via acosh
        x2 = cmath.sqrt(2.0 + 2j)
        y0 = x2.conjugate()
        y1 = math.sqrt(2.0) - 1j * math.sqrt(2.0)
        y2 = x2 * y1 - y0
        sa = subtree_h_acosh(y0, (0, 1), y1, (1, 1), x2)
        sb = subtree_h_acosh(y1, (1, 1), y2, (0, 1), x2)
        sw = {(1, 0): (0, 1), (0, 1): (1, 0), (1, 1): (1, 1)}
        rr1 = {(1, 0): sa[(1, 0)] + sb[(1, 0)], (0, 1): sa[(0, 1)] + sb[(0, 1)], (1, 1): h_bow_acosh(y1) + sa[(1, 1)] + sb[(1, 1)]}
        l2r = {
            (1, 0): h_bow_acosh(x2) + rr1[sw[(1, 0)]].conjugate(),
            (0, 1): rr1[sw[(0, 1)]].conjugate(),
            (1, 1): rr1[sw[(1, 1)]].conjugate(),
        }
        aa1 = {(1, 0): h_bow_acosh(x2) + rr1[(1, 0)], (0, 1): rr1[(0, 1)], (1, 1): rr1[(1, 1)]}
        aa2 = {k: aa1[k] + aa1[sw[k]].conjugate() for k in aa1}
        blf = p2a["bowditch_LF_double_add"]
        blf_keys = ["one_side_2round_total_im", "exact_minus_half", "two_round_total_abs", "two_round_fixed_kind_11_re", "two_round_individual_kinds_cancel"]
        if check_dict_keys(blf, blf_keys, "front2.2a.bowditch_LF", errs):
            check_float_close(blf, "one_side_2round_total_im", sum(l2r.values()).imag, 1e-5, "front2.2a.bowditch_LF", errs)
            check_float_close(blf, "exact_minus_half", -0.5, 1e-12, "front2.2a.bowditch_LF", errs)
            check_float_bound(blf, "two_round_total_abs", 1e-5, "front2.2a.bowditch_LF", errs)
            check_float_close(blf, "two_round_fixed_kind_11_re", aa2[(1, 1)].real, 1e-5, "front2.2a.bowditch_LF", errs)
            check_int(blf, "two_round_individual_kinds_cancel", int(all(abs(aa2[k]) < 1e-5 for k in aa2)), "front2.2a.bowditch_LF", errs)

    # 2B: Completely disjoint Chebyshev-on-[0, 2] Mayer transfer operator
    m_even_2 = np.array([[-1.0, 0.0], [0.0, 1.0]], dtype=float)
    m_odd_2 = np.array([[-0.5, -math.sqrt(3.0) / 2.0], [math.sqrt(3.0) / 2.0, -0.5]], dtype=float)
    lo1, le1 = mayer_cheb02_ops(1.0, n_nodes=32, m_direct=240)
    t1_1 = lo1 + le1
    t2_1 = np.kron(m_odd_2, lo1) + np.kron(m_even_2, le1)
    ts_1 = lo1 - le1
    ev1 = sorted(np.linalg.eigvals(t1_1), key=lambda z: -abs(z))
    ev2 = sorted(np.linalg.eigvals(t2_1), key=lambda z: -abs(z))
    evs = sorted(np.linalg.eigvals(ts_1), key=lambda z: -abs(z))
    assert abs(ev1[0] - 1.0) < 1e-11 and abs(ev1[1] - GKW_REF) < 1e-11

    def rad2_cheb(sx):
        lx, rx = mayer_cheb02_ops(sx, n_nodes=30, m_direct=220)
        tx = np.kron(m_odd_2, lx) + np.kron(m_even_2, rx)
        return float(max(abs(np.linalg.eigvals(tx)))) - 1.0

    scrit_cheb = float(brentq(rad2_cheb, 0.55, 1.0, xtol=1e-11))

    # Disjoint 50,000-term periodic-orbit trace at s = 1.5 + Cheb[0,2] N=36 trace check
    lo15, le15 = mayer_cheb02_ops(1.5, n_nodes=36, m_direct=240)
    t1_15 = lo15 + le15
    t2_15 = np.kron(m_odd_2, lo15) + np.kron(m_even_2, le15)
    ts_15 = lo15 - le15
    n_po = 50000
    tr1_po = tr2_po = trs_po = 0.0
    for n in range(1, n_po + 1):
        xn = 2.0 / (n + math.sqrt(n * n + 4.0))
        wt = (xn ** 3.0) / (1.0 + xn * xn)
        tr1_po += wt
        if n & 1:
            tr2_po -= wt
            trs_po += wt
        else:
            trs_po -= wt
    tail = 1.0 / (2.0 * n_po * n_po)
    tr1_po += tail
    tr2_po -= 0.5 * tail
    assert abs(np.trace(t1_15) - tr1_po) < 2e-6 and abs(np.trace(t2_15) - tr2_po) < 2e-6 and abs(np.trace(ts_15) - trs_po) < 2e-6

    p2b = p2["part_2b_mayer_monoid_transfer_s3"]
    if check_dict_keys(p2b, ["taylor_basis_N", "gkw_benchmark_s1", "s1_s3_spectrum", "ruelle_lefschetz_trace_s1p5", "s_scan"], "front2.2b", errs):
        check_int(p2b, "taylor_basis_N", 36, "front2.2b", errs)
        gkw = p2b["gkw_benchmark_s1"]
        if check_dict_keys(gkw, ["lambda_0", "lambda_0_err", "lambda_1_gkw", "lambda_1_gkw_err"], "front2.2b.gkw", errs):
            check_float_close(gkw, "lambda_0", ev1[0].real, 1e-10, "front2.2b.gkw", errs)
            check_float_bound(gkw, "lambda_0_err", 1e-10, "front2.2b.gkw", errs)
            check_float_close(gkw, "lambda_1_gkw", ev1[1].real, 1e-10, "front2.2b.gkw", errs)
            check_float_bound(gkw, "lambda_1_gkw_err", 1e-10, "front2.2b.gkw", errs)

        sp1 = p2b["s1_s3_spectrum"]
        sp1_keys = [
            "V1_leading", "V1_subleading_gkw", "V2_leading_re", "V2_leading_im_abs", "V2_leading_abs",
            "V2_leading_arg_deg", "Vsgn_leading", "V2_is_complex_conjugate_pair",
            "V2_dominates_scalar_gkw_gap", "T3_direct_sum_err", "s_crit_V2_spectral_radius_1",
        ]
        if check_dict_keys(sp1, sp1_keys, "front2.2b.s1", errs):
            check_float_close(sp1, "V1_leading", ev1[0].real, 1e-9, "front2.2b.s1", errs)
            check_float_close(sp1, "V1_subleading_gkw", ev1[1].real, 1e-9, "front2.2b.s1", errs)
            check_float_close(sp1, "V2_leading_re", ev2[0].real, 1e-9, "front2.2b.s1", errs)
            check_float_close(sp1, "V2_leading_im_abs", abs(ev2[0].imag), 1e-9, "front2.2b.s1", errs)
            check_float_close(sp1, "V2_leading_abs", abs(ev2[0]), 1e-9, "front2.2b.s1", errs)
            check_float_close(sp1, "V2_leading_arg_deg", math.degrees(abs(cmath.phase(ev2[0]))), 1e-6, "front2.2b.s1", errs)
            check_float_close(sp1, "Vsgn_leading", evs[0].real, 1e-9, "front2.2b.s1", errs)
            check_int(sp1, "V2_is_complex_conjugate_pair", int(abs(ev2[0] - ev2[1].conjugate()) < 1e-10 and abs(ev2[0].imag) > 0.1), "front2.2b.s1", errs)
            check_int(sp1, "V2_dominates_scalar_gkw_gap", int(abs(ev2[0]) > abs(ev1[1])), "front2.2b.s1", errs)
            check_float_bound(sp1, "T3_direct_sum_err", 1e-10, "front2.2b.s1", errs)
            check_float_close(sp1, "s_crit_V2_spectral_radius_1", scrit_cheb, 1e-8, "front2.2b.s1", errs)

        rl = p2b["ruelle_lefschetz_trace_s1p5"]
        rl_keys = ["Tr_T1_mat", "Tr_T1_po", "Tr_T1_err", "Tr_T2_mat", "Tr_T2_po", "Tr_T2_err", "Tr_Tsgn_mat", "Tr_Tsgn_po", "Tr_Tsgn_err"]
        if check_dict_keys(rl, rl_keys, "front2.2b.rl", errs):
            check_float_close(rl, "Tr_T1_mat", tr1_po, 1e-8, "front2.2b.rl", errs)
            check_float_close(rl, "Tr_T1_po", tr1_po, 1e-8, "front2.2b.rl", errs)
            check_float_bound(rl, "Tr_T1_err", 1e-8, "front2.2b.rl", errs)
            check_float_close(rl, "Tr_T2_mat", tr2_po, 1e-8, "front2.2b.rl", errs)
            check_float_close(rl, "Tr_T2_po", tr2_po, 1e-8, "front2.2b.rl", errs)
            check_float_bound(rl, "Tr_T2_err", 1e-8, "front2.2b.rl", errs)
            check_float_close(rl, "Tr_Tsgn_mat", trs_po, 1e-8, "front2.2b.rl", errs)
            check_float_close(rl, "Tr_Tsgn_po", trs_po, 1e-8, "front2.2b.rl", errs)
            check_float_bound(rl, "Tr_Tsgn_err", 1e-8, "front2.2b.rl", errs)

        s_vals = (0.75, 1.0, 1.25, 1.5, 2.0, 2.5)
        sc = p2b["s_scan"]
        if not isinstance(sc, list) or len(sc) != len(s_vals):
            errs.append("front2.2b.s_scan: wrong len")
        else:
            skeys = ["s", "lam_V1", "lam_V2_re", "lam_V2_im_abs", "lam_V2_abs", "lam_Vsgn", "ratio_V2_over_V1", "det_I_minus_T1", "det_I_minus_T2", "det_I_plus_T2"]
            for idx, (row, sv) in enumerate(zip(sc, s_vals)):
                rpath = f"front2.2b.s_scan[{idx}]"
                if not check_dict_keys(row, skeys, rpath, errs):
                    continue
                lo_s, le_s = (lo1, le1) if sv == 1.0 else ((lo15, le15) if sv == 1.5 else mayer_cheb02_ops(sv, n_nodes=30, m_direct=220))
                t1_s = lo_s + le_s
                t2_s = np.kron(m_odd_2, lo_s) + np.kron(m_even_2, le_s)
                ts_s = lo_s - le_s
                l1 = sorted(np.linalg.eigvals(t1_s), key=lambda z: -abs(z))[0]
                l2 = sorted(np.linalg.eigvals(t2_s), key=lambda z: -abs(z))[0]
                ls = sorted(np.linalg.eigvals(ts_s), key=lambda z: -abs(z))[0]
                d1m = float(np.linalg.det(np.eye(len(t1_s)) - t1_s).real)
                d2m = float(np.linalg.det(np.eye(len(t2_s)) - t2_s).real)
                d2p = float(np.linalg.det(np.eye(len(t2_s)) + t2_s).real)
                check_float_close(row, "s", sv, 1e-12, rpath, errs)
                check_float_close(row, "lam_V1", l1.real, 1e-7, rpath, errs)
                check_float_close(row, "lam_V2_re", l2.real, 1e-7, rpath, errs)
                check_float_close(row, "lam_V2_im_abs", abs(l2.imag), 1e-7, rpath, errs)
                check_float_close(row, "lam_V2_abs", abs(l2), 1e-7, rpath, errs)
                check_float_close(row, "lam_Vsgn", ls.real, 1e-7, rpath, errs)
                check_float_close(row, "ratio_V2_over_V1", abs(l2) / abs(l1), 1e-7, rpath, errs)
                check_float_close(row, "det_I_minus_T1", d1m, 1e-5, rpath, errs)
                check_float_close(row, "det_I_minus_T2", d2m, 1e-5, rpath, errs)
                check_float_close(row, "det_I_plus_T2", d2p, 1e-5, rpath, errs)

    # 2C: Producer Haar + disjoint fresh-seed Chebyshev Haar
    p2c = p2["part_2c_haar_diffs"]
    if check_dict_keys(p2c, ["T1_s1_U36", "T2_s1_U72", "Tsgn_s1_U36"], "front2.2c", errs):
        for k in ("T1_s1_U36", "T2_s1_U72", "Tsgn_s1_U36"):
            check_float_bound(p2c, k, 1e-12, "front2.2c", errs)

    rng2 = np.random.default_rng(900201)
    h2 = {}
    for lbl, mat in (("front2_cheb_T1_U32", t1_1), ("front2_cheb_T2_U64", t2_1), ("front2_cheb_Tsgn_U32", ts_1)):
        u = haar_u_mezzadri(rng2, mat.shape[0])
        ms = u @ mat.astype(complex) @ u.conj().T
        assert np.max(np.abs(mat - ms)) > 1e-3
        ea = sorted(np.linalg.eigvals(mat), key=lambda z: (-round(abs(z), 7), -round(z.real, 7), -z.imag))[:3]
        eb = sorted(np.linalg.eigvals(ms), key=lambda z: (-round(abs(z), 7), -round(z.real, 7), -z.imag))[:3]
        d_ev = float(max(abs(a - b) for a, b in zip(ea, eb)))
        d_sv = float(np.max(np.abs(np.linalg.svd(mat, compute_uv=False) - np.linalg.svd(ms, compute_uv=False))))
        d = max(d_ev, d_sv)
        assert d < 1e-12
        h2[lbl] = d
    return h2


# ---------------------------------------------------------------------------
# Front 3 Disjoint Recomputation (Pure NumPy float64 + SVD, ZERO SymPy!)
# ---------------------------------------------------------------------------

def sln_np_basis(n):
    mats = []
    for i in range(n):
        for j in range(n):
            if i != j:
                m = np.zeros((n, n), dtype=float)
                m[i, j] = 1.0
                mats.append(m)
    for i in range(n - 1):
        m = np.zeros((n, n), dtype=float)
        m[i, i] = 1.0
        m[i + 1, i + 1] = -1.0
        mats.append(m)
    return mats


def np_decompose(mat, basis):
    cols = np.column_stack([b.ravel() for b in basis])
    sol, _, _, _ = np.linalg.lstsq(cols, mat.ravel(), rcond=None)
    assert np.max(np.abs(cols @ sol - mat.ravel())) < 1e-12
    return sol


def eps_perm(seq):
    if len(set(seq)) < len(seq):
        return 0.0
    inv = sum(1 for a in range(len(seq)) for b in range(a + 1, len(seq)) if seq[a] > seq[b])
    return -1.0 if (inv & 1) else 1.0


def build_np_kac(name):
    """Pure NumPy float64 structure tensor F[x, y, z] + direct SVD ranks & Cartan prolongation."""
    if name in ("E(3,6)", "E(3,8)"):
        sl3 = sln_np_basis(3)
        sl2 = sln_np_basis(2)
        basis = [(0, 0)] * 12
        idx_m1 = {}
        for i in range(3):
            for a in range(2):
                idx_m1[(i, a)] = len(basis)
                basis.append((-1, 1))
        idx_m2 = {}
        for k in range(3):
            idx_m2[k] = len(basis)
            basis.append((-2, 0))
        idx_m3 = {}
        if name == "E(3,8)":
            for a in range(2):
                idx_m3[a] = len(basis)
                basis.append((-3, 1))
        dim = len(basis)
        deg = [b[0] for b in basis]
        par = [b[1] for b in basis]
        f_ten = np.zeros((dim, dim, dim), dtype=float)

        def set_b(x, y, vec):
            f_ten[x, y, :] = vec
            f_ten[y, x, :] = -((-1) ** (par[x] * par[y])) * vec

        for a in range(8):
            for b in range(a + 1, 8):
                v = np.zeros(dim)
                v[:8] = np_decompose(sl3[a] @ sl3[b] - sl3[b] @ sl3[a], sl3)
                set_b(a, b, v)
        for a in range(3):
            for b in range(a + 1, 3):
                v = np.zeros(dim)
                v[8:11] = np_decompose(sl2[a] @ sl2[b] - sl2[b] @ sl2[a], sl2)
                set_b(8 + a, 8 + b, v)
        for m in range(8):
            md = -sl3[m].T
            for i in range(3):
                for a in range(2):
                    v = np.zeros(dim)
                    for ip in range(3):
                        v[idx_m1[(ip, a)]] = md[ip, i]
                    set_b(m, idx_m1[(i, a)], v)
            for k in range(3):
                v = np.zeros(dim)
                for kp in range(3):
                    v[idx_m2[kp]] = sl3[m][kp, k]
                set_b(m, idx_m2[k], v)
        for m in range(3):
            for i in range(3):
                for a in range(2):
                    v = np.zeros(dim)
                    for ap in range(2):
                        v[idx_m1[(i, ap)]] = sl2[m][ap, a]
                    set_b(8 + m, idx_m1[(i, a)], v)
            if name == "E(3,8)":
                for a in range(2):
                    v = np.zeros(dim)
                    for ap in range(2):
                        v[idx_m3[ap]] = sl2[m][ap, a]
                    set_b(8 + m, idx_m3[a], v)
        for x in range(12, dim):
            v = np.zeros(dim)
            v[x] = float(deg[x])
            set_b(11, x, v)
        for i in range(3):
            for a in range(2):
                for j in range(3):
                    for b in range(2):
                        if a != b:
                            e2 = 1.0 if (a, b) == (0, 1) else -1.0
                            for k in range(3):
                                f_ten[idx_m1[(i, a)], idx_m1[(j, b)], idx_m2[k]] = eps_perm((i, j, k)) * e2
        if name == "E(3,8)":
            for k in range(3):
                for a in range(2):
                    v = np.zeros(dim)
                    v[idx_m3[a]] = 1.0
                    set_b(idx_m2[k], idx_m1[(k, a)], v)
        ev_deg = -2
    elif name == "E(5,10)":
        sl5 = sln_np_basis(5)
        basis = [(0, 0)] * 24
        pairs5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]
        idx_m1 = {}
        for p in pairs5:
            idx_m1[p] = len(basis)
            basis.append((-1, 1))
        idx_m2 = {}
        for k in range(5):
            idx_m2[k] = len(basis)
            basis.append((-2, 0))
        dim = len(basis)
        deg = [b[0] for b in basis]
        par = [b[1] for b in basis]
        f_ten = np.zeros((dim, dim, dim), dtype=float)

        def set_b(x, y, vec):
            f_ten[x, y, :] = vec
            f_ten[y, x, :] = -((-1) ** (par[x] * par[y])) * vec

        for a in range(24):
            for b in range(a + 1, 24):
                v = np.zeros(dim)
                v[:24] = np_decompose(sl5[a] @ sl5[b] - sl5[b] @ sl5[a], sl5)
                set_b(a, b, v)
        for m in range(24):
            for k in range(5):
                v = np.zeros(dim)
                for kp in range(5):
                    v[idx_m2[kp]] = sl5[m][kp, k]
                set_b(m, idx_m2[k], v)
            md = -sl5[m].T
            for (i, j) in pairs5:
                v = np.zeros(dim)
                for ip in range(5):
                    if ip != j and md[ip, i] != 0.0:
                        a, b, sgn = (ip, j, 1.0) if ip < j else (j, ip, -1.0)
                        v[idx_m1[(a, b)]] += sgn * md[ip, i]
                    if ip != i and md[ip, j] != 0.0:
                        a, b, sgn = (i, ip, 1.0) if i < ip else (ip, i, -1.0)
                        v[idx_m1[(a, b)]] += sgn * md[ip, j]
                set_b(m, idx_m1[(i, j)], v)
        for (i, j) in pairs5:
            for (k, l) in pairs5:
                for r in range(5):
                    e5 = eps_perm((i, j, k, l, r))
                    if e5 != 0.0:
                        f_ten[idx_m1[(i, j)], idx_m1[(k, l)], idx_m2[r]] = e5
        ev_deg = -2
    elif name == "E(1,6)":
        so6 = []
        for i in range(6):
            for j in range(i + 1, 6):
                m = np.zeros((6, 6), dtype=float)
                m[i, j] = 1.0
                m[j, i] = -1.0
                so6.append(m)
        basis = [(0, 0)] * 16 + [(-1, 1)] * 6 + [(-2, 0)]
        dim = len(basis)
        deg = [b[0] for b in basis]
        par = [b[1] for b in basis]
        f_ten = np.zeros((dim, dim, dim), dtype=float)

        def set_b(x, y, vec):
            f_ten[x, y, :] = vec
            f_ten[y, x, :] = -((-1) ** (par[x] * par[y])) * vec

        for a in range(15):
            for b in range(a + 1, 15):
                v = np.zeros(dim)
                v[:15] = np_decompose(so6[a] @ so6[b] - so6[b] @ so6[a], so6)
                set_b(a, b, v)
        for m in range(15):
            for i in range(6):
                v = np.zeros(dim)
                for ip in range(6):
                    v[16 + ip] = so6[m][ip, i]
                set_b(m, 16 + i, v)
        for x in range(16, dim):
            v = np.zeros(dim)
            v[x] = float(deg[x])
            set_b(15, x, v)
        for i in range(6):
            f_ten[16 + i, 16 + i, 22] = 1.0
        ev_deg = -2
    elif name == "E(4,4)":
        gl4 = []
        for i in range(4):
            for j in range(4):
                m = np.zeros((4, 4), dtype=float)
                m[i, j] = 1.0
                gl4.append(m)
        basis = [(0, 0)] * 16 + [(0, 1)] * 4 + [(-1, 0)] * 4
        dim = len(basis)
        deg = [b[0] for b in basis]
        par = [b[1] for b in basis]
        f_ten = np.zeros((dim, dim, dim), dtype=float)

        def set_b(x, y, vec):
            f_ten[x, y, :] = vec
            f_ten[y, x, :] = -((-1) ** (par[x] * par[y])) * vec

        for a in range(16):
            for b in range(a + 1, 16):
                v = np.zeros(dim)
                v[:16] = np_decompose(gl4[a] @ gl4[b] - gl4[b] @ gl4[a], gl4)
                set_b(a, b, v)
        for m in range(16):
            md = -gl4[m].T
            trm = float(np.trace(gl4[m]))
            for i in range(4):
                v1 = np.zeros(dim)
                for ip in range(4):
                    v1[20 + ip] = gl4[m][ip, i]
                set_b(m, 20 + i, v1)
                v2 = np.zeros(dim)
                for ip in range(4):
                    v2[16 + ip] = md[ip, i]
                v2[16 + i] += 0.5 * trm
                set_b(m, 16 + i, v2)
        ev_deg = -1
    else:
        raise ValueError(name)

    # Direct NumPy super-Jacobi across ALL triples
    max_jac = 0.0
    for x in range(dim):
        for y in range(x, dim):
            for z in range(y, dim):
                s1 = (-1) ** (par[x] * par[z])
                s2 = (-1) ** (par[y] * par[x])
                s3 = (-1) ** (par[z] * par[y])
                res = (
                    s1 * (f_ten[x, y, :] @ f_ten[:, z, :])
                    + s2 * (f_ten[y, z, :] @ f_ten[:, x, :])
                    + s3 * (f_ten[z, x, :] @ f_ten[:, y, :])
                )
                max_jac = max(max_jac, float(np.max(np.abs(res))))
    assert max_jac < 1e-12

    by_deg = {}
    for idx, b in enumerate(basis):
        by_deg.setdefault(b[0], []).append(idx)
    g0_ev = [i for i in by_deg[0] if par[i] == 0]
    ev_tr = [i for i in by_deg[ev_deg] if par[i] == 0]
    act = np.zeros((len(ev_tr) * len(ev_tr), len(g0_ev)), dtype=float)
    for c, m in enumerate(g0_ev):
        sub = f_ten[m][np.ix_(ev_tr, ev_tr)]
        act[:, c] = sub.ravel()
    sv_act = np.linalg.svd(act, compute_uv=False)
    rk_act = int(np.sum(sv_act > 1e-10))
    ker_act = len(g0_ev) - rk_act

    dim_g1 = None
    h3_mults = None
    dom_wts = None
    cartan_op = None
    if name in ("E(3,6)", "E(3,8)", "E(5,10)"):
        neg_degs = sorted(d for d in by_deg if d < 0)
        umap = {}
        urev = []
        for d in neg_degs:
            for yi in by_deg[d]:
                for oi in by_deg[d + 1]:
                    umap[(yi, oi)] = len(urev)
                    urev.append((yi, oi))
        n_unk = len(urev)
        neg_all = [i for d in neg_degs for i in by_deg[d]]
        rows = []
        for iy, y in enumerate(neg_all):
            for z in neg_all[iy:]:
                td = deg[y] + deg[z] + 1
                if td not in by_deg:
                    continue
                for t in by_deg[td]:
                    rw = np.zeros(n_unk, dtype=float)
                    if (deg[y] + deg[z]) in by_deg:
                        for w in by_deg[deg[y] + deg[z]]:
                            c = f_ten[y, z, w]
                            if c != 0.0:
                                rw[umap[(w, t)]] += c
                    for o in by_deg[deg[y] + 1]:
                        c = f_ten[o, z, t]
                        if c != 0.0:
                            rw[umap[(y, o)]] -= c
                    sy = (-1.0) ** par[y]
                    for o in by_deg[deg[z] + 1]:
                        c = f_ten[y, o, t]
                        if c != 0.0:
                            rw[umap[(z, o)]] -= sy * c
                    if np.max(np.abs(rw)) > 1e-12:
                        rows.append(rw)
        a_mat = np.array(rows, dtype=float)
        _, sv_p, vt_p = np.linalg.svd(a_mat, full_matrices=True)
        rk_p = int(np.sum(sv_p > 1e-10))
        dim_g1 = n_unk - rk_p
        if name in ("E(3,6)", "E(3,8)"):
            q_null = vt_p[rk_p:, :].T  # n_unk x dim_g1

            def cartan_g1(h_idx):
                m_amb = np.zeros((n_unk, n_unk), dtype=float)
                for col, (yi, oi) in enumerate(urev):
                    for op in by_deg[deg[oi]]:
                        val = f_ten[h_idx, oi, op]
                        if val != 0.0:
                            m_amb[umap[(yi, op)], col] += val
                    for yp in by_deg[deg[yi]]:
                        val = f_ten[h_idx, yp, yi]
                        if val != 0.0:
                            m_amb[umap[(yp, oi)], col] -= val
                return q_null.T @ m_amb @ q_null

            h1, h2, h3 = cartan_g1(6), cartan_g1(7), cartan_g1(10)
            cartan_op = (h1 + 2.0 * h2 + 3.0 * h3).astype(complex)
            ev_h3 = sorted(int(round(v)) for v in np.linalg.eigvals(h3).real)
            h3_mults = {str(k): v for k, v in sorted(Counter(ev_h3).items())}
            comb = h1 + 2.71828 * h2 + 7.38905 * h3
            _, p_eig = np.linalg.eig(comb)
            p_inv = np.linalg.inv(p_eig)
            d1 = np.diag(p_inv @ h1 @ p_eig).real
            d2 = np.diag(p_inv @ h2 @ p_eig).real
            d3 = np.diag(p_inv @ h3 @ p_eig).real
            wts = Counter((int(round(a)), int(round(b)), int(round(c))) for a, b, c in zip(d1, d2, d3))
            dom_wts = [[list(w), int(m)] for w, m in sorted(wts.items()) if w[0] >= 0 and w[1] >= 0 and w[2] >= 0]

    return {
        "name": name,
        "even_coord_dim": len(ev_tr),
        "odd_coord_dim": int(name.split(",")[1].rstrip(")")),
        "local_grade_dims": {str(d): len(by_deg[d]) for d in sorted(by_deg)},
        "dim_g0_even": len(g0_ev),
        "rank_g0_even_on_even_trans": rk_act,
        "kernel_dim_g0_even_on_even_trans": ker_act,
        "has_commuting_sl3_disjoint_from_even_trans": int(ker_act >= 8 and len(ev_tr) >= 3),
        "dim_g1": dim_g1,
        "h3_mults": h3_mults,
        "dom_wts": dom_wts,
        "cartan_op": cartan_op,
    }


def check_front3(p3, errs):
    root_keys = ["front", "part_3a_all_5_exceptions", "part_3b_obstruction_summary", "part_3d_haar_diffs", "score"]
    if not check_dict_keys(p3, root_keys, "front3", errs):
        return {}
    check_str(p3, "score", "0 of 19", "front3", errs)
    if not isinstance(p3.get("front"), str) or not p3["front"]:
        errs.append("front3.front: expected non-empty str")

    names = ("E(1,6)", "E(3,6)", "E(3,8)", "E(4,4)", "E(5,10)")
    recomp = [build_np_kac(nm) for nm in names]

    a5 = p3["part_3a_all_5_exceptions"]
    if not isinstance(a5, list) or len(a5) != 5:
        errs.append("front3.part_3a_all_5_exceptions: expected list len 5")
    else:
        base_keys = [
            "name", "even_coord_dim", "odd_coord_dim", "local_grade_dims",
            "exact_Q_super_jacobi_violations", "dim_g0_even", "rank_g0_even_on_even_trans",
            "kernel_dim_g0_even_on_even_trans", "has_commuting_sl3_disjoint_from_even_trans",
        ]
        for idx, (row, exp) in enumerate(zip(a5, recomp)):
            rpath = f"front3.3a[{idx}]"
            ekeys = list(base_keys)
            if exp["dim_g1"] is not None:
                ekeys.append("exact_Q_cartan_prolong_dim_g1")
            if exp["h3_mults"] is not None:
                ekeys.extend(["g1_H_sl2_weight_mults", "g1_H_sl2_zero_weight_count", "g1_dominant_weights_sl3_sl2"])
            if not check_dict_keys(row, ekeys, rpath, errs):
                continue
            check_str(row, "name", exp["name"], rpath, errs)
            check_int(row, "even_coord_dim", exp["even_coord_dim"], rpath, errs)
            check_int(row, "odd_coord_dim", exp["odd_coord_dim"], rpath, errs)
            check_int(row, "exact_Q_super_jacobi_violations", 0, rpath, errs)
            check_int(row, "dim_g0_even", exp["dim_g0_even"], rpath, errs)
            check_int(row, "rank_g0_even_on_even_trans", exp["rank_g0_even_on_even_trans"], rpath, errs)
            check_int(row, "kernel_dim_g0_even_on_even_trans", exp["kernel_dim_g0_even_on_even_trans"], rpath, errs)
            check_int(row, "has_commuting_sl3_disjoint_from_even_trans", exp["has_commuting_sl3_disjoint_from_even_trans"], rpath, errs)
            lgd = row["local_grade_dims"]
            if check_dict_keys(lgd, list(exp["local_grade_dims"].keys()), f"{rpath}.local_grade_dims", errs):
                for gk, gv in exp["local_grade_dims"].items():
                    check_int(lgd, gk, gv, f"{rpath}.local_grade_dims", errs)
            if exp["dim_g1"] is not None:
                check_int(row, "exact_Q_cartan_prolong_dim_g1", exp["dim_g1"], rpath, errs)
            if exp["h3_mults"] is not None:
                hm = row["g1_H_sl2_weight_mults"]
                if check_dict_keys(hm, list(exp["h3_mults"].keys()), f"{rpath}.g1_H_sl2_weight_mults", errs):
                    for hk, hv in exp["h3_mults"].items():
                        check_int(hm, hk, hv, f"{rpath}.g1_H_sl2_weight_mults", errs)
                check_int(row, "g1_H_sl2_zero_weight_count", int(exp["h3_mults"].get("0", 0)), rpath, errs)
                dw = row["g1_dominant_weights_sl3_sl2"]
                if not isinstance(dw, list) or len(dw) != len(exp["dom_wts"]):
                    errs.append(f"{rpath}.g1_dominant_weights_sl3_sl2: wrong len")
                else:
                    for wi, (gpair, epair) in enumerate(zip(dw, exp["dom_wts"])):
                        if not isinstance(gpair, list) or len(gpair) != 2:
                            errs.append(f"{rpath}.dom_wts[{wi}]: expected [wt, mult]")
                            continue
                        gwt, gmu = gpair[0], gpair[1]
                        if not isinstance(gwt, list) or len(gwt) != 3 or not all(is_exact_int(x) for x in gwt) or gwt != epair[0]:
                            errs.append(f"{rpath}.dom_wts[{wi}][0]: expected {epair[0]}, got {gwt!r}")
                        if not is_exact_int(gmu) or gmu != epair[1]:
                            errs.append(f"{rpath}.dom_wts[{wi}][1]: expected {epair[1]}, got {gmu!r}")

    p3b = p3["part_3b_obstruction_summary"]
    k3b = [
        "n_exceptions_audited",
        "n_exceptions_with_commuting_sl3_disjoint_from_even_trans",
        "e36_e38_odd_grades_sl2_half_integer_lock",
        "b2085_exterior_d_obstructed_in_all_grades_of_e36_e38",
    ]
    if check_dict_keys(p3b, k3b, "front3.3b", errs):
        n_comm = sum(r["has_commuting_sl3_disjoint_from_even_trans"] for r in recomp)
        e36_r = [r for r in recomp if r["name"] == "E(3,6)"][0]
        e38_r = [r for r in recomp if r["name"] == "E(3,8)"][0]
        obs_ok = int(e36_r["h3_mults"].get("0", 0) == 0 and e38_r["h3_mults"].get("0", 0) == 0)
        check_int(p3b, "n_exceptions_audited", 5, "front3.3b", errs)
        check_int(p3b, "n_exceptions_with_commuting_sl3_disjoint_from_even_trans", n_comm, "front3.3b", errs)
        check_int(p3b, "e36_e38_odd_grades_sl2_half_integer_lock", obs_ok, "front3.3b", errs)
        check_int(p3b, "b2085_exterior_d_obstructed_in_all_grades_of_e36_e38", obs_ok, "front3.3b", errs)

    p3d = p3["part_3d_haar_diffs"]
    if check_dict_keys(p3d, ["E3_6_g1_Cartan_U18", "E3_8_g1_Cartan_U18"], "front3.3d", errs):
        for k in ("E3_6_g1_Cartan_U18", "E3_8_g1_Cartan_U18"):
            check_float_bound(p3d, k, 1e-12, "front3.3d", errs)

    rng3 = np.random.default_rng(900301)
    h3 = {}
    for r in recomp:
        if r["cartan_op"] is not None:
            op = r["cartan_op"]
            u18 = haar_u_mezzadri(rng3, op.shape[0])
            ops = u18 @ op @ u18.conj().T
            assert np.max(np.abs(op - ops)) > 1e-3
            ea = sorted(np.linalg.eigvals(op).real)
            eb = sorted(np.linalg.eigvals(ops).real)
            d = float(max(abs(a - b) for a, b in zip(ea, eb)))
            assert d < 1e-12
            key = f"front3_{r['name'].replace('(', '').replace(')', '').replace(',', '_')}_Cartan_U18"
            h3[key] = d
    return h3


def main():
    errs = []
    p1 = load_json_safe(F1_JSON, "front1", errs)
    p2 = load_json_safe(F2_JSON, "front2", errs)
    p3 = load_json_safe(F3_JSON, "front3", errs)

    haar_all = {}
    if p1 is not None:
        haar_all.update(check_front1(p1, errs))
    if p2 is not None:
        haar_all.update(check_front2(p2, errs))
    if p3 is not None:
        haar_all.update(check_front3(p3, errs))

    out = {
        "suite": "M71 Disjoint Countercheck (Fronts 1, 2, 3)",
        "discrepancy_count": len(errs),
        "discrepancies": errs[:50],
        "countercheck_haar_diffs": haar_all,
        "score": "0 of 19",
    }
    OUT_JSON.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"M71 Countercheck complete: discrepancies={len(errs)}, haar_checks={len(haar_all)}")
    if errs:
        for e in errs[:10]:
            print(f"  DISCREPANCY: {e}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
