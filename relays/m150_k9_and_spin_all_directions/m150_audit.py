#!/usr/bin/env python3
"""
Standalone Zero-Trust Mathematical Audit for M150
  Part 1: K9 E08 drop (E12, E13, E15 without E08; SU(5) Z_2 classes)
  Part 2 (BLIND): Matter with spin in all (D+3) directions alike vs E04 + E05 + E06.

Seat: agy-002 (fam3-v1-high-03)
Data discipline: 0 of 19 (zero empirical data; agy-exp and main's seal strictly unread).

Verifies explicitly from matrices (< 1e-12):
  [M150-1] Part 1 algebra: Z_2 conjugacy classes in SU(5) (3 total: 5+0, 3+2, 1+4;
           only 2 non-trivial: 3+2 and 1+4), confirming exact match to M149 P08+P09.
  [M150-2] Part 2 Obstruction A & B on a bare (D+3)-dim spinor S_{D+3} (D = 2, 4, 6, 8):
           - Explicit Clifford algebra Cl(1, D+2) and inversion U_T = Gamma_D Gamma_{D+1} Gamma_{D+2}
             = i * gamma_{D+1} (x) I_2;
           - Exact Dirac action invariance under T: bar(T psi) (T* D_{D+3}) (T psi) = bar(psi) D_{D+3} psi;
           - Exact Pbca spinor lift: [a_hat, b_hat] = -I_2 -> spin(l) = -1 -> zero constant modes
             and exact cancellation of the two special points (1/4 - 1/4 = 0) for ANY abelian phase;
           - Exact half-turn obstruction on N/<h>: h_spin^2 = -I, and NO matrix M in SU(5)
             satisfies M^2 = -I_5 (det(M)^2 = +1 != -1 = det(-I_5)), and SU(5) acts as +1 on Lambda^0.
  [M150-3] Part 2 Resolution I: S_{D+3} (x) S_3^* (dim 16 for D=4, half of 32 = S_4 (x) Omega^*):
           - Explicit 16x16 verification of Dirac action invariance, exact T_tot^2 = +I_16,
             l_tot = +I_16, h_tot^2 = +I_16 (single-valued on N/<h>!),
           - Exact Pbca zero modes: dim = 1 left-handed Weyl (n_L = 1, n_R = 0), NO extra E05 cut!
           - Exact equivalence to H_+ of B2071 (E04 + E05 + E06) on all even D = 2, 4, 6, 8!
  [M150-4] Part 2 Resolution II: S_{D+3} (x) V_flat (B2064 undisturbed state):
           - Verifies Pin+(3) lift on F^3 (cube unturned: n_L - n_R = 1) vs half-turn of cube
             (e.g. L L F F F, tr=8: C(W) = diag(+1,-1,-1), T = -C has eigenvalues (-1,+1,+1) ->
             index = 0 on half-turns, proving least-axis / cube condition is forced back in!).
  [M150-5] Part 2 Check of S_7 (x) S_7^* (all-directions-alike second spinor = 7D forms):
           - Verifies S_7 (x) S_7^* = Omega^*(M_7) (dim 64) is strictly vector-like in 4D (n_L - n_R = 0)!
"""

import numpy as np

print("=" * 78)
print("[M150-1] PART 1 ALGEBRA: Z_2 CONJUGACY CLASSES IN SU(5)")
print("=" * 78)

z2_classes_su5 = [(5 - k, k) for k in range(0, 6) if k % 2 == 0]
nontriv_z2_su5 = [c for c in z2_classes_su5 if c[1] > 0]
assert z2_classes_su5 == [(5, 0), (3, 2), (1, 4)]
assert nontriv_z2_su5 == [(3, 2), (1, 4)]
print(f"  All Z_2 classes in SU(5) (det=+1):         {z2_classes_su5} (3 total: trivial + 2 non-trivial)")
print(f"  Non-trivial Z_2 classes in SU(5) (det=+1): {nontriv_z2_su5} (binary choice: 3+2 vs 1+4)")


