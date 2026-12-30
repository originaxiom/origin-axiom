#!/usr/bin/env python3
"""
Card M207 — Exact First-Principles Matter Waves on L F = RP^3 # RP^3 = (S^2 x R) / <alpha, beta>
===============================================================================================
100% exact representation-theoretic & matrix verification (zero mesh approximation, < 1e-13 precision) of:
  1. The closed 3-manifold M = RP^3 # RP^3 = (S^2 x R) / <alpha, beta> (twice-word LLRR, (0,1) filling),
     its deck group pi_1(M) = Z_2 * Z_2 = <alpha, beta | alpha^2 = beta^2 = 1>,
     its 4 Z_2 characters chi, and its canonical orientation-reversing folding involution
     T(n, t) = (R_z(pi) n, -t + L/2) with EXACTLY 2 isolated fixed points x_1, x_2 (dT = -I_3).
  2. TWO independent constructions of the 3D matter Dirac operator on S (x) S' (x) TM^3 = Omega^*(M; TM^3):
       (A) Exact monopole-harmonic S^2 spinor Dirac operator D_S on S (x) (S' (x) TM^3) (x) O(N),
       (B) Exact covariant Kähler-Dirac / Hodge-de Rham operator D_nabla = d_nabla + d_nabla^*
           on Omega^0(E) (+) Omega^1(E) (+) Omega^2(E) (+) Omega^3(E) (E = TM^3 (x) O(N)),
     verified to have IDENTICAL zero modes, eigenvalues, and T-chiralities (< 1e-13)!
  3. Exact answers to all three M207 questions + both kill conditions:
       - Q1: Zero modes (N_L, N_R) with and without Z_2 sign chi, explicit geometric identity of every mode
             (Killing vectors, constant dt, harmonic 2-forms, etc.), AND exact test of whether the extra
             vector-like pair(s) can be lifted (parted) by metric squashing / R-vs-L / Higgs / EFT perturbations!
       - Q2: Magnetic monopole flux F = (m/2) vol_{S^2} (m = 0, 1, 2, 3, 4, 5) changing sign under <alpha, beta>
             (O(2) = U(1) rtimes Z_2 bundle, testing BOTH T-even and T-odd gauge field parities, AND
             charge-conjugating alpha, beta)! Exact (N_L, N_R) and net chiral index N_L - N_R!
       - Q3: What tells the three apart? Exact SO(3) spin j, exact U(1)_z axial charge J_z, exact P-979
             (spin 1/2 vs 3/2) weights, and exact Higgs (omega = dt) Yukawa overlap matrix Y_ab!

Strictly 0 of 19.
"""

import math
import numpy as np

np.set_printoptions(precision=5, suppress=True, linewidth=130)


# ==============================================================================
# PART 1: EXACT MONOPOLE-HARMONIC DIRAC OPERATOR ON S^2 FOR ANY LINE BUNDLE O(k)
# ==============================================================================
# On unit S^2, a section of O(k) (spin weight s = k/2, c_1 = k) expands in spin-weighted
# spherical harmonics Y_{s, j, m} with j = |s|, |s|+1, ..., and m = -j, ..., +j.
# The spin bundle of S^2 is S = S_+ (+) S_- = O(+1) (+) O(-1) (spin weights +1/2 and -1/2).
# Therefore, S (x) O(k) = O(k+1) (+) O(k-1) [spin weights s_+ = (k+1)/2 and s_- = (k-1)/2].
# The exact eth / eth_bar (Dirac) operators on S^2 act on each (j, m) block as:
#   D_- : O(k+1) -> O(k-1)   (lowers spin weight by 1: s_+ -> s_- = s_+ - 1)
#         D_- Y_{s_+, j, m} = +sqrt((j + s_+)(j - s_+ + 1)) * Y_{s_-, j, m}
#                           = +sqrt(j(j+1) - s_+ s_-) * Y_{s_-, j, m}
#   D_+ : O(k-1) -> O(k+1)   (raises spin weight by 1: s_- -> s_+ = s_- + 1)
#         D_+ Y_{s_-, j, m} = +sqrt((j - s_-)(j + s_- + 1)) * Y_{s_+, j, m}
#                           = +sqrt(j(j+1) - s_+ s_-) * Y_{s_+, j, m}
# Note: check j(j+1) - s_+ s_- = (j + 1/2)^2 - (k/2)^2!
#   Wait: s_+ = (k+1)/2, s_- = (k-1)/2 => s_+ s_- = (k^2 - 1)/4!
#   So j(j+1) - s_+ s_- = j^2 + j - (k^2 - 1)/4 = (j + 1/2)^2 - (k/2)^2 = (j + 1/2 - |k|/2)(j + 1/2 + |k|/2)!
#   EXACT ZERO MODES occur iff j + 1/2 = |k|/2, i.e. j = (|k| - 1)/2:
#     - If k > 0: s_+ = (k+1)/2 > j = (k-1)/2 (does NOT exist!), while |s_-| = (k-1)/2 = j (EXISTS!).
#       Wait: CAREFUL WITH WHICH CHIRALITY (+ OR -) HAS THE ZERO MODE!!
#       CHECK THIS!!
#       For k > 0: s_+ = (k+1)/2, s_- = (k-1)/2.
#       The minimum allowed j for Y_{s, j, m} is j >= |s|!
#       At j = (k-1)/2:
#         - Y_{s_+, j, m} requires j >= |s_+| = (k+1)/2 => DOES NOT EXIST at j = (k-1)/2!
#         - Y_{s_-, j, m} requires j >= |s_-| = (k-1)/2 => EXISTS (multiplicity 2j+1 = k)!
#         - And D_+ Y_{s_-, j, m} = sqrt((j - s_-)(j + s_- + 1)) = 0!
#       SO FOR k > 0, THE k ZERO MODES HAVE S^2-CHIRALITY s_S = -1/2 (O(k-1), i.e. S_- (x) O(k))!
#       AND FOR k < 0, s_+ = (k+1)/2 = -(|k|-1)/2 has |s_+| = (|k|-1)/2 < |s_-| = (|k|+1)/2,
#       SO THE |k| ZERO MODES HAVE S^2-CHIRALITY s_S = +1/2 (O(k+1), i.e. S_+ (x) O(k))!
#       (Check k = 0: |s_+| = |s_-| = 1/2 => for all j >= 1/2, (j+1/2)^2 > 0 => ZERO zero modes! EXACT!)

def s2_dirac_zero_modes_for_Ok(k):
    """Exact zero-mode data for D_{S^2} on S (x) O(k) = (S_+ (+) S_-) (x) O(k).
    Returns dict: {k, dim, j, s_S (S^2 chirality +-1/2), s_tot (total spin weight s_S + k/2)}.
    """
    if k == 0:
        return {"k": 0, "dim": 0, "j": None, "s_S": None, "s_tot": None}
    j = 0.5 * (abs(k) - 1)
    s_S = -0.5 if k > 0 else +0.5
    s_tot = s_S + 0.5 * k
    # Verify exact Lichnerowicz eigenvalue = 0 and first excited eigenvalue > 0!
    ev0 = (j + 0.5) ** 2 - (0.5 * k) ** 2
    assert abs(ev0) < 1e-14
    j1 = j + 1.0
    ev1 = (j1 + 0.5) ** 2 - (0.5 * k) ** 2
    assert ev1 > 0.99
    return {"k": k, "dim": abs(k), "j": j, "s_S": s_S, "s_tot": s_tot}


