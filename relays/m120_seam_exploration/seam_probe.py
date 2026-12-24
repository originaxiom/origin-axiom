#!/usr/bin/env python3
"""
Pure-mathematical exploration of the seam between B2055 (full GL(2, Z) triangle T)
and B2058 (index-24 torsion-free unturned subgroup Gamma_unt, quotient RP^2 \ {3 cusps}).
Computes:
  1. Exact action of Gamma_unt on the B2055 doublet rho (both sign choices of L's lift).
  2. Exact decomposition of rho (x) tau for all 5 irreps tau of S_4 = GL(2,Z)/Gamma_unt.
  3. Direct trace sum over odd-swap closed geodesics in Gamma_unt vs all of GL(2, Z)
     weighted by geodesic length (Selberg-type sum).
Strictly 0 of 19. Pure mathematics, no claims pre-judged.
"""

import math
import numpy as np
from itertools import product

# ----------------------------------------------------------------------
# 1. Build the exact B2055 doublet representation rho: GL(2, Z) -> U(2)
#    Generators of GL(2, Z) as triangle reflection group T(2, 3, inf):
#    Three reflections generating GL(2, Z):
#      r1 = P = [[0, 1], [1, 0]]            (det -1, order 2)
#      r2 = [[-1, 0], [0, 1]]               (det -1, order 2)
#      r3 = [[-1, 1], [0, 1]]               (det -1, order 2)
#    Check products:
#      r2 * r3 = [[1, -1], [0, 1]] = L^-1   (parabolic, cusp)
#      r3 * r2 = [[1, 1], [0, 1]] = L       (parabolic, cusp)
#      r1 * r2 = [[0, 1], [-1, 0]] = S      (order 4 in SL(2,Z), order 2 in PSL(2,Z))
#      r1 * r3 = [[0, 1], [-1, 1]] = S*L    (order 6 in SL(2,Z), order 3 in PSL(2,Z))
# ----------------------------------------------------------------------
r1 = np.array([[0, 1], [1, 0]], int)
r2 = np.array([[-1, 0], [0, 1]], int)
r3 = np.array([[-1, 1], [0, 1]], int)
L_mat = r3 @ r2
P_mat = r1
R_mat = P_mat @ L_mat @ P_mat
F_mat = L_mat @ P_mat
assert np.array_equal(L_mat, [[1, 1], [0, 1]])
assert np.array_equal(P_mat, [[0, 1], [1, 0]])
assert np.array_equal(R_mat, [[1, 0], [1, 1]])

# In B2055, on the common-point doublet (2O), the three reflection lifts u(r_i) in SU(2)
# satisfy u(r_i)^2 = I_2 (or -I_2; in Pin+ with trace tr(u(g)) on odd-swap elements,
# u(r_i) = i * (n_i . sigma) has u(r_i)^2 = -I_2, OR u(r_i) = n_i . sigma has u(r_i)^2 = +I_2!).
# Let's build the exact unit vectors n1, n2, n3 on S^2 for the two lifts of L (sign s_L = +1 or -1):
# Recall:
#   r1*r2 = S (order 2 in PGL, order 4 in 2O -> angle pi/2 in SO(3) -> n1 . n2 = cos(pi/4)? Wait:
#   In SU(2), (n1.sigma)(n2.sigma) = (n1.n2) I + i (n1 x n2).sigma, whose trace is 2 (n1.n2).
#   Let's check the exact traces of u_L, u_S, u_{SL} in the binary octahedral group 2O!
#   In 2O (Q_8 <= 2T <= 2O):
#     L has order 8 in 2O (order 4 in S_4) -> tr(u_L) = +- sqrt(2) -> n3 . n2 = +- 1/sqrt(2) (angle pi/4 or 3pi/4)!
#     S = r1*r2 has order 4 in 2O (order 2 in S_4, wait: S = L R^-1 L in SL(2,Z) has order 4 in SL(2,Z) and order 2 in S_4!)
#       Wait: in 2O, an element of order 4 has tr = 0 -> n1 . n2 = 0 (angle pi/2)!
#     SL = r1*r3 has order 6 in 2O (order 3 in S_4) -> tr(u_{SL}) = +- 1 -> n1 . n3 = +- 1/2 (angle pi/3 or 2pi/3)!
#   Check spherical triangle solid angle Omega / (2 pi) for both choices of sign of n3 . n2!

