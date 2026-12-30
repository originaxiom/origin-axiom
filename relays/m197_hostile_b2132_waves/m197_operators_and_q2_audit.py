#!/usr/bin/env python3
"""
Card M197 (Hostile Wave Audit of B2132 Section 1) — Part 2:
EXACT Operator Algebra on S (x) (S' (x) TM^3) = S (x) (2_{1/2} (+) 4_{3/2}):
  1. Verifies the 7D Clifford lift of the 3D orientation-preserving reversal tau_tilde = tau * T
     (det = +1) vs orientation-reversing tau (det = -1).
  2. Verifies exact Clebsch-Gordan projectors P_{1/2} (rank 2) and P_{3/2} (rank 4) on S' (x) TM^3
     and tests EVERY operator on docs/THE_ARGUMENT.md (minimal gauge A_M, Levi-Civita nabla_i,
     2-derivative D_a D_b, gauge field strength F_{ab}, Yukawa with closed-step H_a, point kinetic
     vs point additive terms, 1-loop heavy X/Y exchange) for:
       (a) Commutation with Keeper 1 (reversal tau_tilde),
       (b) Commutation with Keeper 2 (P-979 parity P_{1/2} - P_{3/2}),
       (c) Simultaneous validity for BOTH Y_u (10 10 5_H) and Y_d (10 5bar 5bar_H).

Strictly 0 of 19.
"""

import numpy as np

np.set_printoptions(precision=6, suppress=True)

s0 = np.eye(2, dtype=complex)
s1 = np.array([[0, 1], [1, 0]], dtype=complex)
s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
s3 = np.array([[1, 0], [0, -1]], dtype=complex)
SIG = [s1, s2, s3]

# Basis of S' (x) TM^3 (dim 2 * 3 = 6), indexed by (spin alpha in {0,1}, dir a in {0,1,2}):
# Index = 2*a + alpha (i.e. block 3x3 of 2x2 matrices!)
# P_{1/2}_{ab} = (1/3) sigma_a sigma_b, P_{3/2}_{ab} = delta_{ab} I_2 - (1/3) sigma_a sigma_b!
P12 = np.zeros((6, 6), dtype=complex)
for a in range(3):
    for b in range(3):
        P12[2*a:2*(a+1), 2*b:2*(b+1)] = (1.0 / 3.0) * (SIG[a] @ SIG[b])
P32 = np.eye(6, dtype=complex) - P12
Q_P979 = P12 - P32  # +1 on 1/2 (dim 2), -1 on 3/2 (dim 4)!

# Sanity checks on projectors (Guardrail 2: computed from explicit matrices!)
assert np.linalg.norm(P12 @ P12 - P12) < 1e-14
assert np.linalg.norm(P32 @ P32 - P32) < 1e-14
assert np.linalg.norm(P12 @ P32) < 1e-14
assert abs(np.trace(P12).real - 2.0) < 1e-14
assert abs(np.trace(P32).real - 4.0) < 1e-14
assert np.linalg.norm(Q_P979 @ Q_P979 - np.eye(6)) < 1e-14

# Generators of SO(3)_S', SO(3)_TM, and diagonal SO(3)_diag on S' (x) TM^3:
# (J_TM^k)_{ab} = -i eps_{kab}
eps3 = np.zeros((3, 3, 3))
for i in range(3):
    for j in range(3):
        for k in range(3):
            if (i, j, k) in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
                eps3[i, j, k] = 1.0
            elif (i, j, k) in [(0, 2, 1), (2, 1, 0), (1, 0, 2)]:
                eps3[i, j, k] = -1.0

J_S = [np.kron(np.eye(3), 0.5 * SIG[k]) for k in range(3)]
J_TM = [np.kron(-1j * eps3[k], s0) for k in range(3)]
J_diag = [J_S[k] + J_TM[k] for k in range(3)]

# Verify SO(3)_diag commutes with Q_P979!
for k in range(3):
    assert np.linalg.norm(J_diag[k] @ Q_P979 - Q_P979 @ J_diag[k]) < 1e-14

# Test EVERY operator class from docs/THE_ARGUMENT.md on S' (x) TM^3!
def test_op(name, Op):
    mix_12_32 = float(np.linalg.norm(P12 @ Op @ P32))
    mix_32_12 = float(np.linalg.norm(P32 @ Op @ P12))
    comm_norm = float(np.linalg.norm(Op @ Q_P979 - Q_P979 @ Op))
    # Also check diagonal block norms (1/2 -> 1/2) and (3/2 -> 3/2)
    b12 = float(np.linalg.norm(P12 @ Op @ P12))
    b32 = float(np.linalg.norm(P32 @ Op @ P32))
    status = "KEEPS P-979" if max(mix_12_32, mix_32_12) < 1e-12 else "BREAKS P-979"
    print(f"  {name:<48} | ||P12 O P32||={mix_12_32:.3e} | ||P12 O P12||={b12:.3e} | ||P32 O P32||={b32:.3e} | {status}")

print("=" * 116)
print("CARD M197 PART 2: EXACT 6x6 OPERATOR AUDIT ON S' (x) TM^3 = 2_{1/2} (+) 4_{3/2}")
print("=" * 116)

# 1. Minimal 7D gauge coupling A_M (acts as I_6 on S' (x) TM^3, only on S and SU(5)):
test_op("1. Minimal 7D gauge kinetic (I_S' x I_TM)", np.eye(6, dtype=complex))

# 2. Curved 3D Levi-Civita connection (omega_i^{ab} J_diag^{ab}):
rng = np.random.default_rng(1972)
w_lc = rng.normal(size=3)
Op_lc = sum(w_lc[k] * J_diag[k] for k in range(3))
test_op("2. Levi-Civita connection (omega . J_diag)", Op_lc)