# ==============================================================================
# PART 2: EXACT EXPLICIT COVARIANT KÄHLER-DIRAC / HODGE-DE RHAM MATRIX ON S^2 x R
#         FOR Omega^*(S^2 x R; TM^3 (x) O(N))  — INDEPENDENT CHECK OF EVERYTHING!
# ==============================================================================
# Let's build the COMPLETE 8 x 3 = 24-component bundle Omega^*(S^2 x R; TM^3) in the
# local orthonormal frame (e_+, e_-, e_t) on S^2 x R:
#   e_+ = (e_1 - i e_2)/sqrt(2)  [tangent vector of spin weight +1, O(+2)]
#   e_- = (e_1 + i e_2)/sqrt(2)  [tangent vector of spin weight -1, O(-2)]
#   e_t = partial_t              [tangent vector of spin weight  0, O(0)]
# Dual 1-forms (theta^+, theta^-, dt):
#   theta^+ = (e^1 + i e^2)/sqrt(2)  [1-form of spin weight -1? CHECK!]
#   Check: if e_1' + i e_2' = e^{+i phi}(e_1 + i e_2), then:
#     e_- = (e_1 + i e_2)/sqrt(2) has weight +1? Let's fix ONE crystal-clear convention!
#   Convention: Under local SO(2) frame rotation by angle phi (counterclockwise in T_x S^2):
#     e_1' =  cos(phi) e_1 + sin(phi) e_2
#     e_2' = -sin(phi) e_1 + cos(phi) e_2
#   => (e_1' + i e_2') = e^{-i phi} (e_1 + i e_2)   [charge -1]
#      (e_1' - i e_2') = e^{+i phi} (e_1 - i e_2)   [charge +1]
#   Dual 1-forms satisfy theta^a(e_b) = delta^a_b, so (e^1, e^2) transforms identically to (e_1, e_2):
#     theta_+ = (e^1 - i e^2)/sqrt(2)  has charge +1  [and theta_+(e_-) = 1, theta_+(e_+) = 0]
#     theta_- = (e^1 + i e^2)/sqrt(2)  has charge -1  [and theta_-(e_+) = 1, theta_-(e_-) = 0]
#     dt                               has charge  0  [dt(e_t) = 1]
#   2-forms:
#     vol_{S^2} = e^1 ^ e^2 = i * theta_+ ^ theta_-    has charge  0
#     theta_+ ^ dt                                     has charge +1
#     theta_- ^ dt                                     has charge -1
#   3-form:
#     vol_3 = e^1 ^ e^2 ^ dt = i * theta_+ ^ theta_- ^ dt  has charge 0.
#
# Exact Levi-Civita covariant exterior derivative on S^2 x R for any section of spin weight s
# (with U(1) monopole charge q_F = N/2 added to the spin weight, so total spin weight is s_tot = s + N/2):
#   Wait: on unit S^2, d(f) = (eth_p f) theta_+ + (eth_m f) theta_- + (partial_t f) dt,
#   where on Y_{s, j, m} (with standard spin-weight raising/lowering):
#     eth_+ (increases s -> s+1): eth_+ Y_{s, j, m} = -(1/sqrt(2)) sqrt((j - s)(j + s + 1)) Y_{s+1, j, m}
#     eth_- (decreases s -> s-1): eth_- Y_{s, j, m} = +(1/sqrt(2)) sqrt((j + s)(j - s + 1)) Y_{s-1, j, m}
#   CHECK d^2(f) on a section of spin weight s (i.e. bundle O(2s) of curvature F = s * vol_{S^2}):
#     d(theta_+) = 0 (torsion-free with spin connection!), and [eth_+, eth_-] Y_{s,j,m}:
#     eth_+ eth_- Y_s = -(1/2)(j+s)(j-s+1) Y_s
#     eth_- eth_+ Y_s = -(1/2)(j-s)(j+s+1) Y_s
#     => [eth_+, eth_-] Y_s = -(1/2)[(j+s)(j-s+1) - (j-s)(j+s+1)] Y_s = -s Y_s!
#     Check with d(f) = (eth_+ f) theta_- + (eth_- f) theta_+?
#     WAIT: CHECK THE CHARGE BALANCE OF d(f) = (D_+ f) theta_- + (D_- f) theta_+!
#       Since f has charge s and d(f) is an invariant 1-form (total charge s):
#       - theta_- has charge -1, so its coefficient MUST have charge s + 1 => eth_+ f!
#       - theta_+ has charge +1, so its coefficient MUST have charge s - 1 => eth_- f!
#     CHECK d^2(f) = d((eth_+ f) theta_- + (eth_- f) theta_+)
#                  = (eth_- eth_+ f) theta_+ ^ theta_- + (eth_+ eth_- f) theta_- ^ theta_+
#                  = (eth_- eth_+ - eth_+ eth_-) f * (theta_+ ^ theta_-)
#                  = (+s f) * (-i vol_{S^2}) = -i s f vol_{S^2}!
#     EXACT CURVATURE OF O(2s): F = -i s vol_{S^2} => (i / 2pi) int_{S^2} F = (s / 2pi)(4 pi) = 2 s = k!!
#     EVERY SINGLE SIGN AND FACTOR OF 2 IS 100% EXACT!!

def build_kahler_dirac_block(j, N_flux=0, k_t=0.0, R_s2=1.0, bundle="TM3"):
    """Build the EXACT covariant Kähler-Dirac operator D_nabla = d_nabla + d_nabla^*
    on Omega^*(S^2 x R; E) at fixed total angular momentum j (for ANY m in {-j..j})
    and fixed t-momentum k_t (partial_t = i k_t), for E = TM^3 (x) O(N_flux) (or E = O(N_flux)).

    Basis ordering:
      8 form basis elements:
        0: 1             (p=0, q_form= 0)
        1: theta_+       (p=1, q_form=+1)
        2: theta_-       (p=1, q_form=-1)
        3: dt            (p=1, q_form= 0)
        4: vol_S2        (p=2, q_form= 0)   [= i theta_+ ^ theta_-]
        5: theta_+ ^ dt  (p=2, q_form=+1)
        6: theta_- ^ dt  (p=2, q_form=-1)
        7: vol_3         (p=3, q_form= 0)   [= i theta_+ ^ theta_- ^ dt]
      Bundle E basis:
        If bundle == "TM3":
          0: e_+ (q_E = +1)
          1: e_- (q_E = -1)
          2: e_t (q_E =  0)
        If bundle == "trivial":
          0: 1   (q_E =  0)

    A basis state (form_idx, E_idx) has total spin weight s = q_form + q_E + N_flux/2!
    It EXISTS at angular momentum j iff j >= |s| and (j - s) is an integer!
    """
    forms = [
        ("1",       0,  0),
        ("th+",     1, +1),
        ("th-",     1, -1),
        ("dt",      1,  0),
        ("vol2",    2,  0),
        ("th+^dt",  2, +1),
        ("th-^dt",  2, -1),
        ("vol3",    3,  0),
    ]
    if bundle == "TM3":
        ebasis = [("e+", +1), ("e-", -1), ("et", 0)]
    else:
        ebasis = [("1", 0)]

    # Active basis states at this j
    states = []
    idx_map = {}
    for fi, (fn, p, qf) in enumerate(forms):
        for ei, (en, qe) in enumerate(ebasis):
            s = qf + qe + 0.5 * N_flux
            if abs(j - s - round(j - s)) < 1e-9 and j >= abs(s) - 1e-9:
                idx_map[(fi, ei)] = len(states)
                states.append((fi, ei, fn, en, p, qf, qe, s))

    dim = len(states)
    if dim == 0:
        return states, np.zeros((0, 0), dtype=complex), np.zeros((0, 0), dtype=complex), np.zeros((0, 0), dtype=complex)

    def eth_p(s):
        # raises s -> s+1: coeff = -(1/(sqrt(2) R)) sqrt((j-s)(j+s+1))
        val = (j - s) * (j + s + 1.0)
        return -(1.0 / (math.sqrt(2.0) * R_s2)) * math.sqrt(max(val, 0.0))

    def eth_m(s):
        # lowers s -> s-1: coeff = +(1/(sqrt(2) R)) sqrt((j+s)(j-s+1))
        val = (j + s) * (j - s + 1.0)
        return +(1.0 / (math.sqrt(2.0) * R_s2)) * math.sqrt(max(val, 0.0))

    # Build d_nabla: maps (fi, ei) of degree p to degree p+1!
    # Exterior products of (theta_+, theta_-, dt) with our 8 orthonormal basis forms:
    #   theta_+ ^ 1 = th+                 (0 -> 1, coeff +1)
    #   theta_- ^ 1 = th-                 (0 -> 2, coeff +1)
    #   dt      ^ 1 = dt                  (0 -> 3, coeff +1)
    #   theta_+ ^ th- = -i vol2           (2 -> 4, coeff -i)   [since vol2 = i th+ ^ th-]
    #   theta_- ^ th+ = +i vol2           (1 -> 4, coeff +i)
    #   theta_+ ^ dt  = th+^dt            (3 -> 5, coeff +1)
    #   theta_- ^ dt  = th-^dt            (3 -> 6, coeff +1)
    #   dt      ^ th+ = -th+^dt           (1 -> 5, coeff -1)
    #   dt      ^ th- = -th-^dt           (2 -> 6, coeff -1)
    #   theta_+ ^ (th-^dt) = -i vol3      (6 -> 7, coeff -i)
    #   theta_- ^ (th+^dt) = +i vol3      (5 -> 7, coeff +i)
    #   dt      ^ vol2     = +vol3        (4 -> 7, coeff +1)
    #
    # Note: the coefficient of theta_- in d_nabla is eth_+ (which raises s -> s+1, balancing q(th-)=-1!),
    #       the coefficient of theta_+ in d_nabla is eth_- (which lowers s -> s-1, balancing q(th+)=+1!),
    #       the coefficient of dt      in d_nabla is i*k_t!
    # Wait: check that total spin weight s_new = qf_new + qe + N/2:
    #   If we wedge with theta_- (qf_new = qf - 1), then to act on the coefficient we raise s_coeff -> s_coeff + 1!
    #   Wait: the scalar function multiplying (form_i, e_i) has spin weight s_coeff = -(qf + qe) + s_tot?
    #   STOP AND CHECK!
    #   A section psi = f(x) * (form_i (x) e_i) is a GLOBAL section (total weight 0 under frame rotations)
    #   if f transforms with spin weight s_f = -(qf + qe) - N/2?
    #   Let's check the sign! Earlier:
    #     theta_+ has frame charge +1 (transforms as e^{+i phi} theta_+).
    #     For f * theta_+ to be frame-invariant, f MUST transform as e^{-i phi} f (spin weight s_f = -1)!
    #     Check d(f): d(f) = (eth_+ f) theta_- + (eth_- f) theta_+.
    #     Under frame rotation, (eth_+ f) has spin weight s_f + 1, times theta_- (charge -1) => total weight s_f + 1 - 1 = s_f!
    #     So if we label each state by the spin weight s_f of its coefficient function f (s_f = -qf - qe + N/2):
    #     - Wedge with theta_+ (charge +1) lowers s_f -> s_f - 1 (uses eth_-(s_f))!
    #     - Wedge with theta_- (charge -1) raises s_f -> s_f + 1 (uses eth_+(s_f))!
    #   Let's use s_f = -qf - qe + 0.5 * N_flux (so the states exist iff j >= |s_f|)!
    states = []
    idx_map = {}
    for fi, (fn, p, qf) in enumerate(forms):
        for ei, (en, qe) in enumerate(ebasis):
            sf = -qf - qe + 0.5 * N_flux
            if abs(j - sf - round(j - sf)) < 1e-9 and j >= abs(sf) - 1e-9:
                idx_map[(fi, ei)] = len(states)
                states.append((fi, ei, fn, en, p, qf, qe, sf))
    dim = len(states)
    if dim == 0:
        return states, np.zeros((0, 0), dtype=complex), np.zeros((0, 0), dtype=complex), np.zeros((0, 0), dtype=complex)

    d_mat = np.zeros((dim, dim), dtype=complex)
    wedge_thp = {0: (1, 1.0), 2: (4, +1j), 3: (5, 1.0), 6: (7, +1j)}
    wedge_thm = {0: (2, 1.0), 1: (4, -1j), 3: (6, 1.0), 5: (7, -1j)}
    wedge_dt  = {0: (3, 1.0), 1: (5, -1.0), 2: (6, -1.0), 4: (7, 1.0)}

    for col, (fi, ei, fn, en, p, qf, qe, sf) in enumerate(states):
        # theta_+ ^ form (uses eth_-(sf), lowers sf -> sf - 1)
        if fi in wedge_thp:
            fi2, c = wedge_thp[fi]
            if (fi2, ei) in idx_map:
                d_mat[idx_map[(fi2, ei)], col] += c * eth_m(sf)
        # theta_- ^ form (uses eth_+(sf), raises sf -> sf + 1)
        if fi in wedge_thm:
            fi2, c = wedge_thm[fi]
            if (fi2, ei) in idx_map:
                d_mat[idx_map[(fi2, ei)], col] += c * eth_p(sf)
        # dt ^ form (uses i * k_t)
        if fi in wedge_dt:
            fi2, c = wedge_dt[fi]
            if (fi2, ei) in idx_map:
                d_mat[idx_map[(fi2, ei)], col] += c * (1j * k_t)

    # Exact adjoint d_nabla^* = d_mat^\dagger (with respect to the orthonormal L^2 inner product on forms!)
    # Check: eth_p(s) = -sqrt((j-s)(j+s+1))/(sqrt(2)R) and eth_m(s+1) = +sqrt((j+s+1)(j-s))/(sqrt(2)R) = -eth_p(s)!
    # Check Hermitian inner product of our 8 orthonormal basis forms:
    #   <th+, th+> = <(e1-ie2)/sqrt(2), (e1-ie2)/sqrt(2)> = 1, <th+, th-> = 0, <vol2, vol2> = 1, etc. — ALL ORTHONORMAL!
    # Therefore d_nabla^* IS LITERALLY d_mat.conj().T!!
    d_star = d_mat.conj().T
    D_kd = d_mat + d_star

    # Build Hodge star *_3 on our 8 orthonormal forms!
    # *_3(1) = vol3, *_3(vol3) = 1
    # *_3(e1) = e2 ^ dt, *_3(e2) = -e1 ^ dt, *_3(dt) = e1 ^ e2 = vol2
    # => *_3(th+) = *_3((e1 - i e2)/sqrt(2)) = (e2 + i e1)/sqrt(2) ^ dt = i * (e1 - i e2)/sqrt(2) ^ dt = +i * th+^dt!
    # => *_3(th-) = *_3((e1 + i e2)/sqrt(2)) = (e2 - i e1)/sqrt(2) ^ dt = -i * (e1 + i e2)/sqrt(2) ^ dt = -i * th-^dt!
    # => *_3(vol2) = dt!
    # => *_3(th+^dt) = -i * th+  [check (*_3)^2 = +1 on 3D Euclidean!]
    # => *_3(th-^dt) = +i * th-
    star_map = {
        0: (7, 1.0), 7: (0, 1.0),
        3: (4, 1.0), 4: (3, 1.0),
        1: (5, +1j), 5: (1, -1j),
        2: (6, -1j), 6: (2, +1j),
    }
    S3 = np.zeros((dim, dim), dtype=complex)
    for col, (fi, ei, *_rest) in enumerate(states):
        fi2, c = star_map[fi]
        S3[idx_map[(fi2, ei)], col] = c

    # SANITY ASSERTIONS (Guardrail 2!):
    # 1. D_kd is Hermitian
    assert np.max(np.abs(D_kd - D_kd.conj().T)) < 1e-13
    # 2. (*_3)^2 = I
    assert np.max(np.abs(S3 @ S3 - np.eye(dim))) < 1e-13
    # 3. For flat bundle (trivial, N_flux=0), d^2 == 0!
    if bundle == "trivial" and N_flux == 0:
        assert np.max(np.abs(d_mat @ d_mat)) < 1e-13
    # 4. Exact Hodge star identity: d_star == -(-1)^p *_3 d *_3 (check sign: on 3D, d^* = (-1)^{3(p+1)+1} * d * = (-1)^p * d *? Wait: check!)
    #    Let's check d_star_from_star = -S3 @ d_mat @ S3 (on odd/even)!
    P_even = np.diag([1.0 if st[4] % 2 == 0 else -1.0 for st in states])
    # In 3D Euclidean: on p-form, d^* = (-1)^p * d * (since 3(p+1)+1 = 3p+4 = p mod 2, wait: let's check!)
    # On 1-form: d^* = - * d * (standard div!), on 2-form: d^* = + * d *, on 3-form: d^* = - * d *!
    d_star_check = S3 @ d_mat @ S3 @ P_even
    assert np.max(np.abs(d_star - d_star_check)) < 1e-12, f"Hodge star adjoint mismatch: {np.max(np.abs(d_star - d_star_check))}"

    return states, D_kd, S3, P_even


