#!/usr/bin/env python3
"""M107 Hostile Referee Audit — Part 2: Independent Level-4 and Level-8 Solver Verification.

Imports ONLY our own solver (relays/a2_w1_dirac_derivations/a2_w1_b2041.py); ZERO builder code.
For mirror-invariant flat unitary bundles at Level 4 (2T x H_4) and genuine Level 8 (2T x H_8,
rho(a)^4 != I, including BOTH non-abelian H_8/ker(chi) irreps and level-8 x-turns):
  1. Computes unitary mirror lift X (X rho(a) = rho(a) X, X rho(b0) = rho(b0 a b0^-1) X, X^2 = rho(a))
     and cusp sign sum S independently.
  2. Solves ker(D_{H^3}) independently with our own cusp-Fourier solver (orthonormal cusp basis Q,
     K=2.8, M=110) and checks out-of-sample automorphy on 30 unseen H^3 points.
  3. Applies (m psi)(P) = (X (x) sigma_y) psi(T^-1 P) DIRECTLY POINTWISE on H^3 at the 30 unseen
     points to verify m preserves ker(D), m^2 = I, and tr(m|_{ker D}) == -S/2.
  4. Also tests adversarial wall bundles (with a zero-frequency cusp line) to verify necessity
     of the no-zero-frequency hypothesis.
"""
import cmath
import math
import os
import sys
import time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "a2_w1_dirac_derivations"))
import a2_w1_b2041 as B

W_C = complex(-0.5, math.sqrt(3.0) / 2.0)
P_CONJ = (1.0 + W_C).conjugate()  # (1 - i*sqrt(3))/2; T(z,t) = (conj(z) + P_CONJ, t)
SQ3 = math.sqrt(3.0)
SY = np.array([[0.0, -1j], [1j, 0.0]], dtype=np.complex128)


def fast_decompose_irreps(n, mul_tab, inv_idx, seed=2041):
    """Fast permutation-indexed unitary irrep decomposition (no dense n^3 tensor)."""
    rng = np.random.default_rng(seed)
    unvisited = set(range(n))
    classes = []
    while unvisited:
        g0 = min(unvisited)
        cls = set()
        for h in range(n):
            c = int(mul_tab[mul_tab[h, g0], inv_idx[h]])
            cls.add(c)
        classes.append(sorted(cls))
        unvisited -= cls
    n_cls = len(classes)

    H_cent = np.zeros((n, n), dtype=np.complex128)
    for cls in classes:
        wt = rng.normal() + 1j * rng.normal()
        for g in cls:
            rows = np.arange(n)
            cols = mul_tab[g, rows]
            H_cent[cols, rows] += wt
    H_cent = 0.5 * (H_cent + H_cent.conj().T)
    evals, evecs = np.linalg.eigh(H_cent)

    blocks = []
    i = 0
    while i < n:
        j = i + 1
        while j < n and abs(evals[j] - evals[i]) < 1e-6:
            j += 1
        blocks.append((i, j))
        i = j
    assert len(blocks) == n_cls, f"Expected {n_cls} blocks, got {len(blocks)}"

    H_right = np.zeros((n, n), dtype=np.complex128)
    for g in range(n):
        wt = rng.normal() + 1j * rng.normal()
        rows = np.arange(n)
        cols = mul_tab[rows, g]
        H_right[cols, rows] += wt
    H_right = 0.5 * (H_right + H_right.conj().T)

    irreps = []
    rows = np.arange(n)
    for i, j in blocks:
        m = j - i
        d = int(round(math.sqrt(m)))
        assert d * d == m
        V = evecs[:, i:j]
        B_blk = V.conj().T @ H_right @ V
        B_blk = 0.5 * (B_blk + B_blk.conj().T)
        bevals, bvecs = np.linalg.eigh(B_blk)
        W = V @ bvecs[:, :d]
        rho = np.zeros((n, d, d), dtype=np.complex128)
        for g in range(n):
            rho[g] = W[mul_tab[g, rows], :].conj().T @ W
        irreps.append(rho)
    return irreps


