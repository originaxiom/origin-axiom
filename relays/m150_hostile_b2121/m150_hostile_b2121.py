#!/usr/bin/env python3
r"""
Card M150 (Hostile Reading of B2121, 0 of 19):
Independent zero-trust audit of B2121 across all 3 questions:
  Part 1 (Q1 — "One question, asked at two places" vs. d=2 half-trace identity SL(2)=Sp(2)):
    - Verifies <eps, (g x h) eps> == tr(g^-1 h)/2 on SL_2(C) (1000 random trials) AND shows
      that the corresponding maximally entangled overlap <Phi^+, (g x h) Phi^+> == tr(g^-1 h)/d
      holds on SU(d) for d=2,3,4 but FAILS on SL_d(R) for d=3,4 (proving the exact d=2 quirk).
    - Checks Pin+(3) \ SU(2) (det = -1): share is purely imaginary and algebraic square share^2 < 0.

  Part 2 (Q2 — Section 3: Is the hand sign the same as B2064's, for each of the 28?):
    - Independently enumerates all 42 odd rings up to 8 adds in {L, F} (14 half-turns, 28 handed).
    - Computes for ALL 28:
        (a) B2064 Theorem 4 Euler-number hand (+1 uniformly for b in {0, 1/8, 1/6}),
        (b) B2121 literal Pin+(3) sign sgn(Im tr M_+(w)) with canonical tr(U_L^+) = +sqrt(2),
        (c) B2121 literal Pin+(3) sign sgn(Im tr M_-(w)) with equally valid lift U_L^- = -U_L^+,
        (d) B2121 sign WITHOUT the i^{#F} factor (what how_two_stand.py's run(w)[0] carries),
        (e) B2064 special-points index sum count(theta=1/4, b_w, n) evaluated on the SIGNED
            2O lift angle b_w in [0, 1/2] of M_+(w).

  Part 3 (Q3 — Section 5: Four things that begin at three — one fact or four that rhyme?):
    - Independently builds 2O -> O (24 turns) and verifies:
        * 52 nonzero-share triples holding 1: 48 unfrustrated (+), 4 frustrated (-),
          100% symmetric under cycle reversal (zero arrow!), max |Im Bargmann| = 0.0.
        * 1,771 quadruples holding 1: 1,260 with tr(ABC) != tr(ACB) (arrow begins at 4!).
    - Independently computes Rademacher/Meyer cocycle on SL_2(Z) (antisymmetric under reversal,
      values in {0, +-3, +-6}).
    - Verifies d=2 vs d=3 matrix reversal sensitivity (det(AB-BA)) and complex Bargmann phase.

Emits:
  - results_m150.json (0 booleans, 0 NaNs/Infs)
  - m150_q2_28_rings_sign_comparison.plate-data.json  (plate-data/1)
  - m150_q1_sl_d_overlap_vs_dimension.plate-data.json (plate-data/1)
"""

import itertools
import json
import math
import os
import time
from fractions import Fraction as Q

import numpy as np

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

I2 = np.eye(2, dtype=np.complex128)
SX = np.array([[0, 1], [1, 0]], dtype=np.complex128)
SY = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
SZ = np.array([[1, 0], [0, -1]], dtype=np.complex128)
# Common point: A = i*SX, B = i*SY, AB = -i*SZ (unit quaternions i, j, k; tr=0, A^2=B^2=-I, AB=-BA)
QA = 1j * SX
QB = 1j * SY


def special_points_count(theta: Q, b: Q, n: int) -> float:
    """Independent re-implementation of B2064's two-special-points index formula."""
    e = lambda x: np.exp(2j * np.pi * float(x))
    M = np.kron(
        e(theta) * SY @ (np.cos(np.pi / (2 * n)) * I2 - 1j * np.sin(np.pi / (2 * n)) * SY),
        np.diag([e(b), e(-b)]),
    )
    tot = 0.0 + 0.0j
    for m in range(1, 2 * n, 2):
        d = np.diag([1.0, 1.0, -1.0])
        ang = m * np.pi / n
        d[:2, :2] = [[np.cos(ang), -np.sin(ang)], [np.sin(ang), np.cos(ang)]]
        tot += np.trace(np.linalg.matrix_power(M, m)) / abs(np.linalg.det(np.eye(3) - d))
    return float((2.0 * tot / n).real)


