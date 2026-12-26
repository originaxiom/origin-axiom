#!/usr/bin/env python3
"""
Track 2 (P-953): Curved Differentials (D^2 != 0), Matrix Factorizations,
and Quillen Superconnections on the Exterior Derivation Family S(0|n).

Pure mathematics only (0 of 19). Strictly native vocabulary of exterior algebras,
Lie superalgebras, homological algebra, and differential forms.
"""

import math
import numpy as np


# =============================================================================
# 1. Exact Exterior Algebra Lambda^*(C^n) and Divergence-Free Superalgebra S(0|n)
# =============================================================================
def popcount(x: int) -> int:
    return bin(x).count('1')


def build_exterior_ops(n: int):
    """Build exact matrix representations of theta_i (left wedge) and d_i (left contraction)
    on Lambda^*(C^n) of dimension 2^n.
    """
    dim = 1 << n
    thetas = []
    partials = []
    for i in range(n):
        T = np.zeros((dim, dim), dtype=np.complex128)
        P = np.zeros((dim, dim), dtype=np.complex128)
        bit = 1 << i
        lower_mask = bit - 1
        for m in range(dim):
            sgn = -1.0 if (popcount(m & lower_mask) % 2 == 1) else 1.0
            if (m & bit) == 0:
                T[m | bit, m] = sgn
            else:
                P[m ^ bit, m] = sgn
        thetas.append(T)
        partials.append(P)

    # Verify exact CAR
    I = np.eye(dim, dtype=np.complex128)
    for i in range(n):
        for j in range(n):
            assert np.max(np.abs(thetas[i] @ thetas[j] + thetas[j] @ thetas[i])) < 1e-15
            assert np.max(np.abs(partials[i] @ partials[j] + partials[j] @ partials[i])) < 1e-15
            expected = I if i == j else np.zeros((dim, dim))
            assert np.max(np.abs(thetas[i] @ partials[j] + partials[j] @ thetas[i] - expected)) < 1e-15

    deg_vec = np.array([popcount(m) for m in range(dim)], dtype=int)
    parity_vec = deg_vec % 2  # 0 even, 1 odd
    return dim, thetas, partials, deg_vec, parity_vec


def theta_monomial_mat(mask: int, n: int, thetas) -> np.ndarray:
    """Matrix for theta_{i_1} ^ ... ^ theta_{i_k} (indices in increasing order)."""
    dim = 1 << n
    M = np.eye(dim, dtype=np.complex128)
    for i in range(n - 1, -1, -1):
        if (mask >> i) & 1:
            M = thetas[i] @ M
    return M


def build_S0n_basis(n: int):
    """Construct an orthonormal basis of divergence-free exterior derivations S(0|n)
    graded by theta-degree d = k - 1 in {-1, 0, +1, ..., n-2} (parity = d mod 2).
    Returns:
      basis_mats: list of (2^n, 2^n) complex matrices
      basis_degs: list of int theta-degrees d = k - 1
      basis_parities: list of int (0 even, 1 odd)
      deg_counts: dict {d: count}
    """
    dim, thetas, partials, deg_vec, parity_vec = build_exterior_ops(n)
    # Precompute all monomial matrices
    mon_mats = [theta_monomial_mat(m, n, thetas) for m in range(dim)]

    basis_mats = []
    basis_degs = []
    basis_parities = []
    deg_counts = {}

    for k in range(0, n + 1):
        # Monomials of degree k
        masks_k = [m for m in range(dim) if popcount(m) == k]
        # Candidate derivations: theta_S partial_j
        # Divergence maps sum_{S, j} c_{S, j} theta_S d_j -> sum_{S, j} c_{S, j} d_j(theta_S) in Lambda^{k-1}
        n_cand = len(masks_k) * n
        if k == 0:
            # div is identically 0
            null_vecs = np.eye(n_cand, dtype=np.float64)
        else:
            masks_km1 = [m for m in range(dim) if popcount(m) == k - 1]
            idx_km1 = {m: idx for idx, m in enumerate(masks_km1)}
            D_div = np.zeros((len(masks_km1), n_cand), dtype=np.float64)
            col = 0
            for m in masks_k:
                for j in range(n):
                    bit = 1 << j
                    if m & bit:
                        sgn = -1.0 if (popcount(m & (bit - 1)) % 2 == 1) else 1.0
                        target = m ^ bit
                        D_div[idx_km1[target], col] = sgn
                    col += 1
            U, s, Vt = np.linalg.svd(D_div, full_matrices=True)
            rank = int(np.sum(s > 1e-10))
            null_vecs = Vt[rank:, :].T  # shape (n_cand, nullity)

        nullity = null_vecs.shape[1]
        d_val = k - 1
        deg_counts[d_val] = nullity
        par = d_val % 2
        # Build explicit (dim, dim) matrices for each null vector
        cand_mats = []
        for m in masks_k:
            for j in range(n):
                cand_mats.append(mon_mats[m] @ partials[j])
        cand_arr = np.array(cand_mats)  # (n_cand, dim, dim)
        for v_idx in range(nullity):
            vec = null_vecs[:, v_idx]
            M = np.tensordot(vec, cand_arr, axes=([0], [0]))
            # Normalize Frobenius norm to 1 for numerical cleanliness
            fn = np.linalg.norm(M)
            if fn > 1e-14:
                M = M / fn
            basis_mats.append(M)
            basis_degs.append(d_val)
            basis_parities.append(par)

    return basis_mats, basis_degs, basis_parities, deg_counts, (dim, thetas, partials, deg_vec, parity_vec)


def supercomm(A: np.ndarray, pA: int, B: np.ndarray, pB: int) -> np.ndarray:
    if pA == 1 and pB == 1:
        return A @ B + B @ A
    return A @ B - B @ A