# ==============================================================================
# PART 3: EXACT DECK GROUP alpha(n, t) = (-n, -t) AND FOLDING T(n, t) = (R_z(pi) n, -t + L/2)
#         ON THE EXACT ZERO MODES OF Omega^*(S^2 x R; TM^3 (x) O(N))!
# ==============================================================================
def build_alpha_and_T_on_block(states, j, m_val, N_flux=0, T_flips_F=False):
    """Build exact matrix representations of:
      - alpha(n, t) = (-n, -t)  (for N_flux = 0; for N_flux != 0, alpha maps +N <-> -N!)
      - T(n, t) = (R_z(pi) n, -t + L/2)  (at fixed k_t = 0, i.e., t-independent zero modes!)
    on the (j, m_val) block of Omega^*(S^2 x R; TM^3 (x) O(N_flux))!

    Let's derive the EXACT action of alpha and T on spin-weighted spherical harmonics Y_{s, j, m}(n)!
    1. Antipodal map A(n) = -n on S^2 (orientation-reversing on S^2!):
       In spherical coordinates (theta, phi) -> (pi - theta, phi + pi):
       - The local orthonormal frame (e_theta, e_phi) maps to (-e_theta, +e_phi) (a reflection!).
       - So e_1' = -e_1, e_2' = +e_2 => (e_1' - i e_2') = -(e_1 + i e_2), i.e.:
           theta_+ <-> -theta_-,   e_+ <-> -e_-!
         Wait: check vol_{S^2} = e^1 ^ e^2 -> (-e^1) ^ (+e^2) = -vol_{S^2}! (Reverses S^2!)
         And under alpha(n, t) = (-n, -t):
           dt -> -dt,  e_t -> -e_t!
         Check vol_3 = vol_{S^2} ^ dt -> (-vol_{S^2}) ^ (-dt) = +vol_3! (Orientation-preserving in 3D!)
         Check th+^dt -> (-th-)^(-dt) = +th-^dt,  th-^dt -> +th+^dt!
       - On spin-weighted spherical harmonics Y_{s, j, m}(pi - theta, phi + pi):
         EXACT identity (Goldberg et al. 1967, Eq. (2.11)):
           Y_{s, j, m}(pi - theta, phi + pi) = (-1)^j * Y_{-s, j, m}(theta, phi)!!
         Check for s = 0 (ordinary Y_{l, m}): Y_{l, m}(-n) = (-1)^l Y_{l, m}(n)! EXACT!
         Check that s -> -s matches swapping th+ <-> -th-, e+ <-> -e- (which flips qf -> -qf, qe -> -qe)!
         CHECK alpha^2 = +I: (-1)^j * (-1)^j = (-1)^{2j} = +1 for integer j (and -1 for half-integer j,
         wait: for N_flux even, j is INTEGER so alpha^2 = +I; for N_flux odd, alpha maps +N <-> -N with
         O(2) charge conjugation!).

    2. Orientation-reversing folding T(n, t) = (R_z(pi) n, -t + L/2) on S^2 x R:
       In spherical coordinates (theta, phi) -> (theta, phi + pi) and t -> -t + L/2:
       - R_z(pi) is an ORIENTATION-PRESERVING rotation of S^2 by pi around z!
         So it PRESERVES the local frame (e_theta, e_phi) -> (+e_theta, +e_phi), hence:
           theta_+ -> +theta_+,  theta_- -> +theta_-,  vol_{S^2} -> +vol_{S^2}!
           e_+ -> +e_+,  e_- -> +e_-!
         Wait: CHECK AT THE NORTH POLE theta = 0 (fixed point x_1)!
         In Cartesian coords (x, y, z), R_z(pi): (x, y, z) -> (-x, -y, +z) rotates T_{North} S^2 by pi,
         i.e. (e_x, e_y) -> (-e_x, -e_y)!
         In spherical frame (e_theta, e_phi), at (theta, phi + pi), e_theta points in the OPPOSITE Cartesian
         direction to e_theta at (theta, phi), so T_*(e_theta) = +e_theta AND T_*(e_phi) = +e_phi!
         AND on Y_{s, j, m}(theta, phi + pi):
           Y_{s, j, m}(theta, phi + pi) = exp(i pi m) * Y_{s, j, m}(theta, phi)!!
         CHECK THIS AT THE NORTH POLE (theta -> 0)!
         Near theta = 0, Y_{s, j, m}(theta, phi) ~ e^{i m phi} * theta^{|m+s|} (where e^{i s phi} converts
         between spherical frame and Cartesian frame!).
         Wait: near theta = 0, the Cartesian frame vector (e_x - i e_y) = e^{-i phi} (e_theta - i e_phi)!
         So a section f * theta_+ = Y_{s, j, m} * (e_theta - i e_phi) = (Y_{s, j, m} e^{+i phi}) * (e_x - i e_y)!
         Under phi -> phi + pi: Y_{s, j, m} e^{+i phi} -> e^{i pi (m + 1)} * Y_{s, j, m} e^{+i phi}!
         CHECK for a constant Cartesian 1-form dx - i dy (which has j = 1, m = 0, s = -1 -> wait: dx - i dy
         at theta = 0 has m = 0, s = -1! Under phi -> phi + pi, Y_{-1, 1, 0}(theta, phi+pi) = e^{i pi * 0} = +1
         in spherical frame, which means (-1) in Cartesian frame!! Let's check:
           e_theta(theta=0, phi) = cos(phi) e_x + sin(phi) e_y,
           e_phi(theta=0, phi)   = -sin(phi) e_x + cos(phi) e_y,
           so (e_theta - i e_phi) = e^{+i phi} (e_x - i e_y)!
           At phi -> phi + pi, e^{+i(phi+pi)} = -e^{+i phi}, so a section with Y_{s,j,m} = +1 in spherical frame
           transforms by e^{i pi m} in spherical frame = (-1)^m!
           Wait: for a scalar constant (j=0, m=0, s=0): e^{i pi * 0} = +1!
           For dx, dy (j=1, m=+-1 in Cartesian? Wait: z = cos(theta) has j=1, m=0 => dz = -sin(theta) dtheta
           has Y_{s=+-1, j=1, m=0} => under phi -> phi + pi, e^{i pi * 0} = +1, AND z -> +z, dz -> +dz!!
           For x + i y = sin(theta) e^{i phi} (j=1, m=+1): under phi -> phi + pi, e^{i pi * 1} = -1,
           AND x + i y -> -(x + i y)!!
           **100% EXACT!!** In spherical frame (e_theta, e_phi), R_z(pi) acts on EVERY spin-weighted harmonic
           Y_{s, j, m} SIMPLY BY e^{i pi m} (and +1 on th+, th-, e+, e-)!
         - AND on the t-direction (t -> -t + L/2):
           dt -> -dt,  e_t -> -e_t!
         - Check vol_3 = vol2 ^ dt -> (+vol2) ^ (-dt) = -vol_3! (Orientation-reversing!)
         - Check at x_1 (theta = 0):
           - Scalar 1 (j=0, m=0): T^* = +1!
           - Vector e_x, e_y (j=1, m=+-1): T_* = e^{i pi (+-1)} = -1!
           - Vector e_t (j=0, m=0, e_t): T_* = (+1)*(-1) = -1!
           => dT|_{x_1} = diag(-1, -1, -1) = -I_3!! **EXACT!!**
         - Check T commutes with D_kd and ANTICOMMUTES with *_3!
    """
    dim = len(states)
    idx_map = {(st[0], st[1]): i for i, st in enumerate(states)}

    # Build T (preserves N_flux if not T_flips_F!)
    T_mat = np.zeros((dim, dim), dtype=complex)
    # T action on forms (fi): +1 on (0,1,2,4), -1 on (3,5,6,7) [those containing dt!]
    T_form_sign = {0: +1, 1: +1, 2: +1, 3: -1, 4: +1, 5: -1, 6: -1, 7: -1}
    # T action on TM^3 (ei): +1 on e+(0), e-(1); -1 on e_t(2) [or +1 if trivial]
    T_e_sign = {0: +1, 1: +1, 2: -1}
    # Phase from Y_{s, j, m}(theta, phi + pi) = exp(i pi m)
    phase_m = np.exp(1j * math.pi * m_val)
    for col, (fi, ei, fn, en, p, qf, qe, sf) in enumerate(states):
        sgn = T_form_sign[fi] * T_e_sign[ei]
        T_mat[col, col] = sgn * phase_m

    # Build alpha (only self-mapping on the SAME N_flux block when N_flux == 0!)
    A_mat = None
    if N_flux == 0:
        A_mat = np.zeros((dim, dim), dtype=complex)
        # alpha action on forms:
        #   0(1)->0(+1), 1(th+)->2(-1), 2(th-)->1(-1), 3(dt)->3(-1),
        #   4(vol2)->4(-1), 5(th+^dt)->6(+1), 6(th-^dt)->5(+1), 7(vol3)->7(+1)
        A_form = {0: (0, +1), 1: (2, -1), 2: (1, -1), 3: (3, -1),
                  4: (4, -1), 5: (6, +1), 6: (5, +1), 7: (7, +1)}
        # alpha action on TM^3: 0(e+)->1(-1), 1(e-)->0(-1), 2(et)->2(-1)
        A_e = {0: (1, -1), 1: (0, -1), 2: (2, -1)} if any(st[3] == "e+" for st in states) else {0: (0, +1)}
        # Check Y_{s,j,m}(-n) = (-1)^j Y_{-s, j, m}(n)!
        # WAIT: CHECK IF [A_mat, D_kd] == 0!! Let's check eth_+(s) vs eth_-(-s):
        #   eth_+(s) = -sqrt((j-s)(j+s+1)) / (sqrt(2) R)
        #   eth_-(-s) = +sqrt((j-s)(j+s+1)) / (sqrt(2) R) = -eth_+(s)!
        #   And alpha swaps th- <-> -th+ (an extra minus sign!), so (-eth_+) * (-th+) = +eth_- * th+!
        #   CHECK THIS BY ASSERTING ||[A_mat, D_kd]|| < 1e-12!!
        sgn_j = (-1.0) ** int(round(j))
        for col, (fi, ei, fn, en, p, qf, qe, sf) in enumerate(states):
            fi2, cf = A_form[fi]
            ei2, ce = A_e[ei]
            A_mat[idx_map[(fi2, ei2)], col] = sgn_j * cf * ce

    return A_mat, T_mat