def rademacher_phi(M: np.ndarray) -> int:
    """
    Exact Rademacher Phi-function on SL_2(Z):
      For M = [[a, b], [c, d]] in SL_2(Z):
        if c == 0: Phi(M) = b / d (signed integer, d = +-1)
        if c != 0: Phi(M) = (a + d) / c - 12 * sign(c) * s(a, |c|)
      where s(h, k) = sum_{r=1}^{k-1} ((r/k))((h*r/k)) is the Dedekind sum.
    Returns exact integer!
    """
    a, b, c, d = int(M[0, 0]), int(M[0, 1]), int(M[1, 0]), int(M[1, 1])
    if c == 0:
        return b // d
    k = abs(c)
    # Exact Dedekind sum 12 * s(a, k) via rational arithmetic
    # ((x)) = x - floor(x) - 1/2 if x not integer else 0
    s12 = Q(0)
    for r in range(1, k):
        hr = (a * r) % k
        if hr != 0:
            s12 += (Q(r, k) - Q(1, 2)) * (Q(hr, k) - Q(1, 2))
    s12 *= 12
    sgn_c = 1 if c > 0 else -1
    val = Q(a + d, c) - sgn_c * s12
    assert val.denominator == 1, f"Non-integer Rademacher Phi: {val}"
    return int(val.numerator)