def project_to_basis(M: np.ndarray, B_flat: np.ndarray, B_pinv: np.ndarray):
    """Project matrix M onto span(B_flat) and return (coeffs, residual_norm)."""
    flat = M.reshape(-1)
    coeffs = B_pinv @ flat
    recon = B_flat @ coeffs
    res = float(np.linalg.norm(flat - recon))
    return coeffs, res


def build_adjoint_matrix(X: np.ndarray, pX: int, basis_mats, basis_parities, B_flat, B_pinv):
    """Exact matrix of ad_X acting on S(0|n) in the given basis."""
    N_alg = len(basis_mats)
    ad = np.zeros((N_alg, N_alg), dtype=np.complex128)
    max_res = 0.0
    for j, (Y, pY) in enumerate(zip(basis_mats, basis_parities)):
        C = supercomm(X, pX, Y, pY)
        coeffs, res = project_to_basis(C, B_flat, B_pinv)
        max_res = max(max_res, res)
        ad[:, j] = coeffs
    return ad, max_res


def haar_unitary(n: int, rng: np.random.Generator) -> np.ndarray:
    Z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / math.sqrt(2.0)
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    U = Q * (d / np.abs(d))
    det = np.linalg.det(U)
    U = U / (det ** (1.0 / n))
    return U


def induced_exterior_unitary(U: np.ndarray, n: int) -> np.ndarray:
    """Induced unitary action Lambda^*(U) on Lambda^*(C^n) for U in SU(n)."""
    dim = 1 << n
    # Build via matrix entries: U_ext[mask_out, mask_in] = det(U[rows=mask_out, cols=mask_in])
    U_ext = np.zeros((dim, dim), dtype=np.complex128)
    U_ext[0, 0] = 1.0
    for k in range(1, n + 1):
        masks = [m for m in range(dim) if popcount(m) == k]
        idx_lists = [[i for i in range(n) if (m >> i) & 1] for m in masks]
        for r_m, r_idx in zip(masks, idx_lists):
            for c_m, c_idx in zip(masks, idx_lists):
                sub = U[np.ix_(r_idx, c_idx)]
                U_ext[r_m, c_m] = np.linalg.det(sub)
    return U_ext


# =============================================================================
# 2. Curved Cohomology & Spectral Contracting Homotopy Analyzer
# =============================================================================
def analyze_curved_operator(D: np.ndarray, parity_vec: np.ndarray, tol: float = 1e-9):
    """Analyze an odd operator D on a Z_2-graded space M with curvature F = D^2.
    Checks:
      - Bianchi identity [D, F] = 0
      - Eigenvalues of F, semisimple vs nilpotent structure
      - Exact isomorphism D: E_lam^even -> E_lam^odd on every lam != 0
      - Exact cohomology H^*(ker(F), D) = (dim H^even, dim H^odd)
    """
    F = D @ D
    bianchi_err = float(np.linalg.norm(D @ F - F @ D))

    # Basis of ker(F)
    U, s, Vt = np.linalg.svd(F)
    rank_F = int(np.sum(s > tol))
    null_F = Vt[rank_F:, :].conj().T  # columns span ker(F)
    dim_kerF = null_F.shape[1]

    # Split ker(F) into even and odd subspaces
    even_mask = (parity_vec == 0)
    odd_mask = (parity_vec == 1)

    def subspace_parity_basis(P_sub, mask):
        # Intersect span(P_sub) with coordinate subspace given by mask
        # Since F is even (commutes with parity), ker(F) decomposes directly!
        proj = P_sub.copy()
        proj[~mask, :] = 0.0
        u, sv, _ = np.linalg.svd(proj, full_matrices=False)
        r = int(np.sum(sv > tol))
        return u[:, :r]

    K_even = subspace_parity_basis(null_F, even_mask)
    K_odd = subspace_parity_basis(null_F, odd_mask)
    assert K_even.shape[1] + K_odd.shape[1] == dim_kerF, "ker(F) failed Z_2 splitting"

    # Restrict D to ker(F): D_eo: K_even -> K_odd, D_oe: K_odd -> K_even
    D_eo = K_odd.conj().T @ D @ K_even
    D_oe = K_even.conj().T @ D @ K_odd
    # Check D maps ker(F) into ker(F) and squares to 0 there!
    leak_err = float(np.linalg.norm(F @ D @ null_F)) if dim_kerF > 0 else 0.0
    sq_ker_err = max(
        float(np.linalg.norm(D_oe @ D_eo)) if D_eo.size else 0.0,
        float(np.linalg.norm(D_eo @ D_oe)) if D_oe.size else 0.0,
    )
    rank_eo = int(np.linalg.matrix_rank(D_eo, tol=tol)) if D_eo.size else 0
    rank_oe = int(np.linalg.matrix_rank(D_oe, tol=tol)) if D_oe.size else 0

    dim_Heven = K_even.shape[1] - rank_eo - rank_oe
    dim_Hodd = K_odd.shape[1] - rank_oe - rank_eo

    # Check invertible part im(F^N) (exact pairing isomorphism)
    # Compute eigenvalues of F (use gap tol 1e-5 for eigvals because repeated zero
    # eigenvalues of non-Hermitian matrices perturb at O(eps^{1/2}) ~ 1e-8)
    eigs_F = np.linalg.eigvals(F)
    eig_tol = max(1e-5, tol)
    nonzero_eigs = eigs_F[np.abs(eigs_F) > eig_tol]
    n_nonzero = len(nonzero_eigs)
    # Check nilpotency defect: generalized nullspace dim vs dim_kerF
    # Generalized zero eigenspace dim = total dim - n_nonzero
    dim_gen_kerF = len(parity_vec) - n_nonzero
    is_semisimple_at_0 = (dim_gen_kerF == dim_kerF)

    # Verify explicit contracting homotopy on im(F) when semisimple at 0:
    # Restrict F and D to im(F) = U[:, :rank_F]
    pairing_err = 0.0
    if rank_F > 0 and is_semisimple_at_0:
        Q_im = U[:, :rank_F]
        F_im = Q_im.conj().T @ F @ Q_im
        D_im = Q_im.conj().T @ D @ Q_im
        F_im_inv = np.linalg.inv(F_im)
        # Check D_im * (F_im_inv @ D_im) == I
        pairing_err = float(np.linalg.norm(D_im @ F_im_inv @ D_im - np.eye(rank_F)))
        # Also verify dim(im^even) == dim(im^odd)
        Im_even = subspace_parity_basis(Q_im, even_mask)
        Im_odd = subspace_parity_basis(Q_im, odd_mask)
        assert Im_even.shape[1] == Im_odd.shape[1], "Charged sector failed even/odd pairing!"
        im_even_dim, im_odd_dim = Im_even.shape[1], Im_odd.shape[1]
    else:
        im_even_dim, im_odd_dim = -1, -1

    return {
        'bianchi_err': bianchi_err,
        'rank_F': rank_F,
        'dim_kerF': dim_kerF,
        'dim_gen_kerF': dim_gen_kerF,
        'semisimple_at_0': is_semisimple_at_0,
        'ker_even': K_even.shape[1],
        'ker_odd': K_odd.shape[1],
        'rank_D_eo': rank_eo,
        'rank_D_oe': rank_oe,
        'H_even': dim_Heven,
        'H_odd': dim_Hodd,
        'leak_err': leak_err,
        'sq_ker_err': sq_ker_err,
        'im_even': im_even_dim,
        'im_odd': im_odd_dim,
        'pairing_err': pairing_err,
        'unique_nonzero_eigs': sorted(set(np.round(nonzero_eigs.real, 5) + 1j * np.round(nonzero_eigs.imag, 5)),
                                      key=lambda z: (z.real, z.imag)),
    }


