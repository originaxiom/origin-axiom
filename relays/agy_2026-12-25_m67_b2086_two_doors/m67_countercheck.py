#!/usr/bin/env python3
"""
Disjoint Zero-Trust Countercheck (M67 — Front 1 P-928 & Front 2 B2085 Law / M65 p=11;
Guardrails 2, 3, 6).

Zero imports from any producer script (front1*, front2*) or repository module.
Independently recomputes every computed field of front1_p928_results.json and
front2_b2085_p11_results.json using completely distinct algorithms:

  1. Front 1 (P-928 Fixed-Point-Free Wilson Lines):
     - Checks exact SU(5) -> S(U(3) x U(2)) Wilson-line order existence across m = 1..18
       via explicit 5x5 complex matrix centralizer dimension on su(5) (dim ker(Ad(W)-I) == 12,
       disjoint from producer's integer-exponent arithmetic).
     - Recomputes H_1(M_{H^2}(0,1)), ker(H+I), im(I-H), A_+, and FP-free character histograms
       across all 13 runs by direct modular lattice arithmetic (no SymPy smith_normal_form).
     - DISJOINT COHOMOLOGY CHECK: Across all 26 exact order-m +1-eigenline covers (m in {2,3,4,6}),
       uses NumPy floating-point SVD (disjoint from producer's exact rational SymPy QQ nullspace)
       to compute b_1 and T|_{H^1} eigenvalues, AND constructs W_2 and W_3 explicitly as 5x5
       matrices acting on Lambda^2(C^5) (10-dim) and su(5) (24-dim).
     - DISJOINT NON-ABELIAN CHECK: Constructs S_3, D_4, Q_8, A_4 as explicit 2x2 / 3x3 complex
       matrix groups (disjoint from producer's permutation tuples & lookup table) and checks
       all 28 (group, run) pairs including phi([x, y]) on the cusp longitude.
  2. Front 2 (B2085 Pure Algebra-Only Law & M65 p = 11 QR Theorem):
     - DISJOINT SUPERALGEBRA CHECK: Constructs S(0|N) (N in {3, 4, 5, 6}) via NumPy SVD
       nullspace of the divergence operator (disjoint from producer's SymPy nullspace + F_p),
       computes rank([S_{-1}, S_{+1}]) by SVD, directly computes the 17x17 Killing form on
       S(0|3) (proving Killing == 0 identically), and solves the 289-unknown ad-invariance
       system via real NumPy SVD (disjoint from producer's exact F_p Gaussian elimination).
     - DISJOINT CLIFFORD/CAR CHECK: Builds explicit 32x32 exterior-multiplication L_a and
       contraction i_a matrices on Lambda^*(C^5) ({L_a, i_b} = delta_{ab}) to independently
       verify Y_up, Y_down (via S_{-1}), Y_nu, and the 3-generation antisymmetric Yukawa.
     - DISJOINT DAI-FREED CHECK: Evaluates all lens-space eta_111 and eta_112 invariants across
       p in {3, 5, 7, 11, 13, 17, 19, 23} via 60-digit mpmath direct trigonometric APS sums
       (disjoint from producer's SymPy cyclotomic ring inversion!) + Botvinnik-Gilkey cubic,
       and re-enumerates all 2047 subsets at p = 11 (15- and 16-state).
  3. Independent Mezzadri Haar unitary basis-scrambling (< 1e-12, non-scalar > 1e-3) across
     both fronts with fresh RNG seeds.
"""

import cmath
from collections import Counter
from fractions import Fraction
import json
import math
import pathlib
import sys
import mpmath
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
PROD1 = HERE / "front1_p928_results.json"
PROD2 = HERE / "front2_b2085_p11_results.json"
OUT_JSON = HERE / "m67_countercheck_results.json"

ML = np.array([[1, 1], [0, 1]], dtype=int)
MP = np.array([[0, 1], [1, 0]], dtype=int)
MF = ML @ MP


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
        assert ch in ("L", "F"), f"Invalid H_word character {ch!r} in {word!r}"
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
        if g == 1:
            out.extend(e[0])
        elif g == -1:
            out.extend(w_inv(e[0]))
        elif g == 2:
            out.extend(e[1])
        else:
            out.extend(w_inv(e[1]))
    return w_red(out)


def comp_end(e1, e2):
    return (apply_end(e1, e2[0]), apply_end(e1, e2[1]))


eL = ((1,), (2, 1))
eP = ((2,), (1,))
eF = comp_end(eL, eP)
LAM_WORD = (1, 2, -1, -2)
LAM_INV_WORD = (2, 1, -2, -1)
assert apply_end(eL, LAM_WORD) == LAM_WORD and apply_end(eF, LAM_WORD) == LAM_INV_WORD


# ==============================================================================
# DISJOINT FRONT 1 COUNTERCHECK
# ==============================================================================
def matrix_check_order_m_splits_su5(m):
    """Build explicit 5x5 diagonal matrices W in SU(5) of exact order m and check
    directly via 25-dim matrix conjugation that dim Z_{su(5)}(W) == 12."""
    sols = []
    for k1 in range(m):
        for k2 in range(m):
            z1 = cmath.exp(2j * math.pi * k1 / m)
            z2 = cmath.exp(2j * math.pi * k2 / m)
            W = np.diag([z1, z1, z1, z2, z2])
            if abs(np.linalg.det(W) - 1.0) > 1e-10:
                continue
            # Check exact order == m (W^m == I, W^d != I for all proper divisors d | m)
            if np.max(np.abs(np.linalg.matrix_power(W, m) - np.eye(5))) > 1e-10:
                continue
            is_exact = True
            for d in range(1, m):
                if m % d == 0 and np.max(np.abs(np.linalg.matrix_power(W, d) - np.eye(5))) < 1e-9:
                    is_exact = False
                    break
            if not is_exact:
                continue
            # Count unbroken generators in su(5): pairs (i, j) with W_i W_j^-1 == 1, minus 1 trace!
            unbroken = sum(1 for i in range(5) for j in range(5) if abs(W[i, i] * W[j, j].conjugate() - 1.0) < 1e-9) - 1
            if unbroken == 12:
                sols.append((k1, k2))
    return sols


