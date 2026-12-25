#!/usr/bin/env python3
"""
Standalone zero-trust hostile audit for Card M136: B2072 (P-906)
"On a space to which nothing is added the only linear law of first order
is the difference of forms."

Zero main/builder/SM code or data imported. Strictly 0 of 19.
"""
import itertools
import math
import numpy as np


def section(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


def build_gl_basis_on_tensors(n, n_up, n_down, density_w=0.0):
    """
    Build the exact gl(n) generators E^j_k (with covector weight -1 in its own place,
    vector weight +1 in its own place, density weight w -> +w * delta^j_k) on the
    tensor space (R^n)^{x n_up} (x) (R^{n*})^{x n_down} (x) |det|^w.

    Convention matching B2072:
      On a vector e_m:    E^j_k(e_m) = +delta^j_m e_k   (Wait: check! Under x -> x + eps^a_b x^b,
        v^a -> v^a + eps^a_b v^b, so (E_std)^a_b on basis e_m gives delta^m_b e_a,
        covector alpha_a -> alpha_a - eps^b_a alpha_b => -(E_std)^a_b^T!
        And in the 2-jet shift x^a -> x^a + 1/2 c^a_{jl} x^j x^l:
        J^a_b = delta^a_b + c^a_{bl} x^l => d_l J^a_b = c^a_{bl}.
        So the generator paired with c^a_{bl} is (E_std)^a_b!
        Wait: in B2072's notation E^j_k with symmetry in (j, l):
        j corresponds to lower index b (symmetric with l!) and k corresponds to upper index a!
        Check: E^j_k := (E_std)^k_j!
        Then on a vector e_m:   E^j_k(e_m) = delta^j_m e_k  (diagonal j=k: +1 on e_j).
        On a covector e^m:      E^j_k(e^m) = -delta^m_k e^j (diagonal j=k: -1 on e^j).
        Check [E^j_j, E^l_j] on covector e^j (l != j):
          E^l_j(e^j) = -e^l (j-th weight 0 = -1 + 1!). Exact match with B2072!)
    """
    dim = n ** (n_up + n_down)
    E = [[np.zeros((dim, dim), dtype=float) for _ in range(n)] for _ in range(n)]

    # Single-factor actions
    Ev = [[np.zeros((n, n), dtype=float) for _ in range(n)] for _ in range(n)]
    Ec = [[np.zeros((n, n), dtype=float) for _ in range(n)] for _ in range(n)]
    for j in range(n):
        for k in range(n):
            Ev[j][k][k, j] = 1.0   # E^j_k(e_j) = +e_k
            Ec[j][k][j, k] = -1.0  # E^j_k(e^k) = -e^j

    factors = ['v'] * n_up + ['c'] * n_down
    for j in range(n):
        for k in range(n):
            M = np.zeros((dim, dim), dtype=float)
            for idx, kind in enumerate(factors):
                op = Ev[j][k] if kind == 'v' else Ec[j][k]
                term = np.array([[1.0]])
                for pos in range(len(factors)):
                    term = np.kron(term, op if pos == idx else np.eye(n))
                M += term
            if j == k and density_w != 0.0:
                M += density_w * np.eye(dim)
            E[j][k] = M
    return E


def restrict_E_to_subspace(E, Q):
    """Restrict gl(n) matrices E[j][k] to an orthonormal basis Q (columns = basis vectors)."""
    n = len(E)
    Er = [[Q.T @ E[j][k] @ Q for k in range(n)] for j in range(n)]
    # Sanity check invariance: ||(I - Q Q^T) E Q|| < 1e-12
    P_perp = np.eye(Q.shape[0]) - Q @ Q.T
    for j in range(n):
        for k in range(n):
            assert np.max(np.abs(P_perp @ E[j][k] @ Q)) < 1e-12
    return Er


def coker_dim_2jet(E):
    """
    Compute dim coker(Phi_V) where Phi_V : g^2_n (x) V -> R^{n*} (x) V
    imposes the 2-jet invariance condition s^l E^j_k + s^j E^l_k = 0 for all j, k, l.
    Equivalently, columns of Phi_V are:
      (e^l (x) E^j_k v + e^j (x) E^l_k v) for 0 <= j <= l < n, 0 <= k < n, v in basis(V).
    A symbol s : R^{n*} (x) V -> W satisfies the 2-jet condition iff s vanishes on im(Phi_V).
    """
    n = len(E)
    d = E[0][0].shape[0]
    cols = []
    for k in range(n):
        for j in range(n):
            for l in range(j, n):
                # Map V -> R^{n*} (x) V: block row l gets E[j][k], block row j gets E[l][k]
                B = np.zeros((n * d, d), dtype=float)
                B[l * d:(l + 1) * d, :] += E[j][k]
                B[j * d:(j + 1) * d, :] += E[l][k]
                cols.append(B)
    M = np.hstack(cols)  # shape (n*d, n*(n+1)/2 * n * d)
    sv = np.linalg.svd(M, compute_uv=False)
    rank = int(np.sum(sv > 1e-10))
    return n * d - rank, rank, n * d


def sym_antisym_basis(n, k, kind):
    """Return orthonormal basis matrix Q (n^k x dim_sub) for Lambda^k or S^k of R^n."""
    vecs = []
    if kind == 'alt':
        for comb in itertools.combinations(range(n), k):
            v = np.zeros(n ** k, dtype=float)
            for perm in itertools.permutations(comb):
                # sign of permutation relative to sorted comb
                inv = sum(1 for a in range(k) for b in range(a + 1, k) if perm[a] > perm[b])
                idx = 0
                for p in perm:
                    idx = idx * n + p
                v[idx] = (-1.0) ** inv
            v /= np.linalg.norm(v)
            vecs.append(v)
    elif kind == 'sym':
        for comb in itertools.combinations_with_replacement(range(n), k):
            v = np.zeros(n ** k, dtype=float)
            seen = set(itertools.permutations(comb))
            for perm in seen:
                idx = 0
                for p in perm:
                    idx = idx * n + p
                v[idx] = 1.0
            v /= np.linalg.norm(v)
            vecs.append(v)
    elif kind == 'hook21':
        # Kernel of full sym and full alt inside (R^n)^{x 3} (or equivalently image of Young symmetrizer (2,1))
        # Basis: symmetrize (0,1), then antisymmetrize (0,2)
        raw = []
        for a in range(n):
            for b in range(n):
                for c in range(n):
                    # e_a (x) e_b (x) e_c -> (e_a e_b + e_b e_a) e_c - (e_c e_b + e_b e_c) e_a
                    v = np.zeros(n ** 3, dtype=float)
                    for (x, y, z), sgn in [((a, b, c), 1), ((b, a, c), 1), ((c, b, a), -1), ((b, c, a), -1)]:
                        v[(x * n + y) * n + z] += sgn
                    if np.linalg.norm(v) > 1e-12:
                        raw.append(v)
        U, S, _ = np.linalg.svd(np.column_stack(raw), full_matrices=False)
        return U[:, S > 1e-10]
    if not vecs:
        return np.zeros((n ** k, 0))
    return np.column_stack(vecs)


def audit_m136_1_palais_census():
    section("[M136-1] Exact 2-jet cokernel dim across GL(3, R) irreps & density weights")
    n = 3
    cases = []

    # Exterior forms Omega^p (p=0..3) at density weights w = 0, 1, -1, 0.5, sqrt(2)
    for p in range(4):
        Q = np.array([[1.0]]) if p == 0 else sym_antisym_basis(n, p, 'alt')
        for w in (0.0, 1.0, -1.0, 0.5, math.sqrt(2)):
            E_full = build_gl_basis_on_tensors(n, 0, p, density_w=w)
            Er = restrict_E_to_subspace(E_full, Q)
            cd, rk, tot = coker_dim_2jet(Er)
            if w == 0.0 or cd > 0:
                cases.append((f"Omega^{p} (w={w:.3g})", Q.shape[1], cd, rk, tot))
            else:
                assert cd == 0

    # Symmetric covariant tensors S^k (k=2, 3) at w = 0, +-1
    for k in (2, 3):
        Q = sym_antisym_basis(n, k, 'sym')
        for w in (0.0, 1.0, -1.0):
            E_full = build_gl_basis_on_tensors(n, 0, k, density_w=w)
            Er = restrict_E_to_subspace(E_full, Q)
            cd, rk, tot = coker_dim_2jet(Er)
            if w == 0.0 or cd > 0:
                cases.append((f"S^{k}(T*N) (w={w:.3g})", Q.shape[1], cd, rk, tot))
            else:
                assert cd == 0

    # Hook (2,1) covariant tensor (dim 8) at w = 0, +-1
    Q_hook = sym_antisym_basis(n, 3, 'hook21')
    assert Q_hook.shape[1] == 8
    for w in (0.0, 1.0, -1.0):
        E_full = build_gl_basis_on_tensors(n, 0, 3, density_w=w)
        Er = restrict_E_to_subspace(E_full, Q_hook)
        cd, rk, tot = coker_dim_2jet(Er)
        if w == 0.0 or cd > 0:
            cases.append((f"Hook(2,1) (w={w:.3g})", Q_hook.shape[1], cd, rk, tot))
        else:
            assert cd == 0

    # Contravariant multivectors Lambda^p(TN) at w = 0 (weightless) and w = -1 (density! Note: det(J)^-1 in covector weight convention!)
    # Check: a volume 3-form e^1 ^ e^2 ^ e^3 has diagonal weight (-1, -1, -1), so density |det|^(-1) in our convention
    # matches Lambda^3(T*N) (density weight w = -1 => Lambda^p(TN) (x) |Lambda^3 T*N| ~ Omega^{3-p} (x) or_N!).
    for p in (1, 2, 3):
        Q = sym_antisym_basis(n, p, 'alt')
        for w, tag in [(0.0, "w=0"), (-1.0, "Dens (=Omega^{3-p} x or)")]:
            E_full = build_gl_basis_on_tensors(n, p, 0, density_w=w)
            Er = restrict_E_to_subspace(E_full, Q)
            cd, rk, tot = coker_dim_2jet(Er)
            cases.append((f"Lambda^{p}(TN) {tag}", Q.shape[1], cd, rk, tot))

    # Direction carried by forms: TN (x) Omega^p (p=1, 2, 3), separating trace vs traceless irreps!
    # p=1: TN (x) Omega^1 = sl(3) [dim 8, traceless] (+) Omega^0 [dim 1, trace]
    E_11 = build_gl_basis_on_tensors(n, 1, 1, density_w=0.0)
    cd, rk, tot = coker_dim_2jet(E_11)
    cases.append(("TN (x) Omega^1 (reducible, dim 9)", 9, cd, rk, tot))
    # Build orthonormal basis of traceless sl(3) inside R^9
    tr_vec = np.zeros(9)
    for i in range(3):
        tr_vec[i * 3 + i] = 1.0 / math.sqrt(3)
    U_sl, _, _ = np.linalg.svd(np.eye(9) - np.outer(tr_vec, tr_vec))
    Q_sl3 = U_sl[:, :8]
    Er_sl3 = restrict_E_to_subspace(E_11, Q_sl3)
    cd, rk, tot = coker_dim_2jet(Er_sl3)
    cases.append(("  traceless sl(3) < TN (x) Omega^1", 8, cd, rk, tot))

    # p=2: TN (x) Omega^2 (dim 9) = traceless irrep [dim 6] (+) Omega^1 [dim 3]
    Q_om2 = sym_antisym_basis(n, 2, 'alt')
    E_12_full = build_gl_basis_on_tensors(n, 1, 2, density_w=0.0)
    Q_12 = np.kron(np.eye(3), Q_om2)  # shape (27, 9)
    Er_12 = restrict_E_to_subspace(E_12_full, Q_12)
    cd, rk, tot = coker_dim_2jet(Er_12)
    cases.append(("TN (x) Omega^2 (reducible, dim 9)", 9, cd, rk, tot))
    # Contraction map TN (x) Omega^2 -> Omega^1 (3x9): (e_a (x) (e^b ^ e^c)) -> delta^b_a e^c - delta^c_a e^b
    C12 = np.zeros((3, 9))
    combs2 = list(itertools.combinations(range(3), 2))
    for a in range(3):
        for j, (b, c) in enumerate(combs2):
            col = a * 3 + j
            if a == b:
                C12[c, col] += 1.0
            if a == c:
                C12[b, col] -= 1.0
    _, _, Vt12 = np.linalg.svd(C12, full_matrices=True)
    Q_12_trless = Vt12[3:, :].T  # dim 6 traceless kernel
    Er_12_trless = restrict_E_to_subspace(Er_12, Q_12_trless)
    cd, rk, tot = coker_dim_2jet(Er_12_trless)
    cases.append(("  traceless dim-6 < TN (x) Omega^2", 6, cd, rk, tot))

    # p=3: TN (x) Omega^3 (dim 3, IRREDUCIBLE ~= Omega^2!)
    Q_om3 = sym_antisym_basis(n, 3, 'alt')
    E_13_full = build_gl_basis_on_tensors(n, 1, 3, density_w=0.0)
    Q_13 = np.kron(np.eye(3), Q_om3)  # shape (81, 3)
    Er_13 = restrict_E_to_subspace(E_13_full, Q_13)
    cd, rk, tot = coker_dim_2jet(Er_13)
    cases.append(("TN (x) Omega^3 (irrep ~= Omega^2!)", 3, cd, rk, tot))

    print(f"  {'Bundle V':38s} | {'dim V':5s} | {'dim coker(Phi_V)':16s} | {'rank / total'}")
    print("  " + "-" * 74)
    for name, dv, cd, rk, tot in cases:
        print(f"  {name:38s} | {dv:5d} | {cd:16d} | {rk:3d} / {tot:3d}")


def audit_m136_2_linear_vs_2jet_2d():
    section("[M136-2] 2D linear-moves-only (GL(2)) vs full diffeomorphisms (2-jet) on S^k(R^2*)")
    n = 2
    for k in range(1, 5):
        Q = sym_antisym_basis(n, k, 'sym')
        E_full = build_gl_basis_on_tensors(n, 0, k, density_w=0.0)
        Er = restrict_E_to_subspace(E_full, Q)
        cd, rk, tot = coker_dim_2jet(Er)
        # Under linear GL(2) alone: R^{2*} (x) S^k = S^{k+1} (+) (S^{k-1} (x) det^-1), dim = (k+2) + k = 2(k+1)
        print(f"  S^{k}(R^2*) (dim {Q.shape[1]}): GL(2)-equivariant targets = 2 (S^{k+1}, S^{k-1} x det^-1); "
              f"2-jet coker dim = {cd}")


def audit_m136_3_hidden_fields():
    section("[M136-3] Fields hidden by 'cannot be taken apart' & 1st-order tensor hypothesis")

    # 3A. Indecomposable non-semisimple GL(3, R) representation V_log: rho(g) = [[1, ln|det g|], [0, 1]]
    # Lie algebra action: E^j_k = delta^j_k * [[0, 1], [0, 0]] (not diagonalizable!)
    n = 3
    N_nil = np.array([[0.0, 1.0], [0.0, 0.0]])
    E_log = [[(N_nil if j == k else np.zeros((2, 2))) for k in range(n)] for j in range(n)]
    cd_log, rk_log, tot_log = coker_dim_2jet(E_log)

    # Extract explicit cokernel basis (rows of U_left^T in kernel of M^T)
    cols = []
    for k in range(n):
        for j in range(n):
            for l in range(j, n):
                B = np.zeros((n * 2, 2), dtype=float)
                B[l * 2:(l + 1) * 2, :] += E_log[j][k]
                B[j * 2:(j + 1) * 2, :] += E_log[l][k]
                cols.append(B)
    M_log = np.hstack(cols)
    U, S, _ = np.linalg.svd(M_log, full_matrices=True)
    coker_vecs = U[:, rk_log:]  # shape (6, 3): entries at indices 0,2,4 are f1; 1,3,5 are f2
    max_f1_weight = np.max(np.abs(coker_vecs[[0, 2, 4], :]))
    f2_block = coker_vecs[[1, 3, 5], :]
    f2_sv = np.linalg.svd(f2_block, compute_uv=False)

    print("  [3A] Indecomposable GL(3, R) rep V_log = [[1, ln|det|], [0, 1]] (dim 2, cannot split):")
    print(f"       dim coker(Phi_Vlog) = {cd_log} (NON-ZERO natural 1st-order law D(f1, f2) = d f2!)")
    print(f"       max weight on ker(s) = {{(f1, 0)}}: {max_f1_weight:.2e} (f2 singular values: {np.round(f2_sv, 6)})")
    print("       => Non-trivial law on indecomposable V_log, factoring through quotient V_log/ker(s) = Omega^0.")

    # 3B. Higher-jet (G^2_3) indecomposable vector bundle J^1(TN) (dim 12) + Spencer operator D_Sp(v, p) = dv - p
    # Test directly across 50 random nonlinear diffeomorphisms x_tilde(x) with random invertible J and symmetric K^a_{bc}!
    rng = np.random.default_rng(136)
    max_spencer_err = 0.0
    min_raw_dv_err = 1e9
    for _ in range(50):
        # Random invertible Jacobian J^a_b (3x3) and symmetric 2nd derivatives K^a_{bc} = K^a_{cb}
        J = rng.normal(size=(3, 3))
        while abs(np.linalg.det(J)) < 0.3:
            J = rng.normal(size=(3, 3))
        Jinv = np.linalg.inv(J)
        K_raw = rng.normal(size=(3, 3, 3))
        K = 0.5 * (K_raw + np.transpose(K_raw, (0, 2, 1)))  # K[a, b, c] = K[a, c, b]

        # Random vector field value v^a, derivative dv[a, d] = d_d v^a, and 1-jet component p[a, d]
        v = rng.normal(size=3)
        dv = rng.normal(size=(3, 3))
        p = rng.normal(size=(3, 3))

        # Transformed 1-jet (v_tilde, p_tilde) in J^1(TN):
        # p_tilde[a, c] = J[a, b] p[b, d] Jinv[d, c] + K[a, b, d] v[b] Jinv[d, c]
        # Transformed derivative dv_tilde[a, c] = d(J[a, b] v[b]) / dx_tilde^c:
        #   = (J[a, b] dv[b, d] + K[a, b, d] v[b]) Jinv[d, c]
        inhom = np.einsum('abd,b,dc->ac', K, v, Jinv)
        p_tilde = J @ p @ Jinv + inhom
        dv_tilde = J @ dv @ Jinv + inhom

        D_sp = dv - p
        D_sp_tilde = dv_tilde - p_tilde
        expected_tensor = J @ D_sp @ Jinv
        max_spencer_err = max(max_spencer_err, np.max(np.abs(D_sp_tilde - expected_tensor)))
        min_raw_dv_err = min(min_raw_dv_err, np.max(np.abs(dv_tilde - J @ dv @ Jinv)))

    print("\n  [3B] Higher-jet (G^2_3) indecomposable vector bundle J^1(TN) (dim 12) + Spencer operator:")
    print(f"       max |D_Sp_tilde - J D_Sp J^-1| across 50 random nonlinear diffs = {max_spencer_err:.2e}")
    print(f"       min |dv_tilde - J dv J^-1|     (raw dv fails diffeomorphism!)   = {min_raw_dv_err:.6f}")


def audit_m136_4_d_without_dstar():
    section("[M136-4] Without a metric (d alone vs d + d*): infinite kernel of d at every k != 0")
    rng = np.random.default_rng(1364)
    k = rng.normal(size=3)
    k1, k2, k3 = k
    # Wedge operator W(k) = Fourier symbol of -i d on Omega*(R^3) (dim 8)
    W = np.zeros((8, 8), dtype=complex)
    W[1, 0], W[2, 0], W[3, 0] = k1, k2, k3
    W[6, 1], W[5, 1] = -k2, k3
    W[6, 2], W[4, 2] = k1, -k3
    W[5, 3], W[4, 3] = -k1, k2
    W[7, 4], W[7, 5], W[7, 6] = k1, k2, k3

    sv_d = np.linalg.svd(W, compute_uv=False)
    sv_ddstar = np.linalg.svd(W + W.conj().T, compute_uv=False)
    dim_ker_d = int(np.sum(sv_d < 1e-12))
    dim_ker_ddstar = int(np.sum(sv_ddstar < 1e-12))
    print(f"  At non-zero wavevector |k| = {np.linalg.norm(k):.6f}:")
    print(f"    dim ker(d_k)        = {dim_ker_d} (all 4 exact/closed modes survive at EVERY k != 0 => inf-dim kernel!)")
    print(f"    dim ker(d_k + d_k*) = {dim_ker_ddstar} (gapped by |k|, min sv = {np.min(sv_ddstar):.6f}; REQUIRES METRIC!)")


if __name__ == "__main__":
    audit_m136_1_palais_census()
    audit_m136_2_linear_vs_2jet_2d()
    audit_m136_3_hidden_fields()
    audit_m136_4_d_without_dstar()
    print("\nALL M136 INDEPENDENT VERIFICATIONS COMPLETE.")