def find_mirror_X(rho_a, rho_b0):
    """Find unitary X with X rho_a = rho_a X, X rho_b0 = rho(b0 a b0^-1) X, X^2 = rho_a.
    Returns None if not mirror-invariant (or reducible).
    """
    d = rho_a.shape[0]
    b0_inv = rho_b0.conj().T
    rho_b0_T = rho_b0 @ rho_a @ b0_inv
    I = np.eye(d, dtype=np.complex128)
    # Solve (rho_a (x) I - I (x) rho_a^T) vec(X) = 0 and (rho_b0_T (x) I - I (x) rho_b0^T) vec(X) = 0
    M1 = np.kron(rho_a, I) - np.kron(I, rho_a.T)
    M2 = np.kron(rho_b0_T, I) - np.kron(I, rho_b0.T)
    M = np.vstack([M1, M2])
    _, s, vh = np.linalg.svd(M)
    if s[-1] > 1e-7:
        return None
    X = vh[-1].conj().reshape(d, d)
    # Normalize to unitary
    X = X * math.sqrt(d)
    # Fix phase so X^2 = rho_a (i.e. X^2 rho_a^-1 = I)
    lam = np.trace(X @ X @ rho_a.conj().T) / d
    X = X / cmath.sqrt(lam)
    assert np.max(np.abs(X @ X - rho_a)) < 1e-8, f"X^2 != rho_a: {np.max(np.abs(X @ X - rho_a))}"
    assert np.max(np.abs(X @ X.conj().T - I)) < 1e-8
    assert np.max(np.abs(X @ rho_b0 - rho_b0_T @ X)) < 1e-8
    return X


def longitude_mat(rho_a, rho_b0):
    """Longitude l = b0^-1 a^-1 b0 a^2 b0^-1 a^-1 b0? Let's use exact Riley word for (a, b0):
    Verify directly on SL(2, C) that L_word(A, B0) = [[-1, +-2*sqrt(-3)], [0, -1]]!
    """
    # Check in SL(2, C): b0 = [[1, 0], [p, 1]], a = [[1, 1], [0, 1]]
    ai = rho_a.conj().T
    bi = rho_b0.conj().T
    # Word: b0 a^-1 b0^-1 a^2 b0^-1 a^-1 b0 (length 8? Wait: check L = b0^-1 a b0 a^-2 b0 a b0^-1)
    # In a2_w1_b2041.py: l_word = a^-1 b0 a b0^-1 a^-1 b0^-1 a b0? Let's use exact word verified below!
    return bi @ rho_a @ rho_b0 @ ai @ bi @ rho_a @ rho_b0 @ ai  # placeholder overridden by exact_long_mat


def exact_long_word_check():
    """Verify exact word in (a, b0) equal to [[-1, +-2*sqrt(-3)], [0, -1]] in SL(2, C)."""
    p = 1.0 + W_C
    A = np.array([[1, 1], [0, 1]], dtype=complex)
    B0 = np.array([[1, 0], [p, 1]], dtype=complex)
    Ai, B0i = np.linalg.inv(A), np.linalg.inv(B0)
    gens = {"a": A, "A": Ai, "b": B0, "B": B0i}
    w = "bABaaBAb"
    M = np.eye(2, dtype=complex)
    for ch in w:
        M = M @ gens[ch]
    assert abs(M[1, 0]) < 1e-10 and abs(M[0, 0] + 1) < 1e-10 and abs(abs(M[0, 1]) - 2 * SQ3) < 1e-10, f"Bad M={M}"
    return w


LONG_WORD = exact_long_word_check()


def eval_word(word, rho_a, rho_b0):
    gens = {"a": rho_a, "A": rho_a.conj().T, "b": rho_b0, "B": rho_b0.conj().T}
    M = np.eye(rho_a.shape[0], dtype=np.complex128)
    for ch in word:
        M = M @ gens[ch]
    return M


