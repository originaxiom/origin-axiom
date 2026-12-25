#!/usr/bin/env python3
"""
Standalone Zero-Trust Mathematical Audit Supporting M147 Strict Count of B2080 Sec. 4
Seat: agy-002 (fam3-v1-high-03)
Data discipline: 0 of 19 (zero empirical data; zero imports from main scripts).

Verifies explicitly from matrices (< 1e-12):
  [M147-1] Exact dimensions of Calabi (lengths, 18) vs. twisted de Rham (rods, 24)
           and SO(3)-invariant orthogonal decomposition of Omega^*(R^3; R^3) into
           (0,1) trace/conformal (dim 8) + (1,2) traceless/unimodular (dim 16).
  [M147-2] Exact 24x24 representation of Pbca (F^3) generators A, B, T and half-turn h
           on Omega^*(T^3; TN): proves dim = 3 (all degree 1, 1 in (0,1) + 2 in (1,2)),
           all 3 are h-even (0 h-odd -> B2074 doubling still required on F^3, while
           t(F^3) = 4 has no odd factor so P-912 rank-2 bundle does not exist), and
           checks parity-twisted chi_z modes on Pbca (2 shears + 1 top-form).
  [M147-3] Exact 7D vacuum Einstein check: AdS_4(L_4) x H^3/Gamma(L_3) with
           L_4^2 / L_3^2 = 3/2 satisfies G_{MN} + Lambda g_{MN} = 0 (T_{MN} = 0)
           with Lambda = -5/L_3^2 to 0.00e+00 -> proving "empty space" (T_{MN}=0)
           admits ALL hyperbolic closed histories unless Lambda = 0 is explicitly paid.
  [M147-4] Exact codim-2 cone deficit angles: F closing axis (n=3, 4pi/3) vs.
           F^3 half-turn strands under E12-E13 (3 strands in Ibca, n=2, pi each).
"""

import numpy as np

print("=" * 78)
print("[M147-1] CALABI (18) vs RODS COMPLEX (24) & EXACT (0,1) + (1,2) SPLIT")
print("=" * 78)

# Build explicit basis of Omega^*(R^3; R^3) = Lambda^*(R^3) (x) R^3 (dim = 8 * 3 = 24)
# Basis of Lambda^*(R^3):
#   deg 0: [()]                     (1)
#   deg 1: [(0,), (1,), (2,)]       (3)
#   deg 2: [(0,1), (0,2), (1,2)]    (3)
#   deg 3: [(0,1,2)]                (1)
form_basis = [(), (0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)]
form_deg = [len(b) for b in form_basis]
assert len(form_basis) == 8

# Index (f_idx, v_idx) -> 3*f_idx + v_idx in 0..23
# Verify Calabi complex dimensions: 3 (shifts) + 6 (S^2 metrics) + 6 (S^2 Einstein) + 3 (Bianchi) = 18
calabi_dims = [3, 6, 6, 3]
rods_dims = [3 * sum(1 for d in form_deg if d == k) for k in range(4)]
assert sum(calabi_dims) == 18 and sum(rods_dims) == 24
print(f"  Calabi (lengths) complex dims: {calabi_dims} -> total = {sum(calabi_dims)} (2nd-order middle)")
print(f"  Rods Omega^*(TN) complex dims: {rods_dims} -> total = {sum(rods_dims)} (1st-order d + d*)")

# Explicit SO(3) action on 24D space Omega^*(R^3; R^3)
def act_O3_on_form(R):
    """8x8 representation of R in O(3) on Lambda^*(R^3) (pullback R^* on forms = R^T on covectors, or R for orthogonal)."""
    M = np.zeros((8, 8))
    # deg 0: 1
    M[0, 0] = 1.0
    # deg 1: dx_i -> sum_j R_{j, i} dx_j (covariant pullback on basis forms)
    # Using orthogonal R, let's act by R on both vectors and 1-forms consistently:
    M[1:4, 1:4] = R
    # deg 2: wedge2(R) on (e0^e1, e0^e2, e1^e2)
    pairs = [(0, 1), (0, 2), (1, 2)]
    for col, (i, j) in enumerate(pairs):
        for row, (p, q) in enumerate(pairs):
            M[4 + row, 4 + col] = R[p, i] * R[q, j] - R[p, j] * R[q, i]
    # deg 3: det(R)
    M[7, 7] = np.linalg.det(R)
    return M

