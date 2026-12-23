#!/usr/bin/env python3
"""M104 (blind): Independent high-norm coefficient extractor for the four bounded level-4 waves.

Uses ONLY our own A2-W1 solver (relays/a2_w1_dirac_derivations/a2_w1_b2041.py) with an
orthonormal cusp eigenbasis Q (||Q^H Q - I|| < 1e-13), at two independent collocation
height sets (Set A: t in [0.65, 1.00]; Set B: t in [0.70, 1.05]), plus out-of-sample
b_0-automorphy verification on 30 unseen H^3 points.

Saves certified coefficients and basis-invariant norms ||c(kappa)||^2 (already normalized by
|kappa|^{1/2} to match Bessel convention, plus raw physical c_wave) to m104_coeffs.json.
"""
import cmath
import json
import math
import os
import sys
import time
from fractions import Fraction as Fr

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "a2_w1_dirac_derivations"))
import a2_w1_b2041 as S


def gen_pts(M_pts, seed, t_lo, t_hi, ti_min=0.58):
    rng = np.random.default_rng(seed)
    pts = []
    while len(pts) < M_pts:
        x = -0.5 + 1.4 * (rng.random() - 0.5)
        y = 0.4 + 1.4 * (rng.random() - 0.5)
        z = complex(x, y)
        t = t_lo + (t_hi - t_lo) * rng.random()
        zi, ti, Ub = S.act_b0_h3(z, t)
        if ti >= ti_min:
            pts.append((z, t, zi, ti, Ub))
    return pts


def fast_decompose_irreps(elems, mul_tab, inv_idx, seed):
    """Exact same seed/algorithm as a2_w1_b2041.decompose_irreps, using permutation indexing (100x faster)."""
    n = len(elems)
    visited = [False] * n
    classes = []
    for i in range(n):
        if visited[i]:
            continue
        cls = set()
        for g in range(n):
            cls.add(int(mul_tab[mul_tab[g, i], inv_idx[g]]))
        for c in cls:
            visited[c] = True
        classes.append(sorted(cls))

    rows = np.arange(n)
    rng = np.random.default_rng(seed)
    M_C = np.zeros((n, n), dtype=np.complex128)
    for cls in classes:
        C_k = np.zeros((n, n), dtype=np.complex128)
        for g in cls:
            C_k[mul_tab[g, rows], rows] += 1.0
        re_w = rng.normal()
        im_w = rng.normal()
        M_C += re_w * (C_k + C_k.conj().T) + 1j * im_w * (C_k - C_k.conj().T)
    M_C = 0.5 * (M_C + M_C.conj().T)
    evals, evecs = np.linalg.eigh(M_C)

    blocks = []
    i = 0
    while i < n:
        j = i + 1
        while j < n and abs(evals[j] - evals[i]) < 1e-6:
            j += 1
        blocks.append(evecs[:, i:j])
        i = j

    M_R = np.zeros((n, n), dtype=np.complex128)
    for _ in range(min(n, 40)):
        h = int(rng.integers(0, n))
        Rh = np.zeros((n, n), dtype=np.complex128)
        Rh[mul_tab[rows, inv_idx[h]], rows] = 1.0
        re_w = rng.normal()
        im_w = rng.normal()
        M_R += re_w * (Rh + Rh.conj().T) + 1j * im_w * (Rh - Rh.conj().T)
    M_R = 0.5 * (M_R + M_R.conj().T)

    irreps = []
    for V in blocks:
        d2 = V.shape[1]
        d = int(round(math.sqrt(d2)))
        B = V.conj().T @ M_R @ V
        B = 0.5 * (B + B.conj().T)
        bvals, bvecs = np.linalg.eigh(B)
        W = V @ bvecs[:, :d]
        # rho[g] = W^* L[g] W where (L[g] W)[mul_tab[g, r], :] = W[r, :] -> W[mul_tab[inv[g], :], :]
        # Equivalently rho[g]_{i,j} = sum_r conj(W[mul_tab[g, r], i]) * W[r, j]
        rho = np.empty((n, d, d), dtype=np.complex128)
        for g in range(n):
            rho[g] = W[mul_tab[g, rows], :].conj().T @ W
        irreps.append(rho)
    return irreps