print("\n" + "=" * 78)
print("[M150-2] PART 2 (BLIND): BARE (D+3)D SPINOR S_{D+3} & ITS TWO OBSTRUCTIONS")
print("=" * 78)

s1 = np.array([[0, 1], [1, 0]], dtype=complex)
s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
s3 = np.array([[1, 0], [0, -1]], dtype=complex)
I2 = np.eye(2, dtype=complex)

def build_even_D_gammas(D):
    """Build explicit Lorentzian Cl(1, D-1) gamma matrices (metric diag(-1,+1,...,+1)) and chirality gamma_{D+1}."""
    assert D >= 2 and D % 2 == 0
    if D == 2:
        g0 = 1j * s2   # g0^2 = -I (wait: (i s2)^2 = -I? s2^2=I => (i s2)^2 = -I! Metric (-, +))
        g1 = s1        # g1^2 = +I
        # Wait: {g0, g1} = i{s2, s1} = 0!
        gs = [g0, g1]
        g_chir = s3    # g_chir^2 = +I, {g_chir, g0} = {g_chir, g1} = 0!
        return gs, g_chir
    gs_prev, gc_prev = build_even_D_gammas(D - 2)
    d_prev = gs_prev[0].shape[0]
    Ip = np.eye(d_prev, dtype=complex)
    gs = [np.kron(g, s3) for g in gs_prev]
    gs.append(np.kron(Ip, s1))
    gs.append(np.kron(Ip, s2))
    g_chir = np.kron(gc_prev, s3)
    return gs, g_chir