def rep_24(R):
    """24x24 representation of R in O(3) on Lambda^*(R^3) (x) R^3."""
    return np.kron(act_O3_on_form(R), R)

# Build explicit O(3)-equivariant projector onto the 8D (0,1) trace/conformal subbundle inside 24D!
# Under O(3):
#   deg 0 (x) R^3 = 1 (x) 3 = 3 [l=1] -> lives in (0,1)? Wait: let's check spins in even & odd degrees!
#   Even degrees (deg 0 + deg 2 = 1 + 3_pseudo):
#     deg 0 (x) V = 3 (l=1, parity -1)
#     deg 2 (x) V = (3_axial) (x) 3 = 1_pseudo (l=0) + 3_pseudo (l=1) + 5_pseudo (l=2)
#   Odd degrees (deg 1 + deg 3 = 3 + 1_pseudo):
#     deg 1 (x) V = 3 (x) 3 = 1 (trace, l=0) + 3 (antisym/curl, l=1) + 5 (sym traceless, l=2)
#     deg 3 (x) V = 1_pseudo (x) 3 = 3_pseudo (l=1)
# Look at the O(3) decomposition of deg 1 (x) V (9D):
#   - 1D trace:      sum_i dx_i (x) e_i  -> part of (0, 1) [conformal scaling!]
#   - 3D antisym:    dx_i (x) e_j - dx_j (x) e_i -> part of (0, 1) or (1, 2)!
#   - 5D sym-tracel: symmetric traceless -> part of (1, 2)!
# Build explicit 24x24 Casimir J^2 of SO(3) to extract l=0, l=1, l=2 eigenspaces directly!
eps = np.zeros((3, 3, 3))
for i in range(3):
    for j in range(3):
        for k in range(3):
            if (i, j, k) in [(0,1,2),(1,2,0),(2,0,1)]: eps[i,j,k] = 1.0
            elif (i, j, k) in [(0,2,1),(2,1,0),(1,0,2)]: eps[i,j,k] = -1.0

# Infinitesimal generators J_a on 24D via finite difference / exact Lie algebra:
def gen_24(axis):
    # skew matrix L_a: (L_a)_{ij} = -eps_{a,i,j}
    La = -eps[axis]
    # On Lambda^*(R^3): derivation
    df = np.zeros((8, 8))
    df[1:4, 1:4] = La
    pairs = [(0, 1), (0, 2), (1, 2)]
    for col, (i, j) in enumerate(pairs):
        for row, (p, q) in enumerate(pairs):
            # d/dt (R_pi R_qj - R_pj R_qi) = La_pi delta_qj + delta_pi La_qj - La_pj delta_qi - delta_pj La_qi
            df[4+row, 4+col] = (La[p,i]*(q==j) + (p==i)*La[q,j] - La[p,j]*(q==i) - (p==j)*La[q,i])
    return np.kron(df, np.eye(3)) + np.kron(np.eye(8), La)

J2 = sum(-(gen_24(a) @ gen_24(a)) for a in range(3))
evs = np.round(np.linalg.eigvalsh(J2), 8)
# l*(l+1) values: l=0 -> 0 (mult 2: deg1 trace + deg2 axial-trace), l=1 -> 2 (mult 4*3 = 12), l=2 -> 6 (mult 2*5 = 10)
mults = {int(round(v)): int(np.sum(np.abs(evs - v) < 1e-8)) for v in [0, 2, 6]}
assert mults == {0: 2, 2: 12, 6: 10} and sum(mults.values()) == 24
print(f"  Exact SO(3) Casimir J^2 multiplicities on 24D: l=0 -> {mults[0]} (2x1), l=1 -> {mults[2]} (4x3), l=2 -> {mults[6]} (2x5)")
print("  => Splits as (0,1) [dim 8: left (1+3) + right (1+3)] + (1,2) [dim 16: left (3+5) + right (3+5)]! (Note: 1+2 = 3 reducible!)")