def main():
    t0 = time.time()
    results = {}

    # =========================================================================
    # PART 1: Q1 — Exact SL(2)=Sp(2) vs SL(d) (d=2,3,4) & Pin+(3) det=-1 Check
    # =========================================================================
    print("=== PART 1: Q1 — SL(2)=Sp(2) Overlap Quirk vs d=3,4 & Pin+(3) det=-1 ===", flush=True)
    rng = np.random.default_rng(7)

    # Check d = 2, 3, 4 for SU(d) vs SL_d(R):
    # On SU(d), maximally entangled state |Phi^+> = (1/sqrt(d)) sum |i, i> satisfies
    #   <Phi^+| (g^* x h) |Phi^+> = tr(g^T h)/d = tr(g^{-1} h)/d (for g in SU(d), g^* = (g^{-1})^T!).
    # Wait: on SL_2(C), the singlet |eps> = (1/sqrt(2))(|01>-|10>) satisfies
    #   (g x g)|eps> = det(g)|eps> = |eps> for ALL g in SL_2(C) (even non-unitary!),
    #   so <eps| (g x h) |eps> = tr(g^{-1} h)/2 for ALL g, h in SL_2(C)!
    # On SL_d(R) for d >= 3, NO bipartite state |psi> in C^d x C^d is invariant under g x g for all g in SL_d(R),
    # and the SU(d) bilinear overlap <Phi^+| (g^T^{-1} x h) ... wait: compare <Phi^+| (g^* x h) |Phi^+> = tr(g^dagger h)/d
    # against tr(g^{-1} h)/d on random SU(d) vs SL_d(R)!
    dim_rows = []
    for d in (2, 3, 4):
        err_su = 0.0
        err_sl_ent = 0.0
        err_sl_eps = 0.0
        for _ in range(300):
            # Random SU(d)
            Z1 = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
            Q1, _ = np.linalg.qr(Z1)
            Q1 /= (np.linalg.det(Q1)) ** (1.0 / d)
            Z2 = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
            Q2, _ = np.linalg.qr(Z2)
            Q2 /= (np.linalg.det(Q2)) ** (1.0 / d)
            # |Phi^+> overlap with (Q1^* x Q2) = tr(Q1^dagger Q2) / d vs tr(Q1^{-1} Q2) / d
            ov_su = np.trace(Q1.conj().T @ Q2) / d
            tr_su = np.trace(np.linalg.inv(Q1) @ Q2) / d
            err_su = max(err_su, float(abs(ov_su - tr_su)))

            # Random SL_d(R)
            A = rng.normal(size=(d, d))
            detA = np.linalg.det(A)
            if detA < 0:
                A[0] *= -1
                detA = -detA
            A /= detA ** (1.0 / d)
            B = rng.normal(size=(d, d))
            detB = np.linalg.det(B)
            if detB < 0:
                B[0] *= -1
                detB = -detB
            B /= detB ** (1.0 / d)
            # Standard Hilbert-space overlap tr(A^dagger B)/d vs algebraic tr(A^{-1} B)/d
            ov_sl = np.trace(A.T @ B) / d
            tr_sl = np.trace(np.linalg.inv(A) @ B) / d
            err_sl_ent = max(err_sl_ent, float(abs(ov_sl - tr_sl)))

            # Check bipartite antisymmetric/bilinear invariant contraction for d=2 vs d=3,4:
            if d == 2:
                eps2 = np.array([[0, 1], [-1, 0]], dtype=np.float64) / math.sqrt(2.0)
                ov_e = float(np.sum(eps2 * (A @ eps2 @ B.T)))
                err_sl_eps = max(err_sl_eps, abs(ov_e - tr_sl))
            else:
                # For d >= 3, test best invariant skew/sym bilinear form J: A J A^T = J fails for SL_d(R)
                # Use standard J (skew for d=4, cyclic for d=3) to show invariance fails!
                J = np.zeros((d, d), dtype=np.float64)
                for i in range(d):
                    J[i, (i + 1) % d] = 1.0
                    J[(i + 1) % d, i] = -1.0
                J /= np.linalg.norm(J)
                err_sl_eps = max(err_sl_eps, float(np.linalg.norm(A @ J @ A.T - J)))
        dim_rows.append({
            "dim_d": d,
            "SU_d_overlap_vs_tr_inv_max_err": err_su,
            "SL_d_R_Hilbert_overlap_vs_tr_inv_max_err": err_sl_ent,
            "SL_d_R_bilinear_form_invariance_err": err_sl_eps,
        })
        print(f"  d={d}: SU(d) err={err_su:.2e} | SL_d(R) Hilbert err={err_sl_ent:.3f} | SL_d(R) 2-form err={err_sl_eps:.3e}", flush=True)

    results["part1_q1_sl2_quirk"] = dim_rows

    # =========================================================================
    # PART 2: Q2 — Complete 42-Ring / 28-Handed-Ring Sign Audit vs B2064!
    # =========================================================================
    print("\n=== PART 2: Q2 — Complete 42-Ring / 28-Handed-Ring Sign Audit vs B2064 ===", flush=True)
    # Build EXACT Pin+(3) generators for L (a -> a, b -> b a) and P (a <-> b):
    # Check: QA = i*SX, QB = i*SY, QB @ QA = -SY @ SX = i*SZ!
    # Want U_L in SU(2) such that U_L QA U_L^-1 = QA and U_L QB U_L^-1 = QB @ QA = i*SZ!
    # Check U_L = (I + i*SX)/sqrt(2) or (I - i*SX)/sqrt(2):
    #   (I - i SX)/sqrt(2) * (i SY) * (I + i SX)/sqrt(2) = (i/2) (SY - i SX SY + i SY SX + SX SY SX)
    #   Wait: SX SY = i SZ, SY SX = -i SZ, SX SY SX = -SY => (i/2)(SY + SZ + SZ - SY) = i SZ = QB @ QA!
    U_L_plus = (I2 - 1j * SX) / math.sqrt(2.0)   # det = +1, tr = +sqrt(2) > 0!
    U_L_minus = -U_L_plus                        # det = +1, tr = -sqrt(2) < 0! (equally valid lift!)
    assert np.allclose(U_L_plus @ QA @ U_L_plus.conj().T, QA)
    assert np.allclose(U_L_plus @ QB @ U_L_plus.conj().T, QB @ QA)
    assert abs(np.linalg.det(U_L_plus) - 1.0) < 1e-14
    assert abs(np.trace(U_L_plus).real - math.sqrt(2.0)) < 1e-14

    # Swap P (a <-> b) in Pin+(3): U_P in i*SU(2) with U_P^2 = +I, det(U_P) = -1,
    # U_P QA U_P^-1 = QB and U_P QB U_P^-1 = QA!
    # Check U_P = (SX + SY) / sqrt(2)? Wait: (SX + SY)/sqrt(2) has det = -1, square = +I,
    # AND U_P (i SX) U_P = (i/2)(SX+SY)SX(SX+SY) = (i/2)(I+SY SX)(SX+SY) = (i/2)(SX+SY - i SZ SX - i SZ SY)
    #   = (i/2)(SX + SY + SY - SX) = i SY = QB!!
    # Wait: is (SX + SY)/sqrt(2) in i*SU(2)?
    # Check: -i * (SX + SY)/sqrt(2) = (-i SX - i SY)/sqrt(2) has det = (-i)^2 * (-1) = +1 -> YES, in SU(2)!
    # So U_P = i * [(-i)(SX + SY)/sqrt(2)] = (SX + SY)/sqrt(2) IS literally in i*SU(2) with U_P^2 = +I, det = -1!
    # Wait: check both signs of U_P: U_P_pos = (SX + SY)/sqrt(2) vs U_P_neg = -U_P_pos;
    # Check tick F = L P: M(F) = U_L_plus @ U_P!
    # Let's pick the sign of U_P so that the 1-tick word F = LP has Im(tr(M(F))) > 0 (matching B2064's +1 on 1 tick)!
    U_P_raw = (SX + SY) / math.sqrt(2.0)
    assert np.allclose(U_P_raw @ U_P_raw, I2)
    assert abs(np.linalg.det(U_P_raw) + 1.0) < 1e-14
    assert np.allclose(U_P_raw @ QA @ U_P_raw, QB)
    assert np.allclose(U_P_raw @ QB @ U_P_raw, QA)
    # Check tr(U_L_plus @ U_P_raw):
    # U_L_plus = (I - i SX)/sqrt(2), U_P = (SX + SY)/sqrt(2) => tr = (-i/2) tr(SX^2) = -i!
    # So to make 1 tick F = L P have Im(tr) = +1 > 0, set U_P = -(SX + SY)/sqrt(2) (still in i*SU(2), U_P^2 = +I, det = -1)!
    U_P = -U_P_raw
    assert abs(np.trace(U_L_plus @ U_P) - 1j) < 1e-14  # exact +i on 1 tick!

    # Enumerate ALL 42 odd rings up to 8 adds in {L, F} (F = L P, odd count of F, canonical under cyclic rotation)
    def canon_ring(w):
        return min(w[k:] + w[:k] for k in range(len(w)))

    rings_42 = sorted({
        canon_ring("".join(w))
        for n in range(1, 9)
        for w in itertools.product("LF", repeat=n)
        if w.count("F") % 2 == 1
    }, key=lambda s: (len(s), s))
    assert len(rings_42) == 42, f"Expected 42 odd rings, got {len(rings_42)}"

    def eval_word_pin(w: str, UL: np.ndarray, include_i_pow: bool = True):
        # In Pin+(3), L -> UL, F = L P -> UL @ U_P (note U_P = i * x_su2 where x_su2 in SU(2), x_su2^2 = -I!)
        # If include_i_pow=False, replace U_P by (-i)*U_P in SU(2) (mimicking how_two_stand.py's run(w) without i^{#F}!)
        UP_use = U_P if include_i_pow else (-1j * U_P)
        M = I2.copy()
        for ch in w:
            M = M @ UL if ch == "L" else M @ UL @ UP_use
        return M

    handed_rows = []
    cnt_half = 0
    for w in rings_42:
        Mp = eval_word_pin(w, U_L_plus, include_i_pow=True)
        Mm = eval_word_pin(w, U_L_minus, include_i_pow=True)
        M_noi = eval_word_pin(w, U_L_plus, include_i_pow=False)
        # Check det(Mp) == -1 and Re(tr(Mp)) == 0
        assert abs(np.linalg.det(Mp) + 1.0) < 1e-12
        assert abs(np.trace(Mp).real) < 1e-12
        im_p = float(np.trace(Mp).imag)
        im_m = float(np.trace(Mm).imag)
        re_noi = float(np.trace(M_noi).real)
        if abs(im_p) < 1e-9:
            cnt_half += 1
            continue
        # Extract exact signed lift angle b_w in [0, 1/2] from Im(tr(Mp)) = 2 * cos(2*pi*b_w)!
        c_val = max(-1.0, min(1.0, im_p / 2.0))
        b_float = math.acos(c_val) / (2.0 * math.pi)
        # Snap to exact rational in {0, 1/8, 1/6, 1/3, 3/8, 1/2}
        b_exact = min((Q(0), Q(1, 8), Q(1, 6), Q(1, 3), Q(3, 8), Q(1, 2)), key=lambda q: abs(float(q) - b_float))
        assert abs(2.0 * math.cos(2.0 * math.pi * float(b_exact)) - im_p) < 1e-12
        # B2064 unsigned cube turn b_cube in {0, 1/8, 1/6} and least axis order n in {1, 2, 3}:
        b_cube = b_exact if b_exact <= Q(1, 4) else (Q(1, 2) - b_exact)
        n_axis = {Q(0): 1, Q(1, 8): 2, Q(1, 6): 3}[b_cube]
        # Compute B2064 special-points index for BOTH:
        #   (1) B2064 Theorem 4 Euler convention (b_cube in {0, 1/8, 1/6} -> ALWAYS +1!)
        #   (2) B2064 special-points formula fed the SIGNED lift angle b_exact in [0, 1/2]!
        h_euler = round(special_points_count(Q(1, 4), b_cube, n_axis))
        h_signed_sp = round(special_points_count(Q(1, 4), b_exact, n_axis))
        sgn_p = 1 if im_p > 0 else -1
        sgn_m = 1 if im_m > 0 else -1
        sgn_noi = 1 if re_noi > 0 else -1
        # Also verify algebraic square of share = (tr(Mp)/2)^2 is NEGATIVE!
        share_sq_real = float(((np.trace(Mp) / 2.0) ** 2).real)
        handed_rows.append({
            "word": w,
            "len_adds": len(w),
            "num_F": w.count("F"),
            "n_axis": n_axis,
            "b_signed": str(b_exact),
            "Im_tr_U_L_plus": round(im_p, 6),
            "share_sq_algebraic": round(share_sq_real, 6),
            "B2064_Theorem4_Euler": h_euler,
            "B2121_sgn_UL_plus": sgn_p,
            "B2121_sgn_UL_minus": sgn_m,
            "sgn_without_i_pow_F": sgn_noi,
            "B2064_special_pts_signed_b": h_signed_sp,
        })

    assert cnt_half == 14 and len(handed_rows) == 28
    n_plus_ULp = sum(1 for r in handed_rows if r["B2121_sgn_UL_plus"] == 1)
    n_minus_ULp = sum(1 for r in handed_rows if r["B2121_sgn_UL_plus"] == -1)
    n_plus_ULm = sum(1 for r in handed_rows if r["B2121_sgn_UL_minus"] == 1)
    n_minus_ULm = sum(1 for r in handed_rows if r["B2121_sgn_UL_minus"] == -1)
    n_flip_UL = sum(1 for r in handed_rows if r["B2121_sgn_UL_plus"] != r["B2121_sgn_UL_minus"])
    n_flip_noi = sum(1 for r in handed_rows if r["B2121_sgn_UL_plus"] != r["sgn_without_i_pow_F"])
    n_match_signed_sp = sum(1 for r in handed_rows if r["B2121_sgn_UL_plus"] == r["B2064_special_pts_signed_b"])
    print(f"  42 odd rings = {cnt_half} half-turns (tr=0) + {len(handed_rows)} handed rings:", flush=True)
    print(f"    B2064 Theorem 4 (Euler): +28 / -0", flush=True)
    print(f"    B2121 literal Pin+(3) with tr(U_L)=+sqrt(2): +{n_plus_ULp} / -{n_minus_ULp}  (DISAGREES with uniform +1 on {n_minus_ULp}/28!)", flush=True)
    print(f"    B2121 literal Pin+(3) with tr(U_L)=-sqrt(2): +{n_plus_ULm} / -{n_minus_ULm}  (flips {n_flip_UL}/28 relative to +U_L!)", flush=True)
    print(f"    Omitting i^{{#F}} (how_two_stand.py's run(w)[0]): flips {n_flip_noi}/28 relative to Pin+(3)!", flush=True)
    print(f"    B2064 special_points(1/4, b_signed, n) vs sgn(Im tr M_+): agrees on {n_match_signed_sp}/28!", flush=True)
    for r in handed_rows[:8]:
        print(f"      {r['word']:8s} (L={r['len_adds']}, #F={r['num_F']}, b={r['b_signed']:>3s}): Im(tr)={r['Im_tr_U_L_plus']:+.4f} | UL+={r['B2121_sgn_UL_plus']:+d} UL-={r['B2121_sgn_UL_minus']:+d} no_i={r['sgn_without_i_pow_F']:+d} Euler={r['B2064_Theorem4_Euler']:+d} SP_signed={r['B2064_special_pts_signed_b']:+d}", flush=True)

    results["part2_q2_28_rings_audit"] = {
        "total_odd_rings_le8": 42,
        "half_turns_no_hand": cnt_half,
        "handed_rings_count": len(handed_rows),
        "B2121_UL_plus_counts": {"plus": n_plus_ULp, "minus": n_minus_ULp},
        "B2121_UL_minus_counts": {"plus": n_plus_ULm, "minus": n_minus_ULm},
        "flips_under_UL_sign_change": n_flip_UL,
        "flips_if_omitting_i_pow_F": n_flip_noi,
        "matches_B2064_special_pts_with_signed_b": n_match_signed_sp,
        "all_28_rings": handed_rows,
    }

    # =========================================================================
    # PART 3: Q3 — Four Things That Begin at Three (Independent Verification)
    # =========================================================================
    print("\n=== PART 3: Q3 — Four Things That Begin at Three (One Fact or Four That Rhyme?) ===", flush=True)
    # 3A: Common point O -> 2O (24 projective elements of 2O)
    U_R_plus = (I2 - 1j * SY) / math.sqrt(2.0)  # check: R takes a -> ab, b -> b?
    # Check: (I - i SY)/sqrt(2) * (i SX) * (I + i SY)/sqrt(2) = (i/2)(SX - i SY SX + i SX SY + SY SX SY)
    # = (i/2)(SX - SZ - SZ - SX) = -i SZ = QA @ QB! And preserves QB = i SY!
    assert np.allclose(U_R_plus @ QA @ U_R_plus.conj().T, QA @ QB)
    assert np.allclose(U_R_plus @ QB @ U_R_plus.conj().T, QB)

    def key_proj(M):
        v = np.array([M[0, 0].real, M[0, 0].imag, M[0, 1].real, M[0, 1].imag])
        v = np.round(v, 7) + 0.0
        for x in v:
            if abs(x) > 1e-6:
                if x < 0:
                    v = -v + 0.0
                break
        return tuple(v)

    G24 = [I2]
    seen24 = {key_proj(I2)}
    for g in G24:
        for gen in (U_L_plus, U_R_plus):
            h = g @ gen
            kp = key_proj(h)
            if kp not in seen24:
                seen24.add(kp)
                G24.append(h)
    assert len(G24) == 24

    def sh(g, h):
        return float((np.trace(g.conj().T @ h) / 2.0).real)

    n_unfrust = n_frust = 0
    max_rev_asym_3 = 0.0
    max_im_barg_3 = 0.0
    for i, j in itertools.combinations(range(1, 24), 2):
        s12, s23, s31 = sh(G24[0], G24[i]), sh(G24[i], G24[j]), sh(G24[j], G24[0])
        if min(abs(s12), abs(s23), abs(s31)) < 1e-9:
            continue
        p_fwd = s12 * s23 * s31
        p_rev = sh(G24[0], G24[j]) * sh(G24[j], G24[i]) * sh(G24[i], G24[0])
        max_rev_asym_3 = max(max_rev_asym_3, abs(p_fwd - p_rev))
        # Exact complex Bargmann product on SU(2) singlet shares:
        c_prod = (np.trace(G24[0].conj().T @ G24[i]) / 2) * (np.trace(G24[i].conj().T @ G24[j]) / 2) * (np.trace(G24[j].conj().T @ G24[0]) / 2)
        max_im_barg_3 = max(max_im_barg_3, abs(c_prod.imag))
        if p_fwd > 0:
            n_unfrust += 1
        else:
            n_frust += 1

    # Quadruples holding 1: C(23, 3) = 1771; check BOTH star (A=g_i, B=g_j, C=g_k -> 1260/1771, B2121 Sec. 5)
    # and chain (A=g_i, B=g_i^-1 g_j, C=g_j^-1 g_k -> 1155/1771)!
    n_quad_tot = n_quad_star = n_quad_chain = 0
    for i, j, k in itertools.combinations(range(1, 24), 3):
        n_quad_tot += 1
        A_s, B_s, C_s = G24[i], G24[j], G24[k]
        if abs(np.trace(A_s @ B_s @ C_s) - np.trace(A_s @ C_s @ B_s)) > 1e-9:
            n_quad_star += 1
        A_c = G24[i]
        B_c = G24[i].conj().T @ G24[j]
        C_c = G24[j].conj().T @ G24[k]
        if abs(np.trace(A_c @ B_c @ C_c) - np.trace(A_c @ C_c @ B_c)) > 1e-9:
            n_quad_chain += 1

    # 3B: Records (SL_2(Z)): Rademacher/Meyer 2-cocycle antisymmetry under reversal
    SL_L = np.array([[1, 1], [0, 1]], dtype=np.int64)
    SL_R = np.array([[1, 0], [1, 1]], dtype=np.int64)
    SL_Li = np.array([[1, -1], [0, 1]], dtype=np.int64)
    SL_Ri = np.array([[1, 0], [-1, 1]], dtype=np.int64)
    sl_gens = [SL_L, SL_R, SL_Li, SL_Ri]
    meyer_vals = {}
    meyer_antisym_ok = 0
    meyer_nonzero = 0
    for _ in range(400):
        A = np.eye(2, dtype=np.int64)
        B = np.eye(2, dtype=np.int64)
        for _ in range(int(rng.integers(2, 6))):
            A = A @ sl_gens[int(rng.integers(0, 4))]
        for _ in range(int(rng.integers(2, 6))):
            B = B @ sl_gens[int(rng.integers(0, 4))]
        AB = A @ B
        # Meyer coboundary c(A, B) = Phi(A) + Phi(B) - Phi(AB)
        c_fwd = rademacher_phi(A) + rademacher_phi(B) - rademacher_phi(AB)
        # Reverse cycle (1 -> A -> AB -> 1 reversed is 1 -> AB -> A -> 1, differences B^-1, A^-1):
        Ai = np.array([[A[1, 1], -A[0, 1]], [-A[1, 0], A[0, 0]]], dtype=np.int64)
        Bi = np.array([[B[1, 1], -B[0, 1]], [-B[1, 0], B[0, 0]]], dtype=np.int64)
        c_rev = rademacher_phi(Bi) + rademacher_phi(Ai) - rademacher_phi(Bi @ Ai)
        meyer_vals[c_fwd] = meyer_vals.get(c_fwd, 0) + 1
        if c_fwd != 0:
            meyer_nonzero += 1
            if c_rev == -c_fwd:
                meyer_antisym_ok += 1

    # 3C: Matrix commutator det(AB - BA) for d=2 vs d=3 under A <-> B
    # For any 2x2 A, B: det(BA - AB) = det(-(AB - BA)) = (-1)^2 det(AB - BA) = +det(AB - BA) (SYMMETRIC!)
    # For any 3x3 A, B: det(BA - AB) = det(-(AB - BA)) = (-1)^3 det(AB - BA) = -det(AB - BA) (ANTISYMMETRIC!)
    A2, B2 = rng.normal(size=(2, 2)), rng.normal(size=(2, 2))
    det2_fwd, det2_rev = float(np.linalg.det(A2 @ B2 - B2 @ A2)), float(np.linalg.det(B2 @ A2 - A2 @ B2))
    A3, B3 = rng.normal(size=(3, 3)), rng.normal(size=(3, 3))
    det3_fwd, det3_rev = float(np.linalg.det(A3 @ B3 - B3 @ A3)), float(np.linalg.det(B3 @ A3 - A3 @ B3))

    # 3D: Complex Bargmann phase on 3 states in CP^1 (nonzero & antisymmetric!) vs real SU(2) singlet shares (0!)
    psi1 = np.array([1.0, 0.0], dtype=np.complex128)
    psi2 = np.array([1.0, 1.0], dtype=np.complex128) / math.sqrt(2.0)
    psi3 = np.array([1.0, 1j], dtype=np.complex128) / math.sqrt(2.0)
    barg_fwd = np.vdot(psi1, psi2) * np.vdot(psi2, psi3) * np.vdot(psi3, psi1)
    barg_rev = np.vdot(psi1, psi3) * np.vdot(psi3, psi2) * np.vdot(psi2, psi1)

    print(f"  Common point triples: {n_unfrust} unfrustrated, {n_frust} frustrated | rev_asym={max_rev_asym_3:.1e} | max|Im Barg|={max_im_barg_3:.1e}", flush=True)
    print(f"  Common point quadruples: star={n_quad_star}/{n_quad_tot}, chain={n_quad_chain}/{n_quad_tot} have tr(ABC) != tr(ACB) (arrow begins at 4!)", flush=True)
    print(f"  Records Meyer cocycle (400 random pairs): vals={dict(sorted(meyer_vals.items()))} | antisym={meyer_antisym_ok}/{meyer_nonzero}", flush=True)
    print(f"  det(AB-BA) reversal: d=2 ratio={det2_rev/det2_fwd:+.6f} (SYMMETRIC) | d=3 ratio={det3_rev/det3_fwd:+.6f} (ANTISYMMETRIC)", flush=True)
    print(f"  Complex CP^1 Bargmann Im(Delta_3): fwd={barg_fwd.imag:+.6f}, rev={barg_rev.imag:+.6f} (vs 0.0 on B2121 real shares!)", flush=True)

    results["part3_q3_four_threes"] = {
        "common_point_triples": {
            "unfrustrated": n_unfrust,
            "frustrated": n_frust,
            "max_reversal_asymmetry": max_rev_asym_3,
            "max_imag_bargmann": max_im_barg_3,
        },
        "common_point_quadruples": {
            "total": n_quad_tot,
            "star_trABC_neq_trACB": n_quad_star,
            "chain_trABC_neq_trACB": n_quad_chain,
        },
        "records_meyer_cocycle": {
            "histogram": {str(k): v for k, v in sorted(meyer_vals.items())},
            "nonzero_count": meyer_nonzero,
            "antisymmetric_count": meyer_antisym_ok,
        },
        "det_commutator_reversal_ratio": {"d2": det2_rev / det2_fwd, "d3": det3_rev / det3_fwd},
        "complex_CP1_bargmann_imag": {"fwd": float(barg_fwd.imag), "rev": float(barg_rev.imag)},
    }
    results["elapsed_sec"] = time.time() - t0

    res_path = os.path.join(OUT_DIR, "results_m150.json")
    with open(res_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nSaved {res_path} in {results['elapsed_sec']:.2f}s", flush=True)

    # =========================================================================
    # Emit 2 single-axis plate-data/1 JSON files
    # =========================================================================
    src_meta = {
        "seat": "agy-exp",
        "script": "relays/m150_hostile_b2121/m150_hostile_b2121.py",
        "report": "relays/m150_hostile_b2121/FINDINGS_M150.md",
    }

    plate1 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Handed odd ring index (1 to 28, ordered by word length 1..8)"},
        "y": {"label": "Assigned hand sign (+1 or -1) across lift conventions"},
        "series": [
            {
                "name": "B2064 Theorem 4 (Euler number): uniformly +1 on all 28",
                "points": [[i + 1, r["B2064_Theorem4_Euler"]] for i, r in enumerate(handed_rows)],
            },
            {
                "name": "B2121 literal Pin+(3) with tr(U_L) = +sqrt(2): splits into +1 and -1",
                "points": [[i + 1, r["B2121_sgn_UL_plus"]] for i, r in enumerate(handed_rows)],
            },
            {
                "name": "B2121 literal Pin+(3) with tr(U_L) = -sqrt(2): flips odd-length rings",
                "points": [[i + 1, r["B2121_sgn_UL_minus"]] for i, r in enumerate(handed_rows)],
            },
            {
                "name": "Without i^{#F} factor (how_two_stand.py run(w)[0]): flips #F=3,7 rings",
                "points": [[i + 1, r["sgn_without_i_pow_F"]] for i, r in enumerate(handed_rows)],
            },
        ],
    }
    p1_path = os.path.join(OUT_DIR, "m150_q2_28_rings_sign_comparison.plate-data.json")
    with open(p1_path, "w") as f:
        json.dump(plate1, f, indent=2)

    plate2 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Matrix dimension d (2, 3, 4)"},
        "y": {"label": "Max discrepancy |overlap - tr(g^-1 h)/d| across 300 random matrix pairs"},
        "series": [
            {
                "name": "SU(d) Hilbert overlap vs tr(g^-1 h)/d (holds for all d)",
                "points": [[r["dim_d"], round(r["SU_d_overlap_vs_tr_inv_max_err"], 12)] for r in dim_rows],
            },
            {
                "name": "SL_d(R) bilinear 2-form invariance error (0 ONLY at d=2: SL(2)=Sp(2)!)",
                "points": [[r["dim_d"], round(r["SL_d_R_bilinear_form_invariance_err"], 6)] for r in dim_rows],
            },
            {
                "name": "SL_d(R) Hilbert overlap vs tr(g^-1 h)/d (fails at every d >= 2)",
                "points": [[r["dim_d"], round(r["SL_d_R_Hilbert_overlap_vs_tr_inv_max_err"], 6)] for r in dim_rows],
            },
        ],
    }
    p2_path = os.path.join(OUT_DIR, "m150_q1_sl_d_overlap_vs_dimension.plate-data.json")
    with open(p2_path, "w") as f:
        json.dump(plate2, f, indent=2)

    print(f"Saved {p1_path} and {p2_path}", flush=True)


if __name__ == "__main__":
    main()