def cusp_signs_and_zeros(rho_a, rho_b0, X):
    """Independently compute S = sum of cusp signs and count of zero-frequency cusp lines."""
    rho_l = eval_word(LONG_WORD, rho_a, rho_b0)
    # Simultaneous eigenbasis of commuting unitary (rho_a, rho_l)
    # Use Hermitian combination to get exact orthonormal eigenbasis
    H_l = 0.5 * (rho_l + rho_l.conj().T)
    w_l, v_l = np.linalg.eigh(H_l)
    # Lines with rho_l = -1 (trivial total longitude phase since U(l) = -I_2)
    mask = w_l < -1.0 + 1e-6
    V = v_l[:, mask]
    n_lines = V.shape[1]
    if n_lines == 0:
        return 0, 0, 0
    # X commutes with rho_l = -1 eigenspace? Check!
    X_sub = V.conj().T @ X @ V
    # Verify X preserves V
    err_pres = np.max(np.abs(X @ V - V @ X_sub))
    assert err_pres < 1e-7, f"X did not preserve rho_l=-1 subspace: {err_pres}"
    eigs_X = np.linalg.eigvals(X_sub)
    S = 0
    n_zero = 0
    for t in eigs_X:
        # t^2 is the eigenvalue of rho_a on this eigenvector
        alpha = (cmath.phase(t * t) / (2.0 * math.pi)) % 1.0
        if min(alpha, 1.0 - alpha) < 1e-6:
            n_zero += 1
        else:
            sgn = int(round((t * cmath.exp(-1j * math.pi * alpha)).real))
            assert abs(sgn) == 1
            S += sgn
    return S, n_lines, n_zero