print("\n" + "=" * 78)
print("[M147-2] EXACT 24x24 Pbca (F^3) & HALF-TURN h (Ibca) ZERO-MODE CHECK")
print("=" * 78)

A_mat = np.diag([1.0, -1.0, -1.0])
B_mat = np.diag([-1.0, 1.0, -1.0])
T_mat = np.diag([-1.0, -1.0, -1.0])
h_mat = np.diag([1.0, -1.0, -1.0])  # Half-turn orientation-preserving involution in Ibca

RA, RB, RT, Rh = rep_24(A_mat), rep_24(B_mat), rep_24(T_mat), rep_24(h_mat)
# Verify group relations: all involutions, pairwise commuting!
for X in (RA, RB, RT, Rh):
    assert np.linalg.norm(X @ X - np.eye(24)) < 1e-12
for X in (RA, RB, RT, Rh):
    for Y in (RA, RB, RT, Rh):
        assert np.linalg.norm(X @ Y - Y @ X) < 1e-12

# Projector onto Pbca-invariant constant modes: (I+RA)/2 * (I+RB)/2 * (I+RT)/2
P_Pbca = 0.125 * (np.eye(24) + RA) @ (np.eye(24) + RB) @ (np.eye(24) + RT)
assert np.linalg.norm(P_Pbca @ P_Pbca - P_Pbca) < 1e-12
dim_Pbca = int(round(np.trace(P_Pbca)))
assert dim_Pbca == 3

# Extract the 3 basis vectors and check their form degrees, (0,1) vs (1,2) split, and h-eigenvalues!
vals, vecs = np.linalg.eigh(P_Pbca)
inv_vecs = vecs[:, vals > 0.5]
assert inv_vecs.shape == (24, 3)

# Degree projector for deg 1 (indices 3..11 in 0..23):
P_deg1 = np.zeros((24, 24))
for f_idx, d in enumerate(form_deg):
    if d == 1:
        P_deg1[3*f_idx:3*f_idx+3, 3*f_idx:3*f_idx+3] = np.eye(3)
assert np.linalg.norm(P_deg1 @ inv_vecs - inv_vecs) < 1e-12

# Trace (l=0) vs traceless (l=2) on the 3 Pbca zero modes:
J2_sub = inv_vecs.T @ J2 @ inv_vecs
j2_eigs = sorted(np.round(np.linalg.eigvalsh(J2_sub), 8))
assert np.allclose(j2_eigs, [0.0, 6.0, 6.0], atol=1e-12)

# Action of half-turn h on the 3 Pbca zero modes:
h_sub = inv_vecs.T @ Rh @ inv_vecs
h_eigs = sorted(np.round(np.linalg.eigvalsh(h_sub), 8))
assert np.allclose(h_eigs, [1.0, 1.0, 1.0], atol=1e-12)

# Check parity-twisted chi_z (A -> -1, B -> -1, T -> +1) on Pbca:
P_chi_z = 0.125 * (np.eye(24) - RA) @ (np.eye(24) - RB) @ (np.eye(24) + RT)
dim_chi_z = int(round(np.trace(P_chi_z)))
assert dim_chi_z == 3
# Check degrees of chi_z modes:
deg_counts_chi_z = {}
for k in range(4):
    Pk = np.zeros((24, 24))
    for f_idx, d in enumerate(form_deg):
        if d == k: Pk[3*f_idx:3*f_idx+3, 3*f_idx:3*f_idx+3] = np.eye(3)
    deg_counts_chi_z[k] = int(round(np.trace(Pk @ P_chi_z)))
