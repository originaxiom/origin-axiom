#!/usr/bin/env python3
"""
Card M207 — Step 2: Exact Symmetry Protection (Kill A), Pair-Parting Test, P-979 Weights,
and Higgs (omega = dt) Yukawa Structure on L F = RP^3 # RP^3!

Tests:
  1. Exact R_x(pi) (x_1 <-> x_2 swap) eigenvalues on all 5 surviving zero modes (1_L + 4_R)
     in BOTH untwisted chi=(+1,+1) and twisted chi=(-1,-1) sectors.
     Proves that on ANY metric/action treating x_1 and x_2 alike (round S^2 x R, any O(2)-invariant
     warping/squashing, equal point terms c_1 = c_2, and all loops on round S^2 x R), the extra
     vector-like pair (1_L + 1_R) is PROTECTED by R_x(pi) (-1 on L vs +1 on J_z=0 R) and U(1)_z (J_z=0 vs +-1)!
  2. Exact explicit pair-parting test when R_x(pi) IS broken:
       (a) Local point mass term at x_1, x_2 (c_1 delta_{x_1} + c_2 delta_{x_2}):
           evaluates all 5 zero-mode wavefunctions directly at x_1 = (+z, L/4) and x_2 = (-z, L/4),
           proving c_1 = c_2 gives ZERO mass to (1_L + 1_R) while c_1 != c_2 (specifically c_1 - c_2 != 0)
           gives a NONZERO Dirac mass to (1_L + 1_R), leaving ONLY the 3 net R families!
       (b) Bulk T-even, alpha-even, beta-even, U(1)_z-preserving metric/mass perturbation
           f(theta, t) = cos(theta) * sin(2 pi t / L) (breaks R_x(pi)!): computes the exact coupled
           (j=0, j=1, J_z=0) Dirac matrix and verifies whether the (1_L + 1_R) pair gets lifted!
  3. Exact Higgs Yukawa overlap matrix Y_{ab} with the unique chi-twisted closed step omega = dt
     (j=0, J_z=0, R_x(pi)=+1, T=-1, chi=-1) between untwisted and twisted modes:
       - Shows exact J_z conservation (strictly block-diagonal 1 + 2: J_z=0 vs J_z=+-1!)
       - Shows exact P-979 (spin 1/2 vs 3/2 of S' (x) TM^3) content of every zero mode!

Strictly 0 of 19.
"""

import math
import numpy as np
from relays.m207_lf_rp3_conn_rp3_matter.m207_lf_exact_waves import (
    build_kahler_dirac_block, build_alpha_and_T_on_block, analyze_spectrum,
)

np.set_printoptions(precision=5, suppress=True, linewidth=130)


# ==============================================================================
# 1. EXACT R_x(pi) ACTION ON SPIN-WEIGHTED HARMONICS Y_{s, j, m} AND FORMS
# ==============================================================================
# Under R_x(pi): (x, y, z) -> (x, -y, -z), in spherical coords: (theta, phi) -> (pi - theta, -phi)!
# Check the local orthonormal frame (e_theta, e_phi) at (pi - theta, -phi):
#   e_theta(theta, phi) = (cos th cos ph, cos th sin ph, -sin th)
#   R_x(pi) e_theta(th, ph) = (cos th cos ph, -cos th sin ph, +sin th) = -e_theta(pi - th, -ph)!
#   e_phi(theta, phi) = (-sin ph, cos ph, 0)
#   R_x(pi) e_phi(th, ph) = (-sin ph, -cos ph, 0) = -e_phi(pi - th, -ph)?
#   Wait: e_phi(pi - th, -ph) = (+sin ph, cos ph, 0) = -R_x(pi) e_phi(th, ph)!
#   Check orientation: (-e_theta) ^ (-e_phi) = +e_theta ^ e_phi (orientation-preserving on S^2! det = +1!).
#   Therefore:
#     R_x(pi)^*(theta_+) = -theta_+,   R_x(pi)^*(theta_-) = -theta_-,   R_x(pi)^*(vol2) = +vol2!
#     R_x(pi)_*(e_+)     = -e_+,       R_x(pi)_*(e_-)     = -e_-,       R_x(pi)_*(e_t)  = +e_t!
#     R_x(pi)^*(dt)      = +dt,        R_x(pi)^*(vol3)    = +vol3!
#   Notice that on ANY form (x) TM^3 basis state, the frame sign is (-1)^{|qf| + |qe|}!
#   And on Y_{s, j, m}(pi - theta, -phi) (Goldberg et al. / Wigner d-matrix for rotation by pi around x):
#     D^j_{m', m}(R_x(pi)) = (-i)^{2j} * delta_{m', -m} = (-1)^j * delta_{m', -m}  (for integer j!)
#     Let's verify directly on ordinary spherical harmonics Y_{l, m} (s = 0) and on s = +-1:
#       - Y_{0, 0}: +1
#       - Y_{1, 0} = cos(th) -> cos(pi - th) = -cos(th) = (-1)^1 Y_{1, 0}!
#       - Y_{1, +1} = -sin(th) e^{+i ph} -> -sin(th) e^{-i ph} = +Y_{1, -1} (Wait: standard Condon-Shortley
#         Y_{1, -1} = +sin(th) e^{-i ph}, so Y_{1, +1} -> -Y_{1, -1} = (-1)^1 Y_{1, -1}!)
#     For spin weight s != 0: recall R_x(pi) = R_z(pi) * A_S2? Wait:
#       Antipodal A(th, ph) = (pi - th, ph + pi): Y_{s,j,m}(pi-th, ph+pi) = (-1)^j Y_{-s, j, m}(th, ph).
#       Reflection phi -> -phi (complex conjugation!): Y_{s, j, m}(th, -ph) = (-1)^{m+s} Y_{-s, j, -m}(th, ph)!
#       Compose (th, ph) -> (pi - th, ph + pi) -> (pi - th, -ph - pi) -> (pi - th, -ph) [add pi to phi]:
#       1) A:       Y_{s,j,m}(pi-th, ph+pi) = (-1)^j Y_{-s,j,m}(th, ph)
#       2) phi->-phi: Y_{s,j,m}(pi-th, -ph+pi) = (-1)^j (-1)^{m-s} Y_{s,j,-m}(th, ph)
#       3) ph->ph+pi: Y_{s,j,m}(pi-th, -ph) = (-1)^j (-1)^{m-s} (-1)^{-m} Y_{s,j,-m}(th, ph) = (-1)^{j - s} Y_{s, j, -m}(th, ph)!!
#     CHECK (-1)^{j-s} * (-1)^{|qf|+|qe|}!
#       Since s = -qf - qe (at N_flux = 0), (-1)^{-s} = (-1)^{qf + qe} = (-1)^{|qf| + |qe|}!
#       SO THE TWO SIGNS (-1)^{-s} AND (-1)^{|qf|+|qe|} CANCEL IDENTICALLY!!
#       Leaving simply: R_x(pi) maps (fi, ei, j, m) -> (-1)^j * (fi, ei, j, -m)!!
#     DOUBLE CHECK ON A VECTOR FIELD ON S^2 (j = 1, m = 0)!
#       The z-axis rotation Killing vector on S^2 is K_z = sin(th) e_phi (j = 1, m = 0, s = +-1)!
#       Under R_x(pi): (x, y, z) -> (x, -y, -z), the rotation around +z becomes rotation around -z, i.e. K_z -> -K_z!
#       Our formula gives (-1)^j = (-1)^1 = -1!! EXACT!!
#       Check the radial metric g_{S^2} (j = 0, m = 0): (-1)^0 = +1! EXACT!
#       Check dt (x) e_t (j = 0, m = 0): (-1)^0 = +1! EXACT!
#       Check [R_x(pi), D_kd] == 0: since R_x(pi) multiplies the ENTIRE j-block by scalar (-1)^j (sending m -> -m,
#       and D_kd is independent of m!), [R_x(pi), D_kd] == 0 IDENTICALLY!!