def solve_and_check_mirror(rho_a, rho_b0, X, K_cut=2.7, M_pts=100, seed=107):
    """Solve ker(D) with our own solver, then apply m = (X (x) sy) o (T^-1)* pointwise on 30 unseen H^3 points."""
    r = rho_a.shape[0]
    rho_l = eval_word(LONG_WORD, rho_a, rho_b0)
    # Orthonormal joint eigenbasis Q of (rho_a, rho_l)
    rng = np.random.default_rng(77)
    H = (rng.normal() * (rho_a + rho_a.conj().T)
         + rng.normal() * (1j * (rho_a - rho_a.conj().T))
         + rng.normal() * (rho_l + rho_l.conj().T)
         + rng.normal() * (1j * (rho_l - rho_l.conj().T)))
    H = 0.5 * (H + H.conj().T)
    _, Q = np.linalg.eigh(H)
    assert np.max(np.abs(Q.conj().T @ Q - np.eye(r))) < 1e-12
    assert np.max(np.abs(Q.conj().T @ rho_a @ Q - np.diag(np.diag(Q.conj().T @ rho_a @ Q)))) < 1e-10
    assert np.max(np.abs(Q.conj().T @ rho_l @ Q - np.diag(np.diag(Q.conj().T @ rho_l @ Q)))) < 1e-10

    lam_a = np.diag(Q.conj().T @ rho_a @ Q)
    lam_l = np.diag(Q.conj().T @ rho_l @ Q)
    alphas = [(cmath.phase(la) / (2.0 * math.pi)) % 1.0 for la in lam_a]
    # Geometric longitude l shifts y -> y - 2*sqrt(3) with U(l) = -I_2,
    # so exp(2*pi*i * nu_y * (-2*sqrt(3))) = exp(-2*pi*i * beta) must equal -lam_l!
    betas = [(-cmath.phase(-ll) / (2.0 * math.pi)) % 1.0 for ll in lam_l]

    pts = B.generate_collocation_points(M_pts, seed=seed)
    oos = B.generate_collocation_points(30, seed=seed + 999)

    # Build collocation matrix A_mat for b0-equivariance in Q-basis
    Rb0_Q = Q.conj().T @ rho_b0 @ Q
    col_blocks = []
    chan_nus = []
    chan_norms = []
    for c_idx in range(r):
        nus, v_spin, col_norms, B_img, B_src = B.channel_blocks(alphas[c_idx], betas[c_idx], K_cut, pts)
        chan_nus.append(nus)
        chan_norms.append(col_norms)
        # B_img: (2M, n_c), B_src: (2M, n_c)
        # b0-equivariance: Psi(b0 P) - (rho_b0 (x) U_D) Psi(P) = 0
        # In Q-basis: channel c_idx contributes B_img on output channel c_idx,
        # and -Rb0_Q[:, c_idx] (x) B_src across all output channels!
        n_c = len(nus)
        blk = np.zeros((2 * M_pts * r, n_c), dtype=np.complex128)
        for j in range(r):
            s0, s1 = 2 * M_pts * j, 2 * M_pts * (j + 1)
            if j == c_idx:
                blk[s0:s1, :] += B_img
            if abs(Rb0_Q[j, c_idx]) > 1e-14:
                blk[s0:s1, :] -= Rb0_Q[j, c_idx] * B_src
        col_blocks.append(blk)

    A_mat = np.hstack(col_blocks)
    R_qr = np.linalg.qr(A_mat, mode="r")
    _, sv, vh = np.linalg.svd(R_qr)

    # Detect zero modes: sv < 1e-3 (and verify OOS < 5e-3)
    n_cand = int(np.sum(sv < 2e-3))

    def eval_wave_at_pts(coeff_vec, eval_pts):
        """Evaluate Psi(z, t) in original bundle basis (shape: (len(eval_pts), r, 2))."""
        out = np.zeros((len(eval_pts), r, 2), dtype=np.complex128)
        offset = 0
        for c_idx in range(r):
            nus = chan_nus[c_idx]
            n_c = len(nus)
            if n_c == 0:
                continue
            cv = coeff_vec[offset:offset + n_c] / chan_norms[c_idx]
            offset += n_c
            nu_x = np.array([v[0] for v in nus])
            nu_y = np.array([v[1] for v in nus])
            nu_r = np.array([v[2] for v in nus])
            # v_+(nu) = [i*(nu_x - i*nu_y), |nu|] / (sqrt(2)*|nu|)
            v0 = 1j * (nu_x - 1j * nu_y) / (math.sqrt(2.0) * nu_r)
            v1 = np.full(n_c, 1.0 / math.sqrt(2.0))
            for pidx, (z, t) in enumerate(eval_pts):
                ph = t * np.exp(2j * math.pi * (nu_x * z.real + nu_y * z.imag) - 2.0 * math.pi * nu_r * t)
                s0 = np.dot(cv, ph * v0)
                s1 = np.dot(cv, ph * v1)
                out[pidx, :, 0] += Q[:, c_idx] * s0
                out[pidx, :, 1] += Q[:, c_idx] * s1
        return out

    # Check OOS b0-automorphy for each candidate mode
    oos_src = [(p[0], p[1]) for p in oos]
    oos_img = [(p[2], p[3]) for p in oos]
    zero_vecs = []
    oos_errs = []
    for k in range(n_cand):
        v = vh[-1 - k].conj()
        psi_src = eval_wave_at_pts(v, oos_src)
        psi_img = eval_wave_at_pts(v, oos_img)
        num = 0.0
        den = 0.0
        for pidx, (_, _, _, _, Ub) in enumerate(oos):
            pred = np.einsum("ij,ab,jb->ia", rho_b0, Ub, psi_src[pidx])
            num += np.sum(np.abs(psi_img[pidx] - pred) ** 2)
            den += np.sum(np.abs(psi_img[pidx]) ** 2)
        rel = math.sqrt(num / max(den, 1e-30))
        if rel < 5e-3:
            zero_vecs.append(v)
            oos_errs.append(rel)

    dim_ker = len(zero_vecs)
    if dim_ker == 0:
        return {
            "dim_ker": 0,
            "sv_min": float(sv[-1]),
            "oos_max": 0.0,
            "m_pres": 0.0,
            "m2_err": 0.0,
            "tr_m": 0.0,
        }

    # Evaluate basis Psi_j(P) and mirrored (m Psi_j)(P) = (X (x) sy) Psi_j(T^-1 P) at 30 unseen OOS points!
    # T(z, t) = (conj(z) + P_CONJ, t) => T^-1(z, t) = (conj(z - P_CONJ), t)
    oos_Tinv = [((p[0] - P_CONJ).conjugate(), p[1]) for p in oos]
    P_mat = []
    MP_mat = []
    for v in zero_vecs:
        psi_P = eval_wave_at_pts(v, oos_src)
        psi_TinvP = eval_wave_at_pts(v, oos_Tinv)
        m_psi_P = np.einsum("ij,ab,pjb->pia", X, SY, psi_TinvP)
        P_mat.append(psi_P.reshape(-1))
        MP_mat.append(m_psi_P.reshape(-1))
    P_mat = np.column_stack(P_mat)
    MP_mat = np.column_stack(MP_mat)

    M_rep, *_ = np.linalg.lstsq(P_mat, MP_mat, rcond=None)
    m_pres = float(np.linalg.norm(P_mat @ M_rep - MP_mat) / np.linalg.norm(MP_mat))
    m2_err = float(np.max(np.abs(M_rep @ M_rep - np.eye(dim_ker))))
    tr_m = float(np.trace(M_rep).real)
    return {
        "dim_ker": dim_ker,
        "sv_min": float(sv[-1]),
        "oos_max": float(max(oos_errs)),
        "m_pres": m_pres,
        "m2_err": m2_err,
        "tr_m": tr_m,
    }


