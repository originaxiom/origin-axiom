#!/usr/bin/env python3
"""
Disjoint Zero-Trust Countercheck (M68 — Front 1 P-932 & Front 2 B2088 Scalars / Maurer-Cartan
/ B2087 W_3 Filter; Guardrails 2, 3, 6).

Zero imports from any producer script (front1*, front2*) or repository module; zero SymPy imports.
Independently recomputes every computed field of front1_p932_results.json and
front2_b2088_results.json using completely distinct algorithms:

  1. Front 1 (P-932 Counts Without Space):
     - Independently enumerates all 17 runs via bitmask necklace generation.
     - Single-syllable L^k P (k = 1..6): independently verifies (x y) T (x y)^-1 == [x, y] T
       via explicit normal-form reduction inside the free product Z_k * Z_2.
     - Multi-syllable (#F >= 3, all 11 runs):
       * Uses explicit 2x2 complex SU(2) Pauli matrix group Q_8 (disjoint from producer's
         lookup table) to verify Q_8 T-fixed non-conjugacy counts.
       * Uses a DUAL F_2-COCYCLE FUNCTIONAL solver (finding an explicit linear functional
         psi in ker(W^T) over F_2 killing all relators and (I+T)Z_1, and verifying
         psi(v_lam) != psi(c(r)) for ALL r in 0..m-1 — disjoint from producer's primal rank
         test!) to certify [T] != [[x, y] T] across all 10 metabelian-separated runs.
       * Uses explicit 4x4 homogeneous integer matrices in GL(4, Z) (disjoint from producer's
         (R, t) tuples) to verify Gamma_FFF relations and exact total = 2 involution classes.
     - Uses NumPy SVD (disjoint from producer's SymPy QQ) for LFFF's m=3 deck operator D|_{H^1}.
  2. Front 2 (B2088 Reading A vs B, Electric-Charge Maurer-Cartan & W_3 Triality Filter):
     - DISJOINT 256x256 8-VARIABLE CAR MATRIX ENGINE: Builds explicit 256x256 sparse CAR
       exterior/contraction matrices L8_a, I8_a ({L8_a, I8_b} = delta_{ab} I_256) on
       Lambda^*(C^5 (+) C^3) (5 odd letters + 3 odd forms dx^p), verifies all 48x48 {P_odd, P_odd}
       and all 45 neutral-scalar pairs directly via 256x256 matrix anticommutator A @ B + B @ A,
       dynamically enumerates maximal Maurer-Cartan vacuum branches, and verifies
       H_5bar H_45 + H_45 H_5bar == 3 Q_em on ALL 256 basis states.
     - DISJOINT COMPLEX MATRIX CHARACTER & DISCRETE TORUS INTEGRATION ENGINE:
       * Computes W_2 and W_3 H^0 light counts directly from complex character traces
         (1/m) sum_r tr(W_m^r) on tensor spaces (zero weight peeling!) and validates dominant
         positive weights, dimension sum, canonical sorting, and piece-summed W_2/W_3 totals.
       * Computes ALL SU(5) Yukawa invariant counts via vectorized 4D discrete torus Fourier
         character integration over (Z/13Z)^4 with Weyl Vandermonde measure (Nyquist-exact,
         disjoint from producer's Weyl alternating-sum formula!).
  3. Global JSON-boolean ban (Guardrail 2), strict int-only gate outside Haar dicts, closed
     key-set checks on every top-level and nested dict/record, exact `"front"` checks, finite
     non-bool Haar gates (< 1e-12), and fresh-seed Mezzadri Haar scrambling.
"""

import cmath
from collections import Counter
import itertools
import json
import math
import pathlib
import sys
import numpy as np
from scipy import sparse

HERE = pathlib.Path(__file__).resolve().parent
PROD1 = HERE / "front1_p932_results.json"
PROD2 = HERE / "front2_b2088_results.json"
OUT_JSON = HERE / "m68_countercheck_results.json"

ML = np.array([[1, 1], [0, 1]], dtype=int)
MP = np.array([[0, 1], [1, 0]], dtype=int)
MF = ML @ MP


def contains_json_bool(obj):
    if isinstance(obj, bool):
        return True
    if isinstance(obj, dict):
        return any(contains_json_bool(v) for v in obj.values())
    if isinstance(obj, list):
        return any(contains_json_bool(v) for v in obj)
    return False


def contains_float_outside_haar(obj, haar_key, path=()):
    """Reject any float value anywhere outside the top-level haar_key dictionary."""
    if isinstance(obj, float):
        return not (len(path) >= 1 and path[0] == haar_key)
    if isinstance(obj, dict):
        return any(contains_float_outside_haar(v, haar_key, path + (k,)) for k, v in obj.items())
    if isinstance(obj, list):
        return any(contains_float_outside_haar(v, haar_key, path) for v in obj)
    return False


def haar_u_mezzadri(rng, n):
    Z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / math.sqrt(2.0)
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    U = Q @ np.diag(d / np.abs(d))
    assert np.max(np.abs(U.conj().T @ U - np.eye(n))) < 1e-12
    return U


def H_mat(word):
    M = np.eye(2, dtype=int)
    for ch in word:
        assert ch in ("L", "F"), f"Invalid char {ch!r}"
        M = M @ (ML if ch == "L" else MF)
    return M


def w_inv(w):
    return tuple(-g for g in reversed(w))


def w_red(w):
    st = []
    for g in w:
        if st and st[-1] == -g:
            st.pop()
        else:
            st.append(g)
    return tuple(st)


def apply_end(e, w):
    out = []
    for g in w:
        out.extend(e[0] if g == 1 else w_inv(e[0]) if g == -1 else e[1] if g == 2 else w_inv(e[1]))
    return w_red(out)


def comp_end(e1, e2):
    return (apply_end(e1, e2[0]), apply_end(e1, e2[1]))


eL = ((1,), (2, 1))
eP = ((2,), (1,))
eF = comp_end(eL, eP)
LAM = (1, 2, -1, -2)
LAM_INV = (2, 1, -2, -1)
assert apply_end(eL, LAM) == LAM and apply_end(eF, LAM) == LAM_INV


def alpha_H(hw):
    a = ((1,), (2,))
    for ch in hw:
        a = comp_end(a, eL if ch == "L" else eF)
    assert apply_end(a, LAM) == LAM_INV
    a2 = comp_end(a, a)
    assert apply_end(a2, LAM) == LAM
    return a, a2


def free_prod_zk_z2_nf(word, k):
    """Exact normal form in Z_k * Z_2 = <x, T | x^k = 1, T^2 = 1>.
    Elements are tuples of ('x', exp_mod_k) and ('T', 1) alternating.
    Input word uses symbols: ('x', e) or ('T', 1)."""
    st = []
    for sym, e in word:
        if sym == "x":
            e = e % k
            if e == 0:
                continue
            if st and st[-1][0] == "x":
                ne = (st[-1][1] + e) % k
                st.pop()
                if ne:
                    st.append(("x", ne))
            else:
                st.append(("x", e))
        else:
            assert sym == "T"
            e = e % 2
            if e == 0:
                continue
            if st and st[-1][0] == "T":
                st.pop()
            else:
                st.append(("T", 1))
    return tuple(st)


def dual_f2_cocycle_separation(aH, aH2, m, chi):
    """Disjoint DUAL F_2-functional certificate for Gamma_H / ([K, K] K^2):
    computes an explicit basis of ker(W^T) over F_2 (all linear functionals psi on C_1(cover; F_2)
    vanishing on im(R) and on (I + T_c1) Z_1) and tests whether for EVERY r in 0..m-1 there
    exists a functional psi in ker(W^T) with psi(v_lam) != psi(c(r))!"""
    r1 = w_red(aH2[0] + (-1,))
    r2 = w_red(aH2[1] + (-2,))

    def lift_v(w, s0=0):
        v = [0] * (2 * m)
        s = s0
        for g in w:
            if g > 0:
                v[2 * s + (g - 1)] += 1
                s = (s + chi[g - 1]) % m
            else:
                s = (s - chi[-g - 1]) % m
                v[2 * s + (-g - 1)] -= 1
        return v, s

    # Build basis of Z_1(cover; F_2) via boundary matrix B
    B = [[0] * (2 * m) for _ in range(m)]
    for s in range(m):
        for gi in (0, 1):
            B[s][2 * s + gi] ^= 1
            B[(s + chi[gi]) % m][2 * s + gi] ^= 1

    def f2_nullspace(mat_rows, ncols):
        A = [r[:] for r in mat_rows]
        nr = len(A)
        pivs = []
        rk = 0
        for c in range(ncols):
            p = next((r for r in range(rk, nr) if A[r][c]), None)
            if p is None:
                continue
            A[rk], A[p] = A[p], A[rk]
            for r in range(nr):
                if r != rk and A[r][c]:
                    A[r] = [A[r][j] ^ A[rk][j] for j in range(ncols)]
            pivs.append(c)
            rk += 1
        basis = []
        for fc in [c for c in range(ncols) if c not in pivs]:
            v = [0] * ncols
            v[fc] = 1
            for ri, pc in enumerate(pivs):
                v[pc] = A[ri][fc]
            basis.append(v)
        return basis, rk

    z1_basis, _ = f2_nullspace(B, 2 * m)
    T_f2 = [[0] * (2 * m) for _ in range(2 * m)]
    for s in range(m):
        for gi in (0, 1):
            v, _ = lift_v(aH[gi], s)
            for ri in range(2 * m):
                T_f2[ri][2 * s + gi] = v[ri] % 2

    rel_rows = [[x % 2 for x in lift_v(r, s)[0]] for r in (r1, r2) for s in range(m)]
    rel_duals, rk_R = f2_nullspace(rel_rows, 2 * m)
    dim_H1K = (m + 1) - rk_R

    W_rows = [r[:] for r in rel_rows]
    for z in z1_basis:
        tz = [sum(T_f2[i][j] * z[j] for j in range(2 * m)) % 2 for i in range(2 * m)]
        W_rows.append([z[i] ^ tz[i] for i in range(2 * m)])
    # Dual cocycle functionals psi in ker(W) (so psi . w == 0 mod 2 for every w in W_rows!)
    dual_funcs, _ = f2_nullspace(W_rows, 2 * m)

    def dot2(u, v):
        return sum(a & b for a, b in zip(u, v)) & 1

    v_lam, sf = lift_v(LAM, 0)
    assert sf == 0
    v_lam_f2 = [x % 2 for x in v_lam]
    lam_nz = int(any(dot2(psi, v_lam_f2) == 1 for psi in rel_duals))

    # Find deck word d with chi(d) == 1 mod m
    d_word = None
    for u0 in range(m):
        for u1 in range(m):
            if (u0 * chi[0] + u1 * chi[1]) % m == 1:
                d_word = (1,) * u0 + (2,) * u1
                break
        if d_word is not None:
            break
    assert d_word is not None

    # Every coset r in 0..m-1 must be separated by at least one dual functional psi in ker(W)!
    all_r_separated = True
    for r in range(m):
        dr = d_word * r
        coc = w_red(dr + apply_end(aH, w_inv(dr)))
        vc, sfc = lift_v(coc, 0)
        assert sfc == 0
        vc_f2 = [x % 2 for x in vc]
        if not any(dot2(psi, v_lam_f2) != dot2(psi, vc_f2) for psi in dual_funcs):
            all_r_separated = False
            break
    return lam_nz, int(all_r_separated), dim_H1K