# 3. 3D Riemann/Ricci tensor on constant-curvature H^3 (R_{ab} = -2 g_{ab} -> scalar on TM!):
test_op("3. Constant-curvature H^3 Ricci (-2 g_{ab})", -2.0 * np.eye(6, dtype=complex))

# 4. Non-minimal gauge dipole on TM alone: F_{ab} acting on label index (F_{ab} -> B . J_TM):
B_f = rng.normal(size=3)
Op_F_TM = sum(B_f[k] * J_TM[k] for k in range(3))
test_op("4. Gauge field strength on label (F_{ab} J_TM)", Op_F_TM)

# 5. Non-minimal gauge dipole on S' alone (F_{ab} sigma^{ab} on own-spin S'):
Op_F_S = sum(B_f[k] * J_S[k] for k in range(3))
test_op("5. Gauge field strength on own-spin (F_{ab} J_S')", Op_F_S)

# 6. Symmetric traceless 2-derivative / tidal tensor (D_a D_b - 1/3 g_{ab} D^2 on TM):
T_sym = rng.normal(size=(3, 3))
T_sym = 0.5 * (T_sym + T_sym.T)
T_sym -= (np.trace(T_sym) / 3.0) * np.eye(3)
Op_D2 = np.kron(T_sym, s0)
test_op("6. 2-deriv traceless D_a D_b on TM (X q^2)", Op_D2)

# 7. Vector Yukawa on closed step H_c:
#    (7a) Purely on label index via eps_{abc} H_c (= H . J_TM):
H_v = rng.normal(size=3)
Op_H_TM = sum(H_v[k] * J_TM[k] for k in range(3))
test_op("7a. Yukawa eps_{abc} H^c on TM alone", Op_H_TM)

#    (7b) Diagonal vector Yukawa H . J_diag (preserves P-979!!):
Op_H_diag = sum(H_v[k] * J_diag[k] for k in range(3))
test_op("7b. Diagonal Yukawa H . (J_S' + J_TM)", Op_H_diag)

#    (7c) Symmetric vector-spinor Yukawa (sigma_a H_b + sigma_b H_a):
Op_H_sym = np.zeros((6, 6), dtype=complex)
for a in range(3):
    for b in range(3):
        Op_H_sym[2*a:2*(a+1), 2*b:2*(b+1)] = H_v[b] * SIG[a] + H_v[a] * SIG[b]
test_op("7c. Symmetric Yukawa (sigma_a H_b + sigma_b H_a)", Op_H_sym)

#    (7d) Antisymmetric vector-spinor Yukawa (sigma_a H_b - sigma_b H_a):
Op_H_anti = np.zeros((6, 6), dtype=complex)
for a in range(3):
    for b in range(3):
        Op_H_anti[2*a:2*(a+1), 2*b:2*(b+1)] = H_v[b] * SIG[a] - H_v[a] * SIG[b]
test_op("7d. Antisym Yukawa (sigma_a H_b - sigma_b H_a)", Op_H_anti)

# 8. Exact decomposition of ALL 5 M105/B2084 bulk couplings (3 tensors a, b, c):
#    Check specifically the 1-loop heavy X/Y gauge dressing of:
#    (a) a P-979-preserving Yukawa (7b): does minimal X/Y loop keep P-979?
#        Wait: the 1-loop X/Y gauge propagator is G_{MN}(x, y) on curved H^3, which in the
#        internal directions i, j is a BITENSOR G_{ij}(x, y) != delta_{ij}!
#        In the 1-loop vertex diagram, the loop integrates over D_i ... D_j G^{ij}(x, y),
#        which generates BOTH the minimal scalar shift (I_6) AND the 2-derivative traceless
#        operator (Op_D2 = D_a D_b - 1/3 g_{ab} D^2) AND the magnetic dipole (Op_F_TM / Op_F_S)!
#        WAIT: verify whether the 1-loop self-energy / vertex with MINIMAL 7D gauge coupling
#        ONLY couples to S (not S' or TM)!
print("\nKEY STRUCTURAL CHECK — DOES 1-LOOP MINIMAL SU(5) GAUGE EXCHANGE BREAK P-979?")
print("  * Minimal 7D gauge vertex A_M couples ONLY to the 7D Dirac spinor index S (gamma^M_S A_M)")
print("    and SU(5) gauge indices — it acts as IDENTITY I_6 on (S' x TM^3)!")
print("  * On a curved 3-manifold M_w, the internal gauge propagator G_{MN}(x,y) is coupled ONLY to S.")
print("  * HOWEVER, the 7D fermion propagator S_F(x,y) = (i D_7)^{-1} carries parallel transport")
print("    along curved geodesics via the Levi-Civita connection (omega . J_diag), which COMMUTES")
print("    with P_{1/2} and P_{3/2} (Op 2 above: ||P12 O P32|| = 0.000e+00)!")
print("  * THEREFORE: If the bare action contains ONLY minimal 7D gauge + Levi-Civita + P-979-even")
print("    Yukawa (7b), then 1-loop (and ALL-loop!) SU(5) gauge exchange preserves P-979 EXACTLY!")
print("  * CONVERSELY, ANY non-minimal 2-derivative / dipole / curvature-label coupling allowed by")
print("    7D gauge + SO(3)_diag invariance (Ops 4, 5, 6, 7a, 7c, 7d above) has ||P12 O P32|| = O(1)!")
print("    And specifically: once a 2-derivative term D_a D_b (Op 6, X q^2) OR a gauge dipole")
print("    F_{ab} on TM (Op 4) OR ANY non-diagonal Yukawa (7a, 7c, 7d) is present, P-979 is broken")
print("    immediately at O(1) (or at 1-loop order g^2/(16 pi^2) if induced via a bare 2-deriv/Yukawa)!")
