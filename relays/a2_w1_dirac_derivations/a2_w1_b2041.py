#!/usr/bin/env python3
"""Card A2-W1 Part 2 (M100): Independent second derivation of B2041 (140 bundles, 0 of 19).
Constructs from first principles (zero main scripts read):
  1. H_4 = <a, b_0> mod 4 inside SL(2, Z[w]/4) (order 320 = 2^4 : D_5) and its 20 irreps
     (4x1D, 4x2D, 12x5D) via regular-representation central + right-action block diagonalization.
  2. 2T = <a, b_0> mod sqrt(-3) = SL(2, F_3) (order 24) and its 7 irreps (1, 1', 1'', 2, 2', 2'', 3).
  3. Exact-PDE Cusp-Fourier D_{H^3} zero-mode solver: expands Psi = t * Phi in exact decaying
     L^2 eigenmodes of peripheral meridian a = U(1) and longitude l = -U(-2 sqrt(-3)), and solves
     b_0-equivariance at overdetermined collocation points near the isometric sphere of b_0.
  4. Two independent refinement settings (K_1=2.2, M_1=72; K_2=2.9, M_2=120) + out-of-sample H^3 check,
     plus level-1 (B2035), level-2 (B2038, 28 bundles), and wrong-sign spin control.
"""
import cmath
import json
import math
import pathlib
import time
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
W_C = complex(-0.5, math.sqrt(3.0) / 2.0)
SQ3 = math.sqrt(3.0)

# ---------------------------------------------------------------------------
# Eisenstein ring O = Z[w], w^2 + w + 1 = 0
# ---------------------------------------------------------------------------
def e_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0] - a[1] * b[1])

def e_add(a, b):
    return (a[0] + b[0], a[1] + b[1])

def e_mod(a, N):
    return (a[0] % N, a[1] % N)

def mat_mul_mod(A, B, N):
    return (
        e_mod(e_add(e_mul(A[0], B[0]), e_mul(A[1], B[2])), N),
        e_mod(e_add(e_mul(A[0], B[1]), e_mul(A[1], B[3])), N),
        e_mod(e_add(e_mul(A[2], B[0]), e_mul(A[3], B[2])), N),
        e_mod(e_add(e_mul(A[2], B[1]), e_mul(A[3], B[3])), N),
    )

def mat_inv_mod(A, N):
    return (
        e_mod(A[3], N),
        e_mod((-A[1][0], -A[1][1]), N),
        e_mod((-A[2][0], -A[2][1]), N),
        e_mod(A[0], N),
    )

def mat_mul_3(A, B):
    return (
        (A[0] * B[0] + A[1] * B[2]) % 3,
        (A[0] * B[1] + A[1] * B[3]) % 3,
        (A[2] * B[0] + A[3] * B[2]) % 3,
        (A[2] * B[1] + A[3] * B[3]) % 3,
    )

def mat_inv_3(A):
    return (A[3], (-A[1]) % 3, (-A[2]) % 3, A[0])

# ---------------------------------------------------------------------------
# Generic Finite Group Decomposition into Exact Unitary Irreps
# ---------------------------------------------------------------------------
def build_group(gens_inv_pairs, mul_fn, ident):
    seen = {ident: 0}
    elems = [ident]
    h = 0
    while h < len(elems):
        x = elems[h]
        h += 1
        for g in gens_inv_pairs:
            y = mul_fn(x, g)
            if y not in seen:
                seen[y] = len(elems)
                elems.append(y)
    n = len(elems)
    mul_tab = np.zeros((n, n), dtype=np.int32)
    for i, a in enumerate(elems):
        for j, b in enumerate(elems):
            mul_tab[i, j] = seen[mul_fn(a, b)]
    inv_idx = np.zeros(n, dtype=np.int32)
    for i in range(n):
        for j in range(n):
            if mul_tab[i, j] == 0:
                inv_idx[i] = j
                break
    return elems, seen, mul_tab, inv_idx


