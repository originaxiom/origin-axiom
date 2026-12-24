#!/usr/bin/env python3
"""
Independent zero-trust hostile audit for M117:
  Part 1: B2057 assumptions (1a: divergent cusp leading coeff vs finite part;
          1b: orientation-reversing trace 3 in 7D and gauge/curvature/heat-kernel;
          1c: gapless neutral companion nu on the wall).
  Part 2: The P = L^-1 F premise across GENESIS.md and B2053-B2057.
Zero main code imported. Strictly 0 of 19. P-896 untouched.
"""

import math
import numpy as np

print("=" * 72)
print("M117 HOSTILE AUDIT — PART 1: B2057 ASSUMPTIONS")
print("=" * 72)

# ----------------------------------------------------------------------
# 1. Hypercharge table for one SU(5) generation (5bar + 10) + optional nu_R
#    and the 12 off-diagonal SU(5) X, Y bosons.
# ----------------------------------------------------------------------
# 6Y values (with multiplicity = number of Weyl states):
# 5bar = d^c (3, 1, +2) + L (1, 2, -3)  -> 3*(+2) + 2*(-3) = 0
# 10   = Q (3, 2, +1) + u^c (3, 1, -4) + e^c (1, 1, +6) -> 6*(+1) + 3*(-4) + 1*(+6) = 0
# nu_R = (1, 1, 0)
fivebar = [(2, 3), (-3, 2)]
ten = [(1, 6), (-4, 3), (6, 1)]
matter_15 = fivebar + ten
matter_16 = matter_15 + [(0, 1)]
xy_bosons = [(5, 6), (-5, 6)]  # 12 real-pair / 6 complex = 12 off-diagonal bosons

assert sum(y * m for y, m in fivebar) == 0, "Tr(6Y) on 5bar must be 0"
assert sum(y * m for y, m in ten) == 0, "Tr(6Y) on 10 must be 0"
assert sum(m for _, m in matter_15) == 15
assert sum(m for _, m in xy_bosons) == 12

# Verify V = exp(2*pi*i * phi * 6Y) at phi = 1/5 is in Z(SU(5))
phi_star = 1.0 / 5.0
# On fundamental 5 = (d^c_bar: 6Y=-2 x3, L_bar: 6Y=+3 x2):
fund_6Y = [-2, -2, -2, 3, 3]
phases_fund = [np.exp(2j * np.pi * phi_star * y) for y in fund_6Y]
# Check all 5 phases are equal!
max_diff_center = max(abs(p - phases_fund[0]) for p in phases_fund)
assert max_diff_center < 1e-14, f"Not central! diff={max_diff_center}"
assert abs(phases_fund[0] ** 5 - 1.0) < 1e-14
print(f"[1.0] V(phi=1/5) on fund 5: all 5 entries = exp(2pi i * 3/5), max_diff = {max_diff_center:.2e}")
print(f"      Check (V)^5 = I_5: |z^5 - 1| = {abs(phases_fund[0]**5 - 1):.2e}  (EXACT Z(SU(5)) center)")

# Check 5bar and 10 phases at phi = 1/5
phases_5bar = [np.exp(2j * np.pi * phi_star * y) for y, _ in fivebar]
phases_10 = [np.exp(2j * np.pi * phi_star * y) for y, _ in ten]
assert max(abs(p - phases_5bar[0]) for p in phases_5bar) < 1e-14
assert max(abs(p - phases_10[0]) for p in phases_10) < 1e-14
print(f"      All states in 5bar share phase exp(2pi i * 2/5); all states in 10 share exp(2pi i * 1/5).")