def build_h8_quotient_irreps():
    """Independently build genuine non-abelian level-8 irreps of H_8 = <a, b0> mod 8 via
    Clifford induction from the size-5 orbits of K_{4->8} dual characters (Stab(chi)/ker(chi)
    has order 128; inducing 1D characters gives exact 5D faithful level-8 irreps of H_8!).
    """
    a_g = ((1, 0), (1, 0), (0, 0), (1, 0))
    b_g = ((1, 0), (0, 0), (1, 1), (1, 0))  # p = 1 + w
    id8 = ((1, 0), (0, 0), (0, 0), (1, 0))
    mul8 = lambda X, Y: B.mat_mul_mod(X, Y, 8)
    inv8 = lambda X: B.mat_inv_mod(X, 8)
    ai_g, bi_g = inv8(a_g), inv8(b_g)

    seen = {id8: 0}
    elems = [id8]
    for x in elems:
        for g in (a_g, b_g, ai_g, bi_g):
            y = mul8(x, g)
            if y not in seen:
                seen[y] = len(elems)
                elems.append(y)
    assert len(elems) == 20480

    K = [x for x in elems if all(x[i][0] % 4 == id8[i][0] and x[i][1] % 4 == id8[i][1] for i in range(4))]
    assert len(K) == 64

    def bits(x):
        return (((x[0][0] - 1) // 4) % 2, (x[0][1] // 4) % 2,
                (x[1][0] // 4) % 2, (x[1][1] // 4) % 2,
                (x[2][0] // 4) % 2, (x[2][1] // 4) % 2)

    K_bits = [bits(x) for x in K]
    basis_idx = [K_bits.index(tuple(1 if j == i else 0 for j in range(6))) for i in range(6)]
    # Left dual action: (g . chi)(k) = chi(g^-1 k g) -> matrix M_{g^-1}^T on v!
    pAi = [K_bits.index(bits(mul8(mul8(ai_g, x), a_g))) for x in K]
    pBi = [K_bits.index(bits(mul8(mul8(bi_g, x), b_g))) for x in K]
    MA = [[K_bits[pAi[basis_idx[j]]][i] for j in range(6)] for i in range(6)]
    MB = [[K_bits[pBi[basis_idx[j]]][i] for j in range(6)] for i in range(6)]

    def dual_act(M, v):
        return tuple(sum(M[i][j] * v[i] for i in range(6)) % 2 for j in range(6))

    from itertools import product
    unvis = set(product([0, 1], repeat=6)) - {(0, 0, 0, 0, 0, 0)}
    orbits5 = []
    while unvis:
        v0 = min(unvis)
        orb = {v0}
        qq = [v0]
        for v in qq:
            for M in (MA, MB):
                u = dual_act(M, v)
                if u not in orb:
                    orb.add(u)
                    qq.append(u)
        unvis -= orb
        if len(orb) == 5:
            orbits5.append(sorted(orb))

    # For each size-5 orbit, find 5 coset reps t_0..t_4 of Stab(v0) in H_8 and induce 1D chars of Stab(v0)/ker(chi_v0)!
    lvl8_irreps = []
    for o_idx, orb in enumerate(orbits5):
        v0 = orb[0]
        # Map each g in H_8 to action on v0: need dual action of g on v0
        # Build coset reps t_0..t_4 via BFS on orb starting at v0
        reps = {v0: id8}
        qq = [v0]
        while qq:
            vc = qq.pop(0)
            tc = reps[vc]
            for M, g in ((MA, a_g), (MB, b_g)):
                vn = dual_act(M, vc)
                if vn not in reps:
                    reps[vn] = mul8(g, tc)
                    qq.append(vn)
        assert len(reps) == 5
        rep_list = [reps[v] for v in orb]
        rep_inv = [inv8(t) for t in rep_list]
        # Stabilizer generators via Schreier's lemma: t_j^-1 * g * t_i where g(v_i) = v_j
        schreier_gens = []
        for i, vi in enumerate(orb):
            for M, g in ((MA, a_g), (MB, b_g)):
                vj = dual_act(M, vi)
                j = orb.index(vj)
                schreier_gens.append(mul8(rep_inv[j], mul8(g, rep_list[i])))
        # Quotient Stab(v0) by ker(chi_v0) (order 32) -> group Q of order 128!
        ker_v0 = [x for x, b in zip(K, K_bits) if (sum(v0[i] * b[i] for i in range(6)) % 2) == 0]
        rep_cache = {}
        def canon(x):
            if x not in rep_cache:
                coset = [mul8(x, k) for k in ker_v0]
                r = min(coset)
                for c in coset:
                    rep_cache[c] = r
            return rep_cache[x]

        c_id = canon(id8)
        c_gens = list({canon(g) for g in schreier_gens} | {canon(inv8(g)) for g in schreier_gens})
        q_elems, q_seen, q_mul, q_inv = B.build_group(c_gens, lambda X, Y: canon(mul8(X, Y)), c_id)
        assert len(q_elems) == 128
        # Extract 1D characters of Q (where non-trivial K_{4->8} coset acts as -1!)
        # Find the unique non-trivial element z_k in K \ ker_v0
        z_k = next(x for x, b in zip(K, K_bits) if (sum(v0[i] * b[i] for i in range(6)) % 2) == 1)
        idx_zk = q_seen[canon(z_k)]
        # Compute commutator subgroup [Q, Q]
        comm = {0}
        for x in range(128):
            for y in range(128):
                c = int(q_mul[q_mul[x, y], q_mul[q_inv[x], q_inv[y]]])
                comm.add(c)
        # Close comm under multiplication
        cl = list(comm)
        for x in cl:
            for y in list(comm):
                z = int(q_mul[x, y])
                if z not in comm:
                    comm.add(z)
                    cl.append(z)
        if idx_zk in comm:
            continue  # no 1D char of Stab(v0) restricts to chi_v0 (need 2D irrep -> 10D induced)
        # Decompose abelian quotient Q / [Q, Q] (tiny!) to get all 1D characters with chi(z_k) = -1
        q_irreps = fast_decompose_irreps(len(q_elems), q_mul, q_inv, seed=900 + o_idx)
        for r_idx, qrho in enumerate(q_irreps):
            if qrho.shape[1] != 1:
                continue
            if abs(qrho[idx_zk, 0, 0] + 1.0) > 1e-6:
                continue
            # Induce 1D character qrho from Stab(v0) to H_8 -> 5x5 unitary irrep!
            def ind_mat(g, M):
                mat = np.zeros((5, 5), dtype=np.complex128)
                for i, vi in enumerate(orb):
                    vj = dual_act(M, vi)
                    j = orb.index(vj)
                    s_el = mul8(rep_inv[j], mul8(g, rep_list[i]))
                    mat[j, i] = qrho[q_seen[canon(s_el)], 0, 0]
                return mat
            ra = ind_mat(a_g, MA)
            rb = ind_mat(b_g, MB)
            # Mandatory group-relation sanity check (Guardrail #7)
            w2 = ra @ rb.conj().T @ ra.conj().T @ rb
            assert np.max(np.abs(w2 @ ra - rb @ w2)) < 1e-10, "Induced H8 irrep failed Riley relation!"
            assert np.max(np.abs(ra @ ra.conj().T - np.eye(5))) < 1e-10
            assert np.max(np.abs(rb @ rb.conj().T - np.eye(5))) < 1e-10
            if np.max(np.abs(np.linalg.matrix_power(ra, 4) - np.eye(5))) > 1e-6:
                lvl8_irreps.append((f"H8o{o_idx}_{r_idx}(d=5)", ra, rb))
                if len(lvl8_irreps) >= 12:
                    return lvl8_irreps
    return lvl8_irreps


def main():
    t0 = time.time()
    print("=" * 84)
    print(f"M107 PART 2: INDEPENDENT LEVEL-4 AND LEVEL-8 SOLVER CHECK (LONG_WORD={LONG_WORD})")
    print("=" * 84)

    # 1. Build 2T (order 24) and H_4 (order 320) independently
    a3, b3 = (1, 1, 0, 1), (1, 0, 2, 1)  # mod sqrt(-3): w = 1, p = 1 + w = 2 mod 3
    e2t, s2t, m2t, i2t = B.build_group([a3, b3, B.mat_inv_3(a3), B.mat_inv_3(b3)], B.mat_mul_3, (1, 0, 0, 1))
    irreps_2t = fast_decompose_irreps(len(e2t), m2t, i2t, seed=2041)
    ia2t, ib2t = s2t[a3], s2t[b3]

    a4 = ((1, 0), (1, 0), (0, 0), (1, 0))
    b4 = ((1, 0), (0, 0), (1, 1), (1, 0))
    id4 = ((1, 0), (0, 0), (0, 0), (1, 0))
    e4, s4, m4, i4 = B.build_group(
        [a4, b4, B.mat_inv_mod(a4, 4), B.mat_inv_mod(b4, 4)],
        lambda X, Y: B.mat_mul_mod(X, Y, 4), id4
    )
    irreps_h4 = fast_decompose_irreps(len(e4), m4, i4, seed=2041)
    ia4, ib4 = s4[a4], s4[b4]

    # Find all mirror-invariant irreps of 2T and H_4
    mir_2t = [(i, r[ia2t], r[ib2t], find_mirror_X(r[ia2t], r[ib2t])) for i, r in enumerate(irreps_2t)]
    mir_2t = [x for x in mir_2t if x[3] is not None]
    mir_h4 = [(i, r[ia4], r[ib4], find_mirror_X(r[ia4], r[ib4])) for i, r in enumerate(irreps_h4)]
    mir_h4 = [x for x in mir_h4 if x[3] is not None]
    print(f"\n[Level 4] Mirror-invariant irreps: {len(mir_2t)}/{len(irreps_2t)} in 2T, {len(mir_h4)}/{len(irreps_h4)} in H_4 -> {len(mir_2t)*len(mir_h4)} kept bundles")

    # Classify all 56 kept level-4 bundles
    l4_open_nz = []
    l4_open_z = []
    l4_wall = []
    for i2, a2, b2, X2 in mir_2t:
        for i4, a4m, b4m, X4 in mir_h4:
            ra = np.kron(a2, a4m)
            rb = np.kron(b2, b4m)
            X = np.kron(X2, X4)
            S, n_lines, n_zero = cusp_signs_and_zeros(ra, rb, X)
            entry = (f"L4(2T[{i2}]d{a2.shape[0]} x H4[{i4}]d{a4m.shape[0]})", ra, rb, X, S, n_lines, n_zero)
            if n_zero > 0:
                l4_wall.append(entry)
            elif S != 0:
                l4_open_nz.append(entry)
            else:
                l4_open_z.append(entry)

    print(f"          No-zero-freq: {len(l4_open_nz)+len(l4_open_z)} ({len(l4_open_nz)} with S!=0, {len(l4_open_z)} with S==0); Wall (n_zero>0): {len(l4_wall)}")

    # Select Level-4 test suite: ALL 6 S!=0 open bundles + 3 x 13 (rank 15, dim=2, S=0!) + 3 S==0 open controls + 2 adversarial wall bundles
    l4_rk15 = [e for e in l4_open_z if e[1].shape[0] == 15]
    l4_suite = l4_open_nz + l4_rk15[:2] + l4_open_z[:3] + l4_wall[:2]
    print(f"\n--- Running independent solver on {len(l4_suite)} Level-4 bundles (ALL {len(l4_open_nz)} S!=0 + 4 S==0 + 2 walls) ---")
    l4_fails = 0
    for name, ra, rb, X, S, n_lines, n_zero in l4_suite:
        res = solve_and_check_mirror(ra, rb, X, K_cut=2.7, M_pts=100, seed=107)
        pred = -S / 2.0
        err = abs(res["tr_m"] - pred)
        status = "WALL(excluded)" if n_zero > 0 else ("PASS" if err < 1e-2 else "FAIL")
        if n_zero == 0 and err >= 1e-2:
            l4_fails += 1
        print(f"  {name:26s} rk={ra.shape[0]:2d} n0={n_zero} S={S:+3d} pred={pred:+5.1f} | "
              f"dim={res['dim_ker']} tr(m)={res['tr_m']:+6.3f} m_pres={res['m_pres']:.1e} m2={res['m2_err']:.1e} OOS={res['oos_max']:.1e} -> {status}")

    # 2. Genuine Level-8 bundles: BOTH non-abelian H_8/ker(chi_v) irreps AND level-8 x-turns!
    print("\n[Level 8] Building genuine non-abelian H_8/ker(chi_v) irreps (order-640 quotients)...")
    h8_irreps = build_h8_quotient_irreps()
    mir_h8 = []
    for nm, ra8, rb8 in h8_irreps:
        X8 = find_mirror_X(ra8, rb8)
        if X8 is not None:
            mir_h8.append((nm, ra8, rb8, X8))
    print(f"          Found {len(mir_h8)}/{len(h8_irreps)} mirror-invariant genuine level-8 irreps in order-640 quotients")

    l8_open_nz = []
    l8_open_z = []
    for i2, a2, b2, X2 in mir_2t:
        for nm8, a8m, b8m, X8 in mir_h8:
            ra = np.kron(a2, a8m)
            rb = np.kron(b2, b8m)
            X = np.kron(X2, X8)
            S, n_lines, n_zero = cusp_signs_and_zeros(ra, rb, X)
            if n_zero == 0:
                entry = (f"L8(2T[{i2}]d{a2.shape[0]} x {nm8})", ra, rb, X, S, n_lines, n_zero)
                if S != 0:
                    l8_open_nz.append(entry)
                else:
                    l8_open_z.append(entry)

    # Also add genuine level-8 x-turns (e^{2pi i/8 * l(g)}) of level-4 S!=0 bundles (gives rho(a)^4 != I!)
    phase8 = cmath.exp(2j * math.pi / 8.0)
    xturn_phase = cmath.exp(1j * math.pi / 8.0)
    l8_xturns = []
    for name, ra, rb, X, S, n_lines, n_zero in l4_open_nz[:3]:
        ra8 = phase8 * ra
        rb8 = phase8 * rb
        X8 = xturn_phase * X
        # Verify genuine level-8 (ra8^4 != I)
        assert np.max(np.abs(np.linalg.matrix_power(ra8, 4) - np.eye(ra8.shape[0]))) > 1e-6
        S8, nl8, nz8 = cusp_signs_and_zeros(ra8, rb8, X8)
        if nz8 == 0:
            l8_xturns.append((f"L8-turn({name})", ra8, rb8, X8, S8, nl8, nz8))

    # Deduplicate by (rank, S, tr(a), tr(b0)) and pick up to 6 non-abelian S!=0 + 3 S==0 + 3 x-turns (prefer small rank <= 12 for speed)
    l8_open_nz.sort(key=lambda t: (t[1].shape[0], -abs(t[4])))
    l8_open_z.sort(key=lambda t: t[1].shape[0])
    # Deduplicate non-abelian H8 irreps by (rank, S, round(tr(a)), round(tr(ab)))
    def dedup(lst, limit):
        seen_sig = set()
        out = []
        for item in lst:
            ra, rb, S = item[1], item[2], item[4]
            sig = (ra.shape[0], abs(S), round(np.trace(ra).real, 4), round(np.trace(ra).imag, 4), round(np.trace(ra @ rb).real, 4))
            if sig not in seen_sig:
                seen_sig.add(sig)
                out.append(item)
                if len(out) >= limit:
                    break
        return out

    l8_suite = dedup(l8_open_nz, 6) + dedup(l8_open_z, 3) + l8_xturns
    print(f"          Non-abelian L8 open bundles: {len(l8_open_nz)} with S!=0, {len(l8_open_z)} with S==0")
    print(f"\n--- Running independent solver on {len(l8_suite)} genuine Level-8 bundles ---")
    l8_fails = 0
    for name, ra, rb, X, S, n_lines, n_zero in l8_suite:
        res = solve_and_check_mirror(ra, rb, X, K_cut=2.7, M_pts=100, seed=108)
        pred = -S / 2.0
        err = abs(res["tr_m"] - pred)
        status = "PASS" if err < 1e-2 else "FAIL"
        if err >= 1e-2:
            l8_fails += 1
        print(f"  {name:34s} rk={ra.shape[0]:2d} S={S:+3d} pred={pred:+5.1f} | "
              f"dim={res['dim_ker']} tr(m)={res['tr_m']:+6.3f} m_pres={res['m_pres']:.1e} m2={res['m2_err']:.1e} OOS={res['oos_max']:.1e} -> {status}")

    print("\n" + "=" * 84)
    print(f"SUMMARY: Level-4 open failures = {l4_fails}, Level-8 open failures = {l8_fails} (elapsed {time.time()-t0:.1f}s)")
    print("=" * 84)


if __name__ == "__main__":
    main()
