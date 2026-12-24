#!/usr/bin/env python3
"""
Exact S_4 character decomposition of the B2055 spectral asymmetry eta(D_T, rho x tau)
for all 5 irreps tau in {1, 1', 2, 3, 3'} of S_4 = GL(2,Z) / Gamma_unt,
and exact verification of the induced eta on Sigma_unt = RP^2 \ {3 cusps}!
Strictly 0 of 19.
"""

import math
import numpy as np
from itertools import product

# ----------------------------------------------------------------------
# 1. Exact character table of the binary octahedral group 2O (order 48)
#    and its relation to S_4 = 2O / {+-I} (order 24)!
# ----------------------------------------------------------------------
# Generators of GL(2, Z): r1 = P, r2 = diag(-1,1), r3 = [[-1,1],[0,1]]
# Recall in B2055:
#   sL = +1 (Omega/2pi = 1/8) and sL = -1 (Omega/2pi = 5/8) with sSL = -1!
# Let's build BOTH the 2-dim doublet rho (for sL = +1 and sL = -1)
# AND all 5 irreps of S_4 = GL(2, Z) / Gamma_unt as explicit matrices on (r1, r2, r3)!

r1 = np.array([[0, 1], [1, 0]], int)
r2 = np.array([[-1, 0], [0, 1]], int)
r3 = np.array([[-1, 1], [0, 1]], int)
L_mat = r3 @ r2
P_mat = r1
F_mat = L_mat @ P_mat

# Verify action of r1, r2, r3 on the 4 cosets / cube diagonals (giving S_4!):
# Better: r1, r2, r3 act on the 3 parities in (Z/2Z)^2 -> S_3, and on Z/4Z -> S_4!
# Let's construct S_4 explicitly as the 24 rotations/permutations of the 4 body diagonals of a cube,
# via the adjoint action of v1, v2, v3 (in SU(2)) on su(2) = R^3 (SO(3) = cube rotations = S_4)!
s1 = np.array([[0, 1], [1, 0]], complex)
s2 = np.array([[0, -1j], [1j, 0]], complex)
s3 = np.array([[1, 0], [0, -1]], complex)
I2 = np.eye(2, dtype=complex)
paulis = [s1, s2, s3]

def dot_sigma(n):
    return n[0]*s1 + n[1]*s2 + n[2]*s3

def su2_to_so3(V):
    """Adjoint representation SU(2) -> SO(3): V sigma_j V^-1 = sum_i R_{ij} sigma_i."""
    R = np.zeros((3, 3), float)
    Vinv = V.conj().T
    for j in range(3):
        M = V @ paulis[j] @ Vinv
        for i in range(3):
            R[i, j] = 0.5 * np.trace(paulis[i] @ M).real
    return R

# Use sL = -1, sSL = -1 (gives Omega/(2pi) = 5/8) to build the exact 3D rep of S_4 (which is independent of sL up to sign? Let's check!)
n1 = np.array([1.0, 0.0, 0.0])
n2 = np.array([0.0, 1.0, 0.0])
n3_plus  = np.array([-0.5, +1.0 / math.sqrt(2.0), 0.5])  # sL=+1, sSL=-1 -> 1/8
n3_minus = np.array([-0.5, -1.0 / math.sqrt(2.0), 0.5])  # sL=-1, sSL=-1 -> 5/8

def build_doublet(n3):
    return [1j*dot_sigma(n1), 1j*dot_sigma(n2), 1j*dot_sigma(n3)]

V_plus = build_doublet(n3_plus)
V_minus = build_doublet(n3_minus)

# Build SO(3) 3D irrep (the cube rotations = S_4 standard 3D rep 3_rot, det = +1):
R3_gens = [su2_to_so3(v) for v in V_plus]
# Check that R3_gens generates a group of order 24 (S_4)!
def group_order(gens):
    d = gens[0].shape[0]
    seen = {}
    q = [np.eye(d)]
    seen[tuple(np.round(np.eye(d).flatten(), 5))] = np.eye(d)
    while q:
        A = q.pop(0)
        for g in gens:
            B = A @ g
            k = tuple(np.round(B.flatten(), 5))
            if k not in seen:
                seen[k] = B
                q.append(B)
    return seen

G_S4 = group_order(R3_gens)
print(f"[1] |SO(3) image of (r1,r2,r3)| = {len(G_S4)} (exact S_4!)")
assert len(G_S4) == 24