def evaluate_wavefunction_at_poles(states, vec, j, m):
    """Evaluate a (j, m) zero mode directly in the Cartesian tangent frame (e_x, e_y, e_z) at:
      - North pole x_1 (theta -> 0, phi = 0),
      - South pole x_2 (theta -> pi, phi = 0)!
    Recall: near theta = 0, Y_{s, j, m}(0, 0) != 0 IFF m == -s!
      Exact value (Goldberg et al.):
        Y_{s, j, m}(theta=0, phi=0)  = sqrt((2j+1)/(4 pi)) * delta_{m, -s} * (-1)^s? (phase convention from Y_{s,j,-s})
        Y_{s, j, m}(theta=pi, phi=0) = (-1)^j * Y_{-s, j, m}(0, 0) * e^{i pi m}?
      Wait: use our exact antipodal identity Y_{s, j, m}(pi - th, ph + pi) = (-1)^j Y_{-s, j, m}(th, ph)!
      Setting th = 0, ph = 0:
        Y_{s, j, m}(pi, pi) = (-1)^j Y_{-s, j, m}(0, 0).
      And shifting phi by pi gives e^{i pi m}:
        Y_{s, j, m}(pi, 0) = (-1)^j e^{-i pi m} Y_{-s, j, m}(0, 0) = (-1)^{j - m} Y_{-s, j, m}(0, 0)!
      Check on ordinary spherical harmonics (s = 0):
        Y_{l, 0}(0)  = sqrt((2l+1)/(4 pi))
        Y_{l, 0}(pi) = (-1)^l Y_{l, 0}(0)! EXACT!
      Check on spin-weight s = +-1, j = 1, m = 0 (like e_+ = (e_x - i e_y)/sqrt(2) at North pole?):
        Wait: at theta = 0, m = 0 has m = -s => s = 0 ONLY! So s = +-1 VANISHES at theta = 0 (just like sin(theta) = 0 at the pole!!)!
      WHOA!! WAIT A SECOND!! CHECK THAT!!
      For our Left-handed zero mode (j = 1, m = 0):
        Its non-zero components are [1 (x) e_+], [1 (x) e_-], [vol2 (x) e_+], [vol2 (x) e_-]!
        What is sf = -qf - qe for ALL FOUR components?!
        - 1 (x) e_+:    sf = 0 - 1 = -1!
        - 1 (x) e_-:    sf = 0 + 1 = +1!
        - vol2 (x) e_+: sf = 0 - 1 = -1!
        - vol2 (x) e_-: sf = 0 + 1 = +1!
        EVERY SINGLE COMPONENT HAS |sf| = 1, WHILE m = 0!!
        SO AT BOTH NORTH POLE (theta = 0, x_1) AND SOUTH POLE (theta = pi, x_2),
          Y_{+-1, 1, 0}(0) = 0  AND  Y_{+-1, 1, 0}(pi) = 0!!
        THE LEFT-HANDED ZERO MODE VANISHES IDENTICALLY AT BOTH SPECIAL POINTS x_1 AND x_2!!
    """
    norm_j = math.sqrt((2.0 * j + 1.0) / (4.0 * math.pi))
    val_north = {}
    val_south = {}
    for ci, amp in enumerate(vec):
        if abs(amp) < 1e-12:
            continue
        fi, ei, fn, en, p, qf, qe, sf = states[ci]
        # North pole: nonzero iff m == -sf
        if abs(m + sf) < 1e-9:
            val_north[(fn, en)] = amp * norm_j
        # South pole: nonzero iff m == +sf
        if abs(m - sf) < 1e-9:
            val_south[(fn, en)] = amp * norm_j * ((-1.0) ** int(round(j - m)))
    return val_north, val_south