def homology_and_b2087_split(MH):
    """Independently compute b_1(Pi_H), |H^1(Z_2; H_1(Pi_H))|, and B2087 SU(5) split existence."""
    t = abs(int(np.trace(MH)))
    det_h2_mi = int(round(np.linalg.det(MH @ MH - np.eye(2, dtype=int))))
    b1_ind = 0 if det_h2_mi != 0 else 2
    ker_hpi = {
        (a, b) for a in range(t) for b in range(t)
        if ((MH[0, 0] + 1) * a + MH[0, 1] * b) % t == 0 and (MH[1, 0] * a + (MH[1, 1] + 1) * b) % t == 0
    }
    im_imh = {
        (((1 - MH[0, 0]) * a - MH[0, 1] * b) % t, (-MH[1, 0] * a + (1 - MH[1, 1]) * b) % t)
        for a in range(t) for b in range(t)
    }
    assert ker_hpi == im_imh and len(ker_hpi) == t
    h1_z2_ind = len(ker_hpi) // len(im_imh)
    has_split = int(any(
        (3 * p + 2 * q) % t == 0 and (p - q) % t != 0
        for p in range(t) for q in range(t)
    ))
    return t, b1_ind, h1_z2_ind, has_split


def word_to_zk_z2_tokens(word):
    """Substitute y = T x T into an F_2 word to obtain tokens in Z_k * Z_2."""
    toks = []
    for g in word:
        if g == 1:
            toks.append(("x", 1))
        elif g == -1:
            toks.append(("x", -1))
        elif g == 2:
            toks.extend([("T", 1), ("x", 1), ("T", 1)])
        else:
            toks.extend([("T", 1), ("x", -1), ("T", 1)])
    return toks