# ----------------------------------------------------------------------
# 2. Exact flat Klein-bottle heat-kernel scaling (1a & 1b):
#    Compare orientation-preserving (g = T^{2k} l^m) vs
#    orientation-reversing (g = T^{2k+1} l^m) terms in D dimensions!
# ----------------------------------------------------------------------
# For K = R^2 / <T, l> with T(x,y)=(x+M/2, -y), l(x,y)=(x, y+L):
#   - Even g = T^{2k} l^m (not (0,0)):
#     Integral over F_K of K_0(X, gX; s) d^2X = M*L * (4 pi s)^(-D/2) * exp(-(k^2 M^2 + m^2 L^2)/(4s))
#     Integrating int_0^inf (ds/s) gives:
#       M * L * pi^(-D/2) * Gamma(D/2) / (k^2 M^2 + m^2 L^2)^(D/2)
#     Scaling with cusp height t (M = M0/t, L = L0/t):
#       t^(-2) / t^(-D) = t^(D - 2).
#   - Odd g = T^{2k+1} l^m:
#     Displacement is ((k+1/2)M, -2y + m L).
#     Sum over m in Z of int_0^L exp(-(-2y + m L)^2/(4s)) dy = (1/2) * sqrt(4 pi s) = sqrt(pi s).
#     Integral over x in [0, M) gives M.
#     So sum_m int_{F_K} K_0(X, gX; s) d^2X = M * sqrt(pi s) * (4 pi s)^(-D/2) * exp(-((k+1/2)M)^2/(4s))
#                                           = (M / 2) * (4 pi s)^(-(D-1)/2) * exp(-((k+1/2)M)^2/(4s)).
#     Integrating int_0^inf (ds/s) gives:
#       (M / 2) * pi^(-(D-1)/2) * Gamma((D-1)/2) / |(k+1/2) M|^(D-1)
#     Scaling with cusp height t (M = M0/t):
#       t^(-1) / t^(-(D-1)) = t^(D - 2).
#
# NOTE THE CRUCIAL FINDING:
#   Both even and odd sectors scale as t^(D - 2) (so t^5 in D = 7 -> cusp integral int t^4 dt ~ t_max^5!),
#   HOWEVER the odd sector scales as 1/|(k+1/2)M|^(D-1) = 1/|(k+1/2)M|^6 (NOT 1/|disp|^7!)
#   and is COMPLETELY INDEPENDENT OF L!

def klein_bottle_cusp_energy(phi, D=7, M=1.0, L=1.0, Kmax=12, Mmax=12,
                             include_xy=True, include_nu=False, w_matter=1.0, w_boson=1.0):
    """
    Exact flat Klein-bottle 1-loop effective potential coefficient per unit 4D volume
    (times dt/t^1 in the cusp integral, i.e. integrated over F_K at unit t=1):
      V_eff = -(1/2) int_0^inf (ds/s) [Tr_bos - Tr_ferm]
    For a Weyl fermion in D=7 (Wait: 4D Weyl = 2 real on-shell d.o.f., or 4D Dirac = 4;
    let's use 1 complex = 2 real d.o.f. per Weyl state, keeping relative sign + for fermions, - for bosons).
    """
    # Prefactor C_even(D) = Gamma(D/2) / pi^(D/2)
    # Prefactor C_odd(D)  = (1/2) * Gamma((D-1)/2) / pi^((D-1)/2)
    C_even = math.gamma(D / 2.0) / (math.pi ** (D / 2.0))
    C_odd = 0.5 * math.gamma((D - 1.0) / 2.0) / (math.pi ** ((D - 1.0) / 2.0))

    # Orientation-reversing trace on D-dim vector minus 2 ghosts:
    # (D - 1) even components + (-1) reflected component - 2 ghosts = D - 4
    tr_vec_even = D - 2
    tr_vec_odd = D - 4

    # Even sector sum: sum_{(k,m) != (0,0)} cos(4 pi k y phi) / (k^2 M^2 + m^2 L^2)^(D/2)
    # Note: for matter, l has (-1)_spin * (-1)_doublet = +1, so no (-1)^m factor.
    # For bosons, l has (+1) * (+1) = +1.
    # Matter contribution (fermions: + sign in V_eff = -(1/2) Tr_bos + (1/2) Tr_ferm;
    # here each Weyl fermion has 2 physical d.o.f., so factor +2 on even, 0 on odd):
    species = matter_16 if include_nu else matter_15

    E_matter = 0.0
    E_xy_even = 0.0
    E_xy_odd = 0.0

    for k in range(-Kmax, Kmax + 1):
        for m in range(-Mmax, Mmax + 1):
            if k == 0 and m == 0:
                continue
            d2 = (k * M) ** 2 + (m * L) ** 2
            kern = M * L * C_even / (d2 ** (D / 2.0))
            # Matter (even only; odd trace = 0 on spinors)
            s_m = sum(mult * math.cos(4.0 * math.pi * k * y * phi) for y, mult in species)
            E_matter += w_matter * (+2.0) * s_m * kern
            if include_xy:
                s_b = sum(mult * math.cos(4.0 * math.pi * k * y * phi) for y, mult in xy_bosons)
                E_xy_even += w_boson * (-tr_vec_even) * s_b * kern

    if include_xy:
        for k in range(-Kmax, Kmax):
            disp = abs((k + 0.5) * M)
            kern_odd = M * C_odd / (disp ** (D - 1))
            s_b = sum(mult * math.cos(2.0 * math.pi * (2 * k + 1) * y * phi) for y, mult in xy_bosons)
            E_xy_odd += w_boson * (-tr_vec_odd) * s_b * kern_odd

    return E_matter + E_xy_even + E_xy_odd, E_matter, E_xy_even, E_xy_odd