def build_groups_and_irreps():
    a_4 = ((1, 0), (1, 0), (0, 0), (1, 0))
    b0_4 = ((1, 0), (0, 0), (1, 1), (1, 0))
    ai_4, b0i_4 = S.mat_inv_mod(a_4, 4), S.mat_inv_mod(b0_4, 4)
    I_4 = ((1, 0), (0, 0), (0, 0), (1, 0))
    l_4 = I_4
    for m in [b0_4, ai_4, b0i_4, a_4, a_4, b0i_4, ai_4, b0_4]:
        l_4 = S.mat_mul_mod(l_4, m, 4)
    elems_4, idx_map_4, mul_4, inv_4 = S.build_group(
        [a_4, ai_4, b0_4, b0i_4], lambda x, y: S.mat_mul_mod(x, y, 4), I_4
    )
    irreps_4 = fast_decompose_irreps(elems_4, mul_4, inv_4, seed=1001)

    a_3 = (1, 1, 0, 1)
    b0_3 = (1, 0, 2, 1)
    ai_3, b0i_3 = S.mat_inv_3(a_3), S.mat_inv_3(b0_3)
    I_3 = (1, 0, 0, 1)
    l_3 = I_3
    for m in [b0_3, ai_3, b0i_3, a_3, a_3, b0i_3, ai_3, b0_3]:
        l_3 = S.mat_mul_3(l_3, m)
    elems_3, idx_map_3, mul_3, inv_3 = S.build_group(
        [a_3, ai_3, b0_3, b0i_3], S.mat_mul_3, I_3
    )
    irreps_3 = fast_decompose_irreps(elems_3, mul_3, inv_3, seed=2002)

    return (
        irreps_3, idx_map_3[a_3], idx_map_3[b0_3], idx_map_3[l_3],
        irreps_4, idx_map_4[a_4], idx_map_4[b0_4], idx_map_4[l_4],
    )