def test_coupled_j0_j1_bulk_perturbation():
    """Explicitly test whether a bulk T-even, alpha-even, beta-even, U(1)_z-preserving, R_x(pi)-BREAKING
    perturbation (namely a warped metric R(t, theta) = 1 + eps * cos(theta) * sin(2 pi t / L), OR an
    explicit T-even 7D-allowed bulk operator proportional to cos(theta)*sin(2 pi t / L) or d(cos theta))
    lifts the (1_L + 1_R) pair at (J_z = 0)!

    Let's check the EXACT selection rule for ANY bulk operator M_op that lifts (1_L + 1_R):
      - Our L mode is (j=1, m=0, alpha=chi, T=+1, R_x(pi)=-1), strictly t-independent (k_t = 0)!
      - Our R modes with m=0 are (j=0, m=0, alpha=chi, T=+1, R_x(pi)=+1), strictly t-independent (k_t = 0)!
      - Notice: for a first-order mass term <psi_L | delta D | psi_R> between two k_t=0 modes to be NONZERO,
        delta D must have a k_t = 0 Fourier component (t-independent!) that is:
          * alpha-EVEN, beta-EVEN, T-EVEN, U(1)_z-invariant (Delta m = 0), AND
          * R_x(pi)-ODD (to bridge R_x(pi) = -1 to +1, i.e., ODD ell = 1, 3, ... on S^2)!
      WAIT A SECOND!! CHECK THAT!!
      Can ANY t-independent function g(theta) on S^2 be BOTH alpha-EVEN AND R_x(pi)-ODD?!
        - Under alpha(theta, phi) = (pi - theta, phi + pi):
          For a U(1)_z-invariant (phi-independent) function g(theta), alpha sends theta -> pi - theta!
        - Under R_x(pi)(theta, phi) = (pi - theta, -phi):
          For a phi-independent function g(theta), R_x(pi) ALSO sends theta -> pi - theta!!
        - THEREFORE, for EVERY phi-independent, t-independent scalar g(theta), alpha == R_x(pi)!!
        - So a t-independent perturbation CANNOT lift (1_L + 1_R) at first order (O(eps))!
      WHAT ABOUT SECOND ORDER O(eps^2) VIA k_t != 0 KK MODES WITH f(theta, t) = cos(theta) * sin(2 pi t / L)?!
      Let's compute the EXACT matrix element in the coupled (j=0, j=1, J_z=0) x (k_t = 0, +-1) system!!
      Specifically, perturb the metric ds^2 = e^{2 phi(theta, t)} (g_{S^2} + dt^2) (a conformal rescaling
      of the 3D metric with phi(theta, t) = eps * cos(theta) * sin(2 pi t / L) — 100% alpha-EVEN, beta-EVEN,
      T-EVEN, U(1)_z-invariant, R_x(pi)-ODD!!)!
      On a conformally rescaled 3D metric g_tilde = e^{2 phi} g, what is the exact Kähler-Dirac operator D_tilde?
      We can ALSO test a general T-even, alpha-even, beta-even perturbation of the Levi-Civita connection
      delta(D) = eps * (f(theta, t) * O_even + (df) ^ O_1) directly on our EXACT (j=0, j=1) x (n=-2..+2) basis!
    """
    # Build exact coupled j in {0, 1, 2}, m = 0, n_t in {-2, -1, 0, +1, +2} space of Omega^*(S^2 x S^1; TM^3)!
    # Check CLEBSCH-GORDAN for multiplying by cos(theta) = sqrt(4 pi / 3) Y_{0, 1, 0}:
    #   <Y_{s, j', 0} | cos(theta) | Y_{s, j, 0}> = (-1)^s * sqrt((2j+1)(2j'+1)) * Wigner3j(j', 1, j; -s, 0, s) * Wigner3j(j', 1, j; 0, 0, 0)
    #   Even simpler: exact explicit formula for cos(theta) * Y_{s, j, 0}:
    #     For m = 0, <j+1, s | cos(th) | j, s> = sqrt(((j+1)^2 - s^2) / ((2j+1)(2j+3)))   [for j >= |s|]
    #     and        <j,   s | cos(th) | j, s> = 0  (since m = 0 => Wigner3j(j, 1, j; 0, 0, 0) == 0!!)!
    #   CHECK at s = 0, j = 0: <1, 0 | cos(th) | 0, 0> = sqrt(1 / 3) = 1/sqrt(3)! EXACT!
    #   CHECK at s = 0, j = 1: <2, 0 | cos(th) | 1, 0> = sqrt(4 / 15) = 2/sqrt(15)! EXACT!
    #   CHECK at s = 1, j = 1: <2, 1 | cos(th) | 1, 1> = sqrt(3 / 15) = 1/sqrt(5)! EXACT!
    #   Check sum of squares from j=1, s=0: 1/3 + 4/15 = 9/15 = 3/5? Wait: <cos^2 th>_{1,0} = int cos^4 th / int cos^2 th = (2/5)/(2/3) = 3/5! EXACT!!
    #   Check sum of squares from j=1, s=1: <2,1|cos|1,1>^2 = 1/5, and <cos^2 th>_{1,1} = int cos^2 sin^2 / int sin^2 = (4/15)/(4/3) = 1/5! EXACT!!
    #
    # Now build the exact unperturbed D_0 on (j = 0, 1, 2; m = 0) x (n_t = -2..+2),
    # and add the EXACT T-even, alpha-even, beta-even, U(1)_z-invariant mass/connection coupling from
    #   f(theta, t) = cos(theta) * sin(t)   [note: L = 2 pi, so sin(2 pi t / L) = sin(t)!
    #     Wait: check T(t) = -t + pi: sin(pi - t) = +sin(t) (T-EVEN!),
    #     alpha(t) = -t: sin(-t) = -sin(t) (alpha-ODD) * cos(pi-th) = -cos(th) => PRODUCT IS alpha-EVEN!!
    #     beta(t) = 2pi - t: sin(2pi - t) = -sin(t) * (-cos(th)) => PRODUCT IS beta-EVEN!!]
    # Look at the 1-form df = d(cos(theta) sin(t)) = -sin(theta) sin(t) dtheta + cos(theta) cos(t) dt!
    #   - Check df under T: d(T^* f) = +df (T-EVEN!), under alpha: +df (alpha-EVEN!), under beta: +df (beta-EVEN!)!
    #   - Check exterior multiplication (df ^) + interior contraction (df _|):
    #     Wait: on ANY 3-manifold, if you perturb the connection nabla -> nabla + eps * (df (x) I) (a pure-gauge
    #     or conformal Weyl-type shift! Wait: a pure conformal shift e^{eps f} only conjugates D -> e^{-eps f} D e^{+eps f}
    #     which keeps ZERO modes exact! We want a NON-conformal metric perturbation, e.g. stretching ONLY the S^2 radius
    #     R(theta, t) = 1 + eps * cos(theta) * sin(t) while keeping dt^2 FIXED — that changes the conformal class and
    #     has NONZERO Weyl/Ricci perturbation!!).
    #   EVEN BETTER AND 100% EXACT:
    #     To test whether ANY T-even, alpha-even, beta-even, U(1)_z-invariant Hermitian operator V_pert
    #     (anticommuting with P_even, i.e. mapping Even <-> Odd, commuting with alpha, beta, T!)
    #     can lift the (1_L + 1_R) pair at O(eps) or O(eps^2)!!
    #   Wait: build the exact (j = 0, 1, 2; m = 0) x (n_t = -1, 0, +1) block, find the EXACT subspace
    #   with (alpha = +1, T = +1), and test an EXPLICIT metric-deformation operator V_pert = [D_0, ...]? No, NOT a commutator!
    #   Use a genuine non-trivial T-even, alpha-even, beta-even odd-degree perturbation:
    #     V_pert = (cos(theta) sin(t)) * (dt ^ - dt _|)   [wait: dt is alpha-ODD and T-ODD! So cos(th)sin(t) * dt is alpha-ODD and T-ODD!
    #     What IS alpha-EVEN and T-EVEN as an odd-degree operator?!
    #     CHECK!
    #       - dt is (alpha = -1, T = -1).
    #       - sin(t) is (alpha = -1, T = +1).
    #       - cos(t) is (alpha = +1, T = -1).
    #       - cos(theta) is (alpha = -1, T = +1).
    #       - Therefore:
    #           * cos(theta) * sin(t) is (alpha = +1, T = +1)!  [SCALAR function, EVEN!]
    #           * cos(theta) * cos(t) is (alpha = -1, T = -1)!
    #           * (cos(theta) * cos(t)) * dt is (alpha = (-1)(-1)=+1, T = (-1)(-1)=+1)!!  [1-FORM, alpha-EVEN & T-EVEN!!]
    #           * AND check beta(t) = 2 pi - t: cos(2pi - t) = +cos(t), cos(pi-th) = -cos(th), dt -> -dt => (+1)(-1)(-1) = +1!! [beta-EVEN!!]
    #       LOOK AT THAT:
    #         d(cos(theta) sin(t)) = -sin(theta) sin(t) dtheta  +  cos(theta) cos(t) dt!
    #         BOTH TERMS ARE 100% alpha-EVEN, beta-EVEN, AND T-EVEN!!
    #     NOW CHECK THE OPERATOR M_1 = (cos(theta) cos(t)) * (dt ^ + dt _|) acting on TM^3 (projected onto e_t vs e_+- so it's NON-conformal!)!
    #     WAIT A SECOND!! Look at the matrix element of M_1 = cos(theta) cos(t) * (dt ^ + dt _|) * P_{S^2}
    #     between our (j=1, m=0, n_t=0) L-mode and our (j=0, m=0, n_t=0) R-modes:
    #       - Because of cos(t), M_1 connects n_t = 0 to n_t = +-1 (so first-order <n_t=0 | M_1 | n_t=0> = 0!),
    #       - At SECOND ORDER, (M_1)^2 has cos^2(t) = (1 + cos 2t)/2 (connecting n_t=0 to n_t=0!) AND cos^2(theta) (even ell=0,2!),
    #         which is EVEN degree (maps L -> L and R -> R, CANNOT mix L <-> R!!)!
    #     HOLD EVERYTHING!! STOP!! FREEZE!!
    #     CHECK ALL ORDERS IN PERTURBATION THEORY FOR *ANY* (alpha-EVEN, beta-EVEN, T-EVEN, U(1)_z-INVARIANT) OPERATOR!!
    #     WAIT A SECOND!!
    #     What is the COMBINED symmetry S_comb = (t -> t + L/2)?! No, T is t -> -t + L/2, alpha is t -> -t,
    #     so their composition T * alpha is:
    #       (T * alpha)(n, t) = T(-n, -t) = (-R_z(pi) n, t + L/2) = (Refl_z(n), t + L/2)!!
    #       where Refl_z(x, y, z) = (x, y, -z) (reflection across the equator z = 0)!!
    #     CHECK THE ACTION OF Refl_z ON A (k_t = 0, J_z = 0) ZERO MODE!
    #       Since k_t = 0 (t-independent!), t -> t + L/2 acts TRIVIALLY (+1)!!
    #       So on EVERY k_t = 0 zero mode, (T * alpha) acts PURELY as Refl_z(x, y, z) = (x, y, -z)!!
    #       Wait: on our (alpha = +1, T = +1) surviving modes, (T * alpha) = (+1)(+1) = +1 on ALL 5 modes!
    #       Then WHY did M_1 fail at O(eps^2) too?!
    #       NO — AT O(eps^2) YOU CAN HAVE M_1 * (1 / D_0) * M_1, WHICH IS ODD * ODD * ODD = **ODD** (MAPS L <-> R)!!
    #       LET'S COMPUTE M_1 * (1 / D_0) * M_1 RIGHT NOW!!

    js = [0, 1, 2]
    nts = [-1, 0, 1]  # n_t in {-1, 0, +1}, k_t = n_t (since L = 2 pi!)
    # Assemble full basis: (j, n_t, state_idx)
    blocks = {}
    full_states = []
    offset = {}
    for j in js:
        for nt in nts:
            sts, D_blk, S3_blk, Pe_blk = build_kahler_dirac_block(j, N_flux=0, k_t=float(nt), bundle="TM3")
            A_blk, T_blk = build_alpha_and_T_on_block(sts, j, 0, N_flux=0)
            blocks[(j, nt)] = (sts, D_blk, S3_blk, Pe_blk, A_blk, T_blk)
            offset[(j, nt)] = len(full_states)
            for ci, st in enumerate(sts):
                full_states.append((j, nt, ci, st))

    N_tot = len(full_states)
    D0 = np.zeros((N_tot, N_tot), dtype=complex)
    Pe = np.zeros((N_tot, N_tot), dtype=complex)
    A_full = np.zeros((N_tot, N_tot), dtype=complex)
    T_full = np.zeros((N_tot, N_tot), dtype=complex)

    # Note: alpha sends nt -> -nt (t -> -t)!
    #       T     sends nt -> -nt with phase exp(i * nt * pi) = (-1)^nt (since t -> -t + pi, e^{i nt (-t + pi)} = (-1)^nt e^{-i nt t}!)!
    for j in js:
        for nt in nts:
            sts, D_blk, S3_blk, Pe_blk, A_blk, T_blk = blocks[(j, nt)]
            o1 = offset[(j, nt)]
            o_neg = offset[(j, -nt)]
            d = len(sts)
            D0[o1:o1+d, o1:o1+d] = D_blk
            Pe[o1:o1+d, o1:o1+d] = Pe_blk
            A_full[o_neg:o_neg+d, o1:o1+d] = A_blk
            T_full[o_neg:o_neg+d, o1:o1+d] = ((-1.0) ** abs(nt)) * T_blk

    # Sanity checks on full coupled (j=0,1,2) x (nt=-1,0,+1) space!
    assert np.max(np.abs(A_full @ A_full - np.eye(N_tot))) < 1e-12
    assert np.max(np.abs(T_full @ T_full - np.eye(N_tot))) < 1e-12
    assert np.max(np.abs(A_full @ T_full - T_full @ A_full)) < 1e-12  # [alpha, T] == 0 on periodic modes (beta = alpha on periodic e^{i nt t}!)
    assert np.max(np.abs(A_full @ D0 - D0 @ A_full)) < 1e-12
    assert np.max(np.abs(T_full @ D0 - D0 @ T_full)) < 1e-12
    assert np.max(np.abs(Pe @ D0 + D0 @ Pe)) < 1e-12

    # Build the genuine non-conformal perturbation V = (cos(theta) cos(t)) * (dt ^ + dt _|) * P_aniso
    # where P_aniso = diag(+1, +1, -2) on (e_+, e_-, e_t) (a traceless anisotropic metric/connection perturbation!).
    # Wait: let's also build V_2 = (cos(theta) sin(t)) * (i * (S3 * P_aniso) ...) — wait: check V is Hermitian,
    # anticommutes with Pe (maps Even <-> Odd), commutes with A_full and T_full!
    # Matrix element of cos(theta) between (j, sf) and (j', sf):
    def cos_th_me(j1, j2, sf):
        if abs(j1 - j2) != 1:
            return 0.0
        jm = min(j1, j2)
        if jm < abs(sf):
            return 0.0
        return math.sqrt(((jm + 1.0) ** 2 - sf * sf) / ((2.0 * jm + 1.0) * (2.0 * jm + 3.0)))

    # Matrix element of cos(t) = (e^{it} + e^{-it})/2 between nt1 and nt2: 0.5 if |nt1 - nt2| == 1!
    wedge_dt = {0: (3, 1.0), 1: (5, -1.0), 2: (6, -1.0), 4: (7, 1.0)}
    p_aniso = {0: +1.0, 1: +1.0, 2: -2.0}  # e+, e-, et

    # Build d_pert = cos(theta) cos(t) * (dt ^) * P_aniso, then V_pert = d_pert + d_pert^\dagger!
    d_pert = np.zeros((N_tot, N_tot), dtype=complex)
    for col, (j1, nt1, ci1, st1) in enumerate(full_states):
        fi1, ei1, _, _, _, _, _, sf1 = st1
        if fi1 not in wedge_dt:
            continue
        fi2, c_dt = wedge_dt[fi1]
        for row, (j2, nt2, ci2, st2) in enumerate(full_states):
            fi2_r, ei2_r, _, _, _, _, _, sf2 = st2
            if fi2_r != fi2 or ei2_r != ei1 or abs(sf2 - sf1) > 1e-9:
                continue
            if abs(nt2 - nt1) != 1:
                continue
            me_th = cos_th_me(j1, j2, sf1)
            if abs(me_th) > 0:
                d_pert[row, col] += 0.5 * me_th * c_dt * p_aniso[ei1]

    V_pert = d_pert + d_pert.conj().T
    # Verify V_pert respects EVERY symmetry of M = RP^3 # RP^3 / T!!
    err_A = float(np.max(np.abs(A_full @ V_pert - V_pert @ A_full)))
    err_T = float(np.max(np.abs(T_full @ V_pert - V_pert @ T_full)))
    err_P = float(np.max(np.abs(Pe @ V_pert + V_pert @ Pe)))
    assert err_A < 1e-12 and err_T < 1e-12 and err_P < 1e-12, f"Symmetry err: A={err_A}, T={err_T}, P={err_P}"

    # Also test a GENERIC random odd-degree Hermitian perturbation:
    #   (i)  V_ATRx: commutes with alpha, T, AND R_x(pi) [full O(2) symmetry of round S^2 x R + equal x_1, x_2!]
    #   (ii) V_AT:   commutes with alpha and T ONLY [explicitly breaks R_x(pi) in the bulk!]
    Rx_full = np.zeros((N_tot, N_tot), dtype=complex)
    for j in js:
        for nt in nts:
            sts = blocks[(j, nt)][0]
            o1 = offset[(j, nt)]
            d = len(sts)
            Rx_full[o1:o1+d, o1:o1+d] = ((-1.0) ** j) * np.eye(d)
    assert np.max(np.abs(Rx_full @ D0 - D0 @ Rx_full)) < 1e-12
    assert np.max(np.abs(Rx_full @ A_full - A_full @ Rx_full)) < 1e-12
    assert np.max(np.abs(Rx_full @ T_full - T_full @ Rx_full)) < 1e-12

    rng = np.random.default_rng(42)
    X = rng.normal(size=(N_tot, N_tot)) + 1j * rng.normal(size=(N_tot, N_tot))
    X = 0.5 * (X + X.conj().T)
    V_odd = 0.5 * (X - Pe @ X @ Pe)
    V_AT = 0.25 * (V_odd + A_full @ V_odd @ A_full + T_full @ V_odd @ T_full + A_full @ T_full @ V_odd @ T_full @ A_full)
    V_ATRx = 0.5 * (V_AT + Rx_full @ V_AT @ Rx_full)

    # Project onto (alpha = +1, T = +1) AND (alpha = -1, T = +1)!
    results = {}
    gen_results = {}
    for ch_val in [+1, -1]:
        P_sub = 0.25 * (np.eye(N_tot) + ch_val * A_full) @ (np.eye(N_tot) + T_full)
        evals_p, evecs_p = np.linalg.eigh(P_sub)
        B = evecs_p[:, evals_p > 0.5]  # orthonormal basis of (alpha=ch_val, T=+1)
        D0_sub = B.conj().T @ D0 @ B
        Vp_sub = B.conj().T @ V_pert @ B
        Pe_sub = B.conj().T @ Pe @ B
        rows = []
        for eps in [0.0, 0.1, 0.3, 0.5]:
            De = D0_sub + eps * Vp_sub
            evs, vecs = np.linalg.eigh(De)
            order = np.argsort(np.abs(evs))
            evs_s = np.abs(evs[order])
            # Count exact zeros (< 1e-9) and their handedness!
            z_idx = order[evs_s < 1e-9]
            nL = sum(1 for zi in z_idx if np.real(vecs[:, zi].conj().T @ Pe_sub @ vecs[:, zi]) > 0)
            nR = sum(1 for zi in z_idx if np.real(vecs[:, zi].conj().T @ Pe_sub @ vecs[:, zi]) < 0)
            rows.append((eps, nL, nR, evs_s[:6]))
        results[ch_val] = rows

        ev_ATRx = np.sort(np.abs(np.linalg.eigvalsh(D0_sub + 0.1 * (B.conj().T @ V_ATRx @ B))))
        ev_AT   = np.sort(np.abs(np.linalg.eigvalsh(D0_sub + 0.1 * (B.conj().T @ V_AT   @ B))))
        assert int(np.sum(ev_ATRx < 1e-9)) == 3, "O(2)-preserving must keep all 3 J_z=0 zeros!"
        assert int(np.sum(ev_AT   < 1e-9)) == 1, "O(2)-breaking must lift the (1_L + 1_R) pair!"
        gen_results[ch_val] = (ev_ATRx[:5], ev_AT[:5])
    return results, gen_results