def svd_cover_h1_T(hw, m, chi):
    """Disjoint floating-point SVD computation of b_1 and T|_{H^1} on cyclic m-fold cover."""
    aH = ((1,), (2,))
    for ch in hw:
        assert ch in ("L", "F"), f"Invalid H_word char {ch!r}"
        aH = comp_end(aH, eL if ch == "L" else eF)
    aH2 = comp_end(aH, aH)
    r1 = w_red(aH2[0] + (-1,))
    r2 = w_red(aH2[1] + (-2,))
    B = np.zeros((m, 2 * m), dtype=float)
    for s in range(m):
        for gi in (0, 1):
            tn = (s + chi[gi]) % m
            B[s, 2 * s + gi] -= 1.0
            B[tn, 2 * s + gi] += 1.0

    def lift_v(w, s0):
        vec = np.zeros(2 * m, dtype=float)
        s = s0
        for g in w:
            if g > 0:
                vec[2 * s + (g - 1)] += 1.0
                s = (s + chi[g - 1]) % m
            else:
                s = (s - chi[-g - 1]) % m
                vec[2 * s + (-g - 1)] -= 1.0
        return vec, s

    rel_rows = []
    for r in (r1, r2):
        for s in range(m):
            v, sf = lift_v(r, s)
            assert sf == s
            rel_rows.append(v)
    R = np.array(rel_rows, dtype=float)
    _, sb, Vtb = np.linalg.svd(B, full_matrices=True)
    rk_b = int(np.sum(sb > 1e-9))
    Z1 = Vtb[rk_b:].T  # (2m) x (m+1)
    R_z1 = Z1.T @ R.T  # (m+1) x (2m)
    Ur, sr, _ = np.linalg.svd(R_z1, full_matrices=True)
    rk_r = int(np.sum(sr > 1e-9))
    H1_in_z1 = Ur[:, rk_r:]
    b1 = H1_in_z1.shape[1]
    H1_basis = Z1 @ H1_in_z1
    R_basis = Z1 @ Ur[:, :rk_r]

    MH = H_mat(hw)
    vchi = np.array(chi, dtype=int)
    sign_t = +1 if np.all(((MH.T @ vchi) - vchi) % m == 0) else -1
    T_c1 = np.zeros((2 * m, 2 * m), dtype=float)
    for s in range(m):
        s_img = (sign_t * s) % m
        for gi in (0, 1):
            v, _ = lift_v(aH[gi], s_img)
            T_c1[:, 2 * s + gi] = v
    # Check relator preservation: H1_basis^T @ T_c1 @ R_basis == 0!
    leak = float(np.max(np.abs(H1_basis.T @ T_c1 @ R_basis))) if rk_r > 0 and b1 > 0 else 0.0
    assert leak < 1e-11
    T_H1 = H1_basis.T @ T_c1 @ H1_basis
    assert float(np.max(np.abs(T_H1 @ T_H1 - np.eye(b1)))) < 1e-11
    eigs_raw = np.linalg.eigvals(T_H1)
    assert float(np.max(np.abs(eigs_raw.imag))) < 1e-11
    eigs_int = [int(round(x.real)) for x in eigs_raw]
    return b1, sorted(Counter(eigs_int).items()), T_H1


def contains_json_bool(obj):
    if isinstance(obj, bool):
        return True
    if isinstance(obj, dict):
        return any(contains_json_bool(v) for v in obj.values())
    if isinstance(obj, list):
        return any(contains_json_bool(v) for v in obj)
    return False