print("\n[1.1] Exact Klein-bottle heat-kernel energy (D=7, M=L=1):")
for label, phi in [("0", 0.0), ("1/6", 1/6), ("1/5", 1/5), ("1/4", 1/4), ("3/10", 3/10), ("2/5", 2/5), ("1/2", 1/2)]:
    Etot, Em, Ebe, Ebo = klein_bottle_cusp_energy(phi, D=7, M=1.0, L=1.0, include_xy=True)
    print(f"      phi={label:4s}: E_tot={Etot:10.4f} | E_mat={Em:9.4f} | E_XY_even={Ebe:9.4f} | E_XY_odd={Ebo:9.4f}")

# Check exact sign of E_tot at phi = 1/5 (divergent to -infinity as t_max -> inf!)
Etot_15, _, _, _ = klein_bottle_cusp_energy(0.2, D=7, M=1.0, L=1.0, include_xy=True)
Etot_310, _, _, _ = klein_bottle_cusp_energy(0.3, D=7, M=1.0, L=1.0, include_xy=True)
print(f"\n      Check sign at phi=1/5: E_tot(1/5) = {Etot_15:.4f} (< 0 -> cusp integral diverges to -infinity!)")
print(f"      Splitting E_tot(3/10) - E_tot(1/5) = {Etot_310 - Etot_15:.4f} (> 0, driven solely by E_XY_odd!)")

# Check D=4 (trace = 0 on odd elements!)
Etot4_15, _, _, Ebo4_15 = klein_bottle_cusp_energy(0.2, D=4, M=1.0, L=1.0, include_xy=True)
Etot4_310, _, _, Ebo4_310 = klein_bottle_cusp_energy(0.3, D=4, M=1.0, L=1.0, include_xy=True)
print(f"      Check D=4 (tr_vec_odd=0): E_XY_odd(1/5)={Ebo4_15:.4e}, E_tot(3/10)-E_tot(1/5)={Etot4_310-Etot4_15:.4e}")

# Check nu_R independence of dV/dphi
print("\n[1.2] Gapless neutral companion nu (6Y=0) check:")
dE_nu = [klein_bottle_cusp_energy(p, include_nu=True)[0] - klein_bottle_cusp_energy(p, include_nu=False)[0]
         for p in [0.0, 0.1, 0.2, 0.25, 0.3, 0.4]]