def decompose_irreps(elems, mul_tab, inv_idx, seed=20261223):
    """Decompose regular representation of finite group G into inequivalent unitary irreps."""
    n = len(elems)
    # Conjugacy classes
    visited = [False] * n
    classes = []
    for i in range(n):
        if visited[i]:
            continue
        cls = set()
        for g in range(n):
            c = int(mul_tab[mul_tab[g, i], inv_idx[g]])
            cls.add(c)
        for c in cls:
            visited[c] = True
        classes.append(sorted(cls))

    # Left & Right regular permutation matrices L[g][x, y] = (g * y == x), R[h][x, y] = (y * h^-1 == x)
    L = np.zeros((n, n, n), dtype=np.complex128)
    R = np.zeros((n, n, n), dtype=np.complex128)
    rows = np.arange(n)
    for g in range(n):
        L[g, mul_tab[g, rows], rows] = 1.0
        R[g, mul_tab[rows, inv_idx[g]], rows] = 1.0

    # Generic Hermitian central operator M_C separates all |classes| two-sided ideals
    rng = np.random.default_rng(seed)
    M_C = np.zeros((n, n), dtype=np.complex128)
    for cls in classes:
        C_k = np.sum(L[cls], axis=0)
        re_w = rng.normal()
        im_w = rng.normal()
        M_C += re_w * (C_k + C_k.conj().T) + 1j * im_w * (C_k - C_k.conj().T)
    M_C = 0.5 * (M_C + M_C.conj().T)
    evals, evecs = np.linalg.eigh(M_C)

    # Cluster eigenvalues of M_C into two-sided blocks of dimension d^2
    blocks = []
    i = 0
    while i < n:
        j = i + 1
        while j < n and abs(evals[j] - evals[i]) < 1e-6:
            j += 1
        blocks.append(evecs[:, i:j])
        i = j
    assert len(blocks) == len(classes), f"Expected {len(classes)} blocks, got {len(blocks)}"

    # Generic Hermitian operator from RIGHT regular rep (commutes with all L[g])
    M_R = np.zeros((n, n), dtype=np.complex128)
    for _ in range(min(n, 40)):
        h = int(rng.integers(0, n))
        re_w = rng.normal()
        im_w = rng.normal()
        M_R += re_w * (R[h] + R[h].conj().T) + 1j * im_w * (R[h] - R[h].conj().T)
    M_R = 0.5 * (M_R + M_R.conj().T)

    irreps = []
    for V in blocks:
        d2 = V.shape[1]
        d = int(round(math.sqrt(d2)))
        assert d * d == d2, f"Block dim {d2} is not a square"
        B = V.conj().T @ M_R @ V
        B = 0.5 * (B + B.conj().T)
        bvals, bvecs = np.linalg.eigh(B)
        # First eigenspace of multiplicity d
        k = 1
        while k < d2 and abs(bvals[k] - bvals[0]) < 1e-6:
            k += 1
        assert k == d, f"Expected sub-block mult {d}, got {k}"
        W = V @ bvecs[:, :d]  # n x d orthonormal invariant column space
        # rho[g] = W^* L[g] W
        rho = np.einsum("ai,gab,bj->gij", W.conj(), L, W)
        irreps.append(rho)

    # Verify unitarity, homomorphism on random pairs, and character orthonormality
    chars = np.array([np.trace(rho, axis1=1, axis2=2) for rho in irreps])
    ortho = (chars @ chars.conj().T) / n
    assert np.max(np.abs(ortho - np.eye(len(irreps)))) < 1e-9, "Character orthogonality failed"
    for idx_r, rho in enumerate(irreps):
        d = rho.shape[1]
        assert np.max(np.abs(np.einsum("gik,gjk->gij", rho.conj(), rho) - np.eye(d))) < 1e-10
        for g in rng.integers(0, n, size=10):
            h = int(rng.integers(0, n))
            assert np.max(np.abs(rho[g] @ rho[h] - rho[mul_tab[g, h]])) < 1e-10
    return irreps, classes, chars


# ---------------------------------------------------------------------------
# Hyperbolic H^3 Action and Spinor Automorphy
# ---------------------------------------------------------------------------
def act_b0_h3(z, t, b0_c=(1+0j, 0j, 1+W_C, 1+0j)):
    """Exact SL(2, C) action on q = z + j t -> q' = (a q + b)(c q + d)^-1 and SU(2) factor U_D."""
    a, b, c, d = b0_c
    # Den = (c z + d) + j (conj(c) * t) -> M(A, B) = [[A, -conj(B)], [B, conj(A)]]
    A_d = c * z + d
    B_d = c.conjugate() * t
    Den = np.array([[A_d, -B_d.conjugate()], [B_d, A_d.conjugate()]], dtype=np.complex128)
    A_n = a * z + b
    B_n = a.conjugate() * t
    Num = np.array([[A_n, -B_n.conjugate()], [B_n, A_n.conjugate()]], dtype=np.complex128)
    Q_img = Num @ np.linalg.inv(Den)
    z_img = Q_img[0, 0]
    t_img = float(Q_img[1, 0].real)
    det_D = float((abs(A_d) ** 2 + abs(B_d) ** 2))
    U_D = Den / math.sqrt(det_D)
    return z_img, t_img, U_D


def generate_collocation_points(M_pts, seed):
    """Deterministic wide cusp-window points p_m = (z_m, t_m) with t in [0.65, 1.00], t_img >= 0.60."""
    rng = np.random.default_rng(seed)
    pts = []
    while len(pts) < M_pts:
        x = -0.5 + 1.4 * (rng.random() - 0.5)
        y = 0.4 + 1.4 * (rng.random() - 0.5)
        z = complex(x, y)
        t = 0.65 + 0.35 * rng.random()
        zi, ti, Ub = act_b0_h3(z, t)
        if ti >= 0.60:
            pts.append((z, t, zi, ti, Ub))
    return pts