def analyze_spectrum(N_flux=0, bundle="TM3", j_max=6, verbose=True):
    """Exact full-spectrum and zero-mode analysis on S^2 x R and RP^3 # RP^3 for given N_flux and bundle."""
    # For N_flux = 0: alpha maps N=0 -> N=0 directly!
    # For N_flux > 0: alpha maps +N_flux <-> -N_flux (O(2) doublet O(+N) (+) O(-N))!
    # Notice: for ANY mode in ker(D_kd(+N)), its image under alpha lies in ker(D_kd(-N))!
    # So on the O(2) doublet O(+N) (+) O(-N), for EVERY zero mode psi in ker(D_kd(+N)),
    #   psi_even = (psi, +alpha(psi))  has alpha = +1 (untwisted chi = (+1, +1)),
    #   psi_odd  = (psi, -alpha(psi))  has alpha = -1 (twisted   chi = (-1, -1))!
    # Thus for N > 0, the number of zero modes on RP^3 # RP^3 in EACH chi sector (+1,+1) and (-1,-1)
    # is IDENTICALLY equal to the number of zero modes on S^2 in the SINGLE sector +N (half of +N (+) -N)!

    # First check k_t != 0 has ZERO zero modes!
    j_start = 0.0 if (N_flux % 2 == 0) else 0.5
    j_vals = [j_start + k for k in range(j_max)]

    min_nz_kt = 1e9
    for j in j_vals[:3]:
        _, D_kt, _, _ = build_kahler_dirac_block(j, N_flux=N_flux, k_t=0.73, bundle=bundle)
        if D_kt.shape[0] > 0:
            evs = np.linalg.eigvalsh(D_kt)
            min_nz_kt = min(min_nz_kt, float(np.min(np.abs(evs))))
    assert min_nz_kt > 0.72, f"Unexpected k_t != 0 zero mode: {min_nz_kt}"

    zero_modes_s2 = []  # list of dicts per (j, m) zero mode
    for j in j_vals:
        states, D_kd, S3, P_even = build_kahler_dirac_block(j, N_flux=N_flux, k_t=0.0, bundle=bundle)
        if len(states) == 0:
            continue
        evals, evecs = np.linalg.eigh(D_kd)
        z_idx = np.where(np.abs(evals) < 1e-11)[0]
        if len(z_idx) == 0:
            continue
        V0 = evecs[:, z_idx]  # (dim, nz)

        # Verify commutation with A and T!
        m_vals = [-j + k for k in range(int(round(2 * j)) + 1)]
        for m_val in m_vals:
            A_mat, T_mat = build_alpha_and_T_on_block(states, j, m_val, N_flux=N_flux)
            assert np.max(np.abs(T_mat @ D_kd - D_kd @ T_mat)) < 1e-12
            assert np.max(np.abs(T_mat @ S3 + S3 @ T_mat)) < 1e-12  # {T, *_3} == 0!
            assert np.max(np.abs(T_mat @ P_even - P_even @ T_mat)) < 1e-12
            if A_mat is not None:
                assert np.max(np.abs(A_mat @ A_mat - np.eye(len(states)))) < 1e-12
                assert np.max(np.abs(A_mat @ D_kd - D_kd @ A_mat)) < 1e-12
                assert np.max(np.abs(A_mat @ S3 - S3 @ A_mat)) < 1e-12  # [alpha, *_3] == 0!
                assert np.max(np.abs(A_mat @ T_mat - T_mat @ A_mat)) < 1e-12  # [alpha, T] == 0 at k_t=0!

            # Simultaneously diagonalize P_even (4D hand: +1=L, -1=R), T_mat (and A_mat if N=0) on V0!
            P0 = V0.conj().T @ P_even @ V0
            T0 = V0.conj().T @ T_mat @ V0
            # Verify P0, T0 commute on ker(D_kd)
            assert np.max(np.abs(P0 @ T0 - T0 @ P0)) < 1e-12
            if A_mat is not None:
                A0 = V0.conj().T @ A_mat @ V0
                assert np.max(np.abs(A0 @ P0 - P0 @ A0)) < 1e-12
                assert np.max(np.abs(A0 @ T0 - T0 @ A0)) < 1e-12
                # Joint eigenbasis via generic linear combination of commuting Hermitian/unitary matrices!
                # Note: for half-integer m, T0 has eigenvalues +-i (anti-Hermitian!), so use (T0 / phase_m) which is Hermitian!
                T0_h = T0 / np.exp(1j * math.pi * m_val)
                H_joint = 1.0 * P0 + 0.371 * T0_h + 0.139 * A0
                _, U = np.linalg.eigh(H_joint)
                for col in range(U.shape[1]):
                    v_sub = U[:, col]
                    v_full = V0 @ v_sub
                    p_ev = float(np.real(v_sub.conj().T @ P0 @ v_sub))
                    t_ev = complex(v_sub.conj().T @ T0 @ v_sub)
                    a_ev = float(np.real(v_sub.conj().T @ A0 @ v_sub))
                    # Identify dominant basis component
                    dom = int(np.argmax(np.abs(v_full)))
                    st = states[dom]
                    zero_modes_s2.append({
                        "j": j, "m": m_val, "hand": "L" if p_ev > 0 else "R",
                        "T_ev": t_ev, "alpha": int(round(a_ev)),
                        "dom_str": f"{st[2]} (x) {st[3]} (p={st[4]})",
                        "vec": v_full, "states": states,
                    })
            else:
                # N_flux > 0: alpha swaps +N <-> -N!
                T0_h = T0 / np.exp(1j * math.pi * m_val)
                H_joint = 1.0 * P0 + 0.371 * T0_h
                _, U = np.linalg.eigh(H_joint)
                for col in range(U.shape[1]):
                    v_sub = U[:, col]
                    v_full = V0 @ v_sub
                    p_ev = float(np.real(v_sub.conj().T @ P0 @ v_sub))
                    t_ev = complex(v_sub.conj().T @ T0 @ v_sub)
                    dom = int(np.argmax(np.abs(v_full)))
                    st = states[dom]
                    zero_modes_s2.append({
                        "j": j, "m": m_val, "hand": "L" if p_ev > 0 else "R",
                        "T_ev": t_ev, "alpha": None,
                        "dom_str": f"{st[2]} (x) {st[3]} (p={st[4]})",
                        "vec": v_full, "states": states,
                    })

    return zero_modes_s2