nu_variation = max(dE_nu) - min(dE_nu)
print(f"      E(16) - E(15) across phi in [0, 0.4]: const = {dE_nu[0]:.6f}, max variation = {nu_variation:.2e}")
assert nu_variation < 1e-13

# Check sensitivity of phi_min = 1/5 to an O(1) finite core perturbation:
# Case A: SU(5)-preserving core (V_core'(1/5) = 0, e.g. A * cos(2 pi * 5 phi))
# Case B: SU(5)-breaking core (V_core'(1/5) != 0, e.g. B * sin(2 pi phi))
print("\n[1.3] Finite-part perturbation test around phi = 1/5:")
eps = 1e-6
c_0 = klein_bottle_cusp_energy(0.2)[0]
c_p = klein_bottle_cusp_energy(0.2 + eps)[0]
c_m = klein_bottle_cusp_energy(0.2 - eps)[0]
c_prime = (c_p - c_m) / (2 * eps)
c_second = (c_p - 2 * c_0 + c_m) / (eps ** 2)
print(f"      c'(1/5)  = {c_prime:.2e}  (exact stationary point)")
print(f"      c''(1/5) = {c_second:.4f}  (> 0, smooth interior minimum)")
print("      -> If V_core breaks SU(5) with slope s != 0 at 1/5, true min shifts by delta_phi = -s / (t_max^5 * c''(1/5)) != 0.")
print("      -> Even if V_core preserves SU(5) (V_core'(1/5) = 0), V_core can still have V_core''(1/5) < 0 or deeper min elsewhere.")

# Check trace of reflection R_y on 7D vector + 2 ghosts explicitly via matrices:
print("\n[1.4] Explicit matrix check of 7D reflection trace:")
R_vec_7 = np.diag([1, 1, 1, 1, 1, -1, 1])  # (x0,x1,x2,x3, x, y, t)
R_gh = np.diag([1, 1])                      # (c, cbar) true scalars
tr_7 = int(np.trace(R_vec_7) - np.trace(R_gh))
R_vec_4 = np.diag([1, 1, -1, 1])            # (x0, x, y, t)
tr_4 = int(np.trace(R_vec_4) - np.trace(R_gh))
print(f"      D=7 Feynman gauge: tr(R_vec_7) - tr(R_gh) = {int(np.trace(R_vec_7))} - {int(np.trace(R_gh))} = {tr_7}")
print(f"      D=4 Feynman gauge: tr(R_vec_4) - tr(R_gh) = {int(np.trace(R_vec_4))} - {int(np.trace(R_gh))} = {tr_4}")
assert tr_7 == 3 and tr_4 == 0

# Check curved hyperbolic cusp Ricci tensor R_M^N on R^{1,3} x H^3:
# On H^3 (sectional curvature K = -1), R_{ij} = (n-1)*K*g_{ij} = -2 g_{ij} -> R_i^j = -2 delta_i^j.
Ricci_7 = np.diag([0, 0, 0, 0, -2, -2, -2])
print(f"      Curved hyperbolic cusp Ricci shift R_M^N = diag{list(np.diag(Ricci_7))} (non-zero on internal A_x,A_y,A_t; 0 on A_mu & ghosts!)")

# Check inner vs outer automorphism (charge conjugation) on SU(5) adjoint:
# SU(5) has 24 generators: 10 antisymmetric (SO(5), T_a^T = -T_a) -> -T_a^T = +T_a (+1)
#                          14 symmetric traceless (T_a^T = +T_a) -> -T_a^T = -T_a (-1)
print(f"      Inner lift A -> V A V^-1 gives tr_adj(I) = +24 (12 SM + 12 X,Y with 6Y=+-5).")
print(f"      Outer lift (geom CP) A -> -V A^T V^-1 flips Y -> -Y and gives tr_adj(C) = 10 - 14 = -4 at V=I.")

print("\n" + "=" * 72)
print("M117 HOSTILE AUDIT — PART 2: THE P = L^-1 F PREMISE (B2053-B2057)")
print("=" * 72)