def channel_blocks(alpha, beta, K_cut, pts, d_l=-1, y_l=-2.0 * SQ3):
    """Build exact 2-spinor collocation stacks for one abelian cusp channel (alpha, beta):
      Psi_{nu}(z, t) = t * exp(2*pi*i*(nu_x x + nu_y y) - 2*pi*|nu|*t) * v_+(nu)
      where v_+(nu) = [i * conj(nu), |nu|] / (sqrt(2) * |nu|) has unit norm!
    Returns (nus, B_img, B_src), each B matrix of shape (2*M, n_nu) column-normalized on domain.
    """
    n1_max = int(math.ceil(K_cut)) + 2
    n2_max = int(math.ceil(K_cut * abs(y_l))) + 2
    nus = []
    for n1 in range(-n1_max, n1_max + 1):
        nu_x = alpha + n1
        if abs(nu_x) > K_cut + 1e-12:
            continue
        for n2 in range(-n2_max, n2_max + 1):
            nu_y = (beta + n2) / abs(y_l)
            r = math.hypot(nu_x, nu_y)
            if 1e-12 < r <= K_cut + 1e-12:
                nus.append((nu_x, nu_y, r))
    nus.sort(key=lambda t: (t[2], t[0], t[1]))
    n_nu = len(nus)
    M = len(pts)

    nu_x_arr = np.array([v[0] for v in nus], dtype=np.float64)
    nu_y_arr = np.array([v[1] for v in nus], dtype=np.float64)
    nu_r_arr = np.array([v[2] for v in nus], dtype=np.float64)
    # Unit null vectors v_+(nu): [i*(nu_x - i*nu_y), |nu|] / (sqrt(2)*|nu|)
    v_spin = np.zeros((2, n_nu), dtype=np.complex128)
    v_spin[0] = (1j * (nu_x_arr - 1j * nu_y_arr)) / (math.sqrt(2.0) * nu_r_arr)
    v_spin[1] = 1.0 / math.sqrt(2.0)

    B_img = np.zeros((2 * M, n_nu), dtype=np.complex128)
    B_src = np.zeros((2 * M, n_nu), dtype=np.complex128)
    # Pure source norm vs collocation pair norm for balanced normalization
    S_raw = np.zeros((2 * M, n_nu), dtype=np.complex128)

    for m, (z, t, zi, ti, Ub) in enumerate(pts):
        x, y = z.real, z.imag
        xi, yi = zi.real, zi.imag
        sc_src = t * np.exp(-2.0 * math.pi * nu_r_arr * t + 2j * math.pi * (nu_x_arr * x + nu_y_arr * y))
        sc_img = ti * np.exp(-2.0 * math.pi * nu_r_arr * ti + 2j * math.pi * (nu_x_arr * xi + nu_y_arr * yi))
        psi_src = v_spin * sc_src[None, :]     # 2 x n_nu
        psi_img = v_spin * sc_img[None, :]     # 2 x n_nu
        S_raw[2 * m : 2 * m + 2, :] = psi_src
        B_img[2 * m : 2 * m + 2, :] = psi_img
        B_src[2 * m : 2 * m + 2, :] = Ub @ psi_src

    # Normalize each basis mode by average domain amplitude across (p_m, b0(p_m))
    # so every basis column has O(1) scale and high-|nu| single columns never masquerade as tiny sv!
    col_norms = np.sqrt((np.sum(np.abs(B_img) ** 2, axis=0) + np.sum(np.abs(B_src) ** 2, axis=0)) / (2.0 * M))
    B_img /= col_norms[None, :]
    B_src /= col_norms[None, :]
    B_img /= math.sqrt(M)
    B_src /= math.sqrt(M)
    return nus, v_spin, col_norms, B_img, B_src