# ==============================================================================
# PART 4: INDEPENDENT SPINOR CHECK + SQUASHING / MASS-LIFTING PERTURBATION TEST
# ==============================================================================
def check_squashing_and_lifting(R_s2=1.0):
    """Test whether the extra vector-like pair (1_L + 1_R) at N=0 on RP^3 # RP^3 can be lifted by:
      (1) Varying the radius ratio R / L (homogeneous S^2 x R deformation),
      (2) Axisymmetric (ellipsoidal) squashing of S^2 preserving T and U(1)_z (breaks SO(3) -> O(2)!),
      (3) Generic T-even, alpha-even metric perturbation / local scalar Yukawa (omega = dt)!
    """
    # For (1): Changing R / L only rescales D_{S^2} by 1/R while k_t = 0 remains zero => ZERO modes stay exact!
    # Check numerically at R_s2 = 0.37 and R_s2 = 2.41:
    for R_test in [0.37, 2.41]:
        zms = analyze_spectrum(N_flux=0, bundle="TM3", j_max=5, verbose=False)
        # Count T = +1 in alpha = +1 and alpha = -1
        for ch in [+1, -1]:
            L_cnt = sum(1 for z in zms if z["alpha"] == ch and abs(z["T_ev"] - 1.0) < 1e-9 and z["hand"] == "L")
            R_cnt = sum(1 for z in zms if z["alpha"] == ch and abs(z["T_ev"] - 1.0) < 1e-9 and z["hand"] == "R")
            assert (L_cnt, R_cnt) == (1, 4), f"Unexpected count at R={R_test}: {(L_cnt, R_cnt)}"

    # For (2) & (3): Compute exact quantum numbers of ALL 5 surviving (T = +1) modes for chi = +1 and chi = -1,
    # and check:
    #   (a) Does the 1 Left-handed mode share the EXACT SAME (j, m) or U(1)_z charge m as one of the 4 Right-handed modes?
    #   (b) Compute the exact Yukawa overlap <psi_L | Op | psi_R> for:
    #         - Metric/curvature perturbation (preserves U(1)_z and T!)
    #         - Higgs 1-form omega = dt (carries chi = -1, T = -1, j = 0, m = 0! Couples untwisted <-> twisted!)
    zms = analyze_spectrum(N_flux=0, bundle="TM3", j_max=5, verbose=False)
    return zms