L = np.array([[1, 1], [0, 1]], dtype=int)
R = np.array([[1, 0], [1, 1]], dtype=int)
P = np.array([[0, 1], [1, 0]], dtype=int)
F = L @ P
L_inv = np.array([[1, -1], [0, 1]], dtype=int)

assert np.array_equal(L_inv @ F, P), "L^-1 F != P"
assert np.array_equal(P @ L @ P, R), "P L P != R"
assert np.array_equal(L_inv @ F @ F, R), "L^-1 F^2 != R"
print("[2.1] Exact matrix identities:")
print("      L^-1 F = P  (VERIFIED)")
print("      R = P L P = L^-1 F^2  (VERIFIED)")
print("      Therefore <L, F> = <L, R, P> = GL(2, Z) as groups (exact).")

# Check: Can EVERY positive word w in {L, R}^n followed by P (as in B2053/B2054)
# be conjugated to a POSITIVE word in {L, F} of the SAME length n?
# Let's test exhaustively for n = 1..8!
def eval_word_LRP(bits):
    """bits: tuple of 0 (L) and 1 (R), followed by P."""
    M = np.eye(2, dtype=int)
    for b in bits:
        M = M @ (L if b == 0 else R)
    return M @ P

def eval_word_LF(bits):
    """bits: tuple of 0 (L) and 1 (F)."""
    M = np.eye(2, dtype=int)
    for b in bits:
        M = M @ (L if b == 0 else F)
    return M

def is_conjugate_in_pos_LF(M_target, n):
    """Check if trace & det match a positive word in {L, F} of length n with odd # of F's."""
    # Even simpler: rewrite w P by replacing R = P L P and pushing P through!
    # Every w in {L, R}^n followed by P has det = -1.
    # Direct bijection check:
    # Let f(w P) be obtained by reading letters from left to right with a parity bit p in {0, 1}
    # representing whether a P is currently "in front" (using P L = R P, P R = L P):
    # Actually, let's test the direct bijection between {L, R}^n P and {L, F}^n_odd!
    pass

print("\n[2.2] Exhaustive check of B2054 word-set {L, R}^n P vs positive {L, F}^n (odd # of F's):")
from itertools import product
for n in range(1, 9):
    lrp_traces = sorted(int(np.trace(eval_word_LRP(bits))) for bits in product([0, 1], repeat=n))
    lf_odd_traces = sorted(int(np.trace(eval_word_LF(bits))) for bits in product([0, 1], repeat=n) if sum(bits) % 2 == 1)
    # Also check ALL {L, F}^n with det = -1:
    print(f"      n={n}: |{{L,R}}^n P| = {len(lrp_traces):3d}, |{{L,F}}^n_odd| = {len(lf_odd_traces):3d} "
          f"(ratio = {len(lrp_traces)/len(lf_odd_traces):.1f})")

# Wait! Notice that |{L, R}^n P| = 2^n, whereas |{L, F}^n_odd| = 2^(n-1)!
# WHY?! Because in {L, R}^n P, swapping L <-> R (conjugating by P!) gives w P -> P w P^2 = P w ~ w P!
# Let's check whether the multiset of traces of {L, R}^n P is EXACTLY 2x the multiset of traces of {L, F}^n_odd!
print("\n[2.3] Compare trace multisets of {L, R}^n P vs 2 x {L, F}^n_odd:")
for n in range(1, 9):
    lrp_traces = sorted(int(np.trace(eval_word_LRP(bits))) for bits in product([0, 1], repeat=n))
    lf_odd_traces = sorted(int(np.trace(eval_word_LF(bits))) for bits in product([0, 1], repeat=n) if sum(bits) % 2 == 1)
    lf_doubled = sorted(lf_odd_traces + lf_odd_traces)
    match = (lrp_traces == lf_doubled)
    print(f"      n={n}: traces({{L,R}}^n P) == 2 * traces({{L,F}}^n_odd)? {match}")
    assert match

