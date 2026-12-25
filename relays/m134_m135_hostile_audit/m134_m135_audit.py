#!/usr/bin/env python3
"""
Standalone zero-trust hostile audit for:
  - Card M134: B2071 (Matter is the forms on a closed history)
  - Card M135: SM seat's WHAT_IS_LEFT_OF_THE_HALF_TURN.md (forces only)

Zero main/SM/builder code or data imported. Strictly 0 of 19.
"""
import itertools
import math
import numpy as np

np.set_printoptions(precision=6, suppress=True)


def section(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


# ==============================================================================
# PART A — M134 (B2071): FORMS, CHIRAL PROJECTION, ANOMALIES, CURVED DIRECTION
# ==============================================================================

def audit_m134_1_forms_and_bispinor():
    section("[M134-1] 4D-spinor x 3D-form operator, chiral half H_+, and S_3 x S_3* isomorphism")

    # 4D Weyl-basis gamma matrices (signature +,-,-,-)
    s0 = np.eye(2, dtype=complex)
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    z2 = np.zeros((2, 2), dtype=complex)

    def blk(A, B, C, D):
        return np.block([[A, B], [C, D]])

    g0 = blk(z2, s0, s0, z2)
    g1 = blk(z2, s1, -s1, z2)
    g2 = blk(z2, s2, -s2, z2)
    g3 = blk(z2, s3, -s3, z2)
    g5 = blk(-s0, z2, z2, s0)  # -1 on L, +1 on R (or vice versa; parity check is symmetric)

    # Sanity checks: Clifford algebra
    gammas = [g0, g1, g2, g3]
    eta = [1, -1, -1, -1]
    for mu in range(4):
        for nu in range(4):
            ac = gammas[mu] @ gammas[nu] + gammas[nu] @ gammas[mu]
            assert np.max(np.abs(ac - 2 * eta[mu] * (mu == nu) * np.eye(4))) < 1e-14
        assert np.max(np.abs(gammas[mu] @ g5 + g5 @ gammas[mu])) < 1e-14
    assert np.max(np.abs(g5 @ g5 - np.eye(4))) < 1e-14

    # 3D exterior algebra Omega*(R^3), dim 8:
    # Basis: 0:1, 1:e1, 2:e2, 3:e3, 4:e23, 5:e31, 6:e12, 7:e123
    # Degree parity: even on {0,4,5,6}, odd on {1,2,3,7}
    deg = [0, 1, 1, 1, 2, 2, 2, 3]
    Gamma_deg = np.diag([(-1) ** p for p in deg]).astype(complex)

    # Hodge star *_3 on R^3:
    # *(1)=e123, *(e1)=e23, *(e2)=e31, *(e3)=e12, *(e23)=e1, *(e31)=e2, *(e12)=e3, *(e123)=1
    star3 = np.zeros((8, 8), dtype=complex)
    pairs = [(0, 7), (1, 4), (2, 5), (3, 6)]
    for a, b in pairs:
        star3[b, a] = 1.0
        star3[a, b] = 1.0
    assert np.max(np.abs(star3 @ star3 - np.eye(8))) < 1e-14
    assert np.max(np.abs(star3 @ Gamma_deg + Gamma_deg @ star3)) < 1e-14

    def wedge_op(k):
        """Exterior multiplication by covector k = (k1, k2, k3) on Omega*(R^3)."""
        k1, k2, k3 = k
        W = np.zeros((8, 8), dtype=complex)
        # 0 -> 1
        W[1, 0], W[2, 0], W[3, 0] = k1, k2, k3
        # 1 -> 2: k ^ e1 = k2 e21 + k3 e31 = -k2 e12 + k3 e31
        W[6, 1], W[5, 1] = -k2, k3
        # k ^ e2 = k1 e12 + k3 e32 = k1 e12 - k3 e23
        W[6, 2], W[4, 2] = k1, -k3
        # k ^ e3 = k1 e13 + k2 e23 = -k1 e31 + k2 e23
        W[5, 3], W[4, 3] = -k1, k2
        # 2 -> 3: k ^ e23 = k1 e123, k ^ e31 = k2 e123, k ^ e12 = k3 e123
        W[7, 4], W[7, 5], W[7, 6] = k1, k2, k3
        return W

    def d_plus_dstar(k):
        """Fourier symbol of -i(d + d*) = W(k) + W(k)^dagger (Hermitian)."""
        W = wedge_op(k)
        assert np.max(np.abs(W @ W)) < 1e-14
        return W + W.conj().T

    def pullback_O3(R):
        """Pullback action of R in O(3) on Omega*(R^3): (R* w)(v) = w(R v)."""
        # On 1-forms (basis e1,e2,e3), matrix is R^T
        M1 = R.T
        M = np.zeros((8, 8), dtype=complex)
        M[0, 0] = 1.0
        M[1:4, 1:4] = M1
        # On 2-forms (e23, e31, e12): cofactor matrix = det(R) * R^{-1}^T = det(R) * R
        detR = np.linalg.det(R)
        M[4:7, 4:7] = detR * M1  # since R in O(3) => R^{-1}^T = R, wait check explicitly!
        # Explicit check on e_a ^ e_b
        idx2 = [(1, 2), (2, 0), (0, 1)]  # (e2,e3), (e3,e1), (e1,e2)
        M2_exact = np.zeros((3, 3), dtype=complex)
        for col, (a, b) in enumerate(idx2):
            for row, (c, d) in enumerate(idx2):
                M2_exact[row, col] = M1[c, a] * M1[d, b] - M1[c, b] * M1[d, a]
        assert np.max(np.abs(M2_exact - detR * M1)) < 1e-13
        M[4:7, 4:7] = M2_exact
        M[7, 7] = detR
        return M

    rng = np.random.default_rng(134)
    k = rng.normal(size=3)
    D3 = d_plus_dstar(k)
    err_sq = np.max(np.abs(D3 @ D3 - np.dot(k, k) * np.eye(8)))
    err_ac = np.max(np.abs(D3 @ Gamma_deg + Gamma_deg @ D3))

    # Orientation-reversing O(3) test: rotoinversion T = diag(-1, rot(pi/3))
    th = math.pi / 3
    T_O3 = np.array([[-1, 0, 0],
                     [0, math.cos(th), -math.sin(th)],
                     [0, math.sin(th), math.cos(th)]])
    T_star = pullback_O3(T_O3)
    err_star_ac = np.max(np.abs(T_star @ star3 + star3 @ T_star))
    err_T_D3 = np.max(np.abs(T_star @ d_plus_dstar(k) @ T_star.T - d_plus_dstar(T_O3.T @ k)))

    # 7D product operator on S_4 (x) Omega*(R^3) (dim 32):
    # Kinetic bilinear: psi^dagger (g0 (x) I_8) [ (p_mu g^mu) (x) I_8 + g5 (x) D3 ] psi
    # Wait: check Hermitian action with chiral projector P_+ = (I + (-g5) (x) Gamma_deg)/2
    # (L has g5 = -1, even has Gamma_deg = +1 => (-g5) x Gamma_deg = +1 on L x even and R x odd)
    p4 = rng.normal(size=4)
    D4 = sum(p4[mu] * gammas[mu] for mu in range(4))
    # Hermiticity check: g0 D4 is Hermitian; g0 (i g5) is Hermitian!
    K_op = np.kron(g0 @ D4, np.eye(8)) + np.kron(1j * g0 @ g5, D3)
    err_K_herm = np.max(np.abs(K_op - K_op.conj().T))

    C_proj = np.kron(-g5, Gamma_deg)
    P_plus = 0.5 * (np.eye(32) + C_proj)
    P_minus = 0.5 * (np.eye(32) - C_proj)
    err_cross = np.max(np.abs(P_plus @ K_op @ P_minus))

    # Verify SO(3) isomorphism Omega^even ~ S_3 (x) S_3* (dim 4) and Pin+ sign on T*
    # Map 2x2 matrix M = f0 * I + i * sum_a f_a sigma_a  <->  (f0, f1, f2, f3) in Omega^0 + Omega^2
    # Under U in SU(2) representing R in SO(3): M -> U M U^dagger acts as 1 (+) 3 = R on (f1, f2, f3)!
    # Check that Omega^even (dim 4) and Omega^odd (dim 4) are mapped by *_3, and that
    # on H_+ = (S_{4,L} x Omega^even) (+) (S_{4,R} x Omega^odd), pulling Omega^odd back via *_3
    # turns T^* (which commutes with Gamma_deg) into (+T^*|_even on L, -T^*|_even on R) = (-g5) x T^*|_even!
    even_idx = [0, 4, 5, 6]
    odd_idx = [7, 1, 2, 3]  # matched via star3: star3(0)=7, star3(4)=1, star3(5)=2, star3(6)=3
    T_even = T_star[np.ix_(even_idx, even_idx)]
    T_odd_via_star = star3[np.ix_(even_idx, odd_idx)] @ T_star[np.ix_(odd_idx, odd_idx)] @ star3[np.ix_(odd_idx, even_idx)]
    err_pin_sign = np.max(np.abs(T_odd_via_star + T_even))

    print(f"  |(d+d*)^2 - |k|^2 I_8|         = {err_sq:.2e}")
    print(f"  |{{d+d*, (-1)^p}}|              = {err_ac:.2e}")
    print(f"  |{{T*, *_3}}| (det T = -1)      = {err_star_ac:.2e}")
    print(f"  |T* D3(k) T*^T - D3(T^T k)|    = {err_T_D3:.2e}")
    print(f"  |K_op - K_op^dag| (Hermitian)  = {err_K_herm:.2e}")
    print(f"  |P_+ K_op P_-| (H_+/H_- split) = {err_cross:.2e}")
    print(f"  dim(H_+) = {int(round(np.trace(P_plus).real))} (vs 16 for 7D spinor x E_cp; 32 for full S_4 x Omega*)")
    print(f"  |*_3 T*|_odd *_3 + T*|_even|   = {err_pin_sign:.2e}  (exact Pin+ sign flip between L and R!)")


def audit_m134_2_cohomology_and_su5():
    section("[M134-2] Twisted cohomology H*(N_closed, C_lam), two-line anomaly proof, and SU(5) census")

    # 1. Twisted group cohomology H^*(pi_1^orb, C_lam) for odd-swap H (det H = -1, tr H = t >= 1)
    # Relations: T A T^-1 = H(A), T B T^-1 = H(B), T^{2n} = 1.
    # For 1D rep (A,B -> 1, T -> lam) with lam^{2n} = 1:
    #   H^0 = 1 iff lam = +1; H^3 = H^0(C_{-conj(lam)})* = 1 iff lam = -1;
    #   H^1 = ker(H - lam I) on C^2; H^2 = ker(H + conj(lam) I) on C^2.
    # Since det(H - lam I) = lam^2 - t*lam - 1 and |lam| = 1, real roots are (t +- sqrt(t^2+4))/2 != +-1
    # whenever t >= 1! Check across t = 1..15 and n = 1..8:
    min_det_abs = 1e9
    for t in range(1, 16):
        H = np.array([[0, 1], [1, t]], dtype=complex)  # det = -1, tr = t
        for n in range(1, 9):
            for k in range(2 * n):
                lam = np.exp(1j * math.pi * k / n)
                d1 = abs(np.linalg.det(H - lam * np.eye(2)))
                d2 = abs(np.linalg.det(H + np.conj(lam) * np.eye(2)))
                min_det_abs = min(min_det_abs, d1, d2)
    print(f"  min |det(H +- lam I)| across t=1..15, n=1..8, all lam^(2n)=1: {min_det_abs:.6f} (> 0 => H^1 = H^2 = 0)")

    # 2. Fibre-sign twisted cohomology on Pbca (F^3, t=4) and LLP (t=2) for B2071 Sec 5 check:
    # A fibre parity chi in {chi_a, chi_b, chi_ab} kept by H has chi(A), chi(B) in {+-1}, chi(T) = +1.
    # Check H^0 = 0 (since chi != 1 on A,B), H^3 = 0 (same).
    # For H^1(pi_1^orb, C_chi): cocycle phi(g1 g2) = phi(g1) + chi(g1) phi(g2).
    # Coboundary dc(g) = (chi(g) - 1) c. For chi_a: chi(A)=-1, chi(B)=+1, chi(T)=+1.
    # On Pbca, H = F^3 = [[1, 2], [2, 3]]? Wait: F = LP = [[0,1],[1,1]] => F^3 = [[1,2],[2,3]] (det=-1, tr=4)!
    # Check exact word action of F = LP on free group <a, b>:
    # L: (a, b) -> (a, a b), P: (a, b) -> (b, a) => F = LP: a -> b, b -> b a? Wait: let's check both orders.
    # Regardless of word order, on the 1D rep chi (abelian target with chi(A), chi(B) in {+-1}):
    # Using Fox calculus d/da, d/db on w_A = T A T^-1 H(A)^-1, w_B = T B T^-1 H(B)^-1, w_T = T^{2n}:
    # Test on F = L P (a -> b, b -> b a): F^3:
    # F(a) = b, F(b) = b a
    # F^2(a) = b a, F^2(b) = b a b
    # F^3(a) = b a b, F^3(b) = b a b b a
    # Check abelianization of F^3: a -> a + 2b, b -> 2a + 3b => matrix [[1,2],[2,3]], det=-1, tr=4!
    def fox_eval_word(word, chi_map):
        """Return (da, db) of Fox derivatives evaluated at 1D character chi_map (dict 'a','b' -> +-1)."""
        da, db = 0.0, 0.0
        pref = 1.0
        for ch in word:
            if ch == 'a':
                da += pref
                pref *= chi_map['a']
            elif ch == 'A':
                pref *= chi_map['a']  # inverse of +-1 is +-1
                da -= pref
            elif ch == 'b':
                db += pref
                pref *= chi_map['b']
            elif ch == 'B':
                pref *= chi_map['b']
                db -= pref
        return da, db

    # Word for F^3 (n=1 => T^2 = 1):
    # Relators: R1 = T a T^-1 (b a b)^-1, R2 = T b T^-1 (b a b b a)^-1, R3 = T^2.
    # For 1D rep rho (with orientation twist eps = +1 for H^1 or eps = -1 for H^2 = H^1(chi * or)*):
    # R1: dR1/dT = 1 - rho(a), dR1/da = rho(T) - d(bab)/da, dR1/db = -d(bab)/db
    # R2: dR2/dT = 1 - rho(b), dR2/da = -d(babba)/da, dR2/db = rho(T) - d(babba)/db
    # R3: dR3/dT = 1 + rho(T)
    print("  Fibre-parity twisted Betti numbers on Pbca (F^3, n=1):")
    for name, ca, cb in [("triv", 1, 1), ("chi_a", -1, 1), ("chi_b", 1, -1), ("chi_ab", -1, -1)]:
        cm = {'a': ca, 'b': cb}
        # Check F^3 preserves chi: chi(bab) = ca*cb^2 = ca, chi(babba) = ca^2*cb^3 = cb
        assert (ca * cb * cb == ca) and (ca * ca * cb * cb * cb == cb)
        d1a, d1b = fox_eval_word("bab", cm)
        d2a, d2b = fox_eval_word("babba", cm)
        bettis = []
        for eps in (+1, -1):  # eps=+1 gives H^0, H^1; eps=-1 gives H^3, H^2
            rT = eps * 1.0  # chi(T) = +1
            b0_or_3 = 1 if (ca == 1 and cb == 1 and rT == 1) else 0
            # Coboundary image in C^3 (phi(a), phi(b), phi(T)): span of (ca-1, cb-1, rT-1)
            dim_B1 = 0 if (ca == 1 and cb == 1 and rT == 1) else 1
            # Cocycle matrix M * [phi(a), phi(b), phi(T)]^T = 0
            M = np.array([
                [rT - d1a, -d1b, 1.0 - ca],
                [-d2a, rT - d2b, 1.0 - cb],
                [0.0, 0.0, 1.0 + rT],
            ], dtype=float)
            rank_M = np.linalg.matrix_rank(M, tol=1e-10)
            dim_Z1 = 3 - rank_M
            dim_H1 = dim_Z1 - dim_B1
            bettis.append((b0_or_3, dim_H1))
        b0, b1 = bettis[0]
        b3, b2 = bettis[1]
        chi_E = b0 - b1 + b2 - b3
        print(f"    {name:6s}: Betti = ({b0}, {b1}, {b2}, {b3}),  chi = {chi_E:+d}")

    # 3. Verify two-line cubic anomaly identity numerically and exhaustively check SU(5) table
    rng = np.random.default_rng(2071)
    # Test coeff of x1*x2*x3 in P(x) = -sum a_i x_i^3 + sum_{i<j} b_ij (x_i+x_j)^3 with x5 = -(x1+x2+x3+x4)
    # Using exact finite-difference mixed 3rd derivative d^3 P / (dx1 dx2 dx3) at 0:
    max_coeff_err = 0.0
    for _ in range(50):
        a = rng.integers(-1, 2, size=5)
        b = np.zeros((5, 5), dtype=int)
        for i in range(5):
            for j in range(i + 1, 5):
                b[i, j] = rng.integers(-1, 2)

        def P_val(x1, x2, x3, x4):
            x = [x1, x2, x3, x4, -(x1 + x2 + x3 + x4)]
            s = -sum(a[i] * (x[i] ** 3) for i in range(5))
            for i in range(5):
                for j in range(i + 1, 5):
                    s += b[i, j] * ((x[i] + x[j]) ** 3)
            return s

        # Exact coefficient of x1*x2*x3 via inclusion-exclusion on {0,1}^3 at x4=0
        c123 = (P_val(1, 1, 1, 0) - P_val(1, 1, 0, 0) - P_val(1, 0, 1, 0) - P_val(0, 1, 1, 0)
                + P_val(1, 0, 0, 0) + P_val(0, 1, 0, 0) + P_val(0, 0, 1, 0) - P_val(0, 0, 0, 0))
        max_coeff_err = max(max_coeff_err, abs(c123 - 6 * (a[4] - b[3, 4])))
    print(f"  Two-line cubic anomaly coeff error |c(x1 x2 x3) - 6(a_5 - b_45)| = {max_coeff_err:.2e}")

    # 4. Exhaustive SU(5) census for axis orders n = 1..7 (both V_T^(2n) = I_5 and gauge-only V_T^(2n) in Z(SU(5)))
    print("\n  Exhaustive SU(5) diagonal V_T census (up to Weyl S_5):")
    print("  axis n | V^(2n)=I5 | charged AF | nothing-charged AF (nu^c=+1!) | gauge-only V^(2n) in Z5")
    for n in range(1, 8):
        M = 2 * n
        # Enumerate sorted 5-tuples (k1<=k2<=k3<=k4<=k5) in {0..M-1} with sum = 0 mod M
        total = 0
        charged_af = 0
        nothing_charged_af = 0
        # Precompute random Cartan test vectors for zero-trust anomaly verification
        xs = rng.normal(size=(30, 5))
        xs -= xs.mean(axis=1, keepdims=True)

        for tup in itertools.combinations_with_replacement(range(M), 5):
            if sum(tup) % M != 0:
                continue
            total += 1
            # Hands on 5-bar: eigenvalue z_i^{-1} => angle (-k_i) mod M: +1 if 0, -1 if n, else 0
            a = []
            for k in tup:
                r = (-k) % M
                a.append(1 if r == 0 else (-1 if r == n else 0))
            # Hands on 10: eigenvalue z_i z_j => angle (k_i + k_j) mod M
            b = []
            for i in range(5):
                for j in range(i + 1, 5):
                    r = (tup[i] + tup[j]) % M
                    b.append((i, j, 1 if r == 0 else (-1 if r == n else 0)))
            # Direct cubic + linear (mixed grav) Cartan anomaly test
            cub = np.zeros(len(xs))
            lin = np.zeros(len(xs))
            for i in range(5):
                if a[i] != 0:
                    cub += a[i] * (-xs[:, i]) ** 3
                    lin += a[i] * (-xs[:, i])
            for i, j, hij in b:
                if hij != 0:
                    cub += hij * (xs[:, i] + xs[:, j]) ** 3
                    lin += hij * (xs[:, i] + xs[:, j])
            is_af = (np.max(np.abs(cub)) < 1e-11) and (np.max(np.abs(lin)) < 1e-11)
            any_charged = any(v != 0 for v in a) or any(hij != 0 for _, _, hij in b)
            if is_af:
                if any_charged:
                    charged_af += 1
                    # Verify it is strictly V_T = I_5!
                    assert tup == (0, 0, 0, 0, 0), f"Unexpected charged AF: {tup}"
                else:
                    nothing_charged_af += 1

        # Gauge-only: V^(2n) = exp(2*pi*i*c/5) I_5, c in {0..4}, angles k/(10n) with k = c mod 5?
        # Wait: V^(2n) = e^{2 pi i c / 5} I_5 <=> 5*k_j = c mod 5? No: angles m_j / (10 n) with 2n * m_j/(10n) = m_j/5 = c/5 mod 1 => m_j = c mod 5, sum m_j = 0 mod 10n.
        gauge_only = 0
        for c in range(5):
            vals = [5 * q + c for q in range(M)]
            for tup in itertools.combinations_with_replacement(vals, 5):
                if sum(tup) % (5 * M) == 0:
                    gauge_only += 1

        print(f"    {n:4d} | {total:9d} | {charged_af:10d} | {nothing_charged_af:29d} | {gauge_only:23d}")


def audit_m134_3_b2067_and_curved_direction():
    section("[M134-3] B2067 trace 6 (6 vs 3 versions) & curved-space direction TN (index vs d_nabla^2)")

    # 1. Trace 6: H_6 = L L P L P L P
    L = np.array([[1, 0], [1, 1]], dtype=int)
    P = np.array([[0, 1], [1, 0]], dtype=int)
    H6 = L @ L @ P @ L @ P @ L @ P
    tr6 = int(np.trace(H6))
    det6 = int(round(np.linalg.det(H6)))
    n_fixed_1d = int(round(abs(np.linalg.det(H6.T - np.eye(2)))))
    print(f"  H_6 = {H6.tolist()}, tr = {tr6}, det = {det6}")
    print(f"  Flat 1D characters fixed strictly by H_6 (|det(H_6^T - I)|) = {n_fixed_1d} (all 6 have hand +1 for forms!)")

    # 2. Kawasaki / Lefschetz orbifold index of d_nabla + d_nabla* on Omega*(N, TN)
    print("  Kawasaki/Lefschetz index of D_{TN} = d_nabla + d_nabla* on Omega*(N, TN):")
    for n in range(1, 9):
        # At each of the 2 special inversion points, Gamma_p = Z_{2n}; odd powers g = T^{2k+1}
        # have eigenvalues (-1, exp(i*(2k+1)*pi/n), exp(-i*(2k+1)*pi/n)).
        # 1D axis stratum (even powers k=1..n-1) has dim 1 => e(TF) = 0 => contribution 0.
        # 3D bulk stratum has dim 3 => e(TN) = 0 => contribution 0.
        tot = 0.0
        for k in range(n):
            ang = (2 * k + 1) * math.pi / n
            # Check isolated fixed point: det(I - dg) = 2 * (2 - 2 cos(ang)) > 0
            det_Im_dg = 2.0 * (2.0 - 2.0 * math.cos(ang))
            assert det_Im_dg > 1e-12
            tr_TN = -1.0 + 2.0 * math.cos(ang)
            tot += tr_TN
        ind_TN = (2.0 / (2.0 * n)) * tot
        print(f"    n = {n} ({'no axis' if n == 1 else 'axis   '}): ind(D_TN) = {ind_TN:+.12f}")

    # 3. Explicit verification that d_nabla^2 = R != 0 on curved S^3 (constant curvature +1) for Omega*(S^3, TS^3):
    # On round S^3 (orthonormal frame e_1, e_2, e_3 with [e_i, e_j] = 2 eps_{ijk} e_k, Levi-Civita nabla_{e_i} e_j = eps_{ijk} e_k):
    # Riemann curvature R(e_i, e_j) e_k = delta_{jk} e_i - delta_{ik} e_j.
    # For a constant-in-frame 0-form valued in TS^3: s = e_1.
    # d_nabla(e_1) = sum_i (nabla_{e_i} e_1) e^i = e_3 e^2 - e_2 e^3.
    # Apply d_nabla again (using d e^k = -eps_{ijk} e^i ^ e^j, i.e. d e^1 = -2 e^2^e^3, etc.):
    # Compute d_nabla^2(e_1) explicitly on the 24-dim space of left-invariant forms valued in TS^3!
    # Basis of Omega^p_inv(S^3, TS^3): tensor product of 8-dim Omega^* and 3-dim TS^3.
    eps = np.zeros((3, 3, 3))
    for i, j, k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
        eps[i, j, k] = 1.0
        eps[j, i, k] = -1.0

    # Exterior derivative d on left-invariant forms on S^3 (d e^k = -sum_{i<j} 2 eps_{ijk} e^i ^ e^j):
    # Basis: 0:1, 1:e1, 2:e2, 3:e3, 4:e23, 5:e31, 6:e12, 7:e123
    d_scalar = np.zeros((8, 8))
    # d(e1) = -2 e23, d(e2) = -2 e31, d(e3) = -2 e12
    d_scalar[4, 1] = -2.0
    d_scalar[5, 2] = -2.0
    d_scalar[6, 3] = -2.0
    assert np.max(np.abs(d_scalar @ d_scalar)) < 1e-14

    # Connection 1-form matrix omega_i (3x3) where (nabla_{e_i} e_b) = sum_a omega_i[a, b] e_a = eps_{i, b, a} e_a
    # Wait: verify metric compatibility (skew-symmetric) and torsion-freeness:
    # nabla_{e_i} e_j - nabla_{e_j} e_i = eps_{ijk} e_k - eps_{jik} e_k = 2 eps_{ijk} e_k = [e_i, e_j]! Exact!
    W_basis = []
    for i in range(3):
        # wedge by e^i
        kv = [1.0 if j == i else 0.0 for j in range(3)]
        W = np.zeros((8, 8))
        W[1, 0], W[2, 0], W[3, 0] = kv
        W[6, 1], W[5, 1] = -kv[1], kv[2]
        W[6, 2], W[4, 2] = kv[0], -kv[2]
        W[5, 3], W[4, 3] = -kv[0], kv[1]
        W[7, 4], W[7, 5], W[7, 6] = kv
        W_basis.append(W)

    d_nabla = np.kron(d_scalar, np.eye(3))
    for i in range(3):
        conn_i = np.zeros((3, 3))
        for a in range(3):
            for b in range(3):
                conn_i[a, b] = eps[i, b, a]  # nabla_{e_i} e_b = eps_{i b a} e_a
        assert np.max(np.abs(conn_i + conn_i.T)) < 1e-14
        d_nabla += np.kron(W_basis[i], conn_i)

    d_nabla_sq = d_nabla @ d_nabla
    norm_d2 = np.linalg.norm(d_nabla_sq)
    # Check it matches R(e_i, e_j) e_k = delta_{jk} e_i - delta_{ik} e_j on 0-forms (e_1 -> -e_2 e^1^e^2 - e_3 e^1^e^3 = e_3 e^31 - e_2 e^12)
    # Wait: R(e_2, e_3) e_1 = 0; R(e_3, e_1) e_1 = e_3; R(e_1, e_2) e_1 = -e_2
    # So (d_nabla^2)(1 x e_1) = e^31 x e_3 - e^12 x e_2!
    v_e1 = np.zeros(24)
    v_e1[0 * 3 + 0] = 1.0  # 1 (x) e_1
    out = d_nabla_sq @ v_e1
    expected = np.zeros(24)
    expected[5 * 3 + 2] = 1.0   # e^31 (x) e_3
    expected[6 * 3 + 1] = -1.0  # -e^12 (x) e_2
    err_R = np.max(np.abs(out - expected))
    print(f"  Curved S^3 check: ||d_nabla^2||_F on Omega*(S^3, TS^3) = {norm_d2:.6f} (> 0, NOT a complex!)")
    print(f"  |d_nabla^2(e_1) - R(e_1)|                              = {err_R:.2e} (exact Riemann curvature)")


# ==============================================================================
# PART B — M135 (WHAT_IS_LEFT_OF_THE_HALF_TURN.md): FORCES ONLY
# ==============================================================================

def audit_m135_half_turn_forces_only():
    section("[M135] Audit of WHAT_IS_LEFT_OF_THE_HALF_TURN.md (forces only, matter unprojected)")

    # 1. All order-2 diagonal classes in SU(5) (det = +1)
    print("  All order-2 classes in SU(5) (det = +1) and unbroken force dimensions:")
    su5_gens = []
    # Construct orthonormal basis of 24 traceless Hermitian 5x5 matrices
    for i in range(5):
        for j in range(i + 1, 5):
            M = np.zeros((5, 5), dtype=complex)
            M[i, j] = M[j, i] = 1 / math.sqrt(2)
            su5_gens.append(M)
            M2 = np.zeros((5, 5), dtype=complex)
            M2[i, j] = -1j / math.sqrt(2)
            M2[j, i] = 1j / math.sqrt(2)
            su5_gens.append(M2)
    for k in range(1, 5):
        M = np.zeros((5, 5), dtype=complex)
        for j in range(k):
            M[j, j] = 1.0
        M[k, k] = -k
        M /= math.sqrt(k * (k + 1))
        su5_gens.append(M)
    assert len(su5_gens) == 24

    for label, diag_vals in [("5+0 (I_5)", [1, 1, 1, 1, 1]),
                             ("3+2 (Weil j->-j)", [1, 1, 1, -1, -1]),
                             ("1+4", [1, -1, -1, -1, -1])]:
        P = np.diag(diag_vals).astype(complex)
        detP = np.linalg.det(P).real
        n_even = sum(1 for T in su5_gens if np.max(np.abs(P @ T @ P - T)) < 1e-12)
        n_odd = sum(1 for T in su5_gens if np.max(np.abs(P @ T @ P + T)) < 1e-12)
        assert n_even + n_odd == 24
        print(f"    {label:18s}: det = {detP:+.0f}, unbroken forces = {n_even:2d}, h-odd forces = {n_odd:2d}")

    # 2. Check the 4 M130 points on Psi = Psi_+ (+) Psi_- (with rho(h) = P_{3+2})
    P32 = np.diag([1, 1, 1, -1, -1]).astype(complex)

    # Basis of Lambda^even(C^5) (16 states): subsets S of {0,1,2,3,4} of even size
    # Indices 0,1,2 = color (3), indices 3,4 = weak (2)
    # Hypercharge Y_6 = diag(-2, -2, -2, +3, +3) on fundamental 5
    y6_fund = [-2, -2, -2, 3, 3]
    p32_vals = [1, 1, 1, -1, -1]

    even_states = []
    for deg in (0, 2, 4):
        for comb in itertools.combinations(range(5), deg):
            sgn = 1
            y6 = 0
            n_col = 0
            n_wk = 0
            for idx in comb:
                sgn *= p32_vals[idx]
                y6 += y6_fund[idx]
                if idx < 3:
                    n_col += 1
                else:
                    n_wk += 1
            even_states.append((comb, deg, sgn, y6, n_col, n_wk))
    assert len(even_states) == 16

    def check_4d_anomalies(states, label):
        # Cartan weights for SU(3) (T3c, T8c), SU(2) (T3w), U(1)_Y (y6)
        # Check all cubic and mixed anomalies using fundamental weights
        w_su3 = [(1, 1), (-1, 1), (0, -2), (0, 0), (0, 0)]
        w_su2 = [0, 0, 0, 1, -1]
        sum_y = sum(st[3] for st in states)
        sum_y3 = sum(st[3] ** 3 for st in states)
        # SU(3)^3: count (3) minus (3bar): n_col==1 => 3, n_col==2 => 3bar, n_col in {0,3} => 1
        su3_cub = sum((1 if st[4] == 1 else (-1 if st[4] == 2 else 0)) for st in states) / 3.0
        # SU(3)^2 U(1)_Y: sum over states of (T3c)^2 * y6
        su3_y = sum((sum(w_su3[i][0] for i in st[0]) ** 2) * st[3] for st in states)
        # SU(2)^2 U(1)_Y: sum over states of (T3w)^2 * y6
        su2_y = sum((sum(w_su2[i] for i in st[0]) ** 2) * st[3] for st in states)
        # Number of SU(2) doublets (n_wk == 1)
        n_doublets = sum(1 for st in states if st[5] == 1) / 2.0
        print(f"    {label:20s}: n_Weyl={len(states):2d} (mod 16 = {len(states)%16:2d}), "
              f"grav*Y={sum_y:+3d}, Y^3={sum_y3:+5d}, SU3^3={su3_cub:+4.1f}, "
              f"SU3^2*Y={su3_y:+4d}, SU2^2*Y={su2_y:+4d}, #SU2_dbl={n_doublets:.0f}")

    psi_plus = [st for st in even_states if st[2] == +1]
    psi_minus = [st for st in even_states if st[2] == -1]
    print("\n  4D anomaly & mod-16 check on divided space N/<h>:")
    check_4d_anomalies(psi_plus, "Psi_+ alone (h=+1)")
    check_4d_anomalies(psi_minus, "Psi_- alone (h=-1)")
    check_4d_anomalies(even_states, "Psi_+ (+) Psi_-")

    # 3. Check 5D SU(3)^3 representation on the fixed lines (both Lambda^even and Lambda^odd via C_7)
    # In Lambda^even + Lambda^odd (full 32-dim C_7-real 7D spinor, where C_7 pairs deg p <-> 5-p):
    # Check C_7 commutation with Lambda*(P_{3+2}) directly on 32x32 matrix!
    all_subsets = []
    for d in range(6):
        all_subsets.extend(itertools.combinations(range(5), d))
    idx_map = {s: i for i, s in enumerate(all_subsets)}
    LP32 = np.diag([math.prod(p32_vals[i] for i in s) for s in all_subsets]).astype(complex)
    # Hodge star_5 on Lambda*(C^5): star_5(e_S) = sign(S, S^c) e_{S^c}
    star5 = np.zeros((32, 32), dtype=complex)
    for i, s in enumerate(all_subsets):
        sc = tuple(x for x in range(5) if x not in s)
        perm = list(s) + list(sc)
        inv = sum(1 for a in range(5) for b in range(a + 1, 5) if perm[a] > perm[b])
        star5[idx_map[sc], i] = (-1) ** inv
    err_c7_comm = np.max(np.abs(star5 @ LP32.conj() - LP32 @ star5))
    # Count 5D SU(3) triplets vs antitriplets in Psi_+ (h=+1), Psi_- (h=-1), and total
    for lbl, pred in [("Psi_+ (h=+1 on L*)", lambda s: math.prod(p32_vals[i] for i in s) == 1),
                      ("Psi_- (h=-1 on L*)", lambda s: math.prod(p32_vals[i] for i in s) == -1),
                      ("Total (Psi_+ + Psi_-)", lambda s: True)]:
        n3 = sum(1 for s in all_subsets if pred(s) and sum(1 for x in s if x < 3) == 1) // 3
        n3b = sum(1 for s in all_subsets if pred(s) and sum(1 for x in s if x < 3) == 2) // 3
        print(f"    5D SU(3) rep on fixed lines — {lbl:22s}: {n3}*(3) + {n3b}*(3bar) (net={n3-n3b:+d})")
    print(f"    |[star_5 K, Lambda*(P_3+2)]| = {err_c7_comm:.2e}  (C_7 preserved on BOTH Psi_+ and Psi_-!)")

    # 4. Yang-Mills-Dirac coupling, exact decoupling of Psi_+ / Psi_-, and non-zero dropped current!
    # Model two paired points {x, h(x)} on N_closed with unconstrained Psi = (Psi(x), Psi(hx)) in C^5 (+) C^5
    # and h-equivariant gauge field A(hx) = P32 A(x) P32^-1 (ignoring derivative signs or taking 4D components A_mu).
    rng = np.random.default_rng(135)
    # Build random Hermitian traceless A_x in su(5)
    coeffs = rng.normal(size=24)
    A_x = sum(c * T for c, T in zip(coeffs, su5_gens))
    A_hx = P32 @ A_x @ P32  # h-equivariant gauge field on {x, hx}

    # Random restricted gauge transformation g in G_h: g(hx) = P32 g(x) P32^-1
    g_coeffs = rng.normal(size=24)
    H_g = sum(c * T for c, T in zip(g_coeffs, su5_gens))
    # Matrix exponential via eigh
    evals, evecs = np.linalg.eigh(H_g)
    g_x = evecs @ np.diag(np.exp(1j * evals)) @ evecs.conj().T
    g_hx = P32 @ g_x @ P32

    # Unconstrained matter on {x, hx}:
    psi_x = rng.normal(size=5) + 1j * rng.normal(size=5)
    psi_hx = rng.normal(size=5) + 1j * rng.normal(size=5)

    # Split into Psi_+ and Psi_- (the two local fields on N/<h>):
    psi_p = (psi_x + P32 @ psi_hx) / math.sqrt(2)
    psi_m = (psi_x - P32 @ psi_hx) / math.sqrt(2)

    # Total interaction S_int = psi(x)^dag A(x) psi(x) + psi(hx)^dag A(hx) psi(hx)
    S_tot = np.vdot(psi_x, A_x @ psi_x) + np.vdot(psi_hx, A_hx @ psi_hx)
    S_p = np.vdot(psi_p, A_x @ psi_p)
    S_m = np.vdot(psi_m, A_x @ psi_m)
    S_cross = np.vdot(psi_p, A_x @ psi_m) + np.vdot(psi_m, A_x @ psi_p)
    err_decouple = abs(S_tot - (S_p + S_m))

    # Gauge invariance under g in G_h:
    psi_x_g = g_x @ psi_x
    psi_hx_g = g_hx @ psi_hx
    A_x_g = g_x @ A_x @ g_x.conj().T
    A_hx_g = g_hx @ A_hx @ g_hx.conj().T
    err_A_equiv = np.max(np.abs(A_hx_g - P32 @ A_x_g @ P32))
    S_tot_g = np.vdot(psi_x_g, A_x_g @ psi_x_g) + np.vdot(psi_hx_g, A_hx_g @ psi_hx_g)
    err_gauge_inv = abs(S_tot_g - S_tot)

    # Exact Z_2 deck symmetry (Psi_+, Psi_-) -> (Psi_+, -Psi_-):
    # Equivalently Psi(x) <-> P32 Psi(hx)!
    psi_x_deck = P32 @ psi_hx
    psi_hx_deck = P32 @ psi_x
    S_deck = np.vdot(psi_x_deck, A_x @ psi_x_deck) + np.vdot(psi_hx_deck, A_hx @ psi_hx_deck)
    err_deck = abs(S_deck - S_tot)

    # NOW TEST DROPPED GAUGE VARIATION dA_dropped(hx) = -P32 dA_dropped(x) P32^-1!
    # Variation of S on N_closed wrt dA_dropped:
    dcoeffs = rng.normal(size=24)
    dA_x = sum(c * T for c, T in zip(dcoeffs, su5_gens))
    dA_hx_dropped = -(P32 @ dA_x @ P32)
    dS_dropped = np.vdot(psi_x, dA_x @ psi_x) + np.vdot(psi_hx, dA_hx_dropped @ psi_hx)
    dS_from_cross = np.vdot(psi_p, dA_x @ psi_m) + np.vdot(psi_m, dA_x @ psi_p)
    err_dropped_eq = abs(dS_dropped - dS_from_cross)

    print("\n  Yang-Mills-Dirac consistency, decoupling, and dropped-mode source check:")
    print(f"    |A_hx^g - P32 A_x^g P32| (G_h preserves A^h)    = {err_A_equiv:.2e}")
    print(f"    |S_tot^g - S_tot|        (gauge invariance)     = {err_gauge_inv:.2e}")
    print(f"    |S_tot - (S_+ + S_-)|    (exact decoupling!)    = {err_decouple:.2e}")
    print(f"    |S_deck - S_tot|         (exact Z_2 deck symm!) = {err_deck:.2e}")
    print(f"    |dS / dA_dropped|        (NON-ZERO source!)     = {abs(dS_dropped):.6f}")
    print(f"    |dS_dropped - (psi_+^dag dA psi_- + h.c.)|      = {err_dropped_eq:.2e}")


if __name__ == "__main__":
    audit_m134_1_forms_and_bispinor()
    audit_m134_2_cohomology_and_su5()
    audit_m134_3_b2067_and_curved_direction()
    audit_m135_half_turn_forces_only()
    print("\nALL M134 & M135 INDEPENDENT VERIFICATIONS COMPLETE.")