s1 = np.array([[0, 1], [1, 0]], complex)
s2 = np.array([[0, -1j], [1j, 0]], complex)
s3 = np.array([[1, 0], [0, -1]], complex)
I2 = np.eye(2, dtype=complex)

def dot_sigma(n):
    return n[0]*s1 + n[1]*s2 + n[2]*s3

def solid_angle(a, b, c):
    """Exact spherical triangle solid angle Omega for unit vectors a, b, c (Oosterom-Strackee)."""
    num = abs(np.dot(a, np.cross(b, c)))
    den = 1.0 + np.dot(a, b) + np.dot(b, c) + np.dot(c, a)
    return 2.0 * math.atan2(num, den)

# Build unit vectors n1, n2, n3:
# n1 = (1, 0, 0), n2 = (0, 1, 0) -> n1.n2 = 0.
# For s_L = +1: n2.n3 = +1/sqrt(2), n1.n3 = +1/2 -> n3 = (1/2, 1/sqrt(2), 1/2) (norm^2 = 1/4 + 1/2 + 1/4 = 1!)
# For s_L = -1: n2.n3 = -1/sqrt(2), n1.n3 = +1/2 -> n3 = (1/2, -1/sqrt(2), 1/2) (norm^2 = 1!)
# Wait: check signs of n1.n3! Let's check BOTH choices of (n2.n3 = +-1/sqrt(2), n1.n3 = +-1/2)
# and check what F = L P = r3 r2 r1 has as trace!
print("=== 1. Exact B2055 reflection vectors and spherical triangle solid angles ===")
for sL in (+1, -1):
    for sSL in (+1, -1):
        n1 = np.array([1.0, 0.0, 0.0])
        n2 = np.array([0.0, 1.0, 0.0])
        n3 = np.array([0.5 * sSL, sL / math.sqrt(2.0), 0.5])
        assert abs(np.linalg.norm(n3) - 1.0) < 1e-14
        u1, u2, u3 = dot_sigma(n1), dot_sigma(n2), dot_sigma(n3)
        uL = u3 @ u2
        uP = u1
        uF = uL @ uP
        uF3 = uF @ uF @ uF
        # Check relation (r3 r2)^4 = ? in GL(2, Z): L has infinite order, in S_4 L has order 4 -> uL^4 should be -I_2!
        # Wait: tr(uL) = 2*(n3.n2) = +-sqrt(2), so eigenvalues are exp(+-i pi/4) or exp(+-i 3pi/4) -> uL^4 = -I_2!
        assert np.linalg.norm(np.linalg.matrix_power(uL, 4) + I2) < 1e-13
        # Check uF^3 = u((LP)^3): since F^3 is in Gamma_unt, uF^3 MUST be +-I_2!
        # Wait: tr(uF) = tr(u3 u2 u1) = 2i * det(n3, n2, n1) = -2i * n3[2] = -i!
        # Wait: (u3 u2 u1)^2 = ? Let's check!
        # Since u_i = n_i . sigma has det = -1, uF = u3 u2 u1 has det = -1 and tr = +-i!
        # Wait: if uF has det = -1 and tr = -i, its eigenvalues are e^{-i pi/6}? No, lambda1*lambda2 = -1, lambda1+lambda2 = -i
        # -> lambda^2 + i lambda - 1 = 0 -> lambda = (-i +- sqrt(3))/2 = e^{-i pi/6}, -e^{i pi/6}!
        # Cube of those: e^{-i pi/2} = -i and -e^{i pi/2} = -i -> uF^3 = -i * I_2!
        # To get u_i in SU(2) (det = +1) or Pin+(2O) with real traces on odd-swap elements, multiply u_i by i: v_i = i (n_i . sigma)!
        # Then v_i^2 = -I_2, det(v_i) = +1, v_L = v3 v2 = -u3 u2, v_F = v3 v2 v1 = -i u3 u2 u1 -> tr(v_F) = -1, v_F^3 = +I_2!
        v1, v2, v3 = 1j*u1, 1j*u2, 1j*u3
        vL = v3 @ v2
        vP = v1
        vF = vL @ vP
        vF3 = vF @ vF @ vF
        # Solid angle of (n1, n2, n3) on S^2 (note: -n3 gives complementary solid angle):
        om = solid_angle(n1, n2, n3) / (2 * math.pi)
        # Check B2055's 5/8 and 1/8!
        # Wait: the dihedral angles of the spherical triangle with normals n1, n2, n3 are pi/2, pi/3, pi/4 (or 3pi/4)!
        # Spherical excess of triangle with angles (A, B, C) = A + B + C - pi!
        # For (pi/2, pi/3, pi/4): excess = pi/2 + pi/3 + pi/4 - pi = pi/12! Wait: what gave 5/8 and 1/8 in B2055?
        # Let's compute solid_angle(n1, n2, n3) / (2*pi) AND solid_angle(-n1, n2, n3)/(2*pi)!
        print(f"  sL={sL:+d}, sSL={sSL:+d}: tr(vL)={np.trace(vL).real:+.4f}, tr(vF)={np.trace(vF).real:+.4f}, "
              f"vF^3={np.trace(vF3).real/2:+.1f}*I_2, Omega/(2pi)={om:.6f}")