def build_bundle_blocks_cache(irreps_2T, irreps_H4, idx_a_2T, idx_l_2T, idx_a_H4, idx_l_H4, K_cut, pts):
    """Find peripheral simultaneous eigenbases for all 140 bundles and precompute distinct (alpha, beta) blocks."""
    bundle_eigs = {}
    needed_ab = set()
    for i2, r2 in enumerate(irreps_2T):
        M_a2 = r2[idx_a_2T]
        M_l2 = r2[idx_l_2T]
        for j4, r4 in enumerate(irreps_H4):
            M_a = np.kron(M_a2, r4[idx_a_H4])
            # Spin sign U_D(l) = -I_2 multiplies rho(l)!
            M_l = -np.kron(M_l2, r4[idx_l_H4])
            D = M_a.shape[0]
            # Simultaneously diagonalize commuting unitary M_a, M_l via generic linear comb
            C_comb = M_a + cmath.exp(0.37j) * M_l + cmath.exp(-0.91j) * (M_a @ M_l)
            vals, Q = np.linalg.eig(C_comb)
            # Re-orthonormalize via QR on degenerate eigenspaces or Gram-Schmidt (actually M_a, M_l are normal so Q is unitary if distinct; if repeated, cluster and QR)
            # Cluster by M_a, M_l eigenvalues directly!
            # Wait: eig of normal matrix in numpy uses Schur -> Q^* M_a Q and Q^* M_l Q diagonal? Let's verify & polish via QR on clusters!
            Q, _ = np.linalg.qr(Q)
            Da = Q.conj().T @ M_a @ Q
            Dl = Q.conj().T @ M_l @ Q
            # Check off-diagonal residual; if degenerate vals mixed non-commuting? No, they commute! Still, split degenerate blocks of vals:
            # Better: refine inside any block where off-diag > 1e-10
            if np.max(np.abs(Da - np.diag(np.diag(Da)))) > 1e-9 or np.max(np.abs(Dl - np.diag(np.diag(Dl)))) > 1e-9:
                # Diagonalize M_a first (Hermitian trick via real/imag or random phase Schur), then M_l in each eigenspace
                va, Qa = np.linalg.eig(M_a)
                Qa, _ = np.linalg.qr(Qa)
                # Cluster va
                used = [False] * D
                cols = []
                for c in range(D):
                    if used[c]:
                        continue
                    grp = [k for k in range(D) if not used[k] and abs(va[k] - va[c]) < 1e-6]
                    for k in grp:
                        used[k] = True
                    V_sub = Qa[:, grp]
                    V_sub, _ = np.linalg.qr(V_sub)
                    sub_l = V_sub.conj().T @ M_l @ V_sub
                    _, Ul = np.linalg.eig(sub_l)
                    Ul, _ = np.linalg.qr(Ul)
                    cols.append(V_sub @ Ul)
                Q = np.hstack(cols)
                Da = Q.conj().T @ M_a @ Q
                Dl = Q.conj().T @ M_l @ Q
            assert np.max(np.abs(Da - np.diag(np.diag(Da)))) < 1e-10
            assert np.max(np.abs(Dl - np.diag(np.diag(Dl)))) < 1e-10
            alphas = []
            betas = []
            for k in range(D):
                # Snap rational phase k/12, m/4 to clean mod 1 float in [0, 1)
                al = (cmath.phase(Da[k, k]) / (2.0 * math.pi)) % 1.0
                be = (cmath.phase(Dl[k, k]) / (2.0 * math.pi)) % 1.0
                al_r = round(al * 24) / 24.0
                be_r = round(be * 24) / 24.0
                assert abs(al - al_r) < 1e-9 or abs(al - al_r - 1.0) < 1e-9
                assert abs(be - be_r) < 1e-9 or abs(be - be_r - 1.0) < 1e-9
                al_r = al_r % 1.0
                be_r = be_r % 1.0
                if abs(al_r - 1.0) < 1e-12: al_r = 0.0
                if abs(be_r - 1.0) < 1e-12: be_r = 0.0
                alphas.append(al_r)
                betas.append(be_r)
                needed_ab.add((al_r, be_r))
            bundle_eigs[(i2, j4)] = (Q, list(zip(alphas, betas)))

    ab_cache = {}
    for ab in sorted(needed_ab):
        ab_cache[ab] = channel_blocks(ab[0], ab[1], K_cut, pts)
    return bundle_eigs, ab_cache


def assemble_and_svd(Q, ab_list, rho_b0, ab_cache, M_pts, sign_spin=+1, want_right_vec=False):
    """Assemble collocation mismatch matrix A for bundle and compute smallest singular values."""
    D = Q.shape[0]
    B_b0 = Q.conj().T @ rho_b0 @ Q  # D x D action of b_0 in peripheral eigenbasis
    col_offsets = [0]
    for ab in ab_list:
        n_nu = ab_cache[ab][3].shape[1]
        col_offsets.append(col_offsets[-1] + n_nu)
    N_cols = col_offsets[-1]
    N_rows = D * 2 * M_pts
    A = np.zeros((N_rows, N_cols), dtype=np.complex128)

    for j in range(D):
        _, _, _, B_img_j, B_src_j = ab_cache[ab_list[j]]
        c0, c1 = col_offsets[j], col_offsets[j + 1]
        # + Psi(b0(p_m)) along e_j:
        A[j * (2 * M_pts) : (j + 1) * (2 * M_pts), c0:c1] += B_img_j
        # - sign_spin * U_D(b0) * Psi(p_m) along B_b0[:, j] = sum_i B_b0[i, j] e_i:
        for i in range(D):
            coeff = -sign_spin * B_b0[i, j]
            if abs(coeff) > 1e-13:
                A[i * (2 * M_pts) : (i + 1) * (2 * M_pts), c0:c1] += coeff * B_src_j

    if want_right_vec:
        _, sv, Vh = np.linalg.svd(A, full_matrices=False)
        return sv, Vh, col_offsets, Q
    else:
        sv = np.linalg.svd(A, compute_uv=False)
        return sv, None, col_offsets, Q