def check_front1(discrepancies):
    p1 = json.loads(PROD1.read_text(encoding="utf-8"))
    if not isinstance(p1, dict):
        discrepancies.append(f"Front1 JSON root is not an object: {type(p1).__name__}")
        return {
            "runs_checked": 0, "single_syllable_checked": 0, "multi_syllable_checked": 0,
            "fff_gl4z_involution_classes": 0, "haar_diffs": {},
        }
    if contains_json_bool(p1):
        discrepancies.append("Front1 JSON contains forbidden boolean value (Guardrail 2)")
    if contains_float_outside_haar(p1, "part_1d_haar_diffs"):
        discrepancies.append("Front1 JSON contains forbidden float outside part_1d_haar_diffs")
    if set(p1.keys()) != {"front", "part_1a_1b_word_group_census", "part_1d_haar_diffs", "score"}:
        discrepancies.append(f"Front1 top-level keys mismatch: {sorted(p1.keys())}")
    if p1.get("front") != "Front 1 (M68 / P-932, Blind to Sealed — Pure Word-Group Classification Without Space)":
        discrepancies.append(f"Front1 front string mismatch: {p1.get('front')!r}")
    if p1.get("score") != "0 of 19":
        discrepancies.append(f"Front1 score mismatch: {p1.get('score')}")
    haar1 = p1.get("part_1d_haar_diffs")
    if not isinstance(haar1, dict) or set(haar1.keys()) != {"FFF_Rx_U3", "LFFF_Deck3_H1_U2", "LFFF_Hmat_U2"}:
        discrepancies.append("Front1 producer Haar keys mismatch")
    else:
        for hk, hv in haar1.items():
            if not (isinstance(hv, (int, float)) and not isinstance(hv, bool) and math.isfinite(hv) and 0.0 <= hv < 1e-12):
                discrepancies.append(f"Front1 producer Haar diff out of range: {hk}={hv!r}")

    sec = p1.get("part_1a_1b_word_group_census")
    expected_sec_keys = {
        "n_runs_total", "n_single_syllable_LkP", "n_multi_syllable_ge3F",
        "n_runs_with_b2087_split", "b2087_obstructed_runs", "n_runs_b1_zero",
        "single_syllable_collapse", "multi_syllable_separation",
        "fff_exact_crystallographic_proof", "all_17_summary",
    }
    if not isinstance(sec, dict):
        discrepancies.append("Front1 missing part_1a_1b_word_group_census dict")
        return {
            "runs_checked": 0, "single_syllable_checked": 0, "multi_syllable_checked": 0,
            "fff_gl4z_involution_classes": 0, "haar_diffs": {},
        }
    sec_keys_ok = set(sec.keys()) == expected_sec_keys
    if not sec_keys_ok:
        discrepancies.append(f"Front1 section keys mismatch: {sorted(sec.keys())}")

    # Independently enumerate all 15 bitmask necklaces up to size 6 + LLLLFFF + LLFLLFLLF
    seen = set()
    exp_runs = []
    for n in range(1, 7):
        for mask in range(1 << n):
            w = "".join("L" if ((mask >> (n - 1 - i)) & 1) == 0 else "F" for i in range(n))
            if w.count("F") % 2 == 0:
                continue
            equiv = [w[i:] + w[:i] for i in range(n)]
            equiv += [s[::-1] for s in equiv]
            c = min(equiv)
            if c not in seen:
                seen.add(c)
                exp_runs.append((n, max(equiv)))
    exp_runs.extend([(7, "LLLLFFF"), (9, "LLFLLFLLF")])
    assert len(exp_runs) == 17

    all_17_list = sec.get("all_17_summary") if isinstance(sec.get("all_17_summary"), list) else []
    actual_17_keys = [(r.get("size"), r.get("H_word")) if isinstance(r, dict) else None for r in all_17_list]
    if actual_17_keys != exp_runs:
        discrepancies.append(f"Front1 all_17_summary ensemble mismatch: {actual_17_keys[:5]}")

    # Build explicit 2x2 complex Pauli matrix group Q_8 (disjoint from producer's lookup table!)
    I2 = np.eye(2, dtype=complex)
    q8_mats = [
        I2, -I2,
        1j * np.array([[0, 1], [1, 0]], dtype=complex),
        -1j * np.array([[0, 1], [1, 0]], dtype=complex),
        1j * np.array([[0, -1j], [1j, 0]], dtype=complex),
        -1j * np.array([[0, -1j], [1j, 0]], dtype=complex),
        1j * np.array([[1, 0], [0, -1]], dtype=complex),
        -1j * np.array([[1, 0], [0, -1]], dtype=complex),
    ]

    def mkey2(A):
        return tuple((int(round(A[i, j].real)), int(round(A[i, j].imag))) for i in range(2) for j in range(2))

    def eval_q8_mat(w, gx, gy):
        cur = I2.copy()
        ix, iy = gx.conj().T, gy.conj().T
        for g in w:
            cur = cur @ (gx if g == 1 else ix if g == -1 else gy if g == 2 else iy)
        return cur

    # Check single-syllable and multi-syllable records
    exp_single = [(n, hw) for (n, hw) in exp_runs if hw.count("F") == 1]
    exp_multi = [(n, hw) for (n, hw) in exp_runs if hw.count("F") >= 3]
    single_list = sec.get("single_syllable_collapse") if isinstance(sec.get("single_syllable_collapse"), list) else []
    multi_list = sec.get("multi_syllable_separation") if isinstance(sec.get("multi_syllable_separation"), list) else []
    if [(r.get("size"), r.get("H_word")) if isinstance(r, dict) else None for r in single_list] != exp_single:
        discrepancies.append("Front1 single_syllable_collapse keys mismatch")
    if [(r.get("size"), r.get("H_word")) if isinstance(r, dict) else None for r in multi_list] != exp_multi:
        discrepancies.append("Front1 multi_syllable_separation keys mismatch")

    sum_by_hw = {
        r["H_word"]: r for r in all_17_list
        if isinstance(r, dict) and isinstance(r.get("H_word"), str)
    }
    exp_single_keys = {
        "size", "H_word", "n_F", "tr_H", "k_order", "b1_Pi", "H1_Z2_H1Pi_order",
        "has_b2087_fp_free_split", "is_single_syllable_LkP", "T_conj_lamT_by_xy",
        "n_inv_classes_in_PiT", "has_internal_2torsion_in_Pi", "vcd_Pi",
        "Lef_Q_T_from_words", "meta_f2_false_positives",
    }
    exp_multi_keys = {
        "size", "H_word", "n_F", "tr_H", "b1_Pi", "H1_Z2_H1Pi_order",
        "has_b2087_fp_free_split", "q8_T_fixed_sep_count",
        "n_metabelian_f2_witnesses_m_le_16", "first_metabelian_witness",
        "T_and_lamT_provably_nonconjugate",
    }
    exp_sum_keys = {
        "size", "H_word", "n_F", "tr_H", "b1_Pi", "H1_Z2_H1Pi_order",
        "has_b2087_fp_free_split", "T_and_lamT_separated_in_Gamma",
    }

    # Tally census totals directly from our own independent loop (ZERO hardcoded totals!)
    tally_total = 0
    tally_single = 0
    tally_multi = 0
    tally_split = 0
    tally_obstructed = []
    tally_b1_zero = 0
    for _, hw_e in exp_runs:
        MH_e = H_mat(hw_e)
        _, b1_e, _, split_e = homology_and_b2087_split(MH_e)
        tally_total += 1
        if hw_e.count("F") == 1:
            tally_single += 1
        else:
            tally_multi += 1
        if split_e:
            tally_split += 1
        else:
            tally_obstructed.append(hw_e)
        if b1_e == 0:
            tally_b1_zero += 1

    exp_single_set = set(exp_single)
    exp_multi_set = set(exp_multi)
    for rec in single_list:
        if not isinstance(rec, dict) or set(rec.keys()) != exp_single_keys:
            discrepancies.append(f"Front1 1A single_syllable keys mismatch on {rec.get('H_word') if isinstance(rec, dict) else None}")
            continue
        hw = rec["H_word"]
        k = rec["size"]
        if not (isinstance(hw, str) and type(k) is int and (k, hw) in exp_single_set):
            discrepancies.append(f"Front1 1A invalid single-syllable H_word/size: {hw!r}, {k!r}")
            continue
        MH = H_mat(hw)
        t, b1_ind, h1_z2_ind, has_split = homology_and_b2087_split(MH)
        aH, aH2 = alpha_H(hw)
        # Verify word-level collapse directly from aH and aH2 (forces x^k = 1, y^k = 1, y = T x T!)
        collapse_ok = (aH[0] == (2,) + (1,) * k and aH[1] == (1,) and aH2[1] == (2,) + (1,) * k)
        # Compute u_conj = (x y) aH((x y)^-1) directly from aH and reduce modulo x^k = 1 in Z_k * Z_2!
        u_conj = w_red((1, 2) + apply_end(aH, (-2, -1)))
        lhs_toks = word_to_zk_z2_tokens(u_conj) + [("T", 1)]
        rhs_toks = word_to_zk_z2_tokens(LAM) + [("T", 1)]
        nf_eq_k = free_prod_zk_z2_nf(lhs_toks, k) == free_prod_zk_z2_nf(rhs_toks, k)
        # Confirm reduction genuinely uses x^k = 1 (fails mod x^{k+1} = 1!)
        nf_neq_kp1 = free_prod_zk_z2_nf(lhs_toks, k + 1) != free_prod_zk_z2_nf(rhs_toks, k + 1)
        nf_eq = int(collapse_ok and nf_eq_k and nf_neq_kp1)
        if nf_eq != 1:
            discrepancies.append(f"Front1 1A Z_k*Z_2 collapse check failed on {hw}")
        meta_fp = 0
        for m in range(2, t + 1):
            if t % m != 0:
                continue
            seen_c = set()
            for a in range(m):
                for b in range(m):
                    if math.gcd(m, math.gcd(a, b)) != 1:
                        continue
                    if not np.all(((MH.T @ np.array([a, b])) - np.array([a, b])) % m == 0):
                        continue
                    line = min(((u * a) % m, (u * b) % m) for u in range(1, m) if math.gcd(u, m) == 1)
                    if line in seen_c:
                        continue
                    seen_c.add(line)
                    _, sep, _ = dual_f2_cocycle_separation(aH, aH2, m, line)
                    meta_fp += sep
        vcd_exp = 0 if k == 1 else 1
        lef_q_ind = 1 - b1_ind
        if (k, 1, t, k, b1_ind, h1_z2_ind, has_split, 1, nf_eq, 1 if nf_eq == 1 else 2, int(k % 2 == 0), vcd_exp, lef_q_ind, meta_fp) != (
            rec["size"], rec["n_F"], rec["tr_H"], rec["k_order"], rec["b1_Pi"], rec["H1_Z2_H1Pi_order"],
            rec["has_b2087_fp_free_split"], rec["is_single_syllable_LkP"], rec["T_conj_lamT_by_xy"],
            rec["n_inv_classes_in_PiT"], rec["has_internal_2torsion_in_Pi"], rec["vcd_Pi"],
            rec["Lef_Q_T_from_words"], rec["meta_f2_false_positives"],
        ):
            discrepancies.append(f"Front1 1A single-syllable mismatch on {hw}")
        sr = sum_by_hw.get(hw)
        if not isinstance(sr, dict) or set(sr.keys()) != exp_sum_keys:
            discrepancies.append(f"Front1 summary keys mismatch on {hw}")
        elif (k, 1, t, b1_ind, h1_z2_ind, has_split, int(meta_fp > 0)) != (
            sr["size"], sr["n_F"], sr["tr_H"], sr["b1_Pi"], sr["H1_Z2_H1Pi_order"],
            sr["has_b2087_fp_free_split"], sr["T_and_lamT_separated_in_Gamma"],
        ):
            discrepancies.append(f"Front1 summary mismatch on {hw}")

    for rec in multi_list:
        if not isinstance(rec, dict) or set(rec.keys()) != exp_multi_keys:
            discrepancies.append(f"Front1 1B multi_syllable keys mismatch on {rec.get('H_word') if isinstance(rec, dict) else None}")
            continue
        hw = rec["H_word"]
        sz = rec["size"]
        if not (isinstance(hw, str) and type(sz) is int and (sz, hw) in exp_multi_set):
            discrepancies.append(f"Front1 1B invalid multi-syllable H_word/size: {hw!r}, {sz!r}")
            continue
        MH = H_mat(hw)
        t, b1_ind, h1_z2_ind, has_split = homology_and_b2087_split(MH)
        aH, aH2 = alpha_H(hw)
        q8_c = 0
        id_k = mkey2(I2)
        for gx in q8_mats:
            for gy in q8_mats:
                if mkey2(eval_q8_mat(aH[0], gx, gy)) == mkey2(gx) and mkey2(eval_q8_mat(aH[1], gx, gy)) == mkey2(gy):
                    if mkey2(eval_q8_mat(LAM, gx, gy)) != id_k:
                        q8_c += 1
        wits = []
        for m in range(2, min(t, 16) + 1):
            if t % m != 0:
                continue
            seen_c = set()
            for a in range(m):
                for b in range(m):
                    if math.gcd(m, math.gcd(a, b)) != 1:
                        continue
                    if not np.all(((MH.T @ np.array([a, b])) - np.array([a, b])) % m == 0):
                        continue
                    line = min(((u * a) % m, (u * b) % m) for u in range(1, m) if math.gcd(u, m) == 1)
                    if line in seen_c:
                        continue
                    seen_c.add(line)
                    lam_nz, sep, d_h1 = dual_f2_cocycle_separation(aH, aH2, m, line)
                    if sep:
                        wits.append({"m": m, "chi": list(line), "dim_H1K_F2": d_h1, "lam_nz": lam_nz})
        sep_ind = int(q8_c > 0 or len(wits) > 0)
        fmw = rec["first_metabelian_witness"]
        if wits and (not isinstance(fmw, dict) or set(fmw.keys()) != {"m", "chi", "dim_H1K_F2", "lam_nz"}):
            discrepancies.append(f"Front1 1B first_metabelian_witness keys mismatch on {hw}")
        if (not wits) and fmw != {}:
            discrepancies.append(f"Front1 1B unexpected first_metabelian_witness on {hw}")
        if (sz, hw.count("F"), t, b1_ind, h1_z2_ind, has_split, q8_c, len(wits), wits[0] if wits else {}, sep_ind) != (
            rec["size"], rec["n_F"], rec["tr_H"], rec["b1_Pi"], rec["H1_Z2_H1Pi_order"],
            rec["has_b2087_fp_free_split"], rec["q8_T_fixed_sep_count"],
            rec["n_metabelian_f2_witnesses_m_le_16"], rec["first_metabelian_witness"],
            rec["T_and_lamT_provably_nonconjugate"],
        ):
            discrepancies.append(f"Front1 1B multi-syllable mismatch on {hw}")
        sr = sum_by_hw.get(hw)
        if not isinstance(sr, dict) or set(sr.keys()) != exp_sum_keys:
            discrepancies.append(f"Front1 summary keys mismatch on {hw}")
        elif (sz, hw.count("F"), t, b1_ind, h1_z2_ind, has_split, sep_ind) != (
            sr["size"], sr["n_F"], sr["tr_H"], sr["b1_Pi"], sr["H1_Z2_H1Pi_order"],
            sr["has_b2087_fp_free_split"], sr["T_and_lamT_separated_in_Gamma"],
        ):
            discrepancies.append(f"Front1 summary mismatch on {hw}")

    if sec_keys_ok:
        if (tally_total, tally_single, tally_multi, tally_split, tally_obstructed, tally_b1_zero) != (
            sec["n_runs_total"], sec["n_single_syllable_LkP"], sec["n_multi_syllable_ge3F"],
            sec["n_runs_with_b2087_split"], sec["b2087_obstructed_runs"], sec["n_runs_b1_zero"],
        ):
            discrepancies.append("Front1 1A/1B totals mismatch")

    # Disjoint 4x4 homogeneous GL(4, Z) matrix verification of FFF exact involution classes!
    def mat4(diag3, t3):
        A = np.eye(4, dtype=int)
        for i in range(3):
            A[i, i] = diag3[i]
            A[i, 3] = t3[i]
        return A

    M_gx = mat4([1, -1, -1], [1, 0, 0])
    M_gy = mat4([-1, 1, -1], [0, 1, 1])
    M_T = mat4([-1, -1, -1], [0, 1, 0])
    aFFF, aFFF2 = alpha_H("FFF")

    def eval_m4(w, A, B):
        cur = np.eye(4, dtype=int)
        iA = np.round(np.linalg.inv(A)).astype(int)
        iB = np.round(np.linalg.inv(B)).astype(int)
        for g in w:
            cur = cur @ (A if g == 1 else iA if g == -1 else B if g == 2 else iB)
        return cur

    assert np.array_equal(M_T @ M_T, np.eye(4, dtype=int))
    assert np.array_equal(M_T @ M_gx @ M_T, eval_m4(aFFF[0], M_gx, M_gy))
    assert np.array_equal(M_T @ M_gy @ M_T, eval_m4(aFFF[1], M_gx, M_gy))
    assert np.array_equal(eval_m4(aFFF2[0], M_gx, M_gy), M_gx)
    assert np.array_equal(eval_m4(aFFF2[1], M_gx, M_gy), M_gy)
    M_lam = eval_m4(LAM, M_gx, M_gy)
    assert np.array_equal(M_lam[:3, :3], np.eye(3, dtype=int))
    lam_t = [int(x) for x in M_lam[:3, 3]]

    # Independent GL(4, Z) orbit count mod 4 for all 4 V_4 cosets
    M_gxy = M_gx @ M_gy
    coset_reps = [np.eye(4, dtype=int), M_gx, M_gy, M_gxy]
    exp_cosets = []
    tot_cls = 0
    for C0 in coset_reps:
        Rw = C0[:3, :3]
        sR = C0[:3, 3] % 2
        M_inv = Rw @ M_T[:3, :3]
        if np.array_equal(M_inv, -np.eye(3, dtype=int)):
            # Build all 8 mod-4 matrices in GL(4, Z/4Z) and find conjugacy orbits under <M_gx, M_gy, M_T>!
            pts = set()
            for m in itertools.product((0, 1), repeat=3):
                C = mat4(np.diag(Rw), (sR + 2 * np.array(m)).tolist())
                invM = (C @ M_T) % 4
                pts.add(tuple(int(x) for x in invM[:3, 3]))
            unv = set(pts)
            orbs = []
            while unv:
                u0 = min(unv)
                orb = {u0}
                q = [u0]
                while q:
                    uc = q.pop()
                    Uc = mat4([-1, -1, -1], list(uc))
                    for Gg in (M_gx, M_gy, M_T):
                        iGg = np.round(np.linalg.inv(Gg)).astype(int)
                        Un = (Gg @ Uc @ iGg) % 4
                        un = tuple(int(x) for x in Un[:3, 3])
                        if un not in orb:
                            orb.add(un)
                            q.append(un)
                unv -= orb
                orbs.append(sorted(orb))
            tot_cls += len(orbs)
            exp_cosets.append({
                "R_w_diag": [int(x) for x in np.diag(Rw)],
                "has_involutions": int(len(orbs) > 0),
                "n_conjugacy_classes": len(orbs),
                "orbit_sizes_mod_4": sorted(len(o) for o in orbs),
            })
        else:
            has_s = 0
            for m in itertools.product((0, 1), repeat=3):
                C = mat4(np.diag(Rw), (sR + 2 * np.array(m)).tolist())
                sq = ((C @ M_T) @ (C @ M_T)) % 4
                if np.array_equal(sq[:3, 3], np.zeros(3, dtype=int)):
                    has_s = 1
                    break
            exp_cosets.append({
                "R_w_diag": [int(x) for x in np.diag(Rw)],
                "has_involutions": has_s,
                "n_conjugacy_classes": 0,
                "orbit_sizes_mod_4": [],
            })
    # Independently verify two-way free-group Tietze isomorphism Pi_FFF == G_6!
    def w_conj(c, w):
        return w_red(c + w + w_inv(c))

    r1_f = w_red(aFFF2[0] + (-1,))
    r2_f = w_red(aFFF2[1] + (-2,))
    E5_t = w_red(r1_f + w_conj((1, -2), w_inv(r2_f)))
    E4_t = w_red(r2_f + w_conj((2, 2, -1), w_inv(E5_t)))
    Rb_t = w_conj((-2,), E4_t)
    Ra_t = w_red(w_conj((1,), w_inv(E4_t)) + w_conj((-2, -1), E5_t))
    E4_b = w_conj((2,), Rb_t)
    E5_b = w_conj((1, 2), w_red(w_conj((1,), E4_b) + Ra_t))
    r2_b = w_red(E4_b + w_conj((2, 2, -1), E5_b))
    r1_b = w_red(E5_b + w_conj((1, -2), r2_b))
    tietze_ok = int(Rb_t == (1, 1, 2, 1, 1, -2) and Ra_t == (1, 2, 2, -1, 2, 2) and r1_b == r1_f and r2_b == r2_f)
    assert tietze_ok == 1

    hw_p = sec.get("fff_exact_crystallographic_proof")
    exp_hw_p_keys = {
        "H_word", "gx_diag", "gx_trans", "gy_diag", "gy_trans",
        "T_linear_is_minus_I3", "T_trans", "commutator_lam_trans",
        "tietze_faithfulness_Pi_FFF_iso_G6",
        "coset_involution_audit", "total_involution_conjugacy_classes",
    }
    if not isinstance(hw_p, dict) or set(hw_p.keys()) != exp_hw_p_keys:
        discrepancies.append("Front1 1B fff_exact_crystallographic_proof keys mismatch")
    else:
        coset_list = hw_p["coset_involution_audit"] if isinstance(hw_p["coset_involution_audit"], list) else []
        for cr in coset_list:
            if not isinstance(cr, dict) or set(cr.keys()) != {"R_w_diag", "has_involutions", "n_conjugacy_classes", "orbit_sizes_mod_4"}:
                discrepancies.append("Front1 1B coset_involution_audit item keys mismatch")
        t_is_mI3 = int(np.array_equal(M_T[:3, :3], -np.eye(3, dtype=int)))
        if (
            "FFF", [1, -1, -1], [1, 0, 0], [-1, 1, -1], [0, 1, 1], t_is_mI3, [0, 1, 0], lam_t, tietze_ok, exp_cosets, tot_cls
        ) != (
            hw_p["H_word"], hw_p["gx_diag"], hw_p["gx_trans"], hw_p["gy_diag"], hw_p["gy_trans"],
            hw_p["T_linear_is_minus_I3"], hw_p["T_trans"], hw_p["commutator_lam_trans"],
            hw_p["tietze_faithfulness_Pi_FFF_iso_G6"],
            hw_p["coset_involution_audit"], hw_p["total_involution_conjugacy_classes"],
        ):
            discrepancies.append("Front1 1B fff_exact_crystallographic_proof mismatch")

    # Disjoint SVD + fresh-seed Mezzadri Haar check (seed 2026122691)
    rng = np.random.default_rng(2026122691)
    Rx = np.diag([1.0, -1.0, -1.0]).astype(complex)
    U3 = haar_u_mezzadri(rng, 3)
    Rxs = U3 @ Rx @ U3.conj().T
    assert np.max(np.abs(Rx - Rxs)) > 1e-3
    d_rx = float(max(abs(a - b) for a, b in zip(sorted(np.linalg.eigvals(Rx).real), sorted(np.linalg.eigvals(Rxs).real))))
    assert d_rx < 1e-12

    # Disjoint NumPy SVD construction of LFFF m=3 deck operator D|_{H^1} (zero SymPy!)
    _, aL3_2 = alpha_H("LFFF")
    m = 3
    chi = (1, 1)
    B_np = np.zeros((m, 2 * m), dtype=float)
    for s in range(m):
        for gi in (0, 1):
            B_np[s, 2 * s + gi] -= 1.0
            B_np[(s + chi[gi]) % m, 2 * s + gi] += 1.0

    def lift_np(w, s0):
        vec = np.zeros(2 * m, dtype=float)
        s = s0
        for g in w:
            if g > 0:
                vec[2 * s + (g - 1)] += 1.0
                s = (s + chi[g - 1]) % m
            else:
                s = (s - chi[-g - 1]) % m
                vec[2 * s + (-g - 1)] -= 1.0
        return vec

    R_np = np.array([lift_np(r, s) for r in (w_red(aL3_2[0] + (-1,)), w_red(aL3_2[1] + (-2,))) for s in range(m)])
    _, sb, Vtb = np.linalg.svd(B_np, full_matrices=True)
    Z1_np = Vtb[int(np.sum(sb > 1e-9)):].T
    Ur, sr, _ = np.linalg.svd(Z1_np.T @ R_np.T, full_matrices=True)
    H1_b = Z1_np @ Ur[:, int(np.sum(sr > 1e-9)):]
    assert H1_b.shape == (6, 2)
    D_c1 = np.zeros((2 * m, 2 * m), dtype=float)
    for s in range(m):
        for gi in (0, 1):
            D_c1[2 * ((s + 1) % m) + gi, 2 * s + gi] = 1.0
    D_H1 = (H1_b.T @ D_c1 @ H1_b).astype(complex)
    U2 = haar_u_mezzadri(rng, 2)
    D_H1s = U2 @ D_H1 @ U2.conj().T
    assert np.max(np.abs(D_H1 - D_H1s)) > 1e-3
    e_d = sorted(np.linalg.eigvals(D_H1), key=lambda z: (round(z.real, 6), round(z.imag, 6)))
    e_ds = sorted(np.linalg.eigvals(D_H1s), key=lambda z: (round(z.real, 6), round(z.imag, 6)))
    d_deck = float(max(abs(a - b) for a, b in zip(e_d, e_ds)))
    assert d_deck < 1e-12

    HL = H_mat("LFFF").astype(complex)
    U2b = haar_u_mezzadri(rng, 2)
    HLs = U2b @ HL @ U2b.conj().T
    assert np.max(np.abs(HL - HLs)) > 1e-3
    d_hl = float(max(abs(a - b) for a, b in zip(sorted(np.linalg.eigvals(HL).real), sorted(np.linalg.eigvals(HLs).real))))
    assert d_hl < 1e-12

    return {
        "runs_checked": len(exp_runs),
        "single_syllable_checked": len(exp_single),
        "multi_syllable_checked": len(exp_multi),
        "fff_gl4z_involution_classes": tot_cls,
        "haar_diffs": {"FFF_Rx_U3": d_rx, "LFFF_Deck3_H1_U2": d_deck, "LFFF_Hmat_U2": d_hl},
    }