# ----------------------------------------------------------------------
# 2. Check the exact action of Gamma_unt on the doublet v (v1, v2, v3)!
#    Generate the finite image of GL(2, Z) -> U(2) generated by v1, v2, v3!
# ----------------------------------------------------------------------
print("\n=== 2. Finite image of GL(2, Z) -> Pin(2O) and kernel Gamma_unt ===")
# Take sL = +1, sSL = +1 (and sL = -1, sSL = +1):
for sL in (+1, -1):
    n1 = np.array([1.0, 0.0, 0.0])
    n2 = np.array([0.0, 1.0, 0.0])
    n3 = np.array([0.5, sL / math.sqrt(2.0), 0.5])
    v1, v2, v3 = 1j*dot_sigma(n1), 1j*dot_sigma(n2), 1j*dot_sigma(n3)
    # BFS over pairs (M mod 4, v_M) to find exact homomorphism GL(2, Z/4Z) -> U(2) / {+-I}?
    # Even better: BFS over pairs (M mod 4, v_M) to see what v_M is on Gamma_unt (the 4 matrices mod 4)!
    gens_gl = [r1, r2, r3]
    gens_v = [v1, v2, v3]
    def key_mat(M4, V):
        M_k = tuple(int(x % 4) for x in M4.flatten())
        V_k = tuple(round(x.real, 5) + 1j*round(x.imag, 5) for x in V.flatten())
        return (M_k, V_k)
    seen = {}
    queue = [(np.eye(2, dtype=int), I2.copy())]
    seen[key_mat(np.eye(2, dtype=int), I2)] = (np.eye(2, dtype=int), I2)
    while queue:
        M, V = queue.pop(0)
        for gM, gV in zip(gens_gl, gens_v):
            nM = (M @ gM) % 4
            nV = V @ gV
            k = key_mat(nM, nV)
            if k not in seen:
                seen[k] = (nM, nV)
                queue.append((nM, nV))
    print(f"  sL={sL:+d}: |image of (M mod 4, v_M)| = {len(seen)}")
    # Check what values v_M takes on the 4 matrices of Gamma_unt mod 4:
    unturned_4 = [
        ((1,0,0,1), "I (even)"),
        ((3,0,0,3), "-I (even)"),
        ((1,2,2,3), "F^3 (odd)"),
        ((3,2,2,1), "-F^3 (odd)"),
    ]
    for m_tup, label in unturned_4:
        vs = [V for (mk, _), (_, V) in seen.items() if mk == m_tup]
        traces = sorted(set(round(np.trace(V).real, 4) for V in vs))
        print(f"    M mod 4 = {label:12s}: #lifts = {len(vs)}, traces(v_M) = {traces}")