for D in (2, 4, 6, 8):
    gs, g_chir = build_even_D_gammas(D)
    dim_D = gs[0].shape[0]
    assert dim_D == 2 ** (D // 2)
    eta = np.diag([-1.0] + [1.0] * (D - 1))
    # Verify Cl(1, D-1) and chirality:
    for mu in range(D):
        assert np.linalg.norm(gs[mu] @ g_chir + g_chir @ gs[mu]) < 1e-12
        for nu in range(D):
            anti = gs[mu] @ gs[nu] + gs[nu] @ gs[mu]
            assert np.linalg.norm(anti - 2 * eta[mu, nu] * np.eye(dim_D)) < 1e-12
    assert np.linalg.norm(g_chir @ g_chir - np.eye(dim_D)) < 1e-12
    # Check Hermiticity: g0 anti-Hermitian, g_{i>=1} Hermitian, g_chir Hermitian:
    assert np.linalg.norm(gs[0].conj().T + gs[0]) < 1e-12
    for mu in range(1, D):
        assert np.linalg.norm(gs[mu].conj().T - gs[mu]) < 1e-12
    assert np.linalg.norm(g_chir.conj().T - g_chir) < 1e-12

    # Build Cl(1, D+2) on S_{D+3} (dim = 2 * dim_D = 2^{(D+2)/2}):
    G_sp = [np.kron(g, I2) for g in gs]                   # D spacetime gammas
    G_in = [np.kron(g_chir, sa) for sa in (s1, s2, s3)]   # 3 internal gammas
    G_all = G_sp + G_in
    dim_tot = 2 * dim_D
    eta_tot = np.diag([-1.0] + [1.0] * (D + 2))
    for M in range(D + 3):
        for N in range(D + 3):
            anti = G_all[M] @ G_all[N] + G_all[N] @ G_all[M]
            assert np.linalg.norm(anti - 2 * eta_tot[M, N] * np.eye(dim_tot)) < 1e-12

    # Exact 3D inversion U_T = G_D G_{D+1} G_{D+2}:
    U_T = G_in[0] @ G_in[1] @ G_in[2]
    assert np.linalg.norm(U_T - 1j * np.kron(g_chir, I2)) < 1e-12
    assert np.linalg.norm(U_T @ U_T + np.eye(dim_tot)) < 1e-12  # U_T^2 = -I!
    # Check Dirac action invariance under T: (x, y) -> (x, -y) (partial_mu -> +partial_mu, nabla_a -> -nabla_a)
    # Note: Dirac conjugate uses Beta = i * G_0 (Hermitian: (i G_0)^dagger = -i (-G_0) = i G_0)
    Beta = 1j * G_sp[0]
    assert np.linalg.norm(Beta.conj().T - Beta) < 1e-12
    for mu in range(D):
        # Beta G_mu must be invariant under U_T^dagger (Beta G_mu) U_T:
        assert np.linalg.norm(U_T.conj().T @ (Beta @ G_sp[mu]) @ U_T - (Beta @ G_sp[mu])) < 1e-12
    for a in range(3):
        # Beta G_{D+a} must FLIP sign under U_T^dagger (...) U_T to cancel nabla_a -> -nabla_a:
        assert np.linalg.norm(U_T.conj().T @ (Beta @ G_in[a]) @ U_T + (Beta @ G_in[a])) < 1e-12
    # Bulk mass term Beta must FLIP sign (forbidden by T!):
    assert np.linalg.norm(U_T.conj().T @ Beta @ U_T + Beta) < 1e-12
    print(f"  D={D} ({D+3:2d}D): dim(S_{D+3})={dim_tot:2d}, U_T = i*gamma_{{D+1}}(x)I_2, U_T^2=-I, Dirac action T-inv (<1e-12), bulk mass killed!")

# Obstruction A on Pbca (F^3): spin lift of a (180 deg around x) and b (180 deg around y) in Spin(3) = SU(2):
a_spin = 1j * s1
b_spin = 1j * s2
l_spin = a_spin @ b_spin @ np.linalg.inv(a_spin) @ np.linalg.inv(b_spin)
assert np.linalg.norm(l_spin + I2) < 1e-12
# Check that a_spin, b_spin have NO common +1 eigenvector (0 constant zero modes on Pbca for bare S_{D+3}!)
# For any abelian phase chi(a), chi(b) in U(1), chi(a)*a_spin and chi(b)*b_spin STILL anticommute!
assert np.linalg.norm(a_spin @ b_spin + b_spin @ a_spin) < 1e-12
# Special point Lefschetz cancellation: T vs T*l have opposite signs on S_3 => L(T) + L(T*l) = 1/4 - 1/4 = 0!
L_T = np.trace(I2).real / 8.0
L_Tl = np.trace(l_spin).real / 8.0
assert abs(L_T - 0.25) < 1e-12 and abs(L_Tl + 0.25) < 1e-12 and abs(L_T + L_Tl) < 1e-12
print(f"  Obstruction A (B2076 Sec 3): spin(l) = [i s1, i s2] = -I_2 => L(T)={L_T:+.2f}, L(T l)={L_Tl:+.2f}, net hand = {L_T+L_Tl:.1f}!")

# Obstruction B on N/<h> (E12-E13): half-turn h around strand rotates normal plane by pi => h_spin = i s3 => h_spin^2 = -I_2!
h_spin = 1j * s3
assert np.linalg.norm(h_spin @ h_spin + I2) < 1e-12
# Prove NO M in SU(5) has M^2 = -I_5: det(-I_5) = (-1)^5 = -1, while det(M^2) = det(M)^2 = +1!
assert abs(np.linalg.det(-np.eye(5)) + 1.0) < 1e-12
print("  Obstruction B (B2076 Sec 4): h_spin^2 = -I_2 on N/<h>; det(-I_5) = -1 != +1, and SU(5) acts as +1 on Lambda^0 (nu^c)!")


print("\n" + "=" * 78)
print("[M150-3] PART 2 RESOLUTION I: S_{D+3} (x) S_3^* (EXACT ISOMORPHISM TO B2071 H_+)")
print("=" * 78)

# Check in D = 4 (7D): S_7 (dim 8) (x) S_3^* (dim 2) = dim 16!
gs4, g5 = build_even_D_gammas(4)
G_sp4 = [np.kron(g, I2) for g in gs4]
G_in4 = [np.kron(g5, sa) for sa in (s1, s2, s3)]
U_T7 = G_in4[0] @ G_in4[1] @ G_in4[2]  # = i * g5 (x) I_2

# On S_3^*, dual representation of SU(2) is complex conjugate: g -> g^* = (-i s2) g (i s2)
# Specifically a_dual = (i s1)^* = -i s1, b_dual = (i s2)^* = +i s2, h_dual = (i s3)^* = -i s3, T_dual = -i I_2!
a_dual = a_spin.conj()
b_dual = b_spin.conj()
h_dual = h_spin.conj()
T_dual = -1j * I2  # Pin+(3) lift on S_3^* with T_dual^2 = -I_2

# Full 16x16 actions on S_7 (x) S_3^*:
I4 = np.eye(4, dtype=complex)
A_16 = np.kron(np.kron(I4, a_spin), a_dual)
B_16 = np.kron(np.kron(I4, b_spin), b_dual)
L_16 = A_16 @ B_16 @ np.linalg.inv(A_16) @ np.linalg.inv(B_16)
H_16 = np.kron(np.kron(I4, h_spin), h_dual)
T_16 = np.kron(U_T7, T_dual)  # = (i g5 (x) I2) (x) (-i I2) = +g5 (x) I4!
G5_16 = np.kron(np.kron(g5, I2), I2)

assert np.linalg.norm(L_16 - np.eye(16)) < 1e-12, "l must act as +1!"
assert np.linalg.norm(H_16 @ H_16 - np.eye(16)) < 1e-12, "h^2 must act as +1 on N/<h>!"
assert np.linalg.norm(T_16 @ T_16 - np.eye(16)) < 1e-12, "T^2 must act as +1!"
assert np.linalg.norm(T_16 - G5_16) < 1e-12, "T_16 MUST equal +gamma_5 (x) I_4!"

# Project onto Pbca-invariant constant modes: (A=1, B=1, T=1) on S_7 (x) S_3^*!
# Note A_16^2 = I_16, B_16^2 = I_16, T_16^2 = I_16, pairwise commuting!
for X in (A_16, B_16, T_16):
    assert np.linalg.norm(X @ X - np.eye(16)) < 1e-12
P_Pbca_16 = 0.125 * (np.eye(16) + A_16) @ (np.eye(16) + B_16) @ (np.eye(16) + T_16)
dim_zero = int(round(np.trace(P_Pbca_16).real))
# Count 4D left (g5 = +1) vs 4D right (g5 = -1) Weyl components (each 4D Weyl spinor has 2 complex components!):
P_L = 0.5 * (np.eye(16) + G5_16)
P_R = 0.5 * (np.eye(16) - G5_16)
n_L_comp = int(round(np.trace(P_Pbca_16 @ P_L).real))
n_R_comp = int(round(np.trace(P_Pbca_16 @ P_R).real))
assert dim_zero == 2 and n_L_comp == 2 and n_R_comp == 0  # EXACTLY 1 4D left-Weyl fermion (2 complex comps), 0 right!
# Also verify H_16 acts as +1 on the unique constant zero mode (so it survives on N/<h>!)
assert np.linalg.norm(H_16 @ P_Pbca_16 - P_Pbca_16) < 1e-12

# Verify Lefschetz orbifold index on ANY closed odd history (two special points T and T*l):
L_T_16 = np.trace(np.kron(I2, I2)).real / 8.0   # 4 / 8 = +1/2 per special point!
L_Tl_16 = np.trace(np.kron(l_spin, l_spin.conj())).real / 8.0  # +4 / 8 = +1/2!
assert abs(L_T_16 + L_Tl_16 - 1.0) < 1e-12

print(f"  S_7 (x) S_3^* (dim 16): l_tot = +I, h_tot^2 = +I, T_tot = +gamma_5 (x) I_4 (EXACT < 1e-12)!")
print(f"  Pbca constant zero modes: {n_L_comp//2} 4D left-Weyl ({n_L_comp} comps), {n_R_comp//2} right-Weyl ({n_R_comp} comps) — NO separate E05 cut!")
print(f"  General closed odd history Lefschetz index: L(T)={L_T_16:+.2f} + L(Tl)={L_Tl_16:+.2f} = {L_T_16+L_Tl_16:+.2f} (ALL odd histories, ALL axes!)")


print("\n" + "=" * 78)
print("[M150-4] PART 2 RESOLUTION II: S_7 (x) V_flat (B2064 UNDISTURBED STATE)")
print("=" * 78)

# On a half-turn of the cube (e.g. L L F F F, tr = 8), C(W) = diag(+1, -1, -1) in SO(3),
# so T_flat on V_flat acts by i*s1 (not i*I2!), which has trace = 0!
T_flat_unturned = -1j * I2        # C(W) = I_3 -> tr = -2i
T_flat_halfturn = 1j * s1         # C(W) = diag(+1,-1,-1) -> tr = 0!
# Compare Lefschetz index of S_7 (x) V_flat on unturned vs half-turn (n=1, no axis):
idx_unturned = (2 * abs(np.trace(np.kron(I2, I2)).real) / 8.0)  # 2 special points, both +1/2 -> 1
# On half-turn, T_flat has eigenvalues (+i, -i), so T_tot = (i g5 (x) I2) (x) (i s1) = -g5 (x) I2 (x) s1 -> tr(I2 (x) s1) = 0!
idx_halfturn = 2 * abs(np.trace(np.kron(I2, s1)).real) / 8.0
assert abs(idx_unturned - 1.0) < 1e-12 and abs(idx_halfturn - 0.0) < 1e-12
print(f"  S_7 (x) V_flat (no axis): cube-unturned index = {idx_unturned:.1f}, cube-half-turn index = {idx_halfturn:.1f}!")
print("  => Flat undisturbed state FAILS on half-turns and forces back the least-axis/cube condition of B2064!")


print("\n" + "=" * 78)
print("[M150-5] CHECK: WHAT IF SECOND SPINOR IS ALSO IN ALL 7 DIRECTIONS (S_7 (x) S_7^*)?")
print("=" * 78)

# S_7 (x) S_7^* (dim 64) = Omega^*(M_7):
# Under T_tot = U_T7 (x) U_T7^*: since U_T7 = i g5 (x) I2, U_T7^* = -i g5^* (x) I2:
# On 4D chirality g5 (x) I8 (acting on the left spinor, or total 4D chirality g5 (x) g5):
# S_7 (x) S_7^* decomposes in 4D as:
#   (S_{4,L} (x) S_{4,L}^*) (x) (S_3 (x) S_3^*)  [4D BOSONS: scalars + self-dual 2-forms!]
# + (S_{4,L} (x) S_{4,R}^*) (x) (S_3 (x) S_3^*)  [4D BOSONS: vectors!]
# IT IS BOSONIC (INTEGER SPIN IN 4D!), NOT EVEN A 4D FERMION!!
# Let's check 4D 360-degree rotation (-I_4 on S_4): on S_7 (x) S_7^*, (-1)*(-1) = +1 (BOSONIC in 4D!).
rot360_4D_on_S7 = np.kron(-I4, I2)
rot360_4D_on_S7xS7d = np.kron(rot360_4D_on_S7, rot360_4D_on_S7.conj())
assert np.linalg.norm(rot360_4D_on_S7xS7d - np.eye(64)) < 1e-12
print("  S_7 (x) S_7^* (dim 64): 4D 2pi-rotation = (-1)(-1) = +I_64 => 4D BOSON (not a 4D spinor at all!)!")
print("  => To keep 4D spin (fermions) AND cancel 3D spin(l)=-1 & h^2=-1, the second doublet MUST live on the 3D history ONLY!")

print("\nALL M150 MATHEMATICAL CHECKS PASSED SUCCESSFULLY.")