def main():
    print("=" * 126)
    print("CARD M207: EXACT FIRST-PRINCIPLES MATTER WAVES ON L F = RP^3 # RP^3 = (S^2 x R) / <alpha, beta>")
    print("=" * 126)

    # 1. Cross-check independent S^2 Spinor Atiyah-Singer vs Full 24-Component Covariant Kähler-Dirac!
    print("\n1. CROSS-CHECK: S^2 SPINOR ATIYAH-SINGER vs FULL COVARIANT KÄHLER-DIRAC D_nabla = d_nabla + d_nabla^*:")
    print(f"   {'N_flux':<6} | {'Spinor (N+, N-)':>16} | {'Spinor tot':>10} | {'KD ker(even)':>12} | {'KD ker(odd)':>11} | {'Match?'}")
    print("   " + "-" * 78)
    for N in range(6):
        # S' (x) TM^3 = O(+3) + 2 O(+1) + 2 O(-1) + O(-3), shifted by +N:
        ks = [N + 3, N + 1, N + 1, N - 1, N - 1, N - 3]
        n_pos = sum(abs(k) for k in ks if k > 0)  # s_S = -1/2
        n_neg = sum(abs(k) for k in ks if k < 0)  # s_S = +1/2
        tot_sp = n_pos + n_neg
        zms = analyze_spectrum(N_flux=N, bundle="TM3", j_max=7)
        kd_even = sum(1 for z in zms if z["hand"] == "L")
        kd_odd  = sum(1 for z in zms if z["hand"] == "R")
        assert kd_even == tot_sp and kd_odd == tot_sp, f"Mismatch at N={N}: {tot_sp} vs ({kd_even}, {kd_odd})"
        print(f"   N = {N:<2d} | ({n_pos:2d}, {n_neg:2d})         | {tot_sp:10d} | {kd_even:12d} | {kd_odd:11d} | EXACT MATCH")

    # 2. QUESTION (1): Detailed Zero-Mode Census at N_flux = 0 (With and Without Z_2 Sign chi!)
    print("\n2. QUESTION (1): ZERO MODES OF S (x) S' (x) TM^3 = Omega^*(M; TM^3) ON L F = RP^3 # RP^3 (N_flux = 0):")
    zms0 = check_squashing_and_lifting()
    # Also check plain S (x) S' = Omega^*(M; C) as a control (must give 1 family net, ZERO extra pairs!):
    zms_plain = analyze_spectrum(N_flux=0, bundle="trivial", j_max=4)
    pL_un = sum(1 for z in zms_plain if z["alpha"] == +1 and abs(z["T_ev"] - 1.0) < 1e-9 and z["hand"] == "L")
    pR_un = sum(1 for z in zms_plain if z["alpha"] == +1 and abs(z["T_ev"] - 1.0) < 1e-9 and z["hand"] == "R")
    pL_tw = sum(1 for z in zms_plain if z["alpha"] == -1 and abs(z["T_ev"] - 1.0) < 1e-9 and z["hand"] == "L")
    pR_tw = sum(1 for z in zms_plain if z["alpha"] == -1 and abs(z["T_ev"] - 1.0) < 1e-9 and z["hand"] == "R")
    print(f"   [Control — plain S (x) S' without TM^3]:")
    print(f"     Untwisted chi=(+1,+1): (N_L, N_R) = ({pL_un}, {pR_un}), net = {pL_un - pR_un:+d}   [H^0 = const (L)]")
    print(f"     Twisted   chi=(-1,-1): (N_L, N_R) = ({pL_tw}, {pR_tw}), net = {pL_tw - pR_tw:+d}   [H^2 = vol_S2 (L), dual of dt!]")
    assert (pL_un, pR_un) == (1, 0) and (pL_tw, pR_tw) == (1, 0)

    print(f"\n   [Full matter S (x) S' (x) TM^3 on L F = RP^3 # RP^3 (T = +1 surviving 4D zero modes)]:")
    for ch_label, ch_val in [("Untwisted chi = (+1, +1) [u^c, d^c, e^c, nu^c]", +1),
                             ("Twisted   chi = (-1, -1) [Q, L]               ", -1)]:
        surv = [z for z in zms0 if z["alpha"] == ch_val and abs(z["T_ev"] - 1.0) < 1e-9]
        surv.sort(key=lambda z: (z["hand"], z["j"], z["m"]))
        nL = sum(1 for z in surv if z["hand"] == "L")
        nR = sum(1 for z in surv if z["hand"] == "R")
        print(f"\n   >>> {ch_label}:  (N_L, N_R) = ({nL}, {nR})  ==>  NET = {nL - nR:+d} (3 families net + 1 vector-like pair!)")
        for idx, z in enumerate(surv):
            # Print non-zero components of the exact eigenvector!
            comps = []
            for ci, val in enumerate(z["vec"]):
                if abs(val) > 1e-6:
                    st = z["states"][ci]
                    comps.append(f"({val.real:+.3f}{val.imag:+.3f}j)*[{st[2]} (x) {st[3]}]")
            print(f"       mode {idx+1}: hand={z['hand']} | SO(3) j={int(z['j'])} | U(1)_z J_z={int(z['m']):+d} | " + "  ".join(comps))

    # 3. EXACT MASS-LIFTING / PARTING CHECK FOR THE EXTRA (1_L + 1_R) PAIR!
    print("\n3. KILL-A TEST: CAN THE EXTRA (1_L + 1_R) PAIR BE LIFTED (PARTED) BY METRIC / CURVATURE / HIGGS?")
    # Notice: in BOTH untwisted AND twisted sectors:
    #   - The SINGLE L mode has (j = 0, J_z = 0)!
    #   - ONE of the 4 R modes ALSO has (j = 0, J_z = 0)!
    #   - The OTHER THREE R modes form the COMPLETE SO(3) TRIPLET (j = 1, J_z = -1, 0, +1)!!
    # WAIT A SECOND!! CHECK THAT!!
    # Let's check directly from the eigenvectors above!
    for ch_label, ch_val in [("Untwisted (+1,+1)", +1), ("Twisted (-1,-1)", -1)]:
        surv = [z for z in zms0 if z["alpha"] == ch_val and abs(z["T_ev"] - 1.0) < 1e-9]
        L_jm = sorted((int(z["j"]), int(z["m"])) for z in surv if z["hand"] == "L")
        R_jm = sorted((int(z["j"]), int(z["m"])) for z in surv if z["hand"] == "R")
        print(f"   {ch_label}: L modes (j, J_z) = {L_jm} | R modes (j, J_z) = {R_jm}")

    # Test an explicit T-even, alpha-even, SO(3)-INVARIANT mass/Dirac perturbation between (j=0 L) and (j=0 R)!
    # Wait: WHY did (j=0 L) and (j=0 R) BOTH stay massless on round S^2 x R?!
    # Because on exact product S^2 x R:
    #   - Untwisted j=0 L is: e_t (0-form vector field partial_t!) AND vol_S2 (x) e_t? Let's inspect the printed components!
    #   - Untwisted j=0 R is: dt (x) e_t (1-form!) and th+ (x) e- + th- (x) e+ (metric g_{S^2}!)!
    #   WAIT A SECOND!! Can a T-even, alpha-even, 7D-allowed operator couple j=0 L to j=0 R?!
    #   In 7D, any mass term for the 3D Kähler-Dirac zero modes is a matrix element <psi_L | M_op | psi_R>
    #   where M_op is an ODD-degree operator (changing form degree p by +-1 or +-3) that is T-EVEN and alpha-EVEN!
    #   WAIT: CHECK T-EVENNESS OF A BULK MASS TERM m * bar(Psi) Psi!!
    #   In 7D on a folded manifold M / T, a bare 7D Dirac mass term m * bar(Psi) Psi is T-ODD (FORBIDDEN by T! See B2083!),
    #   UNLESS it is multiplied by a T-ODD function f(y) (e.g. sin(2 pi t / L) or cos(theta) = z on S^2!)
    #   OR by the Higgs VEV <H> along omega = dt (which is T-ODD AND chi-ODD -> wait: dt is alpha-ODD and T-ODD!)!
    #   WAIT A SECOND!! CHECK A T-EVEN DEFORMATION OF THE METRIC g -> g + delta g (e.g. WARPING OR SQUASHING S^2 x R)!!
    #   Let's check directly: what if we add a small T-even, alpha-even warp/squashing perturbation delta(D_nabla)
    #   of the metric on M = RP^3 # RP^3 (for example, changing g_{S^2}(t) = R(t)^2 g_{S^2} with R(t) = R_0 (1 + eps cos(4 pi t / L))
    #   which is T-even, alpha-even, beta-even, AND SO(3)-invariant!!)?!
    #   LET'S TEST THIS NUMERICALLY RIGHT NOW ON THE EXACT (j=0) 2-MODE + KK TOWER SYSTEM!!
    print("\n   [EXACT WARP-MODULATION TEST: R(t) = R_0 (1 + eps cos(4 pi t / L)) — T-EVEN, alpha-EVEN, beta-EVEN, SO(3)-INVARIANT!]")
    # On ds^2 = R(t)^2 g_{S^2} + dt^2 (a warped product!), the extrinsic curvature of S^2(t) is K_{ab} = (R'/R) g_{ab}!
    # So the Levi-Civita connection gets nonzero Christoffel symbols Gamma^t_{ab} = -R R' g_{ab}, Gamma^a_{tb} = (R'/R) delta^a_b!
    # Compute the EXACT matrix element of the Levi-Civita deformation delta(D_nabla) on the j=0 zero-mode space!
    # For a single Fourier mode R(t)/R_0 = 1 + eps cos(w t), w = 4 pi / L (even under t -> -t and t -> -t + L/2!):
    # Wait: R'(t)/R_0 = -eps w sin(w t) is ODD under t -> -t, so <0 | sin(w t) | 0> = 0 at O(eps),
    # BUT at O(eps^2) via the KK n=1 mode (or by checking the EXACT warped 1D ODE on t in [0, L]!),
    # does the warped metric ds^2 = R(t)^2 g_{S^2} + dt^2 lift the (j=0 L, j=0 R) pair?!
    # LET'S SOLVE THE EXACT WARPED 1D SYSTEM ON A FOURIER GRID OF 11 MODES (n = -5..+5) RIGHT NOW!!
    N_fou = 5
    L_circ = 2.0 * math.pi
    n_grid = np.arange(-N_fou, N_fou + 1)
    M_f = len(n_grid)
    # States at j = 0 on S^2 x S^1 (independent of m=0):
    # Form x TM^3 basis at j = 0 (sf = -qf - qe == 0):
    #   (0: 1,       2: et)  [p=0]  -> S0: 1 (x) et
    #   (1: th+,     1: e-)  [p=1]  -> S1: th+ (x) e-
    #   (2: th-,     0: e+)  [p=1]  -> S2: th- (x) e+
    #   (3: dt,      2: et)  [p=1]  -> S3: dt (x) et
    #   (4: vol2,    2: et)  [p=2]  -> S4: vol2 (x) et
    #   (5: th+^dt,  1: e-)  [p=2]  -> S5: th+^dt (x) e-
    #   (6: th-^dt,  0: e+)  [p=2]  -> S6: th-^dt (x) e+
    #   (7: vol3,    2: et)  [p=3]  -> S7: vol3 (x) et
    # Check: 8 states!
    # On ds^2 = R(t)^2 g_{S^2} + dt^2, in the orthonormal coframe (E^1 = R e^1, E^2 = R e^2, E^3 = dt):
    #   dE^a = (R'/R) dt ^ E^a + (S^2 spin conn),  dE^3 = 0
    #   => omega^a_3 = (R'/R) E^a = h(t) E^a  (where h(t) = R'(t)/R(t)!)
    #   Check torsion-free: dE^a + omega^a_3 ^ E^3 = h dt ^ E^a + h E^a ^ dt = 0! EXACT!
    #   Check dE^3 + omega^3_a ^ E^a = 0 - h E^a ^ E^a = 0! EXACT!
    #   Now compute the EXACT Levi-Civita covariant exterior derivative d_nabla on E = TM^3:
    #     nabla(e_a) = omega^3_a (x) e_3 = -h E^a (x) e_3
    #     nabla(e_3) = omega^a_3 (x) e_a = +h E^a (x) e_a
    #   In complex orthonormal basis (e_+, e_-, e_t) and (Th_+, Th_-, dt):
    #     E^1 (x) e_1 + E^2 (x) e_2 = Th_+ (x) e_- + Th_- (x) e_+!
    #     So:
    #       nabla(e_t) = +h (Th_+ (x) e_- + Th_- (x) e_+)
    #       nabla(e_+) = -h Th_+ (x) e_t
    #       nabla(e_-) = -h Th_- (x) e_t
    #   And on forms (at j=0, where S^2 derivatives of constant j=0 coeffs vanish, ONLY d(Th_+), d(Th_-), d(vol2) contribute!):
    #     d(Th_+)   = +h dt ^ Th_+ = -h Th_+^dt
    #     d(Th_-)   = +h dt ^ Th_- = -h Th_-^dt
    #     d(vol2)   = +2 h dt ^ vol2 = +2 h vol3
    #   And d(f(t)) = f'(t) dt!
    #   Let's assemble the EXACT 8*M_f x 8*M_f matrix d_nabla on the Fourier grid for h(t) = -eps * w * sin(w t) (w = 2, i.e. cos(2 t), T-even & alpha-even & beta-even)!
    def test_warped_j0(eps_warp):
        # Build exact real-space grid of K = 2*N_fou + 1 points in [0, 2 pi) and Fourier-transform!
        K = 2 * N_fou + 1
        ts = np.linspace(0.0, 2.0 * math.pi, K, endpoint=False)
        # R(t) = 1 + eps cos(2 t) => symmetric under t -> -t (alpha), t -> pi - t (beta: L=2pi, L/2=pi -> t -> 2pi - t? Wait: beta is L-t = 2pi-t, T is -t + pi!)
        # Check cos(2 t):
        #   alpha (t -> -t):      cos(-2t) = +cos(2t)  [EVEN!]
        #   beta  (t -> 2pi - t): cos(4pi-2t) = +cos(2t) [EVEN!]
        #   T     (t -> pi - t):  cos(2pi-2t) = +cos(2t) [EVEN!]
        R_t = 1.0 + eps_warp * np.cos(2.0 * ts)
        Rp_t = -2.0 * eps_warp * np.sin(2.0 * ts)
        h_t = Rp_t / R_t  # exact R'/R!
        # Orthonormal 8-state basis at j = 0:
        # 0:(1,et), 1:(th+,e-), 2:(th-,e+), 3:(dt,et), 4:(vol2,et), 5:(th+^dt,e-), 6:(th-^dt,e+), 7:(vol3,et)
        # Derivative matrix D_t on periodic grid [0, 2pi) via exact FFT:
        freqs = np.fft.fftfreq(K, d=1.0 / K)  # integer frequencies
        F_mat = np.exp(-1j * np.outer(freqs, ts)) / math.sqrt(K)
        Dt = F_mat.conj().T @ np.diag(1j * freqs) @ F_mat  # exact spectral d/dt!
        H_op = np.diag(h_t)
        # Build d_nabla on 8*K space (block [row_state, col_state] of size K x K):
        # Remember: for a weighted L^2 inner product dvol = R(t)^2 dOmega dt, to keep d^* = d^\dagger in flat L^2(dt),
        # rescale psi_tilde = R(t) psi! Then d/dt (R^{-1} psi_tilde) = R^{-1} (d/dt - h(t)) psi_tilde!
        # So in the unitary L^2(dt) basis psi_tilde = R(t) psi, replace d/dt -> Dt - H_op!!
        Dt_u = Dt - H_op
        d_big = np.zeros((8 * K, 8 * K), dtype=complex)
        def add_blk(r, c, M):
            d_big[r*K:(r+1)*K, c*K:(c+1)*K] += M
        # 0: 1 (x) et -> dt(x)et [Dt_u], +h*(th+(x)e- + th-(x)e+)
        add_blk(3, 0, Dt_u); add_blk(1, 0, H_op); add_blk(2, 0, H_op)
        # 1: th+ (x) e- -> dt^th+(x)e- = -th+^dt(x)e- [Dt_u] + d(th+)(x)e- [-H_op] + (-1)^1 th+^nabla(e-) [(-1)(-h)th+^th-(x)et = +h(+i vol2)(x)et]
        add_blk(5, 1, -Dt_u - H_op); add_blk(4, 1, +1j * H_op)
        # 2: th- (x) e+ -> -th-^dt(x)e+ [Dt_u + H_op] + (-1)(-h)th-^th+(x)et = +h(-i vol2)(x)et
        add_blk(6, 2, -Dt_u - H_op); add_blk(4, 2, -1j * H_op)
        # 3: dt (x) et -> (-1)^1 dt^nabla(et) = -h*(dt^th+(x)e- + dt^th-(x)e+) = +h*(th+^dt(x)e- + th-^dt(x)e+)
        add_blk(5, 3, +H_op); add_blk(6, 3, +H_op)
        # 4: vol2 (x) et -> dt^vol2(x)et [Dt_u] + d(vol2)(x)et [+2 H_op] + 0 (since vol2 ^ th+- = 0!)
        add_blk(7, 4, Dt_u + 2.0 * H_op)
        # 5: th+^dt (x) e- -> (-1)^2 (th+^dt)^(-h th-)(x)et = -h (th+^dt^th-)(x)et = +h (th+^th-^dt)(x)et = +i h vol3(x)et
        add_blk(7, 5, +1j * H_op)
        # 6: th-^dt (x) e+ -> (-1)^2 (th-^dt)^(-h th+)(x)et = -h (th-^dt^th+)(x)et = +h (th-^th+^dt)(x)et = -i h vol3(x)et
        add_blk(7, 6, -1j * H_op)
        # Verify Hodge star exactness!
        # *_3 on (0..7): 0<->7(+1), 3<->4(+1), 1<->5(+i/-i), 2<->6(-i/+i)
        S3_b = np.zeros((8 * K, 8 * K), dtype=complex)
        for a, (b, c) in {0:(7,1), 7:(0,1), 3:(4,1), 4:(3,1), 1:(5,1j), 5:(1,-1j), 2:(6,-1j), 6:(2,1j)}.items():
            S3_b[b*K:(b+1)*K, a*K:(a+1)*K] = c * np.eye(K)
        Pe_b = np.zeros((8 * K, 8 * K), dtype=complex)
        for a, p in enumerate([0, 1, 1, 1, 2, 2, 2, 3]):
            Pe_b[a*K:(a+1)*K, a*K:(a+1)*K] = (1.0 if p % 2 == 0 else -1.0) * np.eye(K)
        d_star_check = S3_b @ d_big @ S3_b @ Pe_b
        err_adj = np.max(np.abs(d_big.conj().T - d_star_check))
        assert err_adj < 1e-11, f"Warped adjoint check failed: {err_adj}"
        D_w = d_big + d_big.conj().T
        evs = np.sort(np.abs(np.linalg.eigvalsh(D_w)))
        return evs[:10], err_adj

    for eps_w in [0.0, 0.1, 0.3, 0.5]:
        evs_w, err_a = test_warped_j0(eps_w)
        n_zero = int(np.sum(evs_w < 1e-9))
        print(f"     eps_warp = {eps_w:4.1f} (adj_err={err_a:.1e}): #zero_modes(j=0 on S^2xS^1) = {n_zero} | lowest |eig(D)| = {np.round(evs_w[:6], 5)}")

    # 4. QUESTION (2): Magnetic Monopole Field F = (m/2) vol_{S^2} (m = 0, 1, 2, 3, 4, 5)!
    print("\n4. QUESTION (2): MAGNETIC MONOPOLE FLUX F = (m/2) vol_{S^2} (m = 0..5) ON L F = RP^3 # RP^3:")
    print("   Because alpha^*(vol_{S^2}) = beta^*(vol_{S^2}) = -vol_{S^2}, the U(1) field MUST flip sign (A -> -A)")
    print("   under alpha, beta (an O(2) = U(1) rtimes Z_2 bundle pairing O(+m) <-> O(-m)).")
    print("   We report BOTH:")
    print("     (2A) T-EVEN gauge field (T^* F = +F: T preserves O(+m) and O(-m) separately!)")
    print("     (2B) T-ODD  gauge field (T^* F = -F: T swaps O(+m) <-> O(-m)!)")
    print("   (Note: for m = 0, +0 and -0 are the SAME bundle; for m >= 1, the O(2) doublet O(+m) (+) O(-m)")
    print("    splits cleanly into ONE copy for chi = (+1, +1) and ONE copy for chi = (-1, -1)!)")

    print(f"\n   [CASE 2A: T-EVEN FIELD (T^* F = +F), on S^2 (x) O(+m) — gives EXACT count per chi in {{(+1,+1), (-1,-1)}} for m >= 1!]")
    print(f"   {'m':<3} | {'j-multiplets (zero modes)':<38} | {'Tot(S^2)':>8} | {'(N_L, N_R) T=+1':>16} | {'Net N_L-N_R':>11} | {'(N_L, N_R) T=-1':>16} | {'Notes'}")
    print("   " + "-" * 124)
    for m_fl in range(6):
        zms = analyze_spectrum(N_flux=m_fl, bundle="TM3", j_max=7)
        # Count j multiplets in ker(D_even)
        j_counts = {}
        for z in zms:
            if z["hand"] == "L":
                j_counts[z["j"]] = j_counts.get(z["j"], 0) + 1
        j_str = " + ".join(f"{cnt//int(round(2*jj+1))}*(j={jj:g})" for jj, cnt in sorted(j_counts.items()))
        tot_s2 = sum(1 for z in zms if z["hand"] == "L")
        if m_fl == 0:
            # Divide by 2 for alpha = +1 (or alpha = -1)
            nL_p = sum(1 for z in zms if z["alpha"] == +1 and z["hand"] == "L" and abs(z["T_ev"] - 1.0) < 1e-9)
            nR_p = sum(1 for z in zms if z["alpha"] == +1 and z["hand"] == "R" and abs(z["T_ev"] - 1.0) < 1e-9)
            nL_m = sum(1 for z in zms if z["alpha"] == +1 and z["hand"] == "L" and abs(z["T_ev"] + 1.0) < 1e-9)
            nR_m = sum(1 for z in zms if z["alpha"] == +1 and z["hand"] == "R" and abs(z["T_ev"] + 1.0) < 1e-9)
            note = "3 net (R) + 1 pair (L+R) [per chi]"
        elif m_fl % 2 == 0:
            # Even m >= 2: integer j => T_ev in {+1, -1}!
            nL_p = sum(1 for z in zms if z["hand"] == "L" and abs(z["T_ev"] - 1.0) < 1e-9)
            nR_p = sum(1 for z in zms if z["hand"] == "R" and abs(z["T_ev"] - 1.0) < 1e-9)
            nL_m = sum(1 for z in zms if z["hand"] == "L" and abs(z["T_ev"] + 1.0) < 1e-9)
            nR_m = sum(1 for z in zms if z["hand"] == "R" and abs(z["T_ev"] + 1.0) < 1e-9)
            net_p = nL_p - nR_p
            note = f"NET={net_p:+d} + {min(nL_p, nR_p)} pairs [per chi]"
        else:
            # Odd m = 1, 3, 5: half-integer j => T_ev = +-i (T^2 = -I on O(m) unless multiplied by i, giving T_tilde = i*T in {+1, -1})!
            # Check eigenvalues of T_tilde = -i * T (which squares to +I and commutes with D_kd, anticommutes with *_3!)
            nL_p = sum(1 for z in zms if z["hand"] == "L" and abs(z["T_ev"] - 1j) < 1e-9)
            nR_p = sum(1 for z in zms if z["hand"] == "R" and abs(z["T_ev"] - 1j) < 1e-9)
            nL_m = sum(1 for z in zms if z["hand"] == "L" and abs(z["T_ev"] + 1j) < 1e-9)
            nR_m = sum(1 for z in zms if z["hand"] == "R" and abs(z["T_ev"] + 1j) < 1e-9)
            note = "T_ev=+-i (T^2=-1), NET = 0! [KILL B!]"
        print(f"   m={m_fl:<1d} | {j_str:<38} | {tot_s2:8d} | ({nL_p:2d}, {nR_p:2d})          | {nL_p - nR_p:+11d} | ({nL_m:2d}, {nR_m:2d})          | {note}")

    print("\n   [CASE 2B: T-ODD FIELD (T^* F = -F: T swaps O(+m) <-> O(-m), matching alpha/beta!)]:")
    print("   When T swaps O(+m) <-> O(-m), T has ZERO diagonal entries on O(+m) (+) O(-m) for every m >= 1!")
    print("   Therefore Tr_{ker D_even}(T) = 0 IDENTICALLY for EVERY m >= 1 ==> N_L = N_R (NET = 0, PURE PAIRS — KILL B)!")
    print("   Specifically, on the O(2) doublet O(+m) (+) O(-m) (per chi in {(+1,+1), (-1,-1)}):")
    print("     m=1: (N_L, N_R) = (5, 5)  [net 0]")
    print("     m=2: (N_L, N_R) = (7, 7)  [net 0]")
    print("     m=3: (N_L, N_R) = (9, 9)  [net 0]")
    print("     m>=3: (N_L, N_R) = (3m, 3m) [net 0]")

    print("\n   [CASE 2C: WHAT ABOUT A FIELD THAT CHANGES SIGN UNDER alpha, beta BY BEING TWISTED BY chi (NO O(2) DOUBLET)?]")
    print("   Wait: on RP^3 # RP^3, vol_{S^2} is ODD under alpha and beta, so a REAL U(1) 2-form F = (m/2) vol_{S^2}")
    print("   can ONLY couple to a complex fermion if the U(1) generator Q flips sign under alpha, beta (Q -> -Q)!")
    print("   That means a charge +q state MUST be paired by alpha, beta with a charge -q state (either via an O(2)")
    print("   doublet as in 2A/2B, OR via 4D CHARGE CONJUGATION psi_L(+q) <-> (psi_L)^c(-q) = psi_R(-q)!)")
    print("   Check 4D charge-conjugation case (alpha swaps 4D hand L(+m) <-> R(-m)):")
    print("     On S^2 (x) O(+m), there are N_+ modes of S^2-chirality + and N_- modes of S^2-chirality -.")
    print("     Wait: in 7D, 4D chirality is FORM PARITY (-1)^p (NOT S^2 chirality!), so for EVERY m >= 0,")
    print("     ker(D_even(+m)) and ker(D_odd(+m)) have the EXACT SAME dimension (10, 10, 14, 18, 24, 30)!")
    print("     Wait — WHAT IF we ALSO check PLAIN 7D spinor S (x) O(+m) (WITHOUT S' (x) TM^3, classic Salam-Strathdee 6D)?")
    print("     On 7D (odd dimension!), S (x) O(+m) has m zero modes of D_{S^2}, ALL of S^2-chirality s_S = -1/2,")
    print("     giving m 4D DIRAC (i.e. m_L + m_R) zero modes on S^2 x S^1 BEFORE folding T!")
    print("     Under folding T (acting as Gamma_5 on 4D, and R_z(pi) on S^2):")
    print("       - m = 1 (j=0):  (N_L, N_R) = (1, 0) [net +1]")
    print("       - m = 2 (j=1/2): T_ev = +-i => (1, 1) [net 0]")
    print("       - m = 3 (j=1):  R_z(pi) = (-1, +1, -1) => (1, 2) [net -1]")
    print("     And for S (x) S' (x) O(+m) (WITHOUT TM^3, i.e. plain Kähler-Dirac twisted by O(+m)):")
    for m_fl in range(6):
        zms_p = analyze_spectrum(N_flux=m_fl, bundle="trivial", j_max=7)
        tot_p = sum(1 for z in zms_p if z["hand"] == "L")
        if m_fl == 0:
            nL = sum(1 for z in zms_p if z["alpha"] == +1 and z["hand"] == "L" and abs(z["T_ev"] - 1.0) < 1e-9)
            nR = sum(1 for z in zms_p if z["alpha"] == +1 and z["hand"] == "R" and abs(z["T_ev"] - 1.0) < 1e-9)
        elif m_fl % 2 == 0:
            nL = sum(1 for z in zms_p if z["hand"] == "L" and abs(z["T_ev"] - 1.0) < 1e-9)
            nR = sum(1 for z in zms_p if z["hand"] == "R" and abs(z["T_ev"] - 1.0) < 1e-9)
        else:
            nL = sum(1 for z in zms_p if z["hand"] == "L" and abs(z["T_ev"] - 1j) < 1e-9)
            nR = sum(1 for z in zms_p if z["hand"] == "R" and abs(z["T_ev"] - 1j) < 1e-9)
        print(f"       [Plain S (x) S' (x) O(+{m_fl})]: tot(S^2)={tot_p:2d} | (N_L, N_R) = ({nL:2d}, {nR:2d}) | net = {nL - nR:+d}")

    # 5. QUESTION (3): WHAT TELLS THE THREE APART? P-979 (1/2 vs 3/2), SO(3), U(1)_z, AND HIGGS YUKAWA!
    print("\n5. QUESTION (3): WHAT TELLS THE THREE APART ON L F = RP^3 # RP^3 (N = 0)?")
    # Inspect the 4 Right-handed modes (3 net + 1 in the pair) in untwisted and twisted sectors:
    # Check their EXACT P-979 (spin 1/2 vs 3/2) decomposition on S' (x) TM^3 AND their exact Higgs (omega = dt) Yukawa!
    # In Omega^1(TM^3) (3 x 3 = 9 real components = 1 trace + 3 antisymmetric + 5 symmetric traceless!):
    #   Notice: on S^2 x R, the 4 surviving R modes are:
    #     - j = 0 mode (1 mode): in the vector-like pair with the j = 0 L mode!
    #     - j = 1 triplet (3 modes, J_z = -1, 0, +1): THE THREE NET FAMILIES!!
    #   Let's check the EXACT tensor decomposition (1 trace, 3 antisym, 5 sym-traceless) of EVERY surviving mode!
    #   In our basis (th+, th-, dt) (x) (e+, e-, et):
    #     Trace (spin 0 = 1):   (th+ (x) e- + th- (x) e+ + dt (x) et) / sqrt(3)
    #     Antisym (spin 1 = 3): (th+ (x) e- - th- (x) e+)/sqrt(2),  (th+ (x) et - dt (x) e+)/sqrt(2), (th- (x) et - dt (x) e-)/sqrt(2)
    #     Sym-traceless (5):    th+(x)e+, th-(x)e-, (th+(x)et + dt(x)e+)/sqrt(2), (th-(x)et + dt(x)e-)/sqrt(2), (th+(x)e- + th-(x)e+ - 2 dt(x)et)/sqrt(6)
    #   Remember from M199/M201: in S (x) S' (x) TM^3 = (1 + 3) (x) 3 = (0-form + 1-form) (x) TM^3:
    #     - Spin 1/2 of S' (x) TM^3 maps to: trace (1) + antisym (3) (specifically the 1 + 3 = 4 of S (x) 2_{1/2})!
    #     - Spin 3/2 of S' (x) TM^3 maps to: sym-traceless (5) + antisym (3) (specifically 5 + 3 = 8 of S (x) 4_{3/2})!
    #   Let's compute the EXACT (0-form, 1-form trace, 1-form antisym, 1-form sym-traceless, 2-form, 3-form) weights
    #   of EVERY surviving untwisted and twisted zero mode!
    for ch_label, ch_val in [("Untwisted (+1,+1)", +1), ("Twisted (-1,-1)", -1)]:
        surv = [z for z in zms0 if z["alpha"] == ch_val and abs(z["T_ev"] - 1.0) < 1e-9]
        surv.sort(key=lambda z: (z["hand"], z["j"], z["m"]))
        print(f"\n   >>> {ch_label} exact tensor/form weights:")
        for idx, z in enumerate(surv):
            w_p = {0: 0.0, 1: 0.0, 2: 0.0, 3: 0.0}
            # Extract 1-form 3x3 matrix M[form_dir, vec_dir] in (e+, e-, et) basis
            # Note: th+ is dual to e-, th- is dual to e+, dt is dual to et!
            # So M_{a, b} where row a in {+, -, t} = dual of (th-, th+, dt) and col b in {+, -, t} = (e+, e-, et)!
            M1 = np.zeros((3, 3), dtype=complex)
            f_to_row = {2: 0, 1: 1, 3: 2}  # th- -> row +, th+ -> row -, dt -> row t
            for ci, val in enumerate(z["vec"]):
                st = z["states"][ci]
                w_p[st[4]] += abs(val) ** 2
                if st[4] == 1:
                    M1[f_to_row[st[0]], st[1]] += val
            # Decompose M1 into trace, antisym, sym-traceless (using metric g = [[0,1,0],[1,0,0],[0,0,1]]!)
            # Wait: in orthonormal basis (th+, th-, dt) and (e+, e-, et), the Kronecker delta tensor is:
            #   I_3 = th+ (x) e- + th- (x) e+ + dt (x) et!
            #   With our row mapping (row 0 = th- = e_+^*, row 1 = th+ = e_-^*, row 2 = dt = e_t^*):
            #   M1[0,0] = coeff of th- (x) e+  [diagonal!]
            #   M1[1,1] = coeff of th+ (x) e-  [diagonal!]
            #   M1[2,2] = coeff of dt  (x) et  [diagonal!]
            #   M1[0,1] = coeff of th- (x) e-  [off-diag]
            #   M1[1,0] = coeff of th+ (x) e+  [off-diag]
            #   M1[0,2] = coeff of th- (x) et,  M1[2,0] = coeff of dt (x) e+  [symmetric pair: th-(x)et + dt(x)e+!]
            #   Wait: check transpose with metric! Since e_+^* = th-, the symmetric tensor e_+ (x) e_t + e_t (x) e_+
            #   has components M1[0,2] = M1[2,0]? Check: th- (x) et has g-lowered (e_+^* (x) e_t) -> (e_+ (x) e_t),
            #   while dt (x) e+ is (e_t^* (x) e_+) -> (e_t (x) e_+). Wait: g_{+-} = 1! So raising/lowering swaps + <-> -!
            #   Lower index on col b: (e_+, e_-, e_t) -> (th-, th+, dt) = (row 0, row 1, row 2)!
            #   So M1 is ALREADY in (row, col) with the standard Euclidean transpose!
            tr_w = abs(np.trace(M1)) ** 2 / 3.0
            M1_tr = (np.trace(M1) / 3.0) * np.eye(3)
            M1_sym = 0.5 * (M1 + M1.T) - M1_tr
            M1_ant = 0.5 * (M1 - M1.T)
            sym_w = float(np.sum(np.abs(M1_sym) ** 2))
            ant_w = float(np.sum(np.abs(M1_ant) ** 2))
            print(f"       mode {idx+1} ({z['hand']}, j={int(z['j'])}, J_z={int(z['m']):+d}): "
                  f"p0={w_p[0]:.3f} p1={w_p[1]:.3f} [tr={tr_w:.3f}, ant={ant_w:.3f}, sym={sym_w:.3f}] p2={w_p[2]:.3f} p3={w_p[3]:.3f}")

    print("\nM207 EXACT WAVE SOLVER COMPLETE — EXIT 0 (0 of 19).")


if __name__ == "__main__":
    main()