# Verify which of the 3 generators are odd/even in S_4:
# In SO(3) = S_4, an element of order 2 with tr = -1 is a 180-deg rotation:
#   - about a face axis -> EVEN in S_4 (double transposition)
#   - about an edge midpoint -> ODD in S_4 (transposition)!
# Let's check the traces of r1, r2, r3, L=r3*r2, S=r1*r2, SL=r1*r3 in R3_gens:
R1, R2, R3 = R3_gens
RL = R3 @ R2
RS = R1 @ R2
RSL = R1 @ R3
RF = RL @ R1
print(f"    tr_3(r1)={np.trace(R1):+.1f}, tr_3(r2)={np.trace(R2):+.1f}, tr_3(r3)={np.trace(R3):+.1f}")
print(f"    tr_3(L)={np.trace(RL):+.1f} (order 4 -> ODD in S_4!), tr_3(S)={np.trace(RS):+.1f}, tr_3(SL)={np.trace(RSL):+.1f}, tr_3(F)={np.trace(RF):+.1f} (order 3 -> EVEN!)")

# Identify the S_4 sign character sgn: S_4 -> {+-1} on (r1, r2, r3)!
# In S_4: L = r3*r2 has order 4 (so sgn(L) = -1 -> sgn(r3) = -sgn(r2)).
#         SL = r1*r3 has order 3 (so sgn(SL) = +1 -> sgn(r1) = sgn(r3)).
#         F = L*P = r3*r2*r1 has order 3 (so sgn(F) = +1 -> sgn(r3)*sgn(r2)*sgn(r1) = +1 -> (-1)*sgn(r1) = +1 -> sgn(r1) = -1!).
#         Therefore: sgn(r1) = -1, sgn(r2) = +1, sgn(r3) = -1!
# Check: sgn(S) = sgn(r1)*sgn(r2) = -1 (S is a transposition/odd in S_4!), sgn(L) = (-1)(+1) = -1, sgn(SL) = (-1)(-1) = +1, sgn(F) = +1!
sgn_gens = [-1.0, +1.0, -1.0]
# Verify this is a valid homomorphism S_4 -> {+-1} by checking on all 24 elements!
seen_sgn = {}
q = [(np.eye(3), 1.0)]
seen_sgn[tuple(np.round(np.eye(3).flatten(), 5))] = 1.0
while q:
    A, s = q.pop(0)
    for g, sg in zip(R3_gens, sgn_gens):
        B = A @ g
        ns = s * sg
        k = tuple(np.round(B.flatten(), 5))
        if k in seen_sgn:
            assert abs(seen_sgn[k] - ns) < 1e-12, "sgn not well-defined!"
        else:
            seen_sgn[k] = ns
            q.append((B, ns))
print(f"    S_4 sign character sgn(r1,r2,r3) = {sgn_gens} VERIFIED on all 24 elements!")

# ----------------------------------------------------------------------
# 2. Decompose rho (x) tau into irreps of 2O (the binary octahedral group)!
#    In 2O (order 48), there are 8 irreps:
#      5 factoring through S_4 (central -I acts as +1): 1, 1', 2, 3, 3'  (dims 1,1,2,3,3 -> sum sq = 24)
#      3 faithful spinor irreps (central -I acts as -1):
#        - H_+ (dim 2, our doublet V_plus, tr(L) = -sqrt(2), eta = 1/8)
#        - H_- (dim 2, our doublet V_minus = H_+ x 1', tr(L) = +sqrt(2), eta = 5/8)
#        - Q_4 (dim 4, the unique 4D spinor irrep of 2O!)
#      Check sum of squares of spinor irreps: 2^2 + 2^2 + 4^2 = 4 + 4 + 16 = 24! Total = 48!
# ----------------------------------------------------------------------
# WAIT A SECOND!! LOOK AT THAT!!
# Since Q_4 is the UNIQUE 4D spinor irrep of 2O, what is:
#   H_+ (x) 1  = H_+
#   H_+ (x) 1' = H_-
#   H_+ (x) 2  = Q_4!
#   H_+ (x) 3  = H_+ (+) Q_4  OR  H_- (+) Q_4!  (dim 2*3 = 6 = 2 + 4!)
#   H_+ (x) 3' = H_- (+) Q_4  OR  H_+ (+) Q_4!
# AND WHAT IS eta(D_T, Q_4)?!
# Look at the REGULAR representation decomposition:
#   H_+ (x) C[S_4] = 1*H_+ (+) 1*H_- (+) 2*Q_4 (+) 3*(H_+ (+) Q_4) (+) 3*(H_- (+) Q_4)
#                  = 4*H_+ (+) 4*H_- (+) 8*Q_4 !!
# Wait: check total dimension: 4*2 + 4*2 + 8*4 = 8 + 8 + 32 = 48 = 2 * 24! EXACT!!
#
# NOW COMPUTE eta(D_T, Q_4) DIRECTLY FROM THE SELBERG TRACE SUM (comparing H_+, H_-, Q_4)
# AND FROM THE REGULAR REPRESENTATION IDENTITY:
#   eta(Sigma_unt, rho|_{Gamma_unt}) = 4*eta(H_+) + 4*eta(H_-) + 8*eta(Q_4) !!