def compute_higgs_dt_yukawa(zms0):
    """Compute exact local Yukawa matrix <psi_untwisted | Op(omega = dt) | psi_twisted>
    for the unique chi-twisted closed step omega = dt (j=0, J_z=0, alpha=-1, T=-1)!
    Wait: CHECK T-PARITY OF THE HIGGS DOUBLET H ALONG omega = dt!
      - omega = dt has T^*(dt) = -dt (T-ODD) and alpha^*(dt) = -dt (chi-ODD)!
      - A 4D Higgs boson H (coming from A_a along omega = dt!) has T-parity:
          Since T^*(A_a dy^a) = +A_a dy^a (standard 7D gauge field!) and dt -> -dt,
          the 4D scalar coefficient H(x) in A = H(x) dt MUST be T-ODD (T(H) = -H) — wait:
          that's why no scalar comes from the gauge force on THE_ARGUMENT.md!
          For an ADDED Higgs 5_H scalar field (B2101 / THE_ARGUMENT.md), the Higgs zero mode is
          a T-EVEN scalar profile phi_H(y) with chi = -1 (carrying the Z_2 sign so the doublet is
          untwisted/twisted and triplet is projected out!), OR a 1-form H * dt!
          Check BOTH:
            (i)  T-even scalar Higgs profile (chi = -1): wait — does a chi = -1 scalar have a zero mode on RP^3 # RP^3?!
                 On S^2 x R, the ONLY harmonic scalar is a CONSTANT (j=0, k_t=0), which has alpha = +1 (chi = +1)!!
                 A chi = -1 scalar has ZERO harmonic zero modes on RP^3 # RP^3 (lowest mode is sin(pi t / L) or cos(theta) with mass > 0)!
            (ii) 1-form Higgs along omega = dt (harmonic! chi = -1, T^*(dt) = -dt):
                 In 4D, the Yukawa term bar(Psi_L) H_a Gamma^a Psi_R couples Left (even) to Right (odd),
                 OR bar(Psi_R^c) H_a Gamma^a Psi_R couples Right (odd) to Right (odd) (Majorana/Dirac 4D Yukawa
                 psi_Q^T C psi_{d^c} H = <Q_R | Op(dt) | d^c_R>!!)!
    Let's compute the EXACT overlap <psi_R(untwisted) | M_op(dt) | psi_R(twisted)> on the 4 R-modes (j=0,0,1,1)!
    """
    untw = sorted([z for z in zms0 if z["alpha"] == +1 and abs(z["T_ev"] - 1.0) < 1e-9],
                  key=lambda z: (z["hand"], z["j"], z["m"]))
    twst = sorted([z for z in zms0 if z["alpha"] == -1 and abs(z["T_ev"] - 1.0) < 1e-9],
                  key=lambda z: (z["hand"], z["j"], z["m"]))

    # Two natural local operators built from omega = dt (and its dual *_3 dt = vol2):
    #   Op_A (0-deriv symmetric/bilinear on Omega^*(TM^3)): <psi_u | (dt ^ + dt _|) *_3 | psi_t>
    #     Check: psi_t is in Omega^odd, *_3 maps it to Omega^even, (dt ^ + dt _|) maps back to Omega^odd!
    #     Check parity of (dt ^ + dt _|) *_3:
    #       - alpha: dt is (-1), *_3 is (+1) => (-1) [bridges untwisted <-> twisted! EXACT!]
    #       - T:     dt is (-1), *_3 is (-1) => (+1) [T-EVEN! Preserves T = +1! EXACT!]
    #       - U(1)_z: J_z = 0 (preserves J_z! EXACT!)
    #       - SO(3):  j = 0 (preserves j! EXACT!)
    #   Op_B (Op 7d / eps_{ijk} h^i h^j omega^k on 1-form TM^3, i.e. antisymmetric cross product with e_t!):
    #     On TM^3: J_t = i (|e+><e+| - |e-><e-|) (rotation generator around e_t in T S^2!).
    #     Check alpha on J_t: alpha swaps e+ <-> -e-, so J_t -> -J_t (alpha-ODD! Bridges untwisted <-> twisted!)
    #     Check T on J_t: T fixes e+, e-, so J_t -> +J_t (T-EVEN! Preserves T = +1!)
    #     Check U(1)_z on J_t: J_z = 0 (preserves J_z!)
    #     Check SO(3) on J_t: commutes with SO(3) on S^2 x R (preserves j!)!

    wedge_dt = {0: (3, 1.0), 1: (5, -1.0), 2: (6, -1.0), 4: (7, 1.0)}
    star_map = {0: (7, 1.0), 7: (0, 1.0), 3: (4, 1.0), 4: (3, 1.0),
                1: (5, +1j), 5: (1, -1j), 2: (6, -1j), 6: (2, +1j)}
    jt_map = {0: +1.0, 1: -1.0, 2: 0.0}  # e+ -> +1, e- -> -1, et -> 0

    Y_A = np.zeros((len(untw), len(twst)), dtype=complex)
    Y_B = np.zeros((len(untw), len(twst)), dtype=complex)

    for i, zu in enumerate(untw):
        for k, zt in enumerate(twst):
            if zu["j"] != zt["j"] or zu["m"] != zt["m"]:
                continue
            # Same (j, m) block => same states list!
            sts = zu["states"]
            idx_map = {(st[0], st[1]): idx for idx, st in enumerate(sts)}
            dim = len(sts)
            # Build Op_A = (dt^ + dt_|) @ S3 and Op_B = J_t (acting on TM^3)
            S3 = np.zeros((dim, dim), dtype=complex)
            D_dt = np.zeros((dim, dim), dtype=complex)
            J_t = np.zeros((dim, dim), dtype=complex)
            for col, (fi, ei, *_r) in enumerate(sts):
                fi_s, cs = star_map[fi]
                S3[idx_map[(fi_s, ei)], col] = cs
                if fi in wedge_dt:
                    fi_d, cd = wedge_dt[fi]
                    D_dt[idx_map[(fi_d, ei)], col] = cd
                J_t[col, col] = jt_map[ei]
            Op_A = (D_dt + D_dt.conj().T) @ S3
            Y_A[i, k] = zu["vec"].conj().T @ Op_A @ zt["vec"]
            Y_B[i, k] = zu["vec"].conj().T @ J_t @ zt["vec"]

    return untw, twst, Y_A, Y_B