def eval_candidate_oos(vec, Q, ab_list, col_offsets, ab_cache, rho_b0, pts_oos):
    """Evaluate normalized candidate zero mode on unseen H^3 out-of-sample points p_m -> b0(p_m)."""
    D = Q.shape[0]
    # Reconstruct unnormalized coefficients at each point
    diffs = []
    norms = []
    for (z, t, zi, ti, Ub) in pts_oos:
        x, y = z.real, z.imag
        xi, yi = zi.real, zi.imag
        psi_p = np.zeros((2, D), dtype=np.complex128)
        psi_bp = np.zeros((2, D), dtype=np.complex128)
        for j in range(D):
            nus, v_spin, col_norms, _, _ = ab_cache[ab_list[j]]
            c = vec[col_offsets[j] : col_offsets[j + 1]] / col_norms
            nu_x = np.array([v[0] for v in nus])
            nu_y = np.array([v[1] for v in nus])
            nu_r = np.array([v[2] for v in nus])
            sc_s = t * np.exp(-2.0 * math.pi * nu_r * t + 2j * math.pi * (nu_x * x + nu_y * y))
            sc_i = ti * np.exp(-2.0 * math.pi * nu_r * ti + 2j * math.pi * (nu_x * xi + nu_y * yi))
            psi_p[:, j] = (v_spin * sc_s[None, :]) @ c
            psi_bp[:, j] = (v_spin * sc_i[None, :]) @ c
        # Transform back to original representation basis (optional, unitary invariance keeps norm identical!)
        # Wait: in eigenbasis, rho_b0 acts as B_b0 = Q^* rho_b0 Q!
        B_b0 = Q.conj().T @ rho_b0 @ Q
        lhs = psi_bp
        rhs = (Ub @ psi_p) @ B_b0.T
        diffs.append(float(np.linalg.norm(lhs - rhs)))
        norms.append(float(np.linalg.norm(lhs)))
    rel_oos = math.sqrt(sum(d * d for d in diffs) / max(1e-30, sum(n * n for n in norms)))
    return rel_oos


def check_pde_basis(ab_cache):
    """Control C2: verify D_{H^3} Psi_nu = 0 identically by FD on arbitrary mode."""
    nus, v_spin, _, _, _ = next(iter(ab_cache.values()))
    s1 = np.array([[0, 1], [1, 0]], dtype=np.complex128)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
    s3 = np.array([[1, 0], [0, -1]], dtype=np.complex128)
    z0, t0 = 0.21 + 0.13j, 0.85
    eps = 1e-6
    max_res = 0.0
    for idx in [0, min(5, len(nus) - 1), len(nus) - 1]:
        nx, ny, nr = nus[idx]
        vs = v_spin[:, idx]
        def ev(x, y, t):
            return t * cmath.exp(-2 * math.pi * nr * t + 2j * math.pi * (nx * x + ny * y)) * vs
        val = ev(z0.real, z0.imag, t0)
        dx = (ev(z0.real + eps, z0.imag, t0) - ev(z0.real - eps, z0.imag, t0)) / (2 * eps)
        dy = (ev(z0.real, z0.imag + eps, t0) - ev(z0.real, z0.imag - eps, t0)) / (2 * eps)
        dt = (ev(z0.real, z0.imag, t0 + eps) - ev(z0.real, z0.imag, t0 - eps)) / (2 * eps)
        Dpsi = 1j * (t0 * (s1 @ dx + s2 @ dy + s3 @ dt) - s3 @ val)
        max_res = max(max_res, float(np.linalg.norm(Dpsi)))
    return max_res