# =============================================================================
# 3. Quillen Superconnection over 3D Base (Omega^*(T^3) (x) Lambda^*(C^n))
# =============================================================================
def koszul_tensor(alpha: np.ndarray, deg_alpha: int, X: np.ndarray, par_X: int,
                  form_deg_vec: np.ndarray) -> np.ndarray:
    """Exact Koszul-graded tensor product operator (alpha (x) X) acting on Omega^*(M) (x) Lambda^*(C^n):
    (alpha (x) X)(beta (x) psi) = (-1)^{par_X * deg(beta)} (alpha(beta)) (x) (X psi).
    """
    sign_diag = np.where((par_X * form_deg_vec) % 2 == 1, -1.0, 1.0)
    alpha_signed = alpha * sign_diag[None, :]
    return np.kron(alpha_signed, X)


def main():
    print("=" * 78)
    print("TRACK 2 (P-953): CURVED DIFFERENTIALS (D^2 != 0) & QUILLEN SUPERCONNECTIONS")
    print("=" * 78)
    rng = np.random.default_rng(20261226)

    # -------------------------------------------------------------------------
    # PART 1: Full Family Atlas S(0|n) for n = 2, 3, 4, 5, 6 (T2.1)
    # -------------------------------------------------------------------------
    print("\n--- T2.1: Exact Divergence-Free Exterior Derivation Family S(0|n) (n = 2..6) ---")
    print(f"  {'n':>2s} | {'dim Lambda':>10s} | {'dim S(0|n)':>10s} | {'Formula':>8s} | {'Even':>5s} {'Odd':>5s} | {'Degree profile {d: dim}':32s} | {'Closure':>9s} {'Jacobi':>9s}")
    s_cache = {}
    for n in [2, 3, 4, 5, 6]:
        bm, bd, bp, dcounts, ext = build_S0n_basis(n)
        dim_ext, thetas, partials, deg_vec, parity_vec = ext
        N_alg = len(bm)
        formula = (n - 1) * (1 << n) + 1
        n_even = sum(1 for p in bp if p == 0)
        n_odd = sum(1 for p in bp if p == 1)
        assert N_alg == formula, f"Dimension mismatch for n={n}: {N_alg} vs {formula}"

        B_flat = np.column_stack([M.reshape(-1) for M in bm])
        B_pinv = np.linalg.pinv(B_flat)

        # Verify closure and super-Jacobi on 25 random triples
        max_close = 0.0
        max_jac = 0.0
        for _ in range(25):
            i, j, k = rng.integers(0, N_alg, size=3)
            X, pX = bm[i], bp[i]
            Y, pY = bm[j], bp[j]
            Z, pZ = bm[k], bp[k]
            XY = supercomm(X, pX, Y, pY)
            _, res = project_to_basis(XY, B_flat, B_pinv)
            max_close = max(max_close, res)
            # Super-Jacobi:
            # (-1)^{pX pZ} [X, [Y, Z]] + (-1)^{pY pX} [Y, [Z, X]] + (-1)^{pZ pY} [Z, [X, Y]] = 0
            t1 = ((-1) ** (pX * pZ)) * supercomm(X, pX, supercomm(Y, pY, Z, pZ), (pY + pZ) % 2)
            t2 = ((-1) ** (pY * pX)) * supercomm(Y, pY, supercomm(Z, pZ, X, pX), (pZ + pX) % 2)
            t3 = ((-1) ** (pZ * pY)) * supercomm(Z, pZ, supercomm(X, pX, Y, pY), (pX + pY) % 2)
            max_jac = max(max_jac, float(np.linalg.norm(t1 + t2 + t3)))
        assert max_close < 1e-12
        assert max_jac < 1e-13
        prof = ", ".join(f"{d}:{c}" for d, c in sorted(dcounts.items()) if c > 0)
        print(f"  {n:2d} | {dim_ext:10d} | {N_alg:10d} | {formula:8d} | {n_even:5d} {n_odd:5d} | {prof:32s} | {max_close:9.2e} {max_jac:9.2e}")
        s_cache[n] = (bm, bd, bp, dcounts, ext, B_flat, B_pinv)

    # -------------------------------------------------------------------------
    # PART 2: Exact Curved Cohomology on the B2093 Thm 3 Family (n = 3, 4, 5, 6) (T2.2 & T2.3)
    # -------------------------------------------------------------------------
    print("\n--- T2.2 & T2.3: B2093-Family Curved Operator D = v*d_n + w*th_n*(sum_{i<n-1} th_i d_i - (n-2) th_{n-1} d_{n-1}) ---")
    v_val, w_val = 1.37, 0.89  # arbitrary non-zero random scalars (zero empirical content)
    for n in [3, 4, 5, 6]:
        bm, bd, bp, dcounts, ext, B_flat, B_pinv = s_cache[n]
        dim_ext, thetas, partials, deg_vec, parity_vec = ext

        # Construct D_{-1} = v * partial_{n-1} (0-indexed last generator)
        # Construct D_{+1} = w * theta_{n-1} * (sum_{i=0}^{n-3} theta_i partial_i - (n-2) theta_{n-2} partial_{n-2})
        D_m1 = v_val * partials[n - 1]
        H_diag = np.zeros((dim_ext, dim_ext), dtype=np.complex128)
        for i in range(n - 2):
            H_diag += thetas[i] @ partials[i]
        H_diag -= (n - 2) * (thetas[n - 2] @ partials[n - 2])
        D_p1 = w_val * (thetas[n - 1] @ H_diag)
        D = D_m1 + D_p1

        # Verify D is in S(0|n)_odd!
        _, res_D = project_to_basis(D, B_flat, B_pinv)
        assert res_D < 1e-12, f"D not in S(0|{n}): {res_D}"

        # Verify exact curvature F = D^2 == v*w * H_diag
        F = D @ D
        err_F = float(np.linalg.norm(F - (v_val * w_val) * H_diag))
        assert err_F < 1e-13, f"Curvature formula mismatch: {err_F}"

        # Analyze on exterior module Lambda^*(C^n)
        res_ext = analyze_curved_operator(D, parity_vec)

        # Analyze on adjoint module S(0|n)
        ad_D, res_adD = build_adjoint_matrix(D, 1, bm, bp, B_flat, B_pinv)
        assert res_adD < 1e-12
        res_adj = analyze_curved_operator(ad_D, np.array(bp, dtype=int))

        # Orbit-deformed curved cohomology:
        # Infinitesimal deformations (D + eps dD)^2 = F + eps [xi, F] (allowing F to move along its adjoint orbit!)
        # i.e. dD in S_odd such that ad_D(dD) in im(ad_F: S_even -> S_even), modulo im(ad_D: S_even -> S_odd)!
        # WAIT: if xi in S_even, then dD = [D, xi] gives ad_D(dD) = [D, [D, xi]] = [F, xi] = ad_F(xi)!
        # So EVERY element of im(ad_F) is hit by ad_D(S_even)!
        # Therefore the quotient ker(ad_D(S_odd) mod im(ad_F)) / im(ad_D(S_even)) IS IDENTICALLY EQUAL TO
        # ker(ad_D: z_odd(F) -> z_even(F)) / im(ad_D: z_even(F) -> z_odd(F)) = H^1_curv(S(0|n); D)!!
        # Let's verify this algebraically in code by explicit linear algebra!
        even_idx = [i for i, p in enumerate(bp) if p == 0]
        odd_idx = [i for i, p in enumerate(bp) if p == 1]
        ad_F = ad_D @ ad_D
        # Map A: S_odd -> S_even / im(ad_F|_{S_even})
        # Equivalently: solutions (dD, xi) to ad_D(dD) - ad_F(xi) = 0, projected to dD, modulo {ad_D(eta): eta in S_even}
        # Notice: dD' = dD - ad_D(xi) satisfies ad_D(dD') = ad_D(dD) - ad_F(xi) = 0!
        # Let's verify directly by computing rank([ad_D_{odd->even}, ad_F_{even->even}])!
        M_oe = ad_D[np.ix_(even_idx, odd_idx)]
        M_eo = ad_D[np.ix_(odd_idx, even_idx)]
        F_ee = ad_F[np.ix_(even_idx, even_idx)]
        # Total dim of {dD in S_odd : M_oe dD in im(F_ee)} = dim(S_odd) - (rank([M_oe, F_ee]) - rank(F_ee))
        r_aug = int(np.linalg.matrix_rank(np.hstack([M_oe, F_ee]), tol=1e-9))
        r_Fee = int(np.linalg.matrix_rank(F_ee, tol=1e-9))
        dim_orbit_cocycles = len(odd_idx) - (r_aug - r_Fee)
        dim_orbit_coboundaries = int(np.linalg.matrix_rank(M_eo, tol=1e-9))
        dim_H1_orbit = dim_orbit_cocycles - dim_orbit_coboundaries
        assert dim_H1_orbit == res_adj['H_odd'], (
            f"Orbit H^1 ({dim_H1_orbit}) != Centralizer H^1 ({res_adj['H_odd']})!"
        )

        # Also check degree-by-degree breakdown of H^0_curv and H^1_curv in S(0|n)
        # and verify Haar unitary basis-scrambling invariance (Guardrail 3)!
        U = haar_unitary(n, rng)
        U_ext = induced_exterior_unitary(U, n)
        D_scr = U_ext @ D @ U_ext.conj().T
        res_ext_scr = analyze_curved_operator(D_scr, parity_vec)
        eig_diff = float(np.max(np.abs(
            np.sort_complex(np.linalg.eigvals(D @ D)) - np.sort_complex(np.linalg.eigvals(D_scr @ D_scr))
        )))
        assert eig_diff < 1e-12
        assert (res_ext_scr['dim_kerF'], res_ext_scr['H_even'], res_ext_scr['H_odd']) == (
            res_ext['dim_kerF'], res_ext['H_even'], res_ext['H_odd']
        )

        # Breakdown of z(F) in S(0|n) by theta-degree
        # Compute basis of ker(ad_F) inside each theta-degree
        z_deg = {}
        for d_val in sorted(set(bd)):
            idx_d = [i for i, d in enumerate(bd) if d == d_val]
            if not idx_d:
                continue
            sub_F = ad_F[np.ix_(idx_d, idx_d)]
            r_sub = int(np.linalg.matrix_rank(sub_F, tol=1e-9))
            z_deg[d_val] = len(idx_d) - r_sub

        print(f"\n  n = {n} (dim Lambda = {dim_ext}, dim S(0|{n}) = {len(bm)}, ||F - vw H|| = {err_F:.2e}, Haar eig err = {eig_diff:.2e}):")
        print(f"    Lambda^*(C^{n}): dim ker(F) = {res_ext['dim_kerF']} ({res_ext['ker_even']}E + {res_ext['ker_odd']}O), "
              f"rank(D|_kerF) = ({res_ext['rank_D_eo']},{res_ext['rank_D_oe']}) => "
              f"H_curv = ({res_ext['H_even']}E, {res_ext['H_odd']}O), "
              f"charged paired = {res_ext['im_even']}E <-> {res_ext['im_odd']}O (homotopy err {res_ext['pairing_err']:.2e})")
        print(f"    S(0|{n}) adj:   dim z(F) = {res_adj['dim_kerF']} ({res_adj['ker_even']}E + {res_adj['ker_odd']}O), "
              f"z(F) by deg = {z_deg}")
        print(f"                   charged paired = {res_adj['im_even']}E <-> {res_adj['im_odd']}O (homotopy err {res_adj['pairing_err']:.2e})")
        print(f"                   rank(ad_D|_z(F)): (E->O)={res_adj['rank_D_eo']}, (O->E)={res_adj['rank_D_oe']}")
        print(f"                   H^0_curv (unbroken sym mod D-exact) = {res_adj['H_even']}, "
              f"H^1_curv (surviving curved moduli, fixed-F == orbit-F) = {res_adj['H_odd']} (orbit check = {dim_H1_orbit})")

        # Explicitly verify that top_op = theta_0 ... theta_{n-2} partial_{n-1}
        # (degree n-2, parity (n-2) mod 2) generates the unique 1D class in H^*_curv(S(0|n); D)!
        top_mask = (1 << (n - 1)) - 1
        top_op = theta_monomial_mat(top_mask, n, thetas) @ partials[n - 1]
        top_par = (n - 2) % 2
        top_coeffs, top_in_S_res = project_to_basis(top_op, B_flat, B_pinv)
        assert top_in_S_res < 1e-12
        top_cocycle_err = float(np.linalg.norm(supercomm(D, 1, top_op, top_par)))
        # Check distance of top_coeffs from im(ad_D)
        ad_D_lstsq, _, _, _ = np.linalg.lstsq(ad_D, top_coeffs, rcond=None)
        top_coboundary_dist = float(np.linalg.norm(top_coeffs - ad_D @ ad_D_lstsq)) / float(np.linalg.norm(top_coeffs))
        print(f"                   Unique generator theta_1...theta_{n-1} d_{n} (deg {n-2}, par {top_par}): "
              f"||[D, top]|| = {top_cocycle_err:.2e}, dist_from_im(ad_D) = {top_coboundary_dist:.4f} (NON-TRIVIAL)")
        assert top_cocycle_err < 1e-13 and top_coboundary_dist > 0.5

    # -------------------------------------------------------------------------
    # PART 3: Purely Nilpotent Curvature (F_0 = 0, F_+2 != 0) & Generic Curved D (T2.4)
    # -------------------------------------------------------------------------
    print("\n--- T2.4: Purely Nilpotent Curvature (F = D_{+1}^2 != 0) & Generic Random Curved D ---")
    for n in [3, 4, 5]:
        bm, bd, bp, dcounts, ext, B_flat, B_pinv = s_cache[n]
        dim_ext, thetas, partials, deg_vec, parity_vec = ext

        # 3a. Generic random purely degree-+1 derivation D_{+1} in S(0|n)_{+1} (violates Jacobi => F = F_{+2} nilpotent!)
        idx_p1 = [i for i, d in enumerate(bd) if d == 1]
        c_p1 = rng.standard_normal(len(idx_p1)) + 1j * rng.standard_normal(len(idx_p1))
        D_nilp = sum(c * bm[i] for c, i in zip(c_p1, idx_p1))
        F_nilp = D_nilp @ D_nilp
        max_eig_nilp = float(np.max(np.abs(np.linalg.eigvals(F_nilp))))
        res_nilp_ext = analyze_curved_operator(D_nilp, parity_vec)
        ad_D_nilp, _ = build_adjoint_matrix(D_nilp, 1, bm, bp, B_flat, B_pinv)
        res_nilp_adj = analyze_curved_operator(ad_D_nilp, np.array(bp, dtype=int))

        # 3b. Generic random full odd derivation D in S(0|n)_odd (mixed F_0 + F_{+2} + ...)
        idx_odd = [i for i, p in enumerate(bp) if p == 1]
        c_odd = rng.standard_normal(len(idx_odd)) + 1j * rng.standard_normal(len(idx_odd))
        D_gen = sum(c * bm[i] for c, i in zip(c_odd, idx_odd))
        res_gen_ext = analyze_curved_operator(D_gen, parity_vec)
        ad_D_gen, _ = build_adjoint_matrix(D_gen, 1, bm, bp, B_flat, B_pinv)
        res_gen_adj = analyze_curved_operator(ad_D_gen, np.array(bp, dtype=int))

        # 3c. Rank of differential of squaring map dQ_D: S_odd -> S_even (image dimension of Q(D) = D^2)
        even_idx = [i for i, p in enumerate(bp) if p == 0]
        odd_idx = [i for i, p in enumerate(bp) if p == 1]
        dQ_mat = ad_D_gen[np.ix_(even_idx, odd_idx)]
        rank_dQ = int(np.linalg.matrix_rank(dQ_mat, tol=1e-9))

        print(f"\n  n = {n} (dim S_even = {len(even_idx)}, dim S_odd = {len(odd_idx)}):")
        print(f"    Purely nilpotent D_+1 (F = F_+2, max|eig(F)|={max_eig_nilp:.2e}, rank F={res_nilp_ext['rank_F']}):")
        print(f"      Lambda^*(C^{n}): dim ker(F)={res_nilp_ext['dim_kerF']} ({res_nilp_ext['ker_even']}E+{res_nilp_ext['ker_odd']}O), "
              f"H_curv(ker F, D) = ({res_nilp_ext['H_even']}E, {res_nilp_ext['H_odd']}O)")
        print(f"      S(0|{n}) adj:   dim z(F)={res_nilp_adj['dim_kerF']}, "
              f"H_curv(z(F), ad_D) = ({res_nilp_adj['H_even']}E, {res_nilp_adj['H_odd']}O)")
        print(f"    Generic random D in S(0|{n})_odd:")
        print(f"      Tangent rank of squaring map Q(D)=D^2: {rank_dQ} / {len(even_idx)} even directions "
              f"(codim = {len(even_idx) - rank_dQ})")
        print(f"      Lambda^*(C^{n}): rank(F)={res_gen_ext['rank_F']}/{dim_ext}, dim ker(F)={res_gen_ext['dim_kerF']}, "
              f"H_curv = ({res_gen_ext['H_even']}E, {res_gen_ext['H_odd']}O)")
        print(f"      S(0|{n}) adj:   dim z(F)={res_gen_adj['dim_kerF']} ({res_gen_adj['ker_even']}E+{res_gen_adj['ker_odd']}O), "
              f"H_curv = ({res_gen_adj['H_even']}E, {res_gen_adj['H_odd']}O)")

    # -------------------------------------------------------------------------
    # PART 4: Quillen Superconnections over 3D Base (b_1 = 3) (T2.5)
    # -------------------------------------------------------------------------
    print("\n--- T2.5: Quillen Superconnections A = d_M + Phi_0 + A_1 + Phi_2 + A_3 over 3D Base (n = 5) ---")
    # Build Omega^*(T^3) = Lambda^*(R^3) (dim 8: 1 + 3 + 3 + 1)
    dim_M, dx, d_contr, form_deg_vec, form_par_vec = build_exterior_ops(3)
    bm5, bd5, bp5, _, ext5, _, _ = s_cache[5]
    dim5, th5, pa5, deg5, par5 = ext5

    # Helper to build form-degree p wedge matrices on Omega^*(T^3)
    forms_by_deg = {p: [m for m in range(dim_M) if popcount(m) == p] for p in range(4)}
    form_mats = [theta_monomial_mat(m, 3, dx) for m in range(dim_M)]

    # Use B2093 curved operator Phi_0_base in S(0|5)_odd
    H5 = (th5[0] @ pa5[0] + th5[1] @ pa5[1] + th5[2] @ pa5[2] - 3.0 * (th5[3] @ pa5[3]))
    Phi0_fiber = 1.37 * pa5[4] + 0.89 * (th5[4] @ H5)
    # Random generic fiber operators in S(0|5)_odd and S(0|5)_even (specifically sl_5 degree 0)
    idx_odd5 = [i for i, p in enumerate(bp5) if p == 1]
    idx_sl5 = [i for i, d in enumerate(bd5) if d == 0]

    def rand_fiber(indices):
        c = rng.standard_normal(len(indices)) + 1j * rng.standard_normal(len(indices))
        return sum(ci * bm5[i] for ci, i in zip(c, indices))

    # Build total parity vector on Omega^*(T^3) (x) Lambda^*(C^5) (dim 256)
    tot_par = np.array([(form_par_vec[m] + par5[f]) % 2 for m in range(dim_M) for f in range(dim5)], dtype=int)

    # Indices of the 3 harmonic 1-forms (dx^1, dx^2, dx^3) tensored with Lambda^*(C^5)
    omega1_masks = forms_by_deg[1]  # [1, 2, 4]
    def extract_omega1_blocks(Op):
        """Extract the 3 diagonal (32x32) blocks and off-diagonal blocks of Op on Omega^1 (x) Lambda^5."""
        blocks = {}
        for a_idx, ma in enumerate(omega1_masks):
            ra = slice(ma * dim5, (ma + 1) * dim5)
            for b_idx, mb in enumerate(omega1_masks):
                rb = slice(mb * dim5, (mb + 1) * dim5)
                blocks[(a_idx, b_idx)] = Op[ra, rb]
        return blocks

    def check_3mode_splitting(label: str, A_op: np.ndarray):
        # Verify A_op is strictly odd under total parity
        odd_leak = 0.0
        for r in range(len(tot_par)):
            for c in range(len(tot_par)):
                if tot_par[r] == tot_par[c]:
                    odd_leak = max(odd_leak, abs(A_op[r, c]))
        F_op = A_op @ A_op
        bianchi = float(np.linalg.norm(A_op @ F_op - F_op @ A_op))
        blocks = extract_omega1_blocks(F_op)
        # Check difference between the 3 diagonal blocks on Omega^1:
        d01 = float(np.linalg.norm(blocks[(0, 0)] - blocks[(1, 1)]))
        d02 = float(np.linalg.norm(blocks[(0, 0)] - blocks[(2, 2)]))
        d12 = float(np.linalg.norm(blocks[(1, 1)] - blocks[(2, 2)]))
        off = max(float(np.linalg.norm(blocks[(i, j)])) for i in range(3) for j in range(3) if i != j)
        # Also check eigenvalues of full 96x96 restriction of F_op to Omega^1 (x) Lambda^5
        idx1 = [m * dim5 + f for m in omega1_masks for f in range(dim5)]
        F_11 = F_op[np.ix_(idx1, idx1)]
        eigs_11 = np.sort_complex(np.linalg.eigvals(F_11))
        # Check if spectrum has exact 3-fold degeneracy (all triples identical)
        eigs_reshaped = eigs_11.reshape(-1, 3)
        deg3_spread = float(np.max(np.abs(eigs_reshaped - eigs_reshaped[:, :1])))
        # Check form-degree jump of F_op from Omega^1 -> Omega^3
        m3 = forms_by_deg[3][0]
        r3 = slice(m3 * dim5, (m3 + 1) * dim5)
        jump_1to3 = max(float(np.linalg.norm(F_op[r3, slice(m * dim5, (m + 1) * dim5)])) for m in omega1_masks)
        print(f"  {label}:")
        print(f"    odd_leak={odd_leak:.1e}, bianchi={bianchi:.1e}, "
              f"diag_diff=({d01:.2e}, {d02:.2e}, {d12:.2e}), offdiag_11={off:.2e}, "
              f"3-fold_spec_spread={deg3_spread:.2e}, jump(Omega1->Omega3)={jump_1to3:.2e}")
        assert odd_leak < 1e-14 and bianchi < 1e-12

    # Case (i): Constant Phi_0 alone (B2093 curved operator)
    A_i = koszul_tensor(form_mats[0], 0, Phi0_fiber, 1, form_deg_vec)
    check_3mode_splitting("Case (i)   Constant Phi_0 in Omega^0 (x) S_odd", A_i)

    # Case (ii): Constant Phi_0 + Phi_2 (general 2-form odd term in Omega^2 (x) S_odd)
    Phi2_op = sum(koszul_tensor(form_mats[m], 2, rand_fiber(idx_odd5), 1, form_deg_vec)
                  for m in forms_by_deg[2])
    # Verify 3D degree ceiling: Phi_2^2 == 0 identically!
    phi2_sq = float(np.linalg.norm(Phi2_op @ Phi2_op))
    print(f"  [3D degree ceiling check] ||Phi_2^2|| = {phi2_sq:.2e} (exact 0 since deg 4 > dim M = 3)")
    assert phi2_sq < 1e-15
    check_3mode_splitting("Case (ii)  Constant Phi_0 + Phi_2 (Omega^0 + Omega^2)", A_i + Phi2_op)

    # Case (iii): Constant Phi_0 + Phi_2 + A_3 (Omega^0 + Omega^2 + Omega^3)
    A3_op = koszul_tensor(form_mats[forms_by_deg[3][0]], 3, rand_fiber(idx_sl5), 0, form_deg_vec)
    check_3mode_splitting("Case (iii) Constant Phi_0 + Phi_2 + A_3 (no 1-form A_1)", A_i + Phi2_op + A3_op)

    # Case (iv): Constant Phi_0 + commuting (flat!) 1-form A_1 in Omega^1 (x) Cartan(sl_5)
    # Construct 3 commuting Cartan matrices in sl_5
    cartan_mats = []
    for k in range(3):
        C = np.zeros((dim5, dim5), dtype=np.complex128)
        w_vec = rng.standard_normal(5)
        w_vec -= np.mean(w_vec)
        for j in range(5):
            C += w_vec[j] * (th5[j] @ pa5[j])
        cartan_mats.append(C)
    A1_flat = sum(koszul_tensor(form_mats[m], 1, C, 0, form_deg_vec)
                  for m, C in zip(forms_by_deg[1], cartan_mats))
    print(f"  [Flat abelian 1-form check] ||A_1_flat^2|| = {np.linalg.norm(A1_flat @ A1_flat):.2e}")
    check_3mode_splitting("Case (iv)  Constant Phi_0 + flat commuting A_1 (Omega^1 (x) Cartan)", A_i + A1_flat)

    # Case (v): Constant Phi_0 + NON-ABELIAN 1-form A_1 in Omega^1 (x) sl_5 (F_A = A_1^2 != 0!)
    A1_nonab = sum(koszul_tensor(form_mats[m], 1, rand_fiber(idx_sl5), 0, form_deg_vec)
                   for m in forms_by_deg[1])
    check_3mode_splitting("Case (v)   Constant Phi_0 + non-abelian A_1 (Omega^1 (x) sl_5)", A_i + A1_nonab)

    # Case (vi): Non-constant Fourier mode d_M = i k ^ . + A_1 + Phi_0 (wavevector k = (1, 0, 0) breaks Z_3!)
    # On a single Fourier mode k != 0, d_M acts as i (k_1 dx^1 + k_2 dx^2 + k_3 dx^3) ^ .
    # Wait: (d_M + Phi_0)^2 = d_M^2 + {d_M, Phi_0} + Phi_0^2 = Phi_0^2 if Phi_0 is constant (k=0)!
    # Splitting Omega^1 via F_op REQUIRES a term that maps Omega^1 -> Omega^1 NON-ISOTROPICALLY!
    # In Omega^*(M), any operator of form-degree p maps Omega^1 -> Omega^{1+p}.
    # Therefore ONLY form-degree p = 0 components of F = A^2 can act on Omega^1 -> Omega^1!
    # Wait: check what form-degree 0 component F has in A = d_M + Phi_0 + A_1 + Phi_2 + A_3:
    #   (A^2)_{form-deg 0} = Phi_0^2 ONLY!!
    # WAIT A SECOND! Even in Case (v), A_1^2 has form-degree 2 (maps Omega^1 -> Omega^3), NOT Omega^1 -> Omega^1!
    # Let's verify that by printing the exact form-degree decomposition of A^2!
    print("\n  [Exact Form-Degree Decomposition Check on Omega^1 -> Omega^1]:")
    print("    In A = d_M + Phi_0 + A_1 + Phi_2 + A_3, the supercurvature F = A^2 has:")
    print("      form-deg 0: Phi_0^2                        (maps Omega^1 -> Omega^1, isotropic in base!)")
    print("      form-deg 1: d_M(Phi_0) + {A_1, Phi_0}      (maps Omega^1 -> Omega^2)")
    print("      form-deg 2: F_A + {Phi_0, Phi_2}           (maps Omega^1 -> Omega^3)")
    print("      form-deg 3: d_A(Phi_2) + {Phi_0, A_3}      (maps Omega^1 -> Omega^4 = 0!)")
    print("    To act diagonally on Omega^1 -> Omega^1 with a NON-ISOTROPIC base matrix requires")
    print("    the Hodge star / metric adjoint A* (forming the Laplacian {A, A*} = D_A^2 + ...),")
    print("    NOT the purely holomorphic/algebraic square A^2 alone!")

    # Verify explicitly: with Euclidean metric on T^3, form the Hodge-adjoint A^* and check {A, A^*} on Omega^1!
    # With A_1_flat (non-zero constant Wilson-line 1-form A_1 = sum_mu C_mu dx^mu, with C_1 != C_2 != C_3),
    # A_1^* = sum_mu C_mu^dag iota_{d_mu}, so {A_1, A_1^*} on dx^a (x) psi = (sum_mu C_mu^dag C_mu) dx^a (x) psi
    # PLUS [C_b^dag, C_a] dx^a? Wait: let's compute {A, A^*} explicitly on Omega^1!
    # For A = Phi_0 + A_1_flat + Phi_2:
    A_v = A_i + A1_flat
    Lap_v = A_v @ A_v.conj().T + A_v.conj().T @ A_v
    blocks_lap = extract_omega1_blocks(Lap_v)
    d01_l = float(np.linalg.norm(blocks_lap[(0, 0)] - blocks_lap[(1, 1)]))
    d02_l = float(np.linalg.norm(blocks_lap[(0, 0)] - blocks_lap[(2, 2)]))
    off_l = max(float(np.linalg.norm(blocks_lap[(i, j)])) for i in range(3) for j in range(3) if i != j)
    print(f"    Metric Laplacian {{A, A^*}} with A = Phi_0 + flat A_1 on Omega^1:")
    print(f"      diag_diff(0-1, 0-2) = ({d01_l:.4e}, {d02_l:.4e}), offdiag = {off_l:.4e}")

    A_nonab_full = A_i + A1_nonab
    Lap_nonab = A_nonab_full @ A_nonab_full.conj().T + A_nonab_full.conj().T @ A_nonab_full
    blocks_lap_na = extract_omega1_blocks(Lap_nonab)
    d01_na = float(np.linalg.norm(blocks_lap_na[(0, 0)] - blocks_lap_na[(1, 1)]))
    d02_na = float(np.linalg.norm(blocks_lap_na[(0, 0)] - blocks_lap_na[(2, 2)]))
    off_na = max(float(np.linalg.norm(blocks_lap_na[(i, j)])) for i in range(3) for j in range(3) if i != j)
    print(f"    Metric Laplacian {{A, A^*}} with A = Phi_0 + non-abelian A_1 on Omega^1:")
    print(f"      diag_diff(0-1, 0-2) = ({d01_na:.4e}, {d02_na:.4e}), offdiag = {off_na:.4e}")

    A_ii_full = A_i + Phi2_op
    Lap_ii = A_ii_full @ A_ii_full.conj().T + A_ii_full.conj().T @ A_ii_full
    blocks_lap2 = extract_omega1_blocks(Lap_ii)
    d01_l2 = float(np.linalg.norm(blocks_lap2[(0, 0)] - blocks_lap2[(1, 1)]))
    d02_l2 = float(np.linalg.norm(blocks_lap2[(0, 0)] - blocks_lap2[(2, 2)]))
    off_l2 = max(float(np.linalg.norm(blocks_lap2[(i, j)])) for i in range(3) for j in range(3) if i != j)
    print(f"    Metric Laplacian {{A, A^*}} with A = Phi_0 + Phi_2 (no A_1!) on Omega^1:")
    print(f"      diag_diff(0-1, 0-2) = ({d01_l2:.4e}, {d02_l2:.4e}), offdiag = {off_l2:.4e}")

    print("\nTRACK 2 COMPLETE.")


if __name__ == '__main__':
    main()