# ==============================================================================
# DISJOINT FRONT 2 COUNTERCHECK (256x256 8-VAR CAR MATRIX ENGINE + TORUS INTEGRATION)
# ==============================================================================
def check_front2(discrepancies):
    p2 = json.loads(PROD2.read_text(encoding="utf-8"))
    if not isinstance(p2, dict):
        discrepancies.append(f"Front2 JSON root is not an object: {type(p2).__name__}")
        return {
            "car_Q3_em_max_err": 0.0, "sm_character_max_err": 0.0,
            "neutral_pairs_checked": 0, "readings_checked": 0, "haar_diffs": {},
        }
    if contains_json_bool(p2):
        discrepancies.append("Front2 JSON contains forbidden boolean value (Guardrail 2)")
    if contains_float_outside_haar(p2, "part_2d_haar_diffs"):
        discrepancies.append("Front2 JSON contains forbidden float outside part_2d_haar_diffs")
    if set(p2.keys()) != {
        "front", "part_2a_superalgebra_maurer_cartan",
        "part_2b_electric_charge_mc_theorem", "part_2c_wilson_line_triality_filter",
        "part_2d_haar_diffs", "score",
    }:
        discrepancies.append(f"Front2 top-level keys mismatch: {sorted(p2.keys())}")
    if p2.get("front") != "Front 2 (M68 / B2088 Sec 6 #1 + B2087 W_3 Filter, Blind to Sealed)":
        discrepancies.append(f"Front2 front string mismatch: {p2.get('front')!r}")
    if p2.get("score") != "0 of 19":
        discrepancies.append(f"Front2 score mismatch: {p2.get('score')}")
    haar2 = p2.get("part_2d_haar_diffs")
    if not isinstance(haar2, dict) or set(haar2.keys()) != {"Q3_em_U5", "ad_H5bar_24x45_U24_U45"}:
        discrepancies.append("Front2 producer Haar keys mismatch")
    else:
        for hk, hv in haar2.items():
            if not (isinstance(hv, (int, float)) and not isinstance(hv, bool) and math.isfinite(hv) and 0.0 <= hv < 1e-12):
                discrepancies.append(f"Front2 producer Haar diff out of range: {hk}={hv!r}")

    # 1. Build 32x32 CAR matrices on Lambda^*(C^5) AND full 256x256 8-variable sparse CAR matrices on Lambda^*(C^5 (+) C^3)
    L_ops = [np.zeros((32, 32), dtype=float) for _ in range(5)]
    I_ops = [np.zeros((32, 32), dtype=float) for _ in range(5)]
    for a in range(5):
        for m in range(32):
            sgn = -1.0 if (bin(m & ((1 << a) - 1)).count("1") & 1) else 1.0
            if not ((m >> a) & 1):
                L_ops[a][m | (1 << a), m] = sgn
            else:
                I_ops[a][m ^ (1 << a), m] = sgn
    for a in range(5):
        for b in range(5):
            ac = L_ops[a] @ I_ops[b] + I_ops[b] @ L_ops[a]
            assert np.max(np.abs(ac - (np.eye(32) if a == b else np.zeros((32, 32))))) < 1e-12

    # Full 256x256 8-variable sparse CAR operators (5 odd letters bits 0..4 + 3 odd forms dx^p bits 5..7)
    L8_ops = []
    I8_ops = []
    for a in range(8):
        rL, cL, vL = [], [], []
        rI, cI, vI = [], [], []
        for m in range(256):
            sgn = -1.0 if (bin(m & ((1 << a) - 1)).count("1") & 1) else 1.0
            if not ((m >> a) & 1):
                rL.append(m | (1 << a))
                cL.append(m)
                vL.append(sgn)
            else:
                rI.append(m ^ (1 << a))
                cI.append(m)
                vI.append(sgn)
        L8_ops.append(sparse.csr_matrix((vL, (rL, cL)), shape=(256, 256)))
        I8_ops.append(sparse.csr_matrix((vI, (rI, cI)), shape=(256, 256)))
    I256 = sparse.eye(256, format="csr")
    for a in range(8):
        for b in range(8):
            diff = (L8_ops[a] @ I8_ops[b] + I8_ops[b] @ L8_ops[a]) - (I256 if a == b else 0 * I256)
            assert diff.nnz == 0 or float(np.max(np.abs(diff.data))) < 1e-12

    def mon_L8_op(mask):
        op = I256.copy()
        for a in range(8):
            if (mask >> a) & 1:
                op = op @ L8_ops[a]
        return op

    def mon_L_op(mask):
        op = np.eye(32, dtype=float)
        for a in range(5):
            if (mask >> a) & 1:
                op = op @ L_ops[a]
        return op

    # Represent every letter derivation (mask, a) directly as a 32x32 matrix M = L_mask @ I_a!
    W_basis = [(m, a) for m in range(32) for a in range(5)]
    W_mats = [mon_L_op(m) @ I_ops[a] for (m, a) in W_basis]

    by_deg_mats = {}
    for d in range(-1, 5):
        cols = [i for i, (m, _) in enumerate(W_basis) if bin(m).count("1") - 1 == d]
        rows = [m for m in range(32) if bin(m).count("1") == d]
        if not rows:
            by_deg_mats[d] = [W_mats[i] for i in cols]
        else:
            ridx = {m: r for r, m in enumerate(rows)}
            D = np.zeros((len(rows), len(cols)), dtype=float)
            for j, ci in enumerate(cols):
                m, a = W_basis[ci]
                v = I_ops[a][:, m]
                for mr in rows:
                    if abs(v[mr]) > 0.5:
                        D[ridx[mr], j] = v[mr]
            _, s, Vt = np.linalg.svd(D, full_matrices=True)
            ns = Vt[int(np.sum(s > 1e-9)):]
            mats = []
            for row in ns:
                M_op = np.zeros((32, 32), dtype=float)
                for j, c in enumerate(row):
                    if abs(c) > 1e-12:
                        M_op += c * W_mats[cols[j]]
                mats.append(M_op)
            by_deg_mats[d] = mats

    n_Le = len(by_deg_mats[0]) + len(by_deg_mats[2])
    n_Lo = len(by_deg_mats[-1]) + len(by_deg_mats[1]) + len(by_deg_mats[3])
    assert (len(by_deg_mats[-1]), len(by_deg_mats[0]), len(by_deg_mats[1]), len(by_deg_mats[2]), len(by_deg_mats[3]), len(by_deg_mats[4])) == (5, 24, 45, 40, 15, 0)

    def mat_anticomm_rank(mats1, mats2):
        vecs = []
        for A in mats1:
            for B in mats2:
                vecs.append((A @ B + B @ A).ravel())
        return int(np.sum(np.linalg.svd(np.array(vecs), compute_uv=False) > 1e-8))

    exp_ll = {
        "{L_d-1_5bar, L_d1_45} -> L_d0_24": [mat_anticomm_rank(by_deg_mats[-1], by_deg_mats[1]), len(by_deg_mats[0])],
        "{L_d-1_5bar, L_d3_15bar} -> L_d2_40bar": [mat_anticomm_rank(by_deg_mats[-1], by_deg_mats[3]), len(by_deg_mats[2])],
        "{L_d1_45, L_d1_45} -> L_d2_40bar": [mat_anticomm_rank(by_deg_mats[1], by_deg_mats[1]), len(by_deg_mats[2])],
    }
    assert mat_anticomm_rank(by_deg_mats[-1], by_deg_mats[-1]) == 0
    assert mat_anticomm_rank(by_deg_mats[1], by_deg_mats[3]) == 0
    assert mat_anticomm_rank(by_deg_mats[3], by_deg_mats[3]) == 0

    def mat_lp_rank(mats_L, k_in):
        mons = [m for m in range(32) if bin(m).count("1") == k_in]
        vecs = []
        for A in mats_L:
            for m in mons:
                vecs.append(A[:, m])
        return int(np.sum(np.linalg.svd(np.array(vecs), compute_uv=False) > 1e-8))

    exp_lp = {
        "{L_d-1_5bar, P_k2} -> P_k1": [mat_lp_rank(by_deg_mats[-1], 2), math.comb(5, 1)],
        "{L_d-1_5bar, P_k4} -> P_k3": [mat_lp_rank(by_deg_mats[-1], 4), math.comb(5, 3)],
        "{L_d1_45, P_k2} -> P_k3": [mat_lp_rank(by_deg_mats[1], 2), math.comb(5, 3)],
    }
    assert mat_lp_rank(by_deg_mats[-1], 0) == 0 and mat_lp_rank(by_deg_mats[1], 0) == 0 and mat_lp_rank(by_deg_mats[3], 0) == 0
    assert mat_lp_rank(by_deg_mats[1], 4) == 0 and mat_lp_rank(by_deg_mats[3], 2) == 0 and mat_lp_rank(by_deg_mats[3], 4) == 0

    # Directly construct BOTH P_even and P_odd in the 256x256 8-variable CAR algebra,
    # and compute ALL 48 x 48 pairs {P_odd, P_odd} directly!
    P_even_256 = [mon_L8_op(m) @ I8_ops[5 + p] for p in range(3) for m in range(32) if (bin(m).count("1") - 1) % 2 == 0]
    P_odd_256 = [mon_L8_op(m) @ I8_ops[5 + p] for p in range(3) for m in range(32) if (bin(m).count("1") - 1) % 2 == 1]
    n_Pe = len(P_even_256)
    n_Po = len(P_odd_256)
    n_even = n_Le + n_Pe
    n_odd = n_Lo + n_Po
    n_tot = n_even + n_odd
    assert n_Pe == 48 and n_Po == 48
    pp_max_err = 0.0
    for i1 in range(n_Po):
        for i2 in range(i1, n_Po):
            ac_pp = P_odd_256[i1] @ P_odd_256[i2] + P_odd_256[i2] @ P_odd_256[i1]
            if ac_pp.nnz > 0:
                pp_max_err = max(pp_max_err, float(np.max(np.abs(ac_pp.data))))
    pp_zero_ind = int(pp_max_err < 1e-12)
    assert pp_zero_ind == 1

    s2a = p2.get("part_2a_superalgebra_maurer_cartan")
    exp_s2a_keys = {
        "dim_total", "dim_even", "dim_odd", "dim_L_even", "dim_L_odd",
        "dim_P_even", "dim_P_odd", "maurer_cartan_LL_ranks",
        "maurer_cartan_LP_ranks_per_dir", "maurer_cartan_PP_identically_zero",
    }
    if not isinstance(s2a, dict) or set(s2a.keys()) != exp_s2a_keys:
        discrepancies.append(f"Front2 2A keys mismatch: {sorted(s2a.keys()) if isinstance(s2a, dict) else None}")
    elif (n_tot, n_even, n_odd, n_Le, n_Lo, n_Pe, n_Po, exp_ll, exp_lp, pp_zero_ind) != (
        s2a["dim_total"], s2a["dim_even"], s2a["dim_odd"], s2a["dim_L_even"], s2a["dim_L_odd"],
        s2a["dim_P_even"], s2a["dim_P_odd"], s2a["maurer_cartan_LL_ranks"],
        s2a["maurer_cartan_LP_ranks_per_dir"], s2a["maurer_cartan_PP_identically_zero"],
    ):
        discrepancies.append("Front2 2A CAR superalgebra MC mismatch")

    # 2B: Unified 256x256 8-variable CAR matrix anticommutator check of ALL 45 neutral pairs!
    H5b_M = I_ops[4]
    H5b_256 = I8_ops[4]
    H45_256 = (
        L8_ops[0] @ L8_ops[4] @ I8_ops[0]
        + L8_ops[1] @ L8_ops[4] @ I8_ops[1]
        + L8_ops[2] @ L8_ops[4] @ I8_ops[2]
        - 3.0 * L8_ops[3] @ L8_ops[4] @ I8_ops[3]
    )
    H15b_256 = L8_ops[0] @ L8_ops[1] @ L8_ops[2] @ L8_ops[3] @ I8_ops[4]
    ac_5_45_256 = H5b_256 @ H45_256 + H45_256 @ H5b_256
    Q3_op_256 = -L8_ops[0] @ I8_ops[0] - L8_ops[1] @ I8_ops[1] - L8_ops[2] @ I8_ops[2] + 3.0 * L8_ops[3] @ I8_ops[3]
    diff_q3 = ac_5_45_256 - Q3_op_256
    car_q3_err = 0.0 if diff_q3.nnz == 0 else float(np.max(np.abs(diff_q3.data)))
    assert car_q3_err < 1e-13
    diag_5 = [int(round(ac_5_45_256[1 << i, 1 << i])) for i in range(5)]
    equals_3_qem = int(diag_5 == [-1, -1, -1, 3, 0])

    neut_256 = [
        ("H_5bar", H5b_256),
        ("H_45", H45_256),
        ("H_15bar", H15b_256),
        ("P0_1", I8_ops[5]),
        ("P1_1", I8_ops[6]),
        ("P2_1", I8_ops[7]),
        ("P0_5bar_neut", mon_L8_op(0b01111) @ I8_ops[5]),
        ("P1_5bar_neut", mon_L8_op(0b01111) @ I8_ops[6]),
        ("P2_5bar_neut", mon_L8_op(0b01111) @ I8_ops[7]),
    ]
    n_neut = len(neut_256)
    n_pairs_ind = 0
    nz_pairs = []
    bad_idx = set()
    for i in range(n_neut):
        n1, M1 = neut_256[i]
        for j in range(i, n_neut):
            n2, M2 = neut_256[j]
            n_pairs_ind += 1
            ac_m = M1 @ M2 + M2 @ M1
            norm = 0.0 if ac_m.nnz == 0 else float(np.max(np.abs(ac_m.data)))
            if norm > 1e-12:
                nz_pairs.append([n1, n2])
                bad_idx.add((i, j))
                bad_idx.add((j, i))
    # Dynamically enumerate maximal cliques from computed bad_idx (ZERO hardcoded branch lists!)
    cliques_ind = []
    for mask in range(1, 1 << n_neut):
        S = [i for i in range(n_neut) if (mask >> i) & 1]
        if all((a, b) not in bad_idx for a in S for b in S):
            cliques_ind.append(set(S))
    max_cl = [sorted(c) for c in cliques_ind if not any(c < c2 for c2 in cliques_ind)]
    exp_branches = [[neut_256[i][0] for i in cl] for cl in max_cl]
    assert nz_pairs == [["H_5bar", "H_45"]] and len(exp_branches) == 2

    s2b = p2.get("part_2b_electric_charge_mc_theorem")
    exp_s2b_keys = {
        "n_neutral_scalars_reading_B", "n_unordered_pairs_including_squares",
        "n_zero_pairs", "n_nonzero_pairs", "unique_nonzero_pair",
        "H5bar_H45_bracket_sl5_diag", "H5bar_H45_equals_3_Qem",
        "n_maximal_mc_vacuum_branches", "maximal_mc_branch_dims", "maximal_mc_branches",
    }
    if not isinstance(s2b, dict) or set(s2b.keys()) != exp_s2b_keys:
        discrepancies.append(f"Front2 2B keys mismatch: {sorted(s2b.keys()) if isinstance(s2b, dict) else None}")
    elif (n_neut, n_pairs_ind, n_pairs_ind - len(nz_pairs), len(nz_pairs), nz_pairs[0], diag_5, equals_3_qem, len(exp_branches), [len(b) for b in exp_branches], exp_branches) != (
        s2b["n_neutral_scalars_reading_B"], s2b["n_unordered_pairs_including_squares"],
        s2b["n_zero_pairs"], s2b["n_nonzero_pairs"], s2b["unique_nonzero_pair"],
        s2b["H5bar_H45_bracket_sl5_diag"], s2b["H5bar_H45_equals_3_Qem"],
        s2b["n_maximal_mc_vacuum_branches"], s2b["maximal_mc_branch_dims"], s2b["maximal_mc_branches"],
    ):
        discrepancies.append("Front2 2B neutral Higgs MC mismatch")

    # 2C: Disjoint Complex Matrix Character Traces (W_2, W_3) + 4D Discrete Torus Integration (Yukawas!)
    # Torus integration over (Z/13Z)^4 in T^4 subset SU(5): z_0..z_3 in {e^{2pi i k/13}}, z_4 = prod(z_i^-1).
    # Exact Nyquist bound: |Delta|^2 has max per-coordinate exponent 8, M_a*M_b <= 2, scalar <= 2 => 8+2+2 = 12 < 13!
    G_ord = 13
    roots = np.exp(2j * math.pi * np.arange(G_ord) / G_ord)
    grid = np.array(list(itertools.product(range(G_ord), repeat=4)), dtype=int)  # 28561 x 4
    z0, z1, z2, z3 = roots[grid[:, 0]], roots[grid[:, 1]], roots[grid[:, 2]], roots[grid[:, 3]]
    z4 = np.conj(z0 * z1 * z2 * z3)
    Z5 = np.stack([z0, z1, z2, z3, z4], axis=1)  # 28561 x 5

    # Vandermonde |Delta(z)|^2 / 120
    vand = np.ones(len(Z5), dtype=complex)
    for i in range(5):
        for j in range(i + 1, 5):
            vand *= (Z5[:, i] - Z5[:, j])
    haar_w = (np.abs(vand) ** 2) / (120.0 * (G_ord ** 4))
    assert abs(float(np.sum(haar_w)) - 1.0) < 1e-11

    def char_ext(k, Z):
        """Character of Lambda^k(C^5) evaluated on torus points Z (M x 5)."""
        if k == 0:
            return np.ones(len(Z), dtype=complex)
        out = np.zeros(len(Z), dtype=complex)
        for comb in itertools.combinations(range(5), k):
            prod = np.ones(len(Z), dtype=complex)
            for idx in comb:
                prod *= Z[:, idx]
            out += prod
        return out

    def char_V_letter(k, Z):
        """Character of Lambda^k(C^5) (x) (C^5)* / Lambda^{k-1}(C^5)."""
        c_dual = np.sum(np.conj(Z), axis=1)
        res = char_ext(k, Z) * c_dual
        if k >= 1:
            res = res - char_ext(k - 1, Z)
        return res

    # Exact complex character evaluation at W_2^r and W_3^r (ZERO weight peeling!)
    w3 = cmath.exp(2j * math.pi / 3)
    Z_W2 = np.array([[1, 1, 1, 1, 1], [1, 1, 1, -1, -1]], dtype=complex)
    Z_W3 = np.array([[1, 1, 1, 1, 1], [w3, w3, w3, 1, 1], [w3.conjugate(), w3.conjugate(), w3.conjugate(), 1, 1]], dtype=complex)

    def wilson_h0_from_char(char_fn):
        c2 = char_fn(Z_W2)
        c3 = char_fn(Z_W3)
        h0_2 = int(round(np.mean(c2).real))
        h0_3 = int(round(np.mean(c3).real))
        assert abs(np.mean(c2) - h0_2) < 1e-11 and abs(np.mean(c3) - h0_3) < 1e-11
        dim = int(round(c2[0].real))
        return dim, h0_2, dim - h0_2, h0_3, dim - h0_3

    M_chars = {"1": char_ext(0, Z5), "10": char_ext(2, Z5), "5bar": char_ext(4, Z5)}
    pairs = list(itertools.combinations_with_replacement(["1", "10", "5bar"], 2))

    def torus_yukawas(char_fn):
        ch = char_fn(Z5)
        y_dir = []
        y_cnj = []
        for a, b in pairs:
            v_d = np.sum(haar_w * M_chars[a] * M_chars[b] * ch)
            v_c = np.sum(haar_w * M_chars[a] * M_chars[b] * np.conj(ch))
            id_d = int(round(v_d.real))
            id_c = int(round(v_c.real))
            assert abs(v_d - id_d) < 1e-10 and abs(v_c - id_c) < 1e-10
            if id_d > 0:
                y_dir.append(f"{a}*{b}")
            if id_c > 0:
                y_cnj.append(f"{a}*{b}")
        return y_dir, y_cnj

    spec_A = [
        ("24_L_d0", 1, lambda Z: char_V_letter(1, Z)),
        ("40bar_L_d2", 1, lambda Z: char_V_letter(3, Z)),
        ("5_P_k1", 3, lambda Z: char_ext(1, Z)),
        ("10bar_P_k3", 3, lambda Z: char_ext(3, Z)),
        ("1_P_k5", 3, lambda Z: char_ext(5, Z)),
    ]
    spec_B = [
        ("5bar_L_d-1", 1, lambda Z: char_V_letter(0, Z)),
        ("45_L_d1", 1, lambda Z: char_V_letter(2, Z)),
        ("15bar_L_d3", 1, lambda Z: char_V_letter(4, Z)),
        ("1_P_k0", 3, lambda Z: char_ext(0, Z)),
        ("10_P_k2", 3, lambda Z: char_ext(2, Z)),
        ("5bar_P_k4", 3, lambda Z: char_ext(4, Z)),
    ]

    # Disjoint SM character verification: evaluate explicit sum of SM pieces on 20 well-separated
    # torus points (|u_i - u_j| >= 0.25 and sum(th[:3]) in (1.2, 1.8) < pi -> zero branch cut!).
    rng_ch = np.random.default_rng(2026122699)
    n_pts = 20
    base_th = np.array([0.15, 0.55, 0.95, 0.25])
    th_sm = base_th[None, :] + rng_ch.uniform(-0.04, 0.04, size=(n_pts, 4))
    z_sm_pos = np.zeros((n_pts, 5), dtype=complex)
    z_sm_pos[:, :4] = np.exp(1j * th_sm)
    z_sm_pos[:, 4] = np.exp(-1j * np.sum(th_sm, axis=1))

    def su3_char(p, q, zc):
        det = zc[:, 0] * zc[:, 1] * zc[:, 2]
        d13 = det ** (1.0 / 3.0)
        u = zc / d13[:, None]
        exps = (p + q + 2, q + 1, 0)
        num = np.zeros(len(zc), dtype=complex)
        den = (u[:, 0] - u[:, 1]) * (u[:, 0] - u[:, 2]) * (u[:, 1] - u[:, 2])
        for perm in itertools.permutations(range(3)):
            sgn = -1.0 if sum(1 for i in range(3) for j in range(i + 1, 3) if perm[i] > perm[j]) & 1 else 1.0
            num += sgn * (u[:, perm[0]] ** exps[0]) * (u[:, perm[1]] ** exps[1]) * (u[:, perm[2]] ** exps[2])
        return num / den

    def sm_piece_char(pc, Z):
        p, q = pc["su3_pq"]
        d2 = pc["su2_dim"]
        y6 = pc["Y6"]
        c3 = su3_char(p, q, Z[:, :3])
        det2 = Z[:, 3] * Z[:, 4]
        w_sq = np.sqrt(det2)
        v0 = Z[:, 3] / w_sq
        v1 = Z[:, 4] / w_sq
        c2 = np.zeros(len(Z), dtype=complex)
        for r in range(d2):
            c2 += (v0 ** (d2 - 1 - r)) * (v1 ** r)
        return c3 * c2 * (det2 ** (y6 / 6.0))

    s2c = p2.get("part_2c_wilson_line_triality_filter")
    if not isinstance(s2c, dict) or set(s2c.keys()) != {"reading_A_even_112", "reading_B_odd_113"}:
        discrepancies.append("Front2 2C top keys mismatch")

    exp_tot_keys = {
        "total_states", "sm_singlets", "letter_sm_singlets",
        "W2_H0_light", "W2_H1Todd_light", "W3_H0_light", "W3_H1Todd_light",
        "W3_H0_nonzero_triality_states", "W2_H0_nonzero_triality_states",
        "W2_H1Todd_nonzero_triality_states", "W2_H0_higgs_doublets", "W3_H0_higgs_doublets",
    }
    exp_irrep_keys = {
        "name", "multiplicity", "yukawa_direct", "yukawa_conj", "dim", "n_sm_pieces",
        "sm_singlets", "W2_H0_light", "W2_H1Todd_light", "W3_H0_light", "W3_H1Todd_light",
        "W3_H0_nonzero_triality_states", "W2_H0_nonzero_triality_states",
        "W2_H1Todd_nonzero_triality_states", "W2_H0_higgs_doublets", "W3_H0_higgs_doublets",
        "pieces",
    }
    exp_piece_keys = {"su3_pq", "su3_dim", "su2_dim", "Y6", "W2_phase", "W3_phase"}
    max_char_err = 0.0
    readings_checked = 0
    if isinstance(s2c, dict):
        for rkey, spec in (("reading_A_even_112", spec_A), ("reading_B_odd_113", spec_B)):
            rblk = s2c.get(rkey)
            if not isinstance(rblk, dict) or set(rblk.keys()) != {"irreps", "totals"}:
                discrepancies.append(f"Front2 2C {rkey} section keys mismatch")
            if not isinstance(rblk, dict):
                continue
            readings_checked += 1
            irreps_list = rblk.get("irreps") if isinstance(rblk.get("irreps"), list) else []
            if [r.get("name") if isinstance(r, dict) else None for r in irreps_list] != [s[0] for s in spec]:
                discrepancies.append(f"Front2 2C {rkey} irrep names mismatch")
            tot_check = Counter()
            all_irreps_valid = len(irreps_list) == len(spec)
            for rec, (name, mult, ch_fn) in zip(irreps_list, spec):
                if not isinstance(rec, dict) or set(rec.keys()) != exp_irrep_keys:
                    discrepancies.append(f"Front2 2C irrep keys mismatch on {rkey} {name}")
                    all_irreps_valid = False
                    continue
                dim, w2_0, w2_1, w3_0, w3_1 = wilson_h0_from_char(ch_fn)
                y_d, y_c = torus_yukawas(ch_fn)
                pcs = rec["pieces"]
                if not isinstance(pcs, list):
                    discrepancies.append(f"Front2 2C pieces not a list on {name}")
                    all_irreps_valid = False
                    continue
                if rec["n_sm_pieces"] != len(pcs):
                    discrepancies.append(f"Front2 2C n_sm_pieces mismatch on {name}")
                # Strictly validate dominant non-negative integer weights, positive dims, dimension sum,
                # canonical piece ordering, and exact piece-summed W_2/W_3 totals (closes negative-weight forgery!).
                ch_su5 = ch_fn(z_sm_pos)
                ch_sm_sum = np.zeros(n_pts, dtype=complex)
                pieces_valid = True
                dim_sum = 0
                pc_w2_0 = pc_w2_1 = pc_w3_0 = pc_w3_1 = 0
                for pc in pcs:
                    if not isinstance(pc, dict) or set(pc.keys()) != exp_piece_keys:
                        discrepancies.append(f"Front2 2C piece keys mismatch on {name}")
                        pieces_valid = False
                        continue
                    pq = pc["su3_pq"]
                    d3, d2, y6, ph2, ph3 = pc["su3_dim"], pc["su2_dim"], pc["Y6"], pc["W2_phase"], pc["W3_phase"]
                    if not (
                        isinstance(pq, list) and len(pq) == 2
                        and type(pq[0]) is int and type(pq[1]) is int and pq[0] >= 0 and pq[1] >= 0
                        and type(d3) is int and d3 >= 1
                        and type(d2) is int and d2 >= 1
                        and type(y6) is int and type(ph2) is int and type(ph3) is int
                    ):
                        discrepancies.append(f"Front2 2C non-dominant or non-positive piece on {name}: {pc}")
                        pieces_valid = False
                        continue
                    p, q = pq
                    if (
                        d3 != (p + 1) * (q + 1) * (p + q + 2) // 2
                        or ph3 != (p - q) % 3
                        or ph2 != (d2 - 1) % 2
                    ):
                        discrepancies.append(f"Front2 2C piece invariants mismatch on {name}")
                        pieces_valid = False
                    dt = d3 * d2
                    dim_sum += dt
                    if ph2 == 0:
                        pc_w2_0 += dt
                    else:
                        pc_w2_1 += dt
                    if ph3 == 0:
                        pc_w3_0 += dt
                    else:
                        pc_w3_1 += dt
                    ch_sm_sum += sm_piece_char(pc, z_sm_pos)
                if not pieces_valid:
                    all_irreps_valid = False
                    continue
                if dim_sum != dim or (pc_w2_0, pc_w2_1, pc_w3_0, pc_w3_1) != (w2_0, w2_1, w3_0, w3_1):
                    discrepancies.append(f"Front2 2C piece dim/Wilson sum mismatch on {name}")
                canon_pieces = sorted(
                    pcs,
                    key=lambda z: (z["su3_dim"] * z["su2_dim"], z["Y6"], z["su3_pq"][0], z["su3_pq"][1]),
                )
                if pcs != canon_pieces:
                    discrepancies.append(f"Front2 2C non-canonical piece ordering on {name}")
                err_ch = float(np.max(np.abs(ch_su5 - ch_sm_sum)))
                max_char_err = max(max_char_err, err_ch)
                if err_ch >= 1e-12:
                    discrepancies.append(f"Front2 2C SM character decomposition mismatch on {name}: err={err_ch:.2e}")

                sm_s = sum(1 for pc in pcs if pc["su3_pq"] == [0, 0] and pc["su2_dim"] == 1 and pc["Y6"] == 0)
                w3_nz = sum(pc["su3_dim"] * pc["su2_dim"] for pc in pcs if pc["W3_phase"] == 0 and (pc["su3_pq"][0] - pc["su3_pq"][1]) % 3 != 0)
                w2_0_nz = sum(pc["su3_dim"] * pc["su2_dim"] for pc in pcs if pc["W2_phase"] == 0 and (pc["su3_pq"][0] - pc["su3_pq"][1]) % 3 != 0)
                w2_1_nz = sum(pc["su3_dim"] * pc["su2_dim"] for pc in pcs if pc["W2_phase"] == 1 and (pc["su3_pq"][0] - pc["su3_pq"][1]) % 3 != 0)
                w2_hd = sum(1 for pc in pcs if pc["W2_phase"] == 0 and pc["su3_pq"] == [0, 0] and pc["su2_dim"] == 2 and abs(pc["Y6"]) == 3)
                w3_hd = sum(1 for pc in pcs if pc["W3_phase"] == 0 and pc["su3_pq"] == [0, 0] and pc["su2_dim"] == 2 and abs(pc["Y6"]) == 3)

                if (mult, dim, sm_s, w2_0, w2_1, w3_0, w3_1, w3_nz, w2_0_nz, w2_1_nz, w2_hd, w3_hd, y_d, y_c) != (
                    rec["multiplicity"], rec["dim"], rec["sm_singlets"], rec["W2_H0_light"], rec["W2_H1Todd_light"],
                    rec["W3_H0_light"], rec["W3_H1Todd_light"], rec["W3_H0_nonzero_triality_states"],
                    rec["W2_H0_nonzero_triality_states"], rec["W2_H1Todd_nonzero_triality_states"],
                    rec["W2_H0_higgs_doublets"], rec["W3_H0_higgs_doublets"],
                    rec["yukawa_direct"], rec["yukawa_conj"],
                ):
                    discrepancies.append(f"Front2 2C mismatch on {rkey} {name}")
                tot_check["total_states"] += mult * dim
                tot_check["sm_singlets"] += mult * sm_s
                if "_L_" in name:
                    tot_check["letter_sm_singlets"] += mult * sm_s
                tot_check["W2_H0_light"] += mult * w2_0
                tot_check["W2_H1Todd_light"] += mult * w2_1
                tot_check["W3_H0_light"] += mult * w3_0
                tot_check["W3_H1Todd_light"] += mult * w3_1
                tot_check["W3_H0_nonzero_triality_states"] += mult * w3_nz
                tot_check["W2_H0_nonzero_triality_states"] += mult * w2_0_nz
                tot_check["W2_H1Todd_nonzero_triality_states"] += mult * w2_1_nz
                tot_check["W2_H0_higgs_doublets"] += mult * w2_hd
                tot_check["W3_H0_higgs_doublets"] += mult * w3_hd
            totals_blk = rblk.get("totals")
            if not isinstance(totals_blk, dict) or set(totals_blk.keys()) != exp_tot_keys:
                discrepancies.append(f"Front2 2C totals keys mismatch on {rkey}")
            elif all_irreps_valid and {k: tot_check[k] for k in exp_tot_keys} != totals_blk:
                discrepancies.append(f"Front2 2C totals mismatch on {rkey}")

    # 2D: Fresh-seed Mezzadri Haar check (seed 2026122692)
    rng = np.random.default_rng(2026122692)
    Q3 = np.diag([-1.0, -1.0, -1.0, 3.0, 0.0]).astype(complex)
    U5 = haar_u_mezzadri(rng, 5)
    Q3s = U5 @ Q3 @ U5.conj().T
    assert np.max(np.abs(Q3 - Q3s)) > 1e-3
    d_q3 = float(max(abs(a - b) for a, b in zip(sorted(np.linalg.eigvals(Q3).real), sorted(np.linalg.eigvals(Q3s).real))))
    assert d_q3 < 1e-12

    # Build 24x45 ad_{H_5bar} directly from our 32x32 CAR matrices!
    # Orthonormalize L_d0 (24) and L_d1 (45) in Frobenius inner product on 32x32 matrices:
    def ortho_mats(mats):
        V = np.array([A.ravel() for A in mats]).T  # 1024 x k
        Q, _ = np.linalg.qr(V)
        return Q

    Q24 = ortho_mats(by_deg_mats[0])   # 1024 x 24
    Q45 = ortho_mats(by_deg_mats[1])   # 1024 x 45
    ad_cols = []
    for j in range(45):
        M45 = Q45[:, j].reshape(32, 32)
        ad_cols.append((H5b_M @ M45 + M45 @ H5b_M).ravel())
    A_car = (Q24.T @ np.column_stack(ad_cols)).astype(complex)  # 24 x 45
    U24 = haar_u_mezzadri(rng, 24)
    U45 = haar_u_mezzadri(rng, 45)
    A_cars = U24 @ A_car @ U45.conj().T
    assert np.max(np.abs(A_car - A_cars)) > 1e-3
    d_ad = float(np.max(np.abs(np.linalg.svd(A_car, compute_uv=False) - np.linalg.svd(A_cars, compute_uv=False))))
    assert d_ad < 1e-12

    return {
        "car_Q3_em_max_err": car_q3_err,
        "sm_character_max_err": max_char_err,
        "neutral_pairs_checked": n_pairs_ind,
        "readings_checked": readings_checked,
        "haar_diffs": {"Q3_em_U5": d_q3, "ad_H5bar_24x45_U24_U45": d_ad},
    }