def main():
    t_start = time.time()
    print("=== A2-W1 Part 2 (B2041 Independent 140-Bundle Dirac Zero-Mode Census) ===")

    # 1. Construct H_4 (order 320) and 2T (order 24)
    a_4 = ((1, 0), (1, 0), (0, 0), (1, 0))
    b0_4 = ((1, 0), (0, 0), (1, 1), (1, 0))
    ai_4, b0i_4 = mat_inv_mod(a_4, 4), mat_inv_mod(b0_4, 4)
    I_4 = ((1, 0), (0, 0), (0, 0), (1, 0))
    negI_4 = ((3, 0), (0, 0), (0, 0), (3, 0))
    l_4 = I_4
    for m in [b0_4, ai_4, b0i_4, a_4, a_4, b0i_4, ai_4, b0_4]:
        l_4 = mat_mul_mod(l_4, m, 4)

    elems_4, idx_map_4, mul_4, inv_4 = build_group([a_4, ai_4, b0_4, b0i_4], lambda x, y: mat_mul_mod(x, y, 4), I_4)
    idx_a_4, idx_b0_4, idx_l_4, idx_nI_4 = idx_map_4[a_4], idx_map_4[b0_4], idx_map_4[l_4], idx_map_4[negI_4]
    print(f"|H_4| = {len(elems_4)} (expected 320), l mod 4 == [[3,2],[0,3]]? {l_4 == ((3,0),(2,0),(0,0),(3,0))}")
    assert len(elems_4) == 320

    irreps_4, cls_4, chars_4 = decompose_irreps(elems_4, mul_4, inv_4, seed=1001)
    # Identify kernel of mod 2 map (H_4 -> D_5)
    ker_mod2 = [i for i, m in enumerate(elems_4) if (m[0][0]%2, m[0][1]%2, m[1][0]%2, m[1][1]%2, m[2][0]%2, m[2][1]%2, m[3][0]%2, m[3][1]%2) == (1,0,0,0,0,0,1,0)]
    print(f"|ker(H_4 -> H_2=D_5)| = {len(ker_mod2)}, |H_4 irreps| = {len(irreps_4)}, dims = {[r.shape[1] for r in irreps_4]}")

    # Label H_4 irreps nicely
    h4_meta = []
    for idx_r, rho in enumerate(irreps_4):
        d = rho.shape[1]
        is_lvl2 = all(np.max(np.abs(rho[k] - np.eye(d))) < 1e-10 for k in ker_mod2)
        tr_a = float(np.trace(rho[idx_a_4]).real)
        tr_nI = float(np.trace(rho[idx_nI_4]).real)
        if d == 1:
            if abs(tr_a - 1.0) < 1e-6 and is_lvl2: lbl = "1(lvl2)"
            elif abs(tr_a + 1.0) < 1e-6 and is_lvl2: lbl = "sign(lvl2)"
            elif abs(tr_a - 1.0) < 1e-6: lbl = f"1a_l4(i={idx_r})"
            else: lbl = f"1s_l4(i={idx_r})"
        elif d == 2:
            lbl = f"2{'(lvl2)' if is_lvl2 else '_l4'}(i={idx_r},tr_a={tr_a:.2f})"
        else:
            lbl = f"5(i={idx_r},tr_a={tr_a:.2f},nI={tr_nI:+.0f})"
        h4_meta.append({"idx": idx_r, "dim": d, "lvl2": is_lvl2, "label": lbl, "tr_a": tr_a, "tr_nI": tr_nI})

    # Construct 2T = SL(2, F_3)
    a_3 = (1, 1, 0, 1)
    b0_3 = (1, 0, 2, 1)
    ai_3, b0i_3 = mat_inv_3(a_3), mat_inv_3(b0_3)
    I_3 = (1, 0, 0, 1)
    negI_3 = (2, 0, 0, 2)
    l_3 = I_3
    for m in [b0_3, ai_3, b0i_3, a_3, a_3, b0i_3, ai_3, b0_3]:
        l_3 = mat_mul_3(l_3, m)
    elems_3, idx_map_3, mul_3, inv_3 = build_group([a_3, ai_3, b0_3, b0i_3], mat_mul_3, I_3)
    idx_a_3, idx_b0_3, idx_l_3, idx_nI_3 = idx_map_3[a_3], idx_map_3[b0_3], idx_map_3[l_3], idx_map_3[negI_3]
    assert len(elems_3) == 24 and l_3 == negI_3
    irreps_3, cls_3, chars_3 = decompose_irreps(elems_3, mul_3, inv_3, seed=2002)
    t2_meta = []
    for idx_r, rho in enumerate(irreps_3):
        d = rho.shape[1]
        tr_a = complex(np.trace(rho[idx_a_3]))
        nI_sgn = round(float(np.trace(rho[idx_nI_3]).real) / d)
        if d == 1:
            lbl = "1" if abs(tr_a - 1.0) < 1e-6 else ("1'" if tr_a.imag > 0 else "1''")
        elif d == 2:
            # In SL(2, F_3), a has order 3 and eigenvalues w, w^2 (sum -1) in standard 2D rep '2'
            lbl = "2" if abs(tr_a + 1.0) < 1e-6 else ("2'" if tr_a.imag < 0 else "2''")
        else:
            lbl = "3"
        t2_meta.append({"idx": idx_r, "dim": d, "label": lbl, "nI_sgn": nI_sgn})
    print(f"|2T| = {len(elems_3)}, irreps = {[m['label'] for m in t2_meta]}")
    print(f"Total bundles = {len(irreps_3)} x {len(irreps_4)} = {len(irreps_3)*len(irreps_4)}, level-2 = {sum(1 for m in h4_meta if m['lvl2'])*len(irreps_3)}")

    # Verify group relations on all irreps (a * b0^-1 * a^-1 * b0) * a == b0 * w2 and [a, l] == 0
    for rho in irreps_4:
        w2 = rho[idx_a_4] @ rho[idx_b0_4].conj().T @ rho[idx_a_4].conj().T @ rho[idx_b0_4]
        assert np.max(np.abs(w2 @ rho[idx_a_4] - rho[idx_b0_4] @ w2)) < 1e-11
        assert np.max(np.abs(rho[idx_a_4] @ rho[idx_l_4] - rho[idx_l_4] @ rho[idx_a_4])) < 1e-11
    for rho in irreps_3:
        w2 = rho[idx_a_3] @ rho[idx_b0_3].conj().T @ rho[idx_a_3].conj().T @ rho[idx_b0_3]
        assert np.max(np.abs(w2 @ rho[idx_a_3] - rho[idx_b0_3] @ w2)) < 1e-11
        assert np.max(np.abs(rho[idx_a_3] @ rho[idx_l_3] - rho[idx_l_3] @ rho[idx_a_3])) < 1e-11

    # 2. Setting 1 (coarse): K_1 = 2.2, M_1 = 72
    K1, M1 = 2.2, 72
    pts_1 = generate_collocation_points(M1, seed=31415)
    print(f"Setting 1: K_1={K1}, M_1={M1}, min_t_src={min(p[1] for p in pts_1):.3f}, min_t_img={min(p[3] for p in pts_1):.3f}")
    beigs_1, ab_cache_1 = build_bundle_blocks_cache(irreps_3, irreps_4, idx_a_3, idx_l_3, idx_a_4, idx_l_4, K1, pts_1)
    pde_err = check_pde_basis(ab_cache_1)
    print(f"Control C2 |D_{{H^3}} Psi_nu| basis check: {pde_err:.2e}")

    # Control C1: wrong spin sign on trivial bundle (1, 1)
    i2_triv = next(m["idx"] for m in t2_meta if m["label"] == "1")
    j4_triv = next(m["idx"] for m in h4_meta if m["label"] == "1(lvl2)")
    Q_t, ab_t = beigs_1[(i2_triv, j4_triv)]
    sv_triv_1, _, _, _ = assemble_and_svd(Q_t, ab_t, np.eye(1), ab_cache_1, M1, sign_spin=+1)
    sv_wrong_1, _, _, _ = assemble_and_svd(Q_t, ab_t, np.eye(1), ab_cache_1, M1, sign_spin=-1)
    print(f"Control C0 (1, 1) Setting 1 smallest 4 sv: {[f'{x:.2e}' for x in sv_triv_1[-4:][::-1]]}")
    print(f"Control C1 wrong spin sign min sv: {sv_wrong_1[-1]:.4f}")

    # Sweep all 140 bundles at Setting 1
    results = []
    for i2, m2 in enumerate(t2_meta):
        for j4, m4 in enumerate(h4_meta):
            D = m2["dim"] * m4["dim"]
            Q, ab_l = beigs_1[(i2, j4)]
            rho_b0 = np.kron(irreps_3[i2][idx_b0_3], irreps_4[j4][idx_b0_4])
            sv, _, _, _ = assemble_and_svd(Q, ab_l, rho_b0, ab_cache_1, M1, sign_spin=+1)
            results.append({
                "i2": i2, "j4": j4,
                "label_2T": m2["label"], "label_H4": m4["label"],
                "lvl2": m4["lvl2"], "dim": D,
                "sv1_smallest5": [float(x) for x in sv[-5:][::-1]],
                "sv1_min": float(sv[-1]),
            })

    results.sort(key=lambda r: r["sv1_min"])
    print(f"\nSetting 1 completed in {time.time() - t_start:.1f}s. Top 18 smallest sv_min across 140 bundles:")
    for r in results[:18]:
        svs = ", ".join(f"{x:.2e}" for x in r["sv1_smallest5"][:4])
        print(f"  {r['label_2T']:4s} x {r['label_H4']:24s} (D={r['dim']:2d}, lvl2={str(r['lvl2']):5s}): [{svs}]")

    # 3. Setting 2 (fine): K_2 = 2.8, M_2 = 120, on all candidates with sv1_min <= 1e-3 + top 8 runners-up + 1 per dim control!
    K2, M2 = 2.8, 120
    pts_2 = generate_collocation_points(M2, seed=271828)
    pts_oos = generate_collocation_points(30, seed=99991)
    print(f"\nSetting 2: K_2={K2}, M_2={M2}, min_t_src={min(p[1] for p in pts_2):.3f}, min_t_img={min(p[3] for p in pts_2):.3f}")
    beigs_2, ab_cache_2 = build_bundle_blocks_cache(irreps_3, irreps_4, idx_a_3, idx_l_3, idx_a_4, idx_l_4, K2, pts_2)

    cand_keys = {(r["i2"], r["j4"]) for r in results if r["sv1_min"] <= 1e-3}
    # Add top 8 non-hit runners-up
    runners = 0
    for r in results:
        if (r["i2"], r["j4"]) not in cand_keys and runners < 8:
            cand_keys.add((r["i2"], r["j4"]))
            runners += 1
    # Add 1 control per distinct dim from remaining bundles
    seen_dims = set()
    for r in results:
        if (r["i2"], r["j4"]) not in cand_keys and r["dim"] not in seen_dims:
            seen_dims.add(r["dim"])
            cand_keys.add((r["i2"], r["j4"]))

    # Control C1 at Setting 2 with OOS check
    Q_t2, ab_t2 = beigs_2[(i2_triv, j4_triv)]
    sv_wrong_2, Vh_wrong_2, offs_w2, _ = assemble_and_svd(Q_t2, ab_t2, np.eye(1), ab_cache_2, M2, sign_spin=-1, want_right_vec=True)
    oos_wrong = eval_candidate_oos(Vh_wrong_2[-1].conj(), Q_t2, ab_t2, offs_w2, ab_cache_2, np.eye(1), pts_oos)
    print(f"Control C1 wrong spin sign Setting 2 min sv: {sv_wrong_2[-1]:.4e} (vs S1 {sv_wrong_1[-1]:.4e}), OOS={oos_wrong:.2e}")

    hits = []
    ambiguous = []
    total_modes = 0
    lvl2_hits = []
    lvl2_modes = 0
    saved_second_wave = None

    for r in results:
        key = (r["i2"], r["j4"])
        if key not in cand_keys:
            r["sv2_smallest5"] = None
            r["zero_modes"] = 0
            r["status"] = "NON_HIT_S1"
            continue
        Q2, ab_l2 = beigs_2[key]
        rho_b0 = np.kron(irreps_3[r["i2"]][idx_b0_3], irreps_4[r["j4"]][idx_b0_4])
        sv2, Vh2, offs2, _ = assemble_and_svd(Q2, ab_l2, rho_b0, ab_cache_2, M2, sign_spin=+1, want_right_vec=True)
        sm2 = [float(x) for x in sv2[-5:][::-1]]
        sm1 = r["sv1_smallest5"]
        r["sv2_smallest5"] = sm2
        # Always compute OOS for top 4 smallest vectors of every tested bundle!
        oos_top4 = [
            eval_candidate_oos(Vh2[-(k + 1)].conj(), Q2, ab_l2, offs2, ab_cache_2, rho_b0, pts_oos)
            for k in range(min(4, len(sm2)))
        ]
        r["oos_top4"] = oos_top4
        k_hit = 0
        amb = False
        oos_vals = []
        for idx_s, s2 in enumerate(sm2[:4]):
            s1 = sm1[idx_s] if idx_s < len(sm1) else 1.0
            oos = oos_top4[idx_s]
            if s2 <= 2e-4 and (s2 <= 0.5 * s1 or (s2 <= 1e-8 and s1 <= 1e-8)) and oos <= 1e-3:
                k_hit += 1
                oos_vals.append(oos)
                if r["label_2T"] == "2" and r["label_H4"] == "sign(lvl2)" and idx_s == 0:
                    # Export normalized unscaled Fourier spectrum for B2040 cross-check!
                    v_cand = Vh2[-1].conj()
                    chans = []
                    for j in range(r["dim"]):
                        nus_j, _, cn_j, _, _ = ab_cache_2[ab_l2[j]]
                        c_un = v_cand[offs2[j] : offs2[j + 1]] / cn_j
                        chans.append({
                            "alpha_beta": list(ab_l2[j]),
                            "modes": [[nus_j[m][0], nus_j[m][1], float(c_un[m].real), float(c_un[m].imag)]
                                      for m in range(len(nus_j)) if abs(c_un[m]) > 1e-8]
                        })
                    saved_second_wave = {"Q_real": Q2.real.tolist(), "Q_imag": Q2.imag.tolist(), "channels": chans}
            elif s2 <= 1e-3 and oos <= 5e-2:
                amb = True
        r["zero_modes"] = k_hit
        r["oos_residuals"] = oos_vals
        r["status"] = "AMBIGUOUS" if amb else ("HIT" if k_hit > 0 else "CONTROL_CLEAR")
        if amb:
            ambiguous.append(r)
        if k_hit > 0:
            hits.append(r)
            total_modes += k_hit
            if r["lvl2"]:
                lvl2_hits.append(r)
                lvl2_modes += k_hit

    print("\n=== SUMMARY OF ZERO MODES (Setting 2 verified + Out-of-Sample H^3 Check) ===")
    for r in hits:
        print(f"  HIT rank={r['zero_modes']} | {r['label_2T']:4s} x {r['label_H4']:24s} (D={r['dim']:2d}, lvl2={str(r['lvl2']):5s}) "
              f"| sv1={[f'{x:.2e}' for x in r['sv1_smallest5'][:3]]} -> sv2={[f'{x:.2e}' for x in r['sv2_smallest5'][:3]]} "
              f"| OOS={[f'{x:.2e}' for x in r['oos_residuals']]} | OOS_next={r['oos_top4'][r['zero_modes']]:.2e}")
    print("\n  Runners-up & Controls tested at Setting 2 (with OOS check):")
    for r in [x for x in results if x["sv2_smallest5"] is not None and x["zero_modes"] == 0][:14]:
        print(f"  {r['status']:13s} | {r['label_2T']:4s} x {r['label_H4']:24s} (D={r['dim']:2d}) "
              f"| sv1_min={r['sv1_min']:.2e} -> sv2={[f'{x:.2e}' for x in r['sv2_smallest5'][:2]]} | OOS_min={r['oos_top4'][0]:.2e}")
    print(f"\nLevel-2 (B2038, 28 bundles): hitting bundles = {len(lvl2_hits)}, total zero modes = {lvl2_modes}")
    print(f"Level-4 (B2041, 140 bundles): hitting bundles = {len(hits)}, total zero modes = {total_modes}, ambiguous = {len(ambiguous)}")
    if ambiguous:
        print("AMBIGUOUS bundles:")
        for r in ambiguous:
            print(" ", r["label_2T"], r["label_H4"], r["sv1_smallest5"][:4], r["sv2_smallest5"][:4])

    out_path = HERE / "b2041_140_bundles_results.json"
    with open(out_path, "w") as f:
        json.dump({
            "settings": {"K1": K1, "M1": M1, "K2": K2, "M2": M2, "sv2_threshold": 2e-4, "oos_threshold": 1e-3},
            "controls": {"C2_pde_err": pde_err, "C1_wrong_sign_sv1": float(sv_wrong_1[-1]), "C1_wrong_sign_sv2": float(sv_wrong_2[-1]), "C1_wrong_sign_oos": float(oos_wrong)},
            "level2_summary": {"hitting_bundles": len(lvl2_hits), "total_modes": lvl2_modes},
            "level4_summary": {"hitting_bundles": len(hits), "total_modes": total_modes, "ambiguous_count": len(ambiguous)},
            "saved_second_wave_2_x_sign": saved_second_wave,
            "bundles": results,
        }, f, indent=2)
    print(f"Wrote {out_path} in {time.time() - t_start:.1f}s")


if __name__ == "__main__":
    main()