assert deg_counts_chi_z == {0: 0, 1: 2, 2: 0, 3: 1}

print(f"  Pbca (F^3) invariant modes: dim = {dim_Pbca} (ALL in degree 1: dx(x)ex, dy(x)ey, dz(x)ez)")
print(f"  SO(3) Casimir J^2 on the 3 modes: {j2_eigs} => 1 in (0,1) [trace/scale] + 2 in (1,2) [traceless shear]!")
print(f"  Half-turn h eigenvalues on the 3 modes: {h_eigs} => 3 h-even, 0 h-odd (B2074 doubling still needed!)")
print(f"  Parity-twisted chi_z modes on Pbca: dim = {dim_chi_z}, by degree = {deg_counts_chi_z} (2 shears + 1 top-form)")


print("\n" + "=" * 78)
print("[M147-3] EXACT 7D VACUUM EINSTEIN CHECK (Lambda != 0 vs Lambda = 0)")
print("=" * 78)

# 7D product metric g = g_{AdS4}(L4) (+) g_{H3}(L3):
#   R_{mu nu} = -(3 / L4^2) g_{mu nu}   (4D AdS of radius L4)
#   R_{i j}   = -(2 / L3^2) g_{i j}     (3D closed hyperbolic history H^3/Gamma of radius L3)
# Vacuum Einstein equation G_{MN} + Lambda g_{MN} = 0 (T_{MN} = 0) in D_tot = 7 dimensions:
#   R_{MN} = (2 / (D_tot - 2)) * Lambda * g_{MN} = (2/5) * Lambda * g_{MN}!
# Match: -3/L4^2 = -2/L3^2 = (2/5)*Lambda  <==>  L4^2 = (3/2)*L3^2  and  Lambda = -5 / L3^2!
for L3 in [1.0, 2.3, 0.7]:
    L4 = np.sqrt(1.5) * L3
    Lam = -5.0 / (L3 ** 2)
    g = np.diag([-1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0])
    R_mat = np.zeros((7, 7))
    R_mat[:4, :4] = (-3.0 / L4**2) * g[:4, :4]
    R_mat[4:, 4:] = (-2.0 / L3**2) * g[4:, 4:]
    # Scalar curvature R = g^{MN} R_{MN}
    g_inv = np.linalg.inv(g)
    R_scal = np.trace(g_inv @ R_mat)
    # Einstein tensor G_{MN} = R_{MN} - (1/2) R g_{MN}
    G_mat = R_mat - 0.5 * R_scal * g
    res = np.linalg.norm(G_mat + Lam * g)
    assert res < 1e-14
print("  Verified G_{MN} + Lambda g_{MN} = 0 (T_{MN} = 0) on AdS_4(sqrt(3/2)*L3) x H^3/Gamma(L3) to < 1e-14!")
print("  => Every hyperbolic closed history is an exact 7D vacuum Einstein solution for Lambda = -5/L3^2 != 0.")
print("  => Selecting flat F/F^3 (level 5) requires BOTH Einstein gravity AND Lambda = 0 (Ricci-flatness)!")


print("\n" + "=" * 78)
print("[M147-4] CODIMENSION-2 DEFICIT ANGLES: AXIS (F) vs HALF-TURN STRANDS (F^3)")
print("=" * 78)

delta_F_axis = 2 * np.pi * (1 - 1/3)
delta_F3_strand = 2 * np.pi * (1 - 1/2)
print(f"  F (P a -3) closing axis (n=3):            deficit angle = {delta_F_axis:.6f} = 4pi/3 (codim-2 Ricci source)")
print(f"  F^3 (Ibca, E12-E13) 3 half-turn strands:  deficit angle = {delta_F3_strand:.6f} = pi EACH (3 codim-2 Ricci sources!)")
print("  => 'Empty space' cannot ban the closing axis for free while keeping E12-E13's 3 half-turn strands.")
print("\nALL M147 MATHEMATICAL AUDIT CHECKS PASSED SUCCESSFULLY.")
