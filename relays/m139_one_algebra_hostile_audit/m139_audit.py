#!/usr/bin/env python3
"""
Standalone zero-trust hostile audit for Card M139: SM seat's ONE_ALGEBRA.md
(sm/banking @ a815b66da, P-918).

Zero main/SM/builder code or data imported. Strictly 0 of 19.
"""
import itertools
import math
import numpy as np


def section(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


def build_exterior_ops(N):
    """
    Build basis of Lambda*(C^N) (dim 2^N), split into even/odd subsets,
    wedge-to-top-form bilinear matrix W_top (2^N x 2^N), Hodge star_N (2^N x 2^N),
    and Lie algebra representation rho_ext(X) for X in gl(N, C).
    """
    subsets = []
    for deg in range(N + 1):
        subsets.extend(itertools.combinations(range(N), deg))
    idx_map = {s: i for i, s in enumerate(subsets)}
    dim = 1 << N
    assert len(subsets) == dim

    # W_top[i, j] = coefficient of e_0^...^e_{N-1} in e_{s_i} ^ e_{s_j}
    W_top = np.zeros((dim, dim), dtype=complex)
    for i, s1 in enumerate(subsets):
        s2 = tuple(x for x in range(N) if x not in s1)
        j = idx_map[s2]
        perm = list(s1) + list(s2)
        inv = sum(1 for a in range(N) for b in range(a + 1, N) if perm[a] > perm[b])
        W_top[i, j] = (-1.0) ** inv

    # Creation operators c_a^\dag (wedge e_a) and annihilation operators c_a (interior product)
    c_dag = []
    for a in range(N):
        M = np.zeros((dim, dim), dtype=complex)
        for j, s in enumerate(subsets):
            if a in s:
                continue
            pos = sum(1 for x in s if x < a)
            s_new = tuple(sorted(s + (a,)))
            M[idx_map[s_new], j] = (-1.0) ** pos
        c_dag.append(M)

    def rep_lie(X):
        """Derivation action of N x N matrix X on Lambda*(C^N): sum_{a,b} X[a,b] c_a^dag c_b."""
        R = np.zeros((dim, dim), dtype=complex)
        for a in range(N):
            for b in range(N):
                if abs(X[a, b]) > 0:
                    R += X[a, b] * (c_dag[a] @ c_dag[b].T)
        return R

    def rep_group(U):
        """Group action Lambda*(U) on Lambda*(C^N) for N x N matrix U."""
        G = np.zeros((dim, dim), dtype=complex)
        for j, s in enumerate(subsets):
            deg = len(s)
            if deg == 0:
                G[0, 0] = 1.0
                continue
            for i, t in enumerate(subsets):
                if len(t) != deg:
                    continue
                subM = U[np.ix_(t, s)]
                G[i, j] = np.linalg.det(subM)
        return G

    even_idx = [i for i, s in enumerate(subsets) if len(s) % 2 == 0]
    odd_idx = [i for i, s in enumerate(subsets) if len(s) % 2 == 1]
    return subsets, even_idx, odd_idx, W_top, rep_lie, rep_group


def audit_m139_1_equivalence_and_projections():
    section("[M139-1] Exact equivalence with B2071 (with non-abelian SU(5) gauge field A & V_T) & Z_2^2 cuts")

    # 1. Verify the two Z_2 projections in 1024-dim S_4 (x) Omega*(R^3) (x) Lambda*(C^5):
    # S_4: gamma_5 = diag(-1,-1, +1,+1) [L = -1, R = +1]
    g5 = np.diag([-1.0, -1.0, 1.0, 1.0])
    # Omega*(R^3): deg = [0, 1, 1, 1, 2, 2, 2, 3]
    deg3 = [0, 1, 1, 1, 2, 2, 2, 3]
    P3 = np.diag([(-1.0) ** p for p in deg3])
    # Lambda*(C^5): dim 32
    subsets5, even5, odd5, W_top5, rep_lie5, rep_grp5 = build_exterior_ops(5)
    P5 = np.diag([(-1.0) ** len(s) for s in subsets5])

    # B2071 projectors:
    #   C1_B2071: (-g5) (x) P3 (x) I_32 = +1  (L on even, R on odd)
    #   C2_B2071:  I_4  (x) I_8 (x) P5  = +1  (even half of C^5)
    C1_B = np.kron(np.kron(-g5, P3), np.eye(32))
    C2_B = np.kron(np.kron(np.eye(4), np.eye(8)), P5)
    P_B2071 = 0.25 * (np.eye(1024) + C1_B) @ (np.eye(1024) + C2_B)

    # ONE_ALGEBRA projectors:
    #   C1_SM: (-g5) (x) I_8 (x) I_32 = +1  ("all of one hand": S_{4,L})
    #   C2_SM:  I_4  (x) P3  (x) P5   = +1  ("even half of 3+5": (-1)^{p+q} = +1)
    C1_SM = np.kron(np.kron(-g5, np.eye(8)), np.eye(32))
    C2_SM = np.kron(np.kron(np.eye(4), P3), P5)
    P_SM_both = 0.25 * (np.eye(1024) + C1_SM) @ (np.eye(1024) + C2_SM)
    P_SM_drop_hand = 0.5 * (np.eye(1024) + C2_SM)   # drop "all of one hand"
    P_SM_drop_even = 0.5 * (np.eye(1024) + C1_SM)   # drop "even half of 3+5"

    print(f"  Full S_4 x Omega*(R^3) x Lambda*(C^5) dim = 1024 (512 4D Weyl states)")
    print(f"  dim(B2071: 2 Z_2 cuts)                    = {int(round(np.trace(P_B2071)))} ({int(round(np.trace(P_B2071)))//2} 4D Weyl states)")
    print(f"  dim(ONE_ALGEBRA: 2 Z_2 cuts)              = {int(round(np.trace(P_SM_both)))} ({int(round(np.trace(P_SM_both)))//2} 4D Weyl states)")
    print(f"  dim(drop 'all of one hand', keep even)    = {int(round(np.trace(P_SM_drop_hand)))} -> net 4D chirality = "
          f"{np.trace(P_SM_drop_hand @ np.kron(np.kron(-g5, np.eye(8)), np.eye(32))):.1f} (VECTOR-LIKE!)")
    # Drop 'even half' on harmonic 0-form (1): keeps 16_L + 16bar_L = vector-like (net chiral rep = 16 - 16 = 0)!
    P_zero_mode = np.kron(np.kron(np.eye(4), np.diag([1, 0, 0, 0, 0, 0, 0, 0])), np.eye(32))
    P_drop_even_zm = P_SM_drop_even @ P_zero_mode
    net_16_minus_16bar = np.trace(P_drop_even_zm @ np.kron(np.kron(np.eye(4), np.eye(8)), P5))
    print(f"  dim(drop 'even half', keep one hand)      = {int(round(np.trace(P_SM_drop_even)))} -> zero-mode (16_L - 16bar_L) = "
          f"{net_16_minus_16bar:.1f} (VECTOR-LIKE!)")

    # 2. Construct explicit covariant d_A + d_A^* with random NON-ABELIAN SU(5) gauge field A_1, A_2, A_3!
    # Basis of Omega*(R^3): 0:1, 1:e1, 2:e2, 3:e3, 4:e23, 5:e31, 6:e12, 7:e123
    def wedge3(k):
        k1, k2, k3 = k
        W = np.zeros((8, 8), dtype=complex)
        W[1, 0], W[2, 0], W[3, 0] = k1, k2, k3
        W[6, 1], W[5, 1] = -k2, k3
        W[6, 2], W[4, 2] = k1, -k3
        W[5, 3], W[4, 3] = -k1, k2
        W[7, 4], W[7, 5], W[7, 6] = k1, k2, k3
        return W

    e_wedge = [wedge3([1 if i == j else 0 for j in range(3)]) for i in range(3)]
    e_int = [W.T for W in e_wedge]  # real transpose = adjoint of wedge under real metric!

    rng = np.random.default_rng(139)
    k = rng.normal(size=3)
    # 3 random anti-Hermitian traceless 5x5 matrices A_1, A_2, A_3 in su(5)
    A_mats = []
    for _ in range(3):
        M = rng.normal(size=(5, 5)) + 1j * rng.normal(size=(5, 5))
        H = 0.5 * (M + M.conj().T)
        H -= (np.trace(H) / 5.0) * np.eye(5)
        A_mats.append(1j * H)  # anti-Hermitian: A^\dag = -A, tr(A) = 0

    # Full covariant Dirac-Kahler operator on Omega*(R^3) (x) Lambda*(C^5) (dim 8*32 = 256):
    # On plane wave e^{i k.x}: d_A = i W(k) (x) I_32 + sum_a e_wedge[a] (x) rho_ext(A_a)
    # Formal adjoint d_A^* = (-i) W(k)^T (x) I_32 + sum_a e_int[a] (x) rho_ext(A_a)^\dag
    # Note: since A_a^\dag = -A_a, rho_ext(A_a)^\dag = -rho_ext(A_a)!
    # Use Hermitian operator D_A = -i (d_A - d_A^*)? Wait: check Hermiticity!
    # In real space: d^dag = d^*, wait: (i k_a e_a)^dag = -i k_a e_a^*, so d_A = i k_a e_a + A_a e_a,
    # and its adjoint (d_A)^dag = -i k_a e_a^* - A_a e_a^*! Wait: in Euclidean d + d^*,
    # d_A = d + A (skew-Hermitian derivative d -> i k_a e_a, plus A_a e_a),
    # and d_A^* = -(d_A)^dag = i k_a e_a^* + A_a e_a^*!
    # WAIT CHECK! In R^3 with metric, d(e^{i k.x}) = i k_a e_a e^{i k.x}, and d^* = -* d *:
    # Check d^* on (e_b e^{i k.x}): -* d (* e_b e^{i k.x}) = -i k_b e^{i k.x} = -i k_a e_a^*!
    # So d_A = i k_a e_a + A_a e_a, and d_A^* = -i k_a e_a^* - A_a e_a^* = (d_A)^dag!!
    # Therefore D_A := -i (d_A + d_A^*)? Wait: (d_A + d_A^*) IS ALREADY HERMITIAN if d_A^* = (d_A)^dag!
    # Wait: check (i k_a e_a)^dag = -i k_a e_a^*, so (i k_a e_a - i k_a e_a^*) IS SKEW-HERMITIAN? No:
    # (i k_a e_a)^dag = -i k_a e_a^*, so (i k_a e_a + (-i k_a e_a^*)) IS HERMITIAN!
    # Check (A_a e_a)^dag = A_a^dag e_a^* = -A_a e_a^*!
    # So D_A := d_A + (d_A)^dag = i k_a (e_a - e_a^*) + A_a (e_a - e_a^*) = (i k_a I_32 + rho(A_a)) (x) (e_a - e_a^*)?
    # Wait: (i k_a e_a)^dag = -i k_a e_a^* => d_A + d_A^dag = i k_a (e_a - e_a^*) + A_a (e_a - e_a^*)!
    # Check square at A=0: (i k_a (e_a - e_a^*))^2 = -k_a k_b (e_a - e_a^*)(e_b - e_b^*) = +|k|^2 I_8! YES!
    # Check Hermiticity: (i k_a (e_a - e_a^*))^dag = -i k_a (e_a^* - e_a) = +i k_a (e_a - e_a^*)! YES!
    # Check (A_a (e_a - e_a^*))^dag = (-A_a)(e_a^* - e_a) = +A_a (e_a - e_a^*)! YES!
    D_A = np.zeros((8 * 32, 8 * 32), dtype=complex)
    for a in range(3):
        ea_diff = e_wedge[a] - e_int[a]
        D_A += np.kron(ea_diff, 1j * k[a] * np.eye(32) + rep_lie5(A_mats[a]))

    err_DA_herm = np.max(np.abs(D_A - D_A.conj().T))
    assert err_DA_herm < 1e-13

    # Verify D_A maps Lambda^even(3+5) STRICTLY INTO Lambda^odd(3+5) (0 overlap back into Lambda^even)!
    tot_even_idx = [i * 32 + j for i in range(8) for j in range(32) if (deg3[i] + len(subsets5[j])) % 2 == 0]
    tot_odd_idx = [i * 32 + j for i in range(8) for j in range(32) if (deg3[i] + len(subsets5[j])) % 2 == 1]
    assert len(tot_even_idx) == 128 and len(tot_odd_idx) == 128
    D_even_to_even = D_A[np.ix_(tot_even_idx, tot_even_idx)]
    err_leaves_even = np.max(np.abs(D_even_to_even))

    # 3. Check SYMMETRY of the Majorana-Weyl bilinear pairing B(u, v) = u^T (I_8 (x) W_top5) D_A v
    # on the 128-dim space Lambda^even(3+5)!!
    # Note: for plane wave mode k, u(-k)^T M(k) v(k) has transpose M(-k)^T!
    # Check M(k) = (I_8 (x) W_top5) @ D_A(k) restricted to tot_even_idx x tot_even_idx:
    # WAIT: D_A maps tot_even -> tot_odd, and W_top5 maps Lambda^even(5) <-> Lambda^odd(5),
    # so (I_8 (x) W_top5) maps tot_odd -> tot_even!
    # Therefore M(k) = (I_8 (x) W_top5) @ D_A(k) maps tot_even -> tot_even!
    D_A_minusk = np.zeros((8 * 32, 8 * 32), dtype=complex)
    for a in range(3):
        ea_diff = e_wedge[a] - e_int[a]
        D_A_minusk += np.kron(ea_diff, 1j * (-k[a]) * np.eye(32) + rep_lie5(A_mats[a]))

    Pair_5 = np.kron(np.eye(8), W_top5)
    M_k = (Pair_5 @ D_A)[np.ix_(tot_even_idx, tot_even_idx)]
    M_mk = (Pair_5 @ D_A_minusk)[np.ix_(tot_even_idx, tot_even_idx)]
    # In position space, bilinear int Psi(x)^T (Pair_5 D_A) Psi(x) dx = sum_k Psi(-k)^T M(k) Psi(k),
    # which is symmetric iff M(k)^T == M(-k) (so at k=0: M^T == M)!
    err_sym_Maj = np.max(np.abs(M_k.T - M_mk))

    # 4. Verify EXACT equivalence of the B2071 Dirac-Kahler operator and ONE_ALGEBRA Majorana-Weyl operator!
    # In B2071:
    #   psi_L in Omega^even (x) Lambda^even(5) (dim 4*16 = 64)
    #   psi_R in Omega^odd  (x) Lambda^even(5) (dim 4*16 = 64)
    #   Coupling: psi_L^dag D_{LR}(k) psi_R + psi_R^dag D_{RL}(k) psi_L
    # In ONE_ALGEBRA:
    #   psi_1 = psi_L in Omega^even (x) Lambda^even(5) (dim 64)
    #   psi_2 = (I_4 (x) W_top5_{odd,even}) psi_R^* in Omega^odd (x) Lambda^odd(5) (dim 64)
    #   Check that psi_1^T M_{12}(k) psi_2 == psi_L^dag D_{LR}(k) psi_R (after taking conjugate of psi_1 -> psi_L^dag,
    #   i.e., the singular values / mass spectrum of M_k match the spectrum of D_B2071 identically!)
    even3 = [0, 4, 5, 6]
    odd3 = [1, 2, 3, 7]
    idx_ee = [i * 32 + j for i in even3 for j in even5]  # 64
    idx_oe = [i * 32 + j for i in odd3 for j in even5]   # 64
    idx_oo = [i * 32 + j for i in odd3 for j in odd5]    # 64

    D_B2071_LR_mk = D_A_minusk[np.ix_(idx_ee, idx_oe)]  # 64 x 64 at -k (conjugate Fourier mode of psi_R(k)!)
    M_SM_12 = (Pair_5 @ D_A)[np.ix_(idx_ee, idx_oo)]    # 64 x 64 at +k
    # Exact intertwining check: W_top5 restricted to (even5, odd5) is unitary (real orthogonal up to signs)!
    W_eo = W_top5[np.ix_(even5, odd5)]
    assert np.max(np.abs(W_eo @ W_eo.T - np.eye(16))) < 1e-13
    U_inter = np.kron(np.eye(4), W_eo)
    D_check = U_inter @ D_A[np.ix_([i * 32 + j for i in even3 for j in odd5], idx_oo)] @ U_inter.T
    err_exact_op = np.max(np.abs(D_check - D_B2071_LR_mk.conj()))
    sv_B2071 = np.linalg.svd(D_B2071_LR_mk, compute_uv=False)
    sv_SM = np.linalg.svd(M_SM_12, compute_uv=False)
    err_spec = np.max(np.abs(sv_B2071 - sv_SM))

    # 5. Verify exact V_T in SU(5) intertwining on flat bundles (for any closed odd history!)
    H_rand = rng.normal(size=(5, 5)) + 1j * rng.normal(size=(5, 5))
    H_rand = 0.5 * (H_rand + H_rand.conj().T)
    H_rand -= (np.trace(H_rand) / 5.0) * np.eye(5)
    ev, ec = np.linalg.eigh(H_rand)
    V_T = ec @ np.diag(np.exp(1j * ev)) @ ec.conj().T
    assert abs(np.linalg.det(V_T) - 1.0) < 1e-13
    G_VT = rep_grp5(V_T)
    G_even = G_VT[np.ix_(even5, even5)]
    G_odd = G_VT[np.ix_(odd5, odd5)]
    err_VT_inter = np.max(np.abs(W_eo @ G_odd @ W_eo.T - G_even.conj()))

    print(f"\n  Non-abelian SU(5) covariant D_A = d_A + d_A^* checks:")
    print(f"    |D_A - D_A^dag| (Hermitian)                        = {err_DA_herm:.2e}")
    print(f"    |D_A|_{{even->even}}| (D_A leaves Lambda^even!)      = {err_leaves_even:.2e}")
    print(f"    |M(k)^T - M(-k)| (exact Majorana-Weyl symmetry!)   = {err_sym_Maj:.2e}")
    print(f"    |U D_odd(k) U^T - D_even(-k)^*| (exact op match!)  = {err_exact_op:.2e}")
    print(f"    max |sv(B2071) - sv(ONE_ALGEBRA)| (KK mass match!) = {err_spec:.2e}")
    print(f"    |W_eo Lambda^odd(V_T) W_eo^T - Lambda^even(V_T)^*| = {err_VT_inter:.2e}")


def audit_m139_2_odd_vs_even_N():
    section("[M139-2] Test across N = 1..8: odd vs even N, SU(N) vs U(N), and 4D SU(N)^3 anomaly")

    rng = np.random.default_rng(1392)
    print(f"  {'N':2s} | {'parity':4s} | {'|W_eo| (even^odd->top)':22s} | {'W_eo sym sign':13s} | "
          f"{'SU(N) inv err':13s} | {'U(N) fail':10s} | {'4D SU(N)^3 anom'}")
    print("  " + "-" * 94)

    for N in range(1, 9):
        subsets, even_idx, odd_idx, W_top, _, rep_grp = build_exterior_ops(N)
        W_eo = W_top[np.ix_(even_idx, odd_idx)]
        norm_eo = np.linalg.norm(W_eo)
        if norm_eo > 1e-12:
            # Check symmetry between W_top[even, odd] and W_top[odd, even]^T:
            W_oe = W_top[np.ix_(odd_idx, even_idx)]
            if np.max(np.abs(W_eo - W_oe.T)) < 1e-12:
                sym_str = "+1 (sym)"
            elif np.max(np.abs(W_eo + W_oe.T)) < 1e-12:
                sym_str = "-1 (antisym)"
            else:
                sym_str = "mixed"
        else:
            sym_str = "N/A (ZERO!)"

        # Random SU(N) and U(N) (det = e^{i*1.23}) invariance of W_top: G^T W_top G == det(U) W_top
        M = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
        H = 0.5 * (M + M.conj().T)
        H -= (np.trace(H) / N) * np.eye(N)
        ev, ec = np.linalg.eigh(H)
        U_su = ec @ np.diag(np.exp(1j * ev)) @ ec.conj().T
        G_su = rep_grp(U_su)
        err_su = np.max(np.abs(G_su.T @ W_top @ G_su - W_top))

        # U(N) with det = exp(i * 1.23)
        U_u = U_su * np.exp(1j * 1.23 / N)
        G_u = rep_grp(U_u)
        err_u = np.max(np.abs(G_u.T @ W_top @ G_u - W_top))

        # 4D SU(N)^3 cubic anomaly of Lambda^even(C^N) using random traceless Cartan vector x
        if N >= 3:
            x = rng.normal(size=N)
            x -= x.mean()
            anom = 0.0
            for i in even_idx:
                w = sum(x[a] for a in subsets[i])
                anom += w ** 3
            # Normalize by fundamental cube sum(x^3)
            fund_cub = sum(xa ** 3 for xa in x)
            anom_ratio = anom / fund_cub
            anom_str = f"{anom_ratio:+.2e}"
        else:
            anom_str = "N/A (N<3)"

        par = "ODD" if N % 2 == 1 else "EVEN"
        print(f"  {N:2d} | {par:4s} | {norm_eo:22.4f} | {sym_str:13s} | {err_su:13.2e} | {err_u:10.4f} | {anom_str}")


if __name__ == "__main__":
    audit_m139_1_equivalence_and_projections()
    audit_m139_2_odd_vs_even_N()
    print("\nALL M139 INDEPENDENT VERIFICATIONS COMPLETE.")