def main():
    print("================ M68 DISJOINT ZERO-TRUST COUNTERCHECK ================")
    discrepancies = []
    r1 = check_front1(discrepancies)
    print(
        f"  [Front 1] Checked {r1['runs_checked']} runs ({r1['single_syllable_checked']} single + {r1['multi_syllable_checked']} multi), "
        f"FFF GL(4,Z) inv classes={r1['fff_gl4z_involution_classes']} | Haar={ {k: f'{v:.2e}' for k, v in r1['haar_diffs'].items()} }"
    )
    r2 = check_front2(discrepancies)
    print(
        f"  [Front 2] Checked 32x32/256x256 CAR (Q3_em err={r2['car_Q3_em_max_err']:.2e}), SM char err={r2['sm_character_max_err']:.2e}, "
        f"{r2['neutral_pairs_checked']} neutral MC pairs, {r2['readings_checked']} readings | Haar={ {k: f'{v:.2e}' for k, v in r2['haar_diffs'].items()} }"
    )

    payload = {
        "countercheck": "M68 Disjoint Zero-Trust Countercheck (Front 1 P-932 & Front 2 B2088 Scalars / MC / W_3)",
        "discrepancy_count": len(discrepancies),
        "discrepancies": discrepancies,
        "front1_summary": r1,
        "front2_summary": r2,
        "score": "0 of 19",
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Discrepancies: {len(discrepancies)} | Wrote {OUT_JSON}")
    if discrepancies:
        for d in discrepancies:
            print(f"  DISCREPANCY: {d}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