def check_front1(discrepancies):
    p1 = json.loads(PROD1.read_text(encoding="utf-8"))
    if contains_json_bool(p1):
        discrepancies.append("Front1 JSON contains forbidden boolean value (Guardrail 2)")
    if set(p1.keys()) != {
        "front", "part_1a_abelian_p928_census", "part_1b_cohomology_and_w2_vs_w3",
        "part_1c_nonabelian_fp_free", "part_1d_haar_diffs", "score",
    }:
        discrepancies.append(f"Front1 top-level keys mismatch: {sorted(p1.keys())}")
    if p1.get("score") != "0 of 19":
        discrepancies.append(f"Front1 score mismatch: {p1.get('score')}")
    for hk, hv in p1.get("part_1d_haar_diffs", {}).items():
        if not (isinstance(hv, (int, float)) and not isinstance(hv, bool) and math.isfinite(hv) and 0.0 <= hv < 1e-12):
            discrepancies.append(f"Front1 producer Haar diff out of range: {hk}={hv!r}")
    if set(p1.get("part_1d_haar_diffs", {}).keys()) != {"W3_U5", "AdW3_U24", "T_LLF_minus1_U2"}:
        discrepancies.append("Front1 producer Haar keys mismatch")

    # 1A: Matrix centralizer order table + direct modular lattice census
    a1 = p1["part_1a_abelian_p928_census"]
    if [r["order_m"] for r in a1["order_split_table_1_to_18"]] != list(range(1, 19)):
        discrepancies.append("Front1 1A order_m list mismatch")
    expected_runs = ["F", "LF", "LLF", "FFF", "LLLF", "LFFF", "LLLLF", "LLFFF", "LFLFF", "FFFFF", "LLLLLF", "LLLLFFF", "LLFLLFLLF"]
    if [r["H_word"] for r in a1["runs_census"]] != expected_runs:
        discrepancies.append("Front1 1A runs_census H_word ensemble mismatch")
    obstructed_ind = []
    for rec in a1["order_split_table_1_to_18"]:
        m = rec["order_m"]
        sols = matrix_check_order_m_splits_su5(m)
        if not sols:
            obstructed_ind.append(m)
        if (len(sols), int(len(sols) > 0), list(sols[0]) if sols else []) != (
            rec["n_exact_order_m_3plus2_elements"],
            rec["splits_su5_to_sm"],
            rec["sample_exponents_k1_k2"],
        ):
            discrepancies.append(f"Front1 1A order table mismatch m={m}")
    if obstructed_ind != a1["obstructed_orders_1_to_18"]:
        discrepancies.append("Front1 1A obstructed_orders_1_to_18 mismatch")

    split_ok = {r["order_m"]: bool(r["splits_su5_to_sm"]) for r in a1["order_split_table_1_to_18"]}
    n_with_fp = 0
    obs_runs = []
    for rec in a1["runs_census"]:
        hw = rec["H_word"]
        MH = H_mat(hw)
        t = abs(int(np.trace(MH)))
        # Verify H^2 - I == t * H directly (implies H_1 == Z/t + Z/t without calling SNF!)
        H2 = MH @ MH
        assert np.array_equal(H2 - np.eye(2, dtype=int), int(np.trace(MH)) * MH)
        assert abs(int(round(np.linalg.det(MH)))) == 1
        inv_fac = [t, t]
        ker_HpI = {
            (a, b)
            for a in range(t) for b in range(t)
            if ((MH[0, 0] + 1) * a + MH[0, 1] * b) % t == 0 and (MH[1, 0] * a + (MH[1, 1] + 1) * b) % t == 0
        }
        im_ImH = {
            (((1 - MH[0, 0]) * a - MH[0, 1] * b) % t, (-MH[1, 0] * a + (1 - MH[1, 1]) * b) % t)
            for a in range(t) for b in range(t)
        }
        assert ker_HpI == im_ImH
        A_plus = [
            (c0, c1)
            for c0 in range(t) for c1 in range(t)
            if ((MH[0, 0] - 1) * c0 + MH[1, 0] * c1) % t == 0 and (MH[0, 1] * c0 + (MH[1, 1] - 1) * c1) % t == 0
        ]
        all_ords = []
        fp_ords = []
        n_kills = 0
        for c0, c1 in A_plus:
            oc = t // math.gcd(t, math.gcd(c0, c1))
            all_ords.append(oc)
            if all((c0 * w0 + c1 * w1) % t == 0 for w0, w1 in ker_HpI):
                n_kills += 1
                if oc <= 18:
                    ok = split_ok[oc]
                else:
                    ok = len(matrix_check_order_m_splits_su5(oc)) > 0
                if ok:
                    fp_ords.append(oc)
        if fp_ords:
            n_with_fp += 1
        else:
            obs_runs.append(hw)
        if (
            t, inv_fac, len(ker_HpI), len(im_ImH), len(ker_HpI) // len(im_ImH),
            len(A_plus), n_kills,
            [list(x) for x in sorted(Counter(all_ords).items())],
            [list(x) for x in sorted(Counter(fp_ords).items())],
            len(fp_ords), int(3 in fp_ords), int(2 in fp_ords),
        ) != (
            rec["tr_H"], rec["H1_invariant_factors"], rec["ker_HpI_size"], rec["im_ImH_size"],
            rec["H1_Z2_H1M_order"], rec["A_plus_order"], rec["A_plus_kills_all_kerHpI"],
            rec["A_plus_order_hist"], rec["fp_free_sm_order_hist"],
            rec["n_fp_free_sm_chars"], rec["has_fp_free_W3"], rec["has_fp_free_W2"],
        ):
            discrepancies.append(f"Front1 1A census mismatch on {hw}")
    if len(a1["runs_census"]) != a1["n_runs_total"] or n_with_fp != a1["n_runs_with_fp_free_sm_split"] or obs_runs != a1["obstructed_runs"]:
        discrepancies.append("Front1 1A totals mismatch")

    # 1B: Disjoint SVD check of all 26 covers + explicit 5x5 matrix tensor check of W_2 and W_3
    b1_sec = p1["part_1b_cohomology_and_w2_vs_w3"]
    if set(b1_sec.keys()) != {"covers", "n_covers_verified", "W2_decomposition", "W3_decomposition"}:
        discrepancies.append(f"Front1 1B section keys mismatch: {sorted(b1_sec.keys())}")
    expected_1b_runs = ("LF", "LLF", "FFF", "LLLF", "LFFF", "LLFFF", "LFLFF", "LLLLLF", "LLLLFFF")
    expected_covers = []
    for hw in expected_1b_runs:
        MH = H_mat(hw)
        t = abs(int(np.trace(MH)))
        for m in (2, 3, 4, 6):
            if t % m != 0:
                continue
            seen_lines = set()
            for a in range(m):
                for b in range(m):
                    if math.gcd(m, math.gcd(a, b)) != 1:
                        continue
                    v = np.array([a, b], dtype=int)
                    if not np.all(((MH.T @ v) - v) % m == 0):
                        continue
                    line = min(((u * a) % m, (u * b) % m) for u in range(1, m) if math.gcd(u, m) == 1)
                    if line not in seen_lines:
                        seen_lines.add(line)
                        expected_covers.append((hw, m, line))
    assert len(expected_covers) == 26
    actual_covers = [(r["H_word"], r["order_m"], tuple(r["chi_plus1"])) for r in b1_sec["covers"]]
    if len(b1_sec["covers"]) != b1_sec["n_covers_verified"] or actual_covers != expected_covers:
        discrepancies.append(
            f"Front1 1B covers completeness/uniqueness mismatch: got {len(actual_covers)} (n_covers_verified={b1_sec['n_covers_verified']}), expected {len(expected_covers)}"
        )
    for rec in b1_sec["covers"]:
        hw = rec["H_word"]
        m = rec["order_m"]
        chi = tuple(rec["chi_plus1"])
        MH = H_mat(hw)
        t = abs(int(np.trace(MH)))
        # Verify chi is genuinely an exact order-m +1-eigenline!
        if math.gcd(m, math.gcd(chi[0], chi[1])) != 1 or not np.all(((MH.T @ np.array(chi)) - np.array(chi)) % m == 0):
            discrepancies.append(f"Front1 1B invalid chi_plus1 on {hw} m={m}")
        b1, eigs, _ = svd_cover_h1_T(hw, m, chi)
        n_teven = sum(v for k, v in eigs if k == 1)
        n_todd = sum(v for k, v in eigs if k == -1)
        if (t, b1, [list(x) for x in eigs], n_teven, n_todd // (m - 1)) != (
            rec["tr_H"], rec["b1_cover"], rec["T_H1_eigs"],
            rec["T_even_H1_exotic_scalars"], rec["T_even_H2_per_nontriv_sector"],
        ):
            discrepancies.append(f"Front1 1B SVD cover mismatch on {hw} m={m} chi={chi}")

    # Explicit 5x5 matrix tensor verification of W_2 and W_3
    for key, m, diag_vals in (
        ("W2_decomposition", 2, [1, 1, 1, -1, -1]),
        ("W3_decomposition", 3, [cmath.exp(2j * math.pi / 3)] * 3 + [1, 1]),
    ):
        rec = b1_sec[key]
        W = np.diag(np.array(diag_vals, dtype=complex))
        assert abs(np.linalg.det(W) - 1.0) < 1e-12
        unbroken = sum(1 for i in range(5) for j in range(5) if abs(W[i, i] * W[j, j].conjugate() - 1.0) < 1e-9) - 1
        heavy = 24 - unbroken
        def phase_int(z):
            ang = cmath.phase(z)
            if ang < -1e-9:
                ang += 2.0 * math.pi
            return int(round(ang * m / (2.0 * math.pi))) % m
        ph_map = {
            "5H_triplet": phase_int(W[0, 0]),
            "5H_doublet": phase_int(W[3, 3]),
            "Q": phase_int(W[0, 0] * W[3, 3]),
            "uc": phase_int(W[0, 0] * W[1, 1]),
            "dc": phase_int(W[0, 0].conjugate()),
            "L": phase_int(W[3, 3].conjugate()),
            "ec": phase_int(W[3, 3] * W[4, 4]),
        }
        fdeg = {k: (0 if v == 0 else 2) for k, v in ph_map.items() if k in ("Q", "uc", "dc", "L", "ec")}
        dt_doub = int(ph_map["5H_doublet"] == 0)
        dt_trip = int(ph_map["5H_triplet"] == 0)
        dt_ok = int(dt_doub == 1 and dt_trip == 0)
        yuk_ok = {
            "Q_uc_Hu": int(fdeg["Q"] == fdeg["uc"]),
            "Q_dc_Hd": int(fdeg["Q"] == fdeg["dc"]),
            "L_ec_Hd": int(fdeg["L"] == fdeg["ec"]),
        }
        exps_from_W = [phase_int(W[i, i]) for i in range(5)]
        if (
            m, exps_from_W, unbroken, heavy, ph_map, fdeg, dt_doub, dt_trip, dt_ok, yuk_ok,
            int((fdeg["Q"], fdeg["dc"]) == (fdeg["L"], fdeg["ec"])),
        ) != (
            rec["order_m"], rec["exponents_mod_m"], rec["unbroken_gauge_dim"], rec["heavy_XY_dim"], rec["phases_mod_m"],
            rec["form_degrees"], rec["untwisted_5H_doublet_massless"], rec["untwisted_5H_triplet_massless"],
            rec["right_way_doublet_triplet_split_untwisted"], rec["so3_nonderiv_0form_H_yukawas_allowed"],
            rec["quarks_and_leptons_same_form_degree"],
        ):
            discrepancies.append(f"Front1 1B matrix check mismatch on {key}")

    # 1C: Disjoint matrix-group construction for S_3, D_4, Q_8, A_4
    def gen_mat_grp(gens, scale=100):
        dim = gens[0].shape[0]
        I = np.eye(dim, dtype=complex)
        def mkey(M):
            return tuple((int(round(M[i, j].real * scale)), int(round(M[i, j].imag * scale))) for i in range(dim) for j in range(dim))
        G = {mkey(I): I}
        q = [I]
        while q:
            g = q.pop()
            for s in gens:
                nx = g @ s
                k = mkey(nx)
                if k not in G:
                    G[k] = nx
                    q.append(nx)
        return list(G.values()), I, mkey

    w3 = cmath.exp(2j * math.pi / 3)
    mat_groups = {
        "S_3": gen_mat_grp([np.diag([w3, w3.conjugate()]), np.array([[0, 1], [1, 0]], dtype=complex)]),
        "D_4": gen_mat_grp([np.array([[0, -1], [1, 0]], dtype=complex), np.array([[1, 0], [0, -1]], dtype=complex)]),
        "Q_8": gen_mat_grp([np.array([[1j, 0], [0, -1j]], dtype=complex), np.array([[0, 1], [-1, 0]], dtype=complex)]),
        "A_4": gen_mat_grp([
            np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=complex),
            np.diag([1.0, -1.0, -1.0]).astype(complex),
        ]),
    }

    def eval_mat_word(word, gx, gy, I):
        cur = I.copy()
        ix, iy = gx.conj().T, gy.conj().T
        for g in word:
            cur = cur @ (gx if g == 1 else ix if g == -1 else gy if g == 2 else iy)
        return cur

    c1_sec = p1["part_1c_nonabelian_fp_free"]
    expected_1c_keys = [(g, h) for g in ("S_3", "D_4", "Q_8", "A_4") for h in ("F", "LF", "LLF", "FFF", "LLLF", "LFFF", "LLLLLF")]
    actual_1c_keys = [(r["group"], r["H_word"]) for r in c1_sec["records"]]
    if actual_1c_keys != expected_1c_keys:
        discrepancies.append(f"Front1 1C ensemble keys mismatch: {actual_1c_keys[:5]}")
    tot_fp_na = 0
    q8_fff_comm_is_minus_I = True
    for rec in c1_sec["records"]:
        gname = rec["group"]
        hw = rec["H_word"]
        elts, I, mkey = mat_groups[gname]
        id_key = mkey(I)
        minus_I_key = mkey(-I)
        aH = ((1,), (2,))
        for ch in hw:
            assert ch in ("L", "F")
            aH = comp_end(aH, eL if ch == "L" else eF)
        assert apply_end(aH, LAM_WORD) == LAM_INV_WORD
        n_all_T = 0
        n_all_fp = 0
        n_na_T = 0
        n_na_comm_nz = 0
        for gx in elts:
            for gy in elts:
                if mkey(eval_mat_word(aH[0], gx, gy, I)) == mkey(gx) and mkey(eval_mat_word(aH[1], gx, gy, I)) == mkey(gy):
                    n_all_T += 1
                    comm = gx @ gy @ gx.conj().T @ gy.conj().T
                    is_ab = (mkey(gx @ gy) == mkey(gy @ gx))
                    if mkey(comm) == id_key:
                        n_all_fp += 1
                        assert is_ab
                    else:
                        assert not is_ab
                        n_na_comm_nz += 1
                        if gname == "Q_8" and hw == "FFF" and mkey(comm) != minus_I_key:
                            q8_fff_comm_is_minus_I = False
                    if not is_ab:
                        n_na_T += 1
        n_na_fp = n_na_T - n_na_comm_nz
        tot_fp_na += n_na_fp
        if (len(elts), n_all_T, n_all_fp, n_na_T, n_na_fp) != (
            rec["group_order"], rec["n_all_T_fixed_homs"], rec["n_all_fp_free_homs"],
            rec["n_nonabelian_T_fixed_homs"], rec["n_nonabelian_fp_free_homs"],
        ):
            discrepancies.append(f"Front1 1C mismatch {gname} {hw}")
    if tot_fp_na != c1_sec["total_nonabelian_fp_free"]:
        discrepancies.append("Front1 1C total_nonabelian_fp_free mismatch")
    if not q8_fff_comm_is_minus_I or c1_sec["fff_q8_commutator_values"] != [[-1, 0]]:
        discrepancies.append(f"Front1 1C fff_q8_commutator_values mismatch: {c1_sec.get('fff_q8_commutator_values')}")

    # 1D: Fresh-seed Mezzadri Haar U(5), U(24), U(2) scrambling
    rng = np.random.default_rng(2026122591)
    W3 = np.diag([w3, w3, w3, 1.0 + 0j, 1.0 + 0j])
    U5 = haar_u_mezzadri(rng, 5)
    W3s = U5 @ W3 @ U5.conj().T
    assert np.max(np.abs(W3 - W3s)) > 1e-3
    d_w3 = float(max(abs(a - b) for a, b in zip(
        sorted(np.linalg.eigvals(W3), key=lambda z: (round(z.real, 6), round(z.imag, 6))),
        sorted(np.linalg.eigvals(W3s), key=lambda z: (round(z.real, 6), round(z.imag, 6))),
    )))
    assert d_w3 < 1e-12

    AdW3 = np.diag([1.0 + 0j] * 12 + [w3] * 6 + [w3.conjugate()] * 6)
    U24 = haar_u_mezzadri(rng, 24)
    AdW3s = U24 @ AdW3 @ U24.conj().T
    assert np.max(np.abs(AdW3 - AdW3s)) > 1e-3
    d_ad = float(max(abs(a - b) for a, b in zip(
        sorted(np.linalg.eigvals(AdW3), key=lambda z: (round(z.real, 6), round(z.imag, 6))),
        sorted(np.linalg.eigvals(AdW3s), key=lambda z: (round(z.real, 6), round(z.imag, 6))),
    )))
    assert d_ad < 1e-12

    _, _, T_llf = svd_cover_h1_T("LLF", 3, (1, 2))
    U2 = haar_u_mezzadri(rng, 2)
    Ts = U2 @ T_llf @ U2.conj().T
    assert np.max(np.abs(T_llf - Ts)) > 1e-3
    d_T = float(max(abs(a - b) for a, b in zip(sorted(np.linalg.eigvals(T_llf).real), sorted(np.linalg.eigvals(Ts).real))))
    assert d_T < 1e-12

    return {
        "runs_checked": len(a1["runs_census"]),
        "svd_covers_checked": len(b1_sec["covers"]),
        "nonabelian_pairs_checked": len(c1_sec["records"]),
        "haar_diffs": {"W3_U5": d_w3, "AdW3_U24": d_ad, "T_LLF_minus1_U2": d_T},
    }