def extract_bundle_modes(name, i2, j4, n_modes, K_cut, M_pts, data):
    irreps_3, ia3, ib3, il3, irreps_4, ia4, ib4, il4 = data
    pts_A = gen_pts(M_pts, seed=101, t_lo=0.65, t_hi=1.00)
    pts_B = gen_pts(M_pts, seed=202, t_lo=0.70, t_hi=1.05)
    pts_oos = gen_pts(30, seed=303, t_lo=0.66, t_hi=0.98)

    # Build orthonormal Q once for this single bundle
    M_a = np.kron(irreps_3[i2][ia3], irreps_4[j4][ia4])
    M_l = -np.kron(irreps_3[i2][il3], irreps_4[j4][il4])
    rho_b0 = np.kron(irreps_3[i2][ib3], irreps_4[j4][ib4])
    D = M_a.shape[0]

    # Exact simultaneous unitary diagonalization of commuting unitary M_a, M_l
    va, Qa = np.linalg.eig(M_a)
    Qa, _ = np.linalg.qr(Qa)
    used = [False] * D
    cols = []
    for c in range(D):
        if used[c]:
            continue
        grp = [k for k in range(D) if not used[k] and abs(va[k] - va[c]) < 1e-6]
        for k in grp:
            used[k] = True
        V_sub, _ = np.linalg.qr(Qa[:, grp])
        sub_l = V_sub.conj().T @ M_l @ V_sub
        _, Ul = np.linalg.eig(sub_l)
        Ul, _ = np.linalg.qr(Ul)
        cols.append(V_sub @ Ul)
    Q = np.hstack(cols)
    orth_err = float(np.linalg.norm(Q.conj().T @ Q - np.eye(D)))
    Da = Q.conj().T @ M_a @ Q
    Dl = Q.conj().T @ M_l @ Q
    assert orth_err < 1e-13
    assert np.max(np.abs(Da - np.diag(np.diag(Da)))) < 1e-10
    assert np.max(np.abs(Dl - np.diag(np.diag(Dl)))) < 1e-10

    ab_list = []
    for k in range(D):
        al = (round(((cmath.phase(Da[k, k]) / (2.0 * math.pi)) % 1.0) * 24) / 24.0) % 1.0
        be = (round(((cmath.phase(Dl[k, k]) / (2.0 * math.pi)) % 1.0) * 24) / 24.0) % 1.0
        if abs(al - 1.0) < 1e-12:
            al = 0.0
        if abs(be - 1.0) < 1e-12:
            be = 0.0
        ab_list.append((al, be))

    def solve_one(pts, label):
        t0 = time.time()
        ab_cache = {ab: S.channel_blocks(ab[0], ab[1], K_cut, pts) for ab in sorted(set(ab_list))}
        # Fast QR-accelerated exact SVD: A = Q_qr @ R_qr -> singular values & right singular vectors of A == those of R_qr!
        B_b0 = Q.conj().T @ rho_b0 @ Q
        col_offsets = [0]
        for ab in ab_list:
            col_offsets.append(col_offsets[-1] + ab_cache[ab][3].shape[1])
        N_cols = col_offsets[-1]
        M_pts_loc = len(pts)
        A = np.zeros((D * 2 * M_pts_loc, N_cols), dtype=np.complex128)
        for j in range(D):
            _, _, _, B_img_j, B_src_j = ab_cache[ab_list[j]]
            c0, c1 = col_offsets[j], col_offsets[j + 1]
            A[j * (2 * M_pts_loc) : (j + 1) * (2 * M_pts_loc), c0:c1] += B_img_j
            for i in range(D):
                coeff = -B_b0[i, j]
                if abs(coeff) > 1e-13:
                    A[i * (2 * M_pts_loc) : (i + 1) * (2 * M_pts_loc), c0:c1] += coeff * B_src_j
        R_qr = np.linalg.qr(A, mode="r")
        _, sv, Vh = np.linalg.svd(R_qr, full_matrices=False)
        vecs = [Vh[-m].conj() for m in range(1, n_modes + 1)]
        oos = [S.eval_candidate_oos(v, Q, ab_list, col_offsets, ab_cache, rho_b0, pts_oos) for v in vecs]
        print(f"  [{name}] {label} (K={K_cut}, M={len(pts)}, cols={col_offsets[-1]}): {time.time()-t0:.1f}s | sv[-4:]={[f'{x:.2e}' for x in sv[-4:][::-1]]} | OOS={[f'{x:.2e}' for x in oos]}", flush=True)
        # Convert each mode vector into dict[(part, x_str, y_str)] -> c_digits = c_raw * |kappa|^{1/2}
        # Note: kappa = 6*nu_x + (2*sqrt(3)*nu_y)*sqrt(-3) = x_k + y_k*sqrt(-3)
        # Since v_spin = [i*conj(nu)/|nu|, 1]/sqrt(2) = (i*conj(nu)/|nu|) * [1, -i*nu/|nu|]/sqrt(2),
        # converting to the [1, -i*k/|k|] spinor frame multiplies c_raw by i*conj(nu)/|nu| = i*exp(-i*arg(kappa))!
        # And multiplying by |kappa|^{1/2} gives the Bessel-frame coefficient c_digits.
        modes_out = []
        for v in vecs:
            d_map = {}
            for j in range(D):
                nus, _, col_norms, _, _ = ab_cache[ab_list[j]]
                c_raw = v[col_offsets[j] : col_offsets[j + 1]] / col_norms
                for (nx, ny, nr), cr in zip(nus, c_raw):
                    xk = Fr(round(nx * 6 * 4), 4)
                    yk = Fr(round(ny * 2.0 * S.SQ3 * 4), 4)
                    nm = xk * xk + 3 * yk * yk
                    kap = complex(float(xk), float(yk) * S.SQ3)
                    # Convert v_spin -> [1, -i k/|k|] frame: multiply by 1j * conj(kap)/|kap|
                    c_bessel = cr * (1j * kap.conjugate() / abs(kap)) * (abs(kap) ** 0.5)
                    d_map[(j, str(xk), str(yk), str(nm))] = c_bessel
            modes_out.append(d_map)
        return sv, oos, modes_out

    svA, oosA, mA = solve_one(pts_A, "SetA")
    svB, oosB, mB = solve_one(pts_B, "SetB")

    # Align bases between SetA and SetB (1D: normalize by smallest-norm nonzero coeff; 2D: pivot alignment)
    if n_modes == 1:
        a0, b0 = mA[0], mB[0]
        # Pick smallest-norm key with large amplitude in a0
        piv = max([k for k in a0 if float(Fr(k[3])) < 4.0], key=lambda k: abs(a0[k]))
        ca, cb = a0[piv], b0[piv]
        aligned_A = [{k: a0[k] / ca for k in a0}]
        aligned_B = [{k: b0[k] / cb for k in b0}]
    else:
        # Pick 2 well-conditioned pivots with norm < 8
        low_keys = [k for k in mA[0] if float(Fr(k[3])) < 8.0 and (abs(mA[0][k]) + abs(mA[1][k])) > 1e-4]
        best = (-1.0, None, None)
        for i1 in range(len(low_keys)):
            for i2_ in range(i1 + 1, len(low_keys)):
                k1, k2 = low_keys[i1], low_keys[i2_]
                det = abs(mA[0][k1] * mA[1][k2] - mA[0][k2] * mA[1][k1])
                if det > best[0]:
                    best = (det, k1, k2)
        p1, p2 = best[1], best[2]
        def align_pair(ms):
            M = np.array([[ms[0][p1], ms[1][p1]], [ms[0][p2], ms[1][p2]]], complex)
            W = np.linalg.inv(M)
            return [{k: W[0, r] * ms[0][k] + W[1, r] * ms[1][k] for k in ms[0]} for r in (0, 1)]
        aligned_A = align_pair(mA)
        aligned_B = align_pair(mB)

    waves_out = []
    for r in range(n_modes):
        rows = []
        a_d, b_d = aligned_A[r], aligned_B[r]
        for k in sorted(a_d, key=lambda q: (Fr(q[3]), q[0], Fr(q[1]), Fr(q[2]))):
            va, vb = a_d[k], b_d[k]
            if abs(va) < 1e-6 and abs(vb) < 1e-6:
                continue
            rows.append({
                "part": k[0], "x": k[1], "y": k[2], "norm": k[3],
                "c": [float(va.real), float(va.imag)],
                "differs": float(abs(va - vb)),
            })
        waves_out.append(rows)
        good = [row for row in rows if row["differs"] < 1e-3 * max(1.0, abs(complex(*row["c"])))]
        max_4nm = max(int(4 * Fr(row["norm"])) for row in good) if good else 0
        print(f"  [{name}] wave {r}: {len(good)}/{len(rows)} certified (<1e-3 rel), max certified 4*norm = {max_4nm}", flush=True)

    return {
        "name": name, "i2": i2, "j4": j4, "dim": D, "orth_err": orth_err,
        "ab_list": ab_list, "K_cut": K_cut, "M_pts": M_pts,
        "svA_small4": [float(x) for x in svA[-4:][::-1]],
        "svB_small4": [float(x) for x in svB[-4:][::-1]],
        "oosA": [float(x) for x in oosA],
        "oosB": [float(x) for x in oosB],
        "waves": waves_out,
    }


def main():
    t0 = time.time()
    print("=== M104 Independent High-Norm Coefficient Extraction ===")
    data = build_groups_and_irreps()
    out = {}
    out["2pp_15"] = extract_bundle_modes("2'' x no. 15", 3, 18, 1, K_cut=3.6, M_pts=180, data=data)
    out["2p_18"] = extract_bundle_modes("2' x no. 18", 2, 7, 1, K_cut=3.6, M_pts=180, data=data)
    out["3_13"] = extract_bundle_modes("3 x no. 13", 4, 8, 2, K_cut=3.3, M_pts=180, data=data)
    path = os.path.join(HERE, "m104_coeffs.json")
    with open(path, "w") as f:
        json.dump(out, f)
    print(f"Done in {time.time()-t0:.1f}s -> {path}")


if __name__ == "__main__":
    main()