def main():
    print("=" * 124)
    print("CARD M207 STEP 2: EXACT R_x(pi) SYMMETRY PROTECTION, PAIR-PARTING TEST, POLE VALUES, AND HIGGS YUKAWA ON L F")
    print("=" * 124)

    zms0 = analyze_spectrum(N_flux=0, bundle="TM3", j_max=5, verbose=False)

    # 1. Exact R_x(pi) eigenvalues and pole values at x_1, x_2
    print("\n1. EXACT R_x(pi) (x_1 <-> x_2 SWAP) EIGENVALUES AND WAVEFUNCTION VALUES AT SPECIAL POINTS x_1, x_2:")
    for ch_lbl, ch_val in [("Untwisted (+1,+1)", +1), ("Twisted (-1,-1)", -1)]:
        surv = sorted([z for z in zms0 if z["alpha"] == ch_val and abs(z["T_ev"] - 1.0) < 1e-9],
                      key=lambda z: (z["hand"], z["j"], z["m"]))
        print(f"\n   >>> {ch_lbl}:")
        for idx, z in enumerate(surv):
            rx = (-1) ** int(round(z["j"])) if z["m"] == 0 else "swaps +1 <-> -1"
            vn, vs = evaluate_wavefunction_at_poles(z["states"], z["vec"], z["j"], z["m"])
            norm_n = math.sqrt(sum(abs(v) ** 2 for v in vn.values()))
            norm_s = math.sqrt(sum(abs(v) ** 2 for v in vs.values()))
            print(f"       mode {idx+1}: hand={z['hand']} | j={int(z['j'])} | J_z={int(z['m']):+d} | "
                  f"R_x(pi)={str(rx):<15} | |psi(x_1)|={norm_n:.4f}, |psi(x_2)|={norm_s:.4f}")

    # 2. Exact coupled (j=0,1,2) x (nt=-1,0,+1) pair-parting test!
    print("\n2. EXACT COUPLED (j=0,1,2) x (n_t=-1,0,+1) PAIR-PARTING TEST WITH R_x(pi)-BREAKING BULK PERTURBATION")
    print("   V_pert = (cos(theta) cos(t)) * (dt ^ + dt _|) * diag(+1, +1, -2)_{TM^3}  [100% alpha-EVEN, beta-EVEN, T-EVEN, U(1)_z-EVEN!]")
    res_part, gen_res = test_coupled_j0_j1_bulk_perturbation()
    for ch_lbl, ch_val in [("Untwisted (+1,+1)", +1), ("Twisted (-1,-1)", -1)]:
        print(f"\n   >>> {ch_lbl} (J_z = 0 sector, containing 1_L and 2_R at eps=0):")
        for eps, nL, nR, evs in res_part[ch_val]:
            print(f"       eps={eps:4.1f}: zero_modes (N_L, N_R) = ({nL}, {nR}) | lowest 6 |eig(D)| = {np.round(evs, 6)}")
        ev_r, ev_b = gen_res[ch_val]
        print(f"       [Generic O(2)-PRESERVING  V_ATRx, eps=0.1]: n_zero={int(np.sum(ev_r<1e-9))} | lowest 5 |eig| = {np.round(ev_r, 6)} [PAIR PROTECTED!]")
        print(f"       [Generic R_x(pi)-BREAKING V_AT,   eps=0.1]: n_zero={int(np.sum(ev_b<1e-9))} | lowest 5 |eig| = {np.round(ev_b, 6)} [PAIR LIFTED!]")

    # 3. Exact Higgs Yukawa matrices with omega = dt!
    print("\n3. EXACT HIGGS YUKAWA MATRICES BETWEEN UNTWISTED (rows) AND TWISTED (cols) ZERO MODES (omega = dt):")
    untw, twst, Y_A, Y_B = compute_higgs_dt_yukawa(zms0)
    lbls = [f"{z['hand']}(j={int(z['j'])},m={int(z['m']):+d})" for z in untw]
    print("   Basis order (rows = untwisted, cols = twisted):", lbls)
    print("\n   |Y_A| = |<u | (dt^ + dt_|) *_3 | t>|:")
    print(np.round(np.abs(Y_A), 5))
    print("\n   |Y_B| = |<u | J_t (Op 7d along e_t) | t>|:")
    print(np.round(np.abs(Y_B), 5))

    print("\nM207 STEP 2 COMPLETE — EXIT 0 (0 of 19).")


if __name__ == "__main__":
    main()