# First verify the exact Clebsch-Gordan decomposition of H_+ (x) tau for all 5 irreps of S_4
# using exact characters on all 48 elements of 2O!
def gen_2O(V_gens, R_gens, sgn_g):
    """Generate all 48 elements of 2O with their H_+, H_-, 3, 3' matrices."""
    seen = {}
    q = [(I2.copy(), I2.copy(), np.eye(3), 1.0)]
    seen[tuple(np.round(I2.flatten(), 5))] = (I2.copy(), I2.copy(), np.eye(3), 1.0)
    while q:
        vp, vm, r3, sg = q.pop(0)
        for gp, gm, gr, gs in zip(V_gens[0], V_gens[1], R_gens, sgn_g):
            nvp = vp @ gp
            nvm = vm @ gm
            nr3 = r3 @ gr
            nsg = sg * gs
            k = tuple(np.round(nvp.flatten(), 5))
            if k not in seen:
                seen[k] = (nvp, nvm, nr3, nsg)
                q.append((nvp, nvm, nr3, nsg))
    return list(seen.values())

elems_2O = gen_2O((V_plus, V_minus), R3_gens, sgn_gens)
print(f"\n[2] |2O| = {len(elems_2O)} (exact!)")
assert len(elems_2O) == 48

# Characters on 2O:
chi_Hp = np.array([np.trace(e[0]) for e in elems_2O])
chi_Hm = np.array([np.trace(e[1]) for e in elems_2O])
chi_1  = np.ones(48)
chi_1p = np.array([e[3] for e in elems_2O])
chi_3  = np.array([np.trace(e[2]) for e in elems_2O])
chi_3p = chi_3 * chi_1p
# Standard 2D irrep of S_4: chi_2 = (chi_3^2 - chi_1 - chi_3 - chi_3p) / 1? Check:
# In S_4, 3 x 3 = 1 + 2 + 3 + 3' -> chi_2 = chi_3^2 - chi_1 - chi_3 - chi_3p!
chi_2 = chi_3**2 - chi_1 - chi_3 - chi_3p
# Unique 4D spinor irrep Q_4 = H_+ x 2:
chi_Q4 = chi_Hp * chi_2

def inner(a, b):
    return np.sum(a.conj() * b) / 48.0

# Verify orthonormality of all 8 irreps of 2O!
irreps = [("1", chi_1), ("1'", chi_1p), ("2", chi_2), ("3", chi_3), ("3'", chi_3p),
          ("H_+", chi_Hp), ("H_-", chi_Hm), ("Q_4", chi_Q4)]
for i, (n1_, c1) in enumerate(irreps):
    for j, (n2_, c2) in enumerate(irreps):
        ip = inner(c1, c2)
        target = 1.0 if i == j else 0.0
        assert abs(ip - target) < 1e-12, f"Not orthonormal: <{n1_}, {n2_}> = {ip}"
print("    All 8 irreps of 2O verified orthonormal to < 1e-12!")

print("\n[3] Exact Clebsch-Gordan decomposition of H_+ (x) tau for all 5 irreps tau of S_4:")
for name, ctau in [("1", chi_1), ("1'", chi_1p), ("2", chi_2), ("3", chi_3), ("3'", chi_3p)]:
    prod_c = chi_Hp * ctau
    m_p = int(round(inner(prod_c, chi_Hp).real))
    m_m = int(round(inner(prod_c, chi_Hm).real))
    m_4 = int(round(inner(prod_c, chi_Q4).real))
    print(f"    H_+ (x) {name:2s} = {m_p}*H_+  +  {m_m}*H_-  +  {m_4}*Q_4")