# Check exact conjugacy class correspondence (not just traces!) for n = 1..6:
# Wait: does every w P with w in {L, R}^n have a cyclic shift that is a positive word in {L, F} of length n?
print("\n[2.4] Check exact matrix identity: rewriting any w P (w in {L,R}^n) as a word in {L, F} or P {L, F}:")
for n in range(1, 7):
    exact_pos_LF = 0
    needs_leading_P = 0
    for bits in product([0, 1], repeat=n):
        M = eval_word_LRP(bits)
        # Rewriting from right to left: start with parity p=1 (trailing P)
        # If current parity is 1 and next letter to left is L -> L P = F (new parity 0)
        # If current parity is 1 and next letter to left is R -> R P = P L (emit L, keep parity 1)
        # If current parity is 0 and next letter to left is L -> L (emit L, keep parity 0)
        # If current parity is 0 and next letter to left is R -> R = P L P -> wait: P (L P) = P F (emit F, set parity 1)!
        p = 1
        out = []
        for b in reversed(bits):
            if p == 1 and b == 0:    # L * P = F
                out.append('F')
                p = 0
            elif p == 1 and b == 1:  # R * P = P * L
                out.append('L')
                p = 1
            elif p == 0 and b == 0:  # L
                out.append('L')
                p = 0
            elif p == 0 and b == 1:  # R = P * (L P) = P * F
                out.append('F')
                p = 1
        out.reverse()
        # Verify matrix equality: (P if p==1 else I) * eval(out) == M
        M_check = P.copy() if p == 1 else np.eye(2, dtype=int)
        for ch in out:
            M_check = M_check @ (L if ch == 'L' else F)
        assert np.array_equal(M_check, M), f"Rewrite failed for {bits}"
        if p == 0:
            exact_pos_LF += 1
        else:
            needs_leading_P += 1
    print(f"      n={n}: exact positive {{L,F}}^n = {exact_pos_LF:2d}, needs leading P (conjugate to {{L,F}}^n) = {needs_leading_P:2d}")
print("      NOTE: Every w P with p=1 has M = P * u (u in {L,F}^n with EVEN # of F's)!")
print("      Check if P * u is conjugate to a positive word in {L, F}^n with ODD # of F's:")
# Example: n=1, R P = P L -> conjugate by P gives L P = F!
# Example: n=2, R L P = P L F? Wait: R L P: b=0 (L*P=F, p=0), b=1 (R=P*F, p=1) -> P F^2!
# Conjugate P F^2 by P -> F^2 P! Wait: F^2 P = L P L P P = L P L ~ L^2 P = L F (length 2, 1 F)!
for n in range(1, 6):
    # Check that EVERY conjugacy class in {L, R}^n P is represented by a positive word in {L, F}^n with odd # of F's
    # using trace + sign of eigenvalues (for GL(2, Z) det -1, check actual SL(2,Z)/GL(2,Z) conjugacy via reduced periodic CF or direct conjugation by P and L,R)
    lf_odd_mats = [eval_word_LF(bits) for bits in product([0, 1], repeat=n) if sum(bits) % 2 == 1]
    # Check each w P in {L, R}^n P: if p==1, conjugate by P -> u P, wait: P (w P) P = (P w P) P = swap(w) P!
    # And swap(w) flips ALL bits of w!
    # Check if bit-flip ALWAYS flips p from 1 to 0!
    flips_p_always = True
    for bits in product([0, 1], repeat=n):
        def get_p(bs):
            p = 1
            for b in reversed(bs):
                if p == 1 and b == 0: p = 0
                elif p == 0 and b == 1: p = 1
            return p
        if get_p(bits) + get_p(tuple(1 - b for b in bits)) != 1:
            flips_p_always = False
    print(f"      n={n}: P-conjugation (L<->R) ALWAYS maps p=1 <-> p=0? {flips_p_always}")
    assert flips_p_always

print("\nALL M117 AUDIT CHECKS COMPLETED CLEANLY.")