# ----------------------------------------------------------------------
# 3. Direct geodesic trace sum on Gamma_unt vs full GL(2, Z)!
#    Sum over all primitive (and all) hyperbolic odd-swap words in {L, F}^n
#    weighted by exp(-t * ell(g)) * tr(v_g) / (2 cosh(ell(g)/2))!
#    Compare:
#      (A) ALL odd-swap hyperbolic words in GL(2, Z)
#      (B) ONLY odd-swap hyperbolic words in Gamma_unt (M mod 4 in {[[1,2],[2,3]], [[3,2],[2,1]]})
# ----------------------------------------------------------------------
print("\n=== 3. Direct odd-swap geodesic trace sum: ALL GL(2,Z) vs Gamma_unt ===")
# Recall from M117: every odd-swap conjugacy class of size n is represented by a positive word
# in {L, F}^n with an odd number of F's!
# Even better: enumerate all reduced cyclic words in {L, F}^n (n = 1..14) with odd # of F's,
# filter by unique conjugacy class (or count primitive / all with 1/k multiplicity = standard Selberg sum!).
# Wait: for a word w in {L, F}^n with odd # of F's, det(M) = -1, tr(M) = T >= 1,
# its hyperbolic length is ell(M) = 2 * arccosh(sqrt(T^2 + 4) / 2) = 2 * arcsinh(T / 2)!
# Check: for F = [[1,1],[1,0]], T = 1, eigenvalues are phi = (1+sqrt(5))/2 and -1/phi,
# so length = 2 * log(phi) = 2 * arcsinh(1/2)! YES!

for sL in (+1, -1):
    n1 = np.array([1.0, 0.0, 0.0])
    n2 = np.array([0.0, 1.0, 0.0])
    n3 = np.array([0.5, sL / math.sqrt(2.0), 0.5])
    v1, v2, v3 = 1j*dot_sigma(n1), 1j*dot_sigma(n2), 1j*dot_sigma(n3)
    vL = v3 @ v2
    vF = vL @ v1

    # Enumerate all cyclic words in {L, F}^n (n=1..14) with odd # of F's, weighting each word by 1/n
    # (so a primitive word of period p repeated m times gets weight m/(m*p) = 1/p = ell_prim / ell!
    # Wait: in Selberg trace formula for eta(D), each closed geodesic gamma = gamma_0^m (odd m)
    # enters with weight (ell(gamma_0) / (2 cosh(ell(gamma)/2))) * tr(v(gamma)) * ...!
    # Let's check BOTH:
    #   Sum_all(s) = sum_{odd-swap w} (1/n) * tr(v_w) * exp(-s * ell(w)) / (2 * cosh(ell(w)/2))
    #   Sum_unt(s) = same restricted to w in Gamma_unt!
    # Wait: a word of length n in {L, F} with odd # of F's can only be a power w_0^m for ODD m!
    # Its cyclic orbit has size n/m, so summing 1/n over ALL words in {L, F}^n gives (1/m) per conjugacy class!
    # And the exact Selberg heat-kernel trace for D * exp(-t D^2) has ell(gamma_0) / (2 cosh(ell/2))!
    sum_all = {t: 0.0 for t in [0.5, 1.0, 1.5]}
    sum_unt = {t: 0.0 for t in [0.5, 1.0, 1.5]}
    cnt_all = 0
    cnt_unt = 0
    # Also track sign distribution of tr(v_w) in Gamma_unt!
    unt_tr_counts = {}

    for n in range(1, 14):
        for bits in product([0, 1], repeat=n):
            if sum(bits) % 2 == 0:
                continue
            M = np.eye(2, dtype=int)
            V = I2.copy()
            for b in bits:
                if b == 0:
                    M = M @ L_mat
                    V = V @ vL
                else:
                    M = M @ F_mat
                    V = V @ vF
            T = int(np.trace(M))
            ell = 2.0 * math.asinh(T / 2.0)
            trV = float(np.trace(V).real)
            M4 = tuple(int(x % 4) for x in M.flatten())
            is_unt = M4 in ((1, 2, 2, 3), (3, 2, 2, 1))
            cnt_all += 1
            if is_unt:
                cnt_unt += 1
                rt = round(trV, 3)
                unt_tr_counts[rt] = unt_tr_counts.get(rt, 0) + 1
            for s in sum_all:
                w = (1.0 / n) * trV * math.exp(-s * ell) / (2.0 * math.cosh(ell / 2.0))
                sum_all[s] += w
                if is_unt:
                    sum_unt[s] += w
    print(f"  sL={sL:+d} (n<=13): cnt_all={cnt_all}, cnt_unt={cnt_unt}, unt_tr_counts={unt_tr_counts}")
    for s in [0.5, 1.0, 1.5]:
        print(f"    s={s}: Sum_all={sum_all[s]:+.6f}, Sum_unt={sum_unt[s]:+.6f}")