# WAIT A SECOND!! CHECK THE TRACE OF Q_4 ON EVERY ELEMENT OF 2O!
# Remember: H_+ (x) 3 = H_+ + Q_4 (or H_- + Q_4), AND H_- = H_+ (x) 1'!
# Look at the Selberg odd-swap trace sum for H_+, H_-, AND Q_4!
# Since chi_Q4(g) = chi_Hp(g) * chi_2(g), we can compute the EXACT geodesic trace sum
# for H_+, H_-, AND Q_4 up to n = 13 in 2 seconds!
print("\n[4] Direct odd-swap geodesic trace sums for H_+, H_-, Q_4, and Gamma_unt:")
vL_p, vF_p = V_plus[2] @ V_plus[1], (V_plus[2] @ V_plus[1]) @ V_plus[0]
vL_m, vF_m = V_minus[2] @ V_minus[1], (V_minus[2] @ V_minus[1]) @ V_minus[0]
RL_3, RF_3 = R3 @ R2, (R3 @ R2) @ R1
sL_1p, sF_1p = sgn_gens[2]*sgn_gens[1], sgn_gens[2]*sgn_gens[1]*sgn_gens[0]

sums = {k: {s: 0.0 for s in [0.25, 0.5, 1.0]} for k in ["H_+", "H_-", "Q_4", "unt_direct", "unt_from_S4"]}

for n in range(1, 14):
    for bits in product([0, 1], repeat=n):
        if sum(bits) % 2 == 0:
            continue
        M = np.eye(2, dtype=int)
        Vp = I2.copy()
        Vm = I2.copy()
        R3m = np.eye(3)
        sg = 1.0
        for b in bits:
            if b == 0:
                M = M @ L_mat; Vp = Vp @ vL_p; Vm = Vm @ vL_m; R3m = R3m @ RL_3; sg *= sL_1p
            else:
                M = M @ F_mat; Vp = Vp @ vF_p; Vm = Vm @ vF_m; R3m = R3m @ RF_3; sg *= sF_1p
        T = int(np.trace(M))
        ell = 2.0 * math.asinh(T / 2.0)
        tr_p = np.trace(Vp).real
        tr_m = np.trace(Vm).real
        tr_3 = np.trace(R3m)
        tr_2 = tr_3**2 - 1.0 - tr_3 - tr_3*sg
        tr_q4 = tr_p * tr_2
        M4 = tuple(int(x % 4) for x in M.flatten())
        is_unt = M4 in ((1, 2, 2, 3), (3, 2, 2, 1))
        tr_reg = 4.0*tr_p + 4.0*tr_m + 8.0*tr_q4
        # Sanity check: regular rep character of S_4 is 24 on Gamma_unt and 0 outside!
        assert abs(tr_reg - (24.0 * tr_p if is_unt else 0.0)) < 1e-9
        for s in [0.25, 0.5, 1.0]:
            kern = (1.0 / n) * math.exp(-s * ell) / (2.0 * math.cosh(ell / 2.0))
            sums["H_+"][s] += tr_p * kern
            sums["H_-"][s] += tr_m * kern
            sums["Q_4"][s] += tr_q4 * kern
            if is_unt:
                sums["unt_direct"][s] += tr_p * kern
            sums["unt_from_S4"][s] += (tr_reg / 24.0) * kern

for s in [0.25, 0.5, 1.0]:
    print(f"    s={s:4.2f}: H_+={sums['H_+'][s]:+.6f}, H_-={sums['H_-'][s]:+.6f}, Q_4={sums['Q_4'][s]:+.6f} | "
          f"unt_direct={sums['unt_direct'][s]:+.6f}, (4H_+ + 4H_- + 8Q_4)/24={sums['unt_from_S4'][s]:+.6f}")
    # Check ratio Q_4 / H_- and Q_4 / H_+!
print("\n[5] Check exact trace of Q_4 on the three reflection mirrors (r1, r2, r3) and on F = L P:")
# On S_4, r1, r2, r3 have traces in 2 (standard 2D rep of S_3 = S_4/V_4):
# Any transposition in S_3 has eigenvalues (+1, -1) on 2 -> trace 0!
# Any even element of order 2 in V_4 acts as +I_2 on 2 -> trace +2!
# Recall sgn(r1) = -1 (odd!), sgn(r2) = +1 (even, in V_4!), sgn(r3) = -1 (odd!)!
# THEREFORE: on the 2D irrep 2 of S_4:
#   r1 -> diag(+1, -1) (tr = 0)
#   r2 -> +I_2         (tr = +2)
#   r3 -> diag(+1, -1) (tr = 0)
# Wait: check 2's eigenvalues on r1, r2, r3 directly!
for name, M3, sg in [("r1=P", R1, -1), ("r2", R2, +1), ("r3", R3, -1), ("L", RL, -1), ("F=LP", RF, +1)]:
    t3 = np.trace(M3)
    t2 = t3**2 - 1 - t3 - t3*sg
    print(f"    {name:5s}: tr_3={t3:+.1f}, sgn={sg:+d}, tr_2={t2:+.1f}")