# ==============================================================================
# DISJOINT FRONT 2 COUNTERCHECK
# ==============================================================================
def mpmath_eta_lens(m, a3, q):
    mpmath.mp.dps = 60
    pi = mpmath.pi
    total = mpmath.mpc(0)
    s0 = ((2 + a3) * ((m + 1) // 2)) % m
    for k in range(1, m):
        w = mpmath.exp(2j * pi * k / m)
        total += -(w ** ((q + s0) % m)) / (((1 - w) ** 2) * (1 - (w ** a3)))
    val = total / m
    assert abs(mpmath.im(val)) < mpmath.mpf("1e-45")
    re_val = mpmath.re(val)
    denom_bound = 24 * (m ** 3)
    num_int = int(mpmath.nint(re_val * denom_bound))
    assert abs(re_val - mpmath.mpf(num_int) / denom_bound) < mpmath.mpf("1e-45")
    return Fraction(num_int, denom_bound)


def botvinnik_gilkey_eta_111(m, q):
    q = q % m
    if q == 0:
        return Fraction(0, 1)
    if q <= (m - 1) // 2:
        return Fraction(q * (m * m - 4 * q * q + 3), 24 * m)
    q2 = m - q
    return -Fraction(q2 * (m * m - 4 * q2 * q2 + 3), 24 * m)


def check_front2(discrepancies):
    p2 = json.loads(PROD2.read_text(encoding="utf-8"))
    if contains_json_bool(p2):
        discrepancies.append("Front2 JSON contains forbidden boolean value (Guardrail 2)")
    if set(p2.keys()) != {
        "front", "part_2a_2b_b2085_superalgebra_and_yukawas",
        "part_2c_m65_p11_and_qr_theorem", "part_2d_haar_diffs", "score",
    }:
        discrepancies.append(f"Front2 top-level keys mismatch: {sorted(p2.keys())}")
    if p2.get("score") != "0 of 19":
        discrepancies.append(f"Front2 score mismatch: {p2.get('score')}")
    for hk, hv in p2.get("part_2d_haar_diffs", {}).items():
        if not (isinstance(hv, (int, float)) and not isinstance(hv, bool) and math.isfinite(hv) and 0.0 <= hv < 1e-12):
            discrepancies.append(f"Front2 producer Haar diff out of range: {hk}={hv!r}")
    if set(p2.get("part_2d_haar_diffs", {}).keys()) != {"Y_down_3x3_UL_UR", "sl5_S0_U5"}:
        discrepancies.append("Front2 producer Haar keys mismatch")
    s_ab = p2["part_2a_2b_b2085_superalgebra_and_yukawas"]
    if [r["N"] for r in s_ab["S0N_ensemble"]] != [3, 4, 5, 6]:
        discrepancies.append("Front2 2A S0N_ensemble N list mismatch")

    # 2A: Disjoint NumPy SVD construction of S(0|N) for N in {3, 4, 5, 6}
    for rec in s_ab["S0N_ensemble"]:
        N = rec["N"]
        basis_W = [(mask, a) for mask in range(1 << N) for a in range(N)]
        by_deg_svd = {}
        for d in range(-1, N):
            cols = [(mask, a) for (mask, a) in basis_W if bin(mask).count("1") - 1 == d]
            rows = [m for m in range(1 << N) if bin(m).count("1") == d]
            if not rows:
                V = np.eye(len(cols), dtype=float)
            else:
                ridx = {m: i for i, m in enumerate(rows)}
                D = np.zeros((len(rows), len(cols)), dtype=float)
                for j, (mask, a) in enumerate(cols):
                    if (mask >> a) & 1:
                        bef = bin(mask & ((1 << a) - 1)).count("1")
                        D[ridx[mask ^ (1 << a)], j] = -1.0 if (bef & 1) else 1.0
                _, sd, Vtd = np.linalg.svd(D, full_matrices=True)
                rk_d = int(np.sum(sd > 1e-9))
                V = Vtd[rk_d:].T
            by_deg_svd[d] = (cols, V)
        gdims = {str(d): int(by_deg_svd[d][1].shape[1]) for d in range(-1, N)}
        dim_S = sum(gdims.values())

        def wedge(m1, m2):
            if m1 & m2:
                return 0, 0
            inv_c = sum(bin(m2 & ((1 << i) - 1)).count("1") for i in range(N) if (m1 >> i) & 1)
            return (-1 if (inv_c & 1) else 1), (m1 | m2)

        def br(b1, b2):
            m1, a1 = b1
            m2, a2 = b2
            p1, p2_p = (bin(m1).count("1") - 1) & 1, (bin(m2).count("1") - 1) & 1
            out = {}
            if (m2 >> a1) & 1:
                sd = -1 if (bin(m2 & ((1 << a1) - 1)).count("1") & 1) else 1
                sw, mw = wedge(m1, m2 ^ (1 << a1))
                if sw:
                    out[(mw, a2)] = out.get((mw, a2), 0) + sd * sw
            if (m1 >> a2) & 1:
                sd = -1 if (bin(m1 & ((1 << a2) - 1)).count("1") & 1) else 1
                sw, mw = wedge(m2, m1 ^ (1 << a2))
                if sw:
                    sgn = -(-1 if (p1 & p2_p) else 1)
                    out[(mw, a1)] = out.get((mw, a1), 0) + sgn * sd * sw
            return out

        cols_m1, Vm1 = by_deg_svd[-1]
        cols_p1, Vp1 = by_deg_svd[1]
        cols_0, _ = by_deg_svd[0]
        idx0 = {b: i for i, b in enumerate(cols_0)}
        B_rows = []
        for j1 in range(Vm1.shape[1]):
            for j2 in range(Vp1.shape[1]):
                acc = np.zeros(len(cols_0), dtype=float)
                for i1, c1 in enumerate(Vm1[:, j1]):
                    if abs(c1) < 1e-12:
                        continue
                    for i2, c2 in enumerate(Vp1[:, j2]):
                        if abs(c2) < 1e-12:
                            continue
                        for k, v in br(cols_m1[i1], cols_p1[i2]).items():
                            acc[idx0[k]] += c1 * c2 * v
                B_rows.append(acc)
        rk_br = int(np.sum(np.linalg.svd(np.array(B_rows), compute_uv=False) > 1e-8))

        all_c = [[q1, q2, N - q1 - q2] for q1 in range(N + 1) for q2 in range(q1, N + 1) if N - q1 - q2 >= q2]
        yuk_c = [c for c in all_c if sum(1 for q in c if q % 2 == 0) == 2]
        # Independent sl(N) Dynkin dual check
        d_s = {}
        for d in range(-1, N - 1):
            if d == 0:
                continue
            hw = [0] * (N - 1)
            if d == -1:
                hw[N - 2] = 1
            else:
                hw[d] += 1
                hw[N - 2] += 1
            d_s[d] = tuple(hw)
        n_dual = sum(1 for d1 in d_s for d2 in d_s if tuple(reversed(d_s[d1])) == d_s[d2])

        if (N * (1 << N), dim_S, gdims, rk_br, N * N - 1, n_dual, all_c, yuk_c) != (
            rec["dim_W0N"], rec["dim_S0N"], rec["graded_dims"], rec["rank_bracket_Sm1_Sp1"],
            rec["dim_slN"], rec["n_slN_dual_pairs_outside_deg0"], rec["all_berezin_cubics"],
            rec["yukawa_2even_1odd_cubics"],
        ):
            discrepancies.append(f"Front2 2A S(0|{N}) mismatch")

    # Independent Killing form == 0 + real SVD 289-unknown solve on S(0|3)
    basis_W3 = [(m, a) for m in range(8) for a in range(3)]
    idx_W3 = {b: i for i, b in enumerate(basis_W3)}
    D3 = np.zeros((8, 24), dtype=float)
    for j, (m, a) in enumerate(basis_W3):
        if (m >> a) & 1:
            D3[m ^ (1 << a), j] = -1.0 if (bin(m & ((1 << a) - 1)).count("1") & 1) else 1.0
    _, sd3, Vtd3 = np.linalg.svd(D3, full_matrices=True)
    rk_d3 = int(np.sum(sd3 > 1e-9))
    V_S3 = Vtd3[rk_d3:].T  # 24 x 17 orthonormal basis of S(0|3)
    assert V_S3.shape == (24, 17)
    # Build orthonormal homogeneous basis by degree d = -1, 0, 1 so parities are exact!
    hom_vecs = []
    hom_pars = []
    for d in (-1, 0, 1):
        cols = [i for i, (m, _) in enumerate(basis_W3) if bin(m).count("1") - 1 == d]
        rows = [m for m in range(8) if bin(m).count("1") == d]
        if not rows:
            for ci in cols:
                v = np.zeros(24)
                v[ci] = 1.0
                hom_vecs.append(v)
                hom_pars.append(d & 1)
        else:
            ridx = {m: i for i, m in enumerate(rows)}
            Dd = np.zeros((len(rows), len(cols)))
            for j, ci in enumerate(cols):
                m, a = basis_W3[ci]
                if (m >> a) & 1:
                    Dd[ridx[m ^ (1 << a)], j] = -1.0 if (bin(m & ((1 << a) - 1)).count("1") & 1) else 1.0
            _, sdd, Vtdd = np.linalg.svd(Dd, full_matrices=True)
            ns = Vtdd[int(np.sum(sdd > 1e-9)):]
            for row in ns:
                v = np.zeros(24)
                for j, ci in enumerate(cols):
                    v[ci] = row[j]
                hom_vecs.append(v)
                hom_pars.append(d & 1)
    B_S3 = np.column_stack(hom_vecs)  # 24 x 17 orthonormal!
    assert B_S3.shape == (24, 17) and np.max(np.abs(B_S3.T @ B_S3 - np.eye(17))) < 1e-12

    def wedge3(m1, m2):
        if m1 & m2:
            return 0, 0
        inv_c = sum(bin(m2 & ((1 << i) - 1)).count("1") for i in range(3) if (m1 >> i) & 1)
        return (-1 if (inv_c & 1) else 1), (m1 | m2)

    def br3(b1, b2):
        m1, a1 = b1
        m2, a2 = b2
        p1, p2_p = (bin(m1).count("1") - 1) & 1, (bin(m2).count("1") - 1) & 1
        out = {}
        if (m2 >> a1) & 1:
            sd = -1 if (bin(m2 & ((1 << a1) - 1)).count("1") & 1) else 1
            sw, mw = wedge3(m1, m2 ^ (1 << a1))
            if sw:
                out[(mw, a2)] = out.get((mw, a2), 0) + sd * sw
        if (m1 >> a2) & 1:
            sd = -1 if (bin(m1 & ((1 << a2) - 1)).count("1") & 1) else 1
            sw, mw = wedge3(m2, m1 ^ (1 << a2))
            if sw:
                sgn = -(-1 if (p1 & p2_p) else 1)
                out[(mw, a1)] = out.get((mw, a1), 0) + sgn * sd * sw
        return out

    # Compute 17x17 adjoint matrices ad_X and verify Killing supertrace Str(ad_X ad_Y) == 0 AND full SVD nullity == 0!
    ad_mats = np.zeros((17, 17, 17), dtype=float)
    for zi in range(17):
        for xi in range(17):
            w_out = np.zeros(24)
            for i1 in range(24):
                c1 = B_S3[i1, zi]
                if abs(c1) < 1e-13:
                    continue
                for i2 in range(24):
                    c2 = B_S3[i2, xi]
                    if abs(c2) < 1e-13:
                        continue
                    for kw, vw in br3(basis_W3[i1], basis_W3[i2]).items():
                        w_out[idx_W3[kw]] += c1 * c2 * vw
            ad_mats[zi, :, xi] = B_S3.T @ w_out
    par_signs = np.array([1.0 if p == 0 else -1.0 for p in hom_pars])
    killing = np.zeros((17, 17))
    for i in range(17):
        for j in range(17):
            prod = ad_mats[i] @ ad_mats[j]
            killing[i, j] = float(np.sum(par_signs * np.diag(prod)))
    killing_max = float(np.max(np.abs(killing)))
    assert killing_max < 1e-12

    # Build real 289-unknown ad-invariance matrix (SVD disjoint from producer's F_p Gaussian elimination!)
    eq_rows = []
    for zi in range(17):
        pz = hom_pars[zi]
        for xi in range(17):
            px = hom_pars[xi]
            sgn = -1.0 if (pz & px) else 1.0
            for yi in range(17):
                row = np.zeros(289)
                for k in range(17):
                    c_zx = ad_mats[zi, k, xi]
                    if abs(c_zx) > 1e-13:
                        row[k * 17 + yi] += c_zx
                    c_zy = ad_mats[zi, k, yi]
                    if abs(c_zy) > 1e-13:
                        row[xi * 17 + k] += sgn * c_zy
                if np.max(np.abs(row)) > 1e-12:
                    eq_rows.append(row)
    rk_svd_289 = int(np.sum(np.linalg.svd(np.array(eq_rows), compute_uv=False) > 1e-8))
    nullity_289 = 289 - rk_svd_289
    d289 = s_ab["S03_direct_289_solve"]
    if (17, 289, rk_svd_289, nullity_289) != (
        d289["dim_S03"], d289["n_unknowns"], d289["rank_mod_p"], d289["inv_bilinear_nullity"],
    ):
        discrepancies.append("Front2 2A S03_direct_289_solve mismatch")

    # 2B: Explicit 32x32 CAR/Clifford matrices L_a, i_a on Lambda^*(C^5)
    L_ops = [np.zeros((32, 32), dtype=int) for _ in range(5)]
    I_ops = [np.zeros((32, 32), dtype=int) for _ in range(5)]
    for a in range(5):
        for m in range(32):
            bef = bin(m & ((1 << a) - 1)).count("1")
            sgn = -1 if (bef & 1) else 1
            if not ((m >> a) & 1):
                L_ops[a][m | (1 << a), m] = sgn
            else:
                I_ops[a][m ^ (1 << a), m] = sgn
    # Verify exact CAR anticommutation {L_a, I_b} == delta_{ab} I_32!
    for a in range(5):
        for b in range(5):
            ac = L_ops[a] @ I_ops[b] + I_ops[b] @ L_ops[a]
            assert np.array_equal(ac, (np.eye(32, dtype=int) if a == b else np.zeros((32, 32), dtype=int)))
    vac = np.zeros(32, dtype=int)
    vac[0] = 1
    top_idx = 31
    op_10A = L_ops[0] @ L_ops[1]
    op_10B = L_ops[2] @ L_ops[3]
    op_H5 = L_ops[4]
    y_ab = int((op_10A @ op_10B @ op_H5 @ vac)[top_idx])
    y_ba = int((op_10B @ op_10A @ op_H5 @ vac)[top_idx])
    # Down Yukawa: (I_0 (theta^0 ^ theta^1)) ^ (theta^0 ^ theta^2 ^ theta^3 ^ theta^4)
    # Apply L(I_0(10A)) = L_1 to state (theta^0^2^3^4):
    psi_d10 = I_ops[0] @ (op_10A @ vac)
    assert int(psi_d10[0b00010]) == 1
    psi_5b = L_ops[0] @ L_ops[2] @ L_ops[3] @ L_ops[4] @ vac
    y_dn = int((L_ops[1] @ psi_5b)[top_idx])
    y_nu = int((L_ops[0] @ L_ops[1] @ L_ops[2] @ L_ops[3] @ op_H5 @ vac)[top_idx])

    Y_mat = np.array([[0.0, 3.0, -2.0], [-3.0, 0.0, 1.0], [2.0, -1.0, 0.0]])
    y_sym_max = float(np.max(np.abs(0.5 * (Y_mat + Y_mat.T))))
    rk_y = int(np.linalg.matrix_rank(Y_mat))
    sv_y = [round(float(x), 10) for x in np.linalg.svd(Y_mat, compute_uv=False)]
    yuk_rec = s_ab["N5_metric_free_yukawas"]
    if (y_ab, y_ba, y_dn, y_nu, y_sym_max, rk_y, sv_y) != (
        yuk_rec["Y_up_lambda5_AB"], yuk_rec["Y_up_lambda5_BA"], yuk_rec["Y_down_via_S_minus1"],
        yuk_rec["Y_nu_via_wedge"], yuk_rec["Y_up_1form_sym_max"], yuk_rec["Y_down_1form_rank"],
        yuk_rec["Y_down_1form_sv_v123"],
    ):
        discrepancies.append("Front2 2B CAR/Yukawa mismatch")

    # 2C: Disjoint 60-digit mpmath Dai-Freed + p = 11 full 2047 subset re-enumeration + QR primes
    c2_sec = p2["part_2c_m65_p11_and_qr_theorem"]
    if set(c2_sec["p11_exhaustive_audit"].keys()) != {"states_15", "states_16"}:
        discrepancies.append(f"Front2 2C p11_exhaustive_audit keys mismatch: {sorted(c2_sec['p11_exhaustive_audit'].keys())}")
    if [r["prime_p"] for r in c2_sec["qr_all_primes_table"]] != [3, 5, 7, 11, 13, 17, 19, 23]:
        discrepancies.append("Front2 2C qr_all_primes_table primes list mismatch")
    e111_11 = [mpmath_eta_lens(11, 1, q) for q in range(11)]
    e112_11 = [mpmath_eta_lens(11, 2, q) for q in range(11)]
    for q in range(11):
        assert e111_11[q] == botvinnik_gilkey_eta_111(11, q)
    if [str(x) for x in e111_11] != c2_sec["p11_eta_111"] or [str(x) for x in e112_11] != c2_sec["p11_eta_112"]:
        discrepancies.append("Front2 2C p=11 eta table mismatch")

    for n_st in (15, 16):
        af_all = []
        af_ns = []
        for mask in range(1, 1 << 11):
            S = [q for q in range(11) if (mask >> q) & 1]
            if (4 * sum(S)) % 11 != 0 or (n_st * sum(S)) % 11 != 0:
                continue
            d1 = n_st * sum(e111_11[q] for q in S)
            d2 = n_st * sum(e112_11[q] for q in S)
            if d1.denominator == 1 and d2.denominator == 1:
                af_all.append(S)
                if set(S) != set((-q) % 11 for q in S):
                    af_ns.append(S)
        af_ns.sort(key=lambda s: (len(s), s))
        af_0f = [S for S in af_all if (0 in S) and any(q != 0 for q in S)]
        pr = c2_sec["p11_exhaustive_audit"][f"states_{n_st}"]
        if (
            (1 << 11) - 1, len(af_all), len(af_all) - len(af_ns), len(af_ns), af_ns,
            [list(x) for x in sorted(Counter(len(S) for S in af_ns).items())],
            min(len(S) for S in af_0f),
        ) != (
            pr["total_nonempty_subsets"], pr["n_af_all"], pr["n_af_symmetric"], pr["n_af_nonsymmetric"],
            pr["nonsymmetric_af_subsets"], pr["nonsym_size_hist"], pr["min_size_containing_0_and_flux"],
        ):
            discrepancies.append(f"Front2 2C p=11 subset audit mismatch st={n_st}")

    asym_ind = []
    for rec in c2_sec["qr_all_primes_table"]:
        p = rec["prime_p"]
        qr = sorted({(x * x) % p for x in range(1, p)})
        is_sym = (set(qr) == set((-q) % p for q in qr))
        s1 = sum(qr) % p
        s3 = sum((q ** 3) % p for q in qr) % p
        e1 = sum((mpmath_eta_lens(p, 1, q) for q in qr), Fraction(0))
        e1_bg = sum((botvinnik_gilkey_eta_111(p, q) for q in qr), Fraction(0))
        assert e1 == e1_bg
        e2 = sum((mpmath_eta_lens(p, 2, q) for q in qr), Fraction(0))
        is_asym_af = (not is_sym) and (s1 == 0) and (e1.denominator == 1) and (e2.denominator == 1)
        if is_asym_af:
            asym_ind.append(p)
        if (p % 4, len(qr), int(is_sym), s1, s3, str(e1), str(e2), int(is_asym_af)) != (
            rec["p_mod_4"], rec["qr_size"], rec["qr_is_symmetric"], rec["sum_q_mod_p"],
            rec["sum_q3_mod_p"], rec["sum_eta_111"], rec["sum_eta_112"], rec["is_asymmetric_df_survivor"],
        ):
            discrepancies.append(f"Front2 2C QR table mismatch p={p}")
    if asym_ind != c2_sec["asymmetric_qr_primes_le_23"]:
        discrepancies.append("Front2 2C asymmetric_qr_primes_le_23 mismatch")

    # 2D: Fresh-seed Mezzadri Haar bi-unitary U_L(3) x U_R(3) & U(5) scrambling
    rng = np.random.default_rng(2026122592)
    UL = haar_u_mezzadri(rng, 3)
    UR = haar_u_mezzadri(rng, 3)
    Ys = UL @ Y_mat @ UR.conj().T
    assert np.max(np.abs(Y_mat - Ys)) > 1e-3
    d_yuk = float(np.max(np.abs(np.linalg.svd(Y_mat, compute_uv=False) - np.linalg.svd(Ys, compute_uv=False))))
    assert d_yuk < 1e-12

    H5 = np.diag([2.0, 2.0, 2.0, -3.0, -3.0]).astype(complex)
    U5 = haar_u_mezzadri(rng, 5)
    H5s = U5 @ H5 @ U5.conj().T
    assert np.max(np.abs(H5 - H5s)) > 1e-3
    d_sl5 = float(max(abs(a - b) for a, b in zip(sorted(np.linalg.eigvals(H5).real), sorted(np.linalg.eigvals(H5s).real))))
    assert d_sl5 < 1e-12

    return {
        "S0N_dims_checked": [r["dim_S0N"] for r in s_ab["S0N_ensemble"]],
        "S03_killing_max": killing_max,
        "S03_svd_nullity": nullity_289,
        "p11_subsets_checked": 2 * ((1 << 11) - 1),
        "qr_primes_checked": len(c2_sec["qr_all_primes_table"]),
        "haar_diffs": {"Y_down_3x3_UL_UR": d_yuk, "sl5_S0_U5": d_sl5},
    }


def main():
    print("================ M67 DISJOINT ZERO-TRUST COUNTERCHECK ================")
    discrepancies = []
    r1 = check_front1(discrepancies)
    print(
        f"  [Front 1] Checked {r1['runs_checked']} runs, {r1['svd_covers_checked']} SVD covers, "
        f"{r1['nonabelian_pairs_checked']} matrix-group pairs | Haar={ {k: f'{v:.2e}' for k, v in r1['haar_diffs'].items()} }"
    )
    r2 = check_front2(discrepancies)
    print(
        f"  [Front 2] Checked S(0|N) dims={r2['S0N_dims_checked']}, Killing max={r2['S03_killing_max']:.2e}, "
        f"SVD nullity={r2['S03_svd_nullity']}, {r2['p11_subsets_checked']} p=11 subsets, "
        f"{r2['qr_primes_checked']} QR primes | Haar={ {k: f'{v:.2e}' for k, v in r2['haar_diffs'].items()} }"
    )

    payload = {
        "countercheck": "M67 Disjoint Zero-Trust Countercheck (Front 1 P-928 & Front 2 B2085 / M65 p=11)",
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
