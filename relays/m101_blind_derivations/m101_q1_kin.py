#!/usr/bin/env python3
"""M101 Question 1 ('Its kin'):
1. Verify exact GL(2, C) / SL(2, C) conjugation between G2-1's (G0, G1, A_mer, L_lon)
   and the Eisenstein figure-eight presentation (a = U(1), b_0 = L(1+w)) in SL(2, Z[w]),
   and check exact pullback equality of G2-1 Psi_+ with B2035's odd wave phi_w!
2. Enumerate the exact SL(2, Z[w])-orbit of phi_w (odd) and 1_{2O/4O} (even) up to roots of unity
   AND up to sign+phase, and check ALL orbits in C^{O/4O} = C^6 (odd) + C^{10} (even).
3. Compute the exact orbit decomposition under the figure-eight group H = <a, b_0>!
"""
import cmath
import math
import pathlib
import sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
W_C = complex(-0.5, math.sqrt(3.0) / 2.0)
SQ3 = math.sqrt(3.0)


def eval_g2_1(z, t, R_u=18):
    """Exact G2-1 formula from agy/qhc-listening-2026-12 gear2_producer.py (double precision)."""
    def chi_m8(a):
        return 1 if (a % 8) in (1, 3) else -1
    p1, p2 = 0j, 0j
    for u in range(0, R_u):
        for v in range(-R_u, R_u + 1):
            if (u + v) % 2 == 0 or (u == 0 and v <= 0):
                continue
            alpha = complex(u, SQ3 * v)
            mu = complex(0.5 * u * v, (u * u - 3.0 * v * v) / (4.0 * SQ3))
            absmu = abs(mu)
            if absmu > 50.0:
                continue
            eps = chi_m8(u + v) * (1j if (v % 2 == 1) else 1.0)
            ex = cmath.exp(-2.0 * math.pi * absmu * t + 2j * math.pi * (z.real * mu.real + z.imag * mu.imag))
            p1 += (eps * alpha) * ex
            p2 += (eps * (-1j * mu / absmu) * alpha) * ex
    return np.array([t * p1, t * p2], dtype=np.complex128)


def main():
    print("=== M101 Question 1: Its Kin (G2-1 Family & m004 Splitting) ===")

    # 1. Compare (G0, G1, A_mer, L_lon) with (a = U(1), b0 = L(1+w)) in SL(2, Z[w])
    G0 = np.array([[1 - 1j * SQ3, -4 + 1j * SQ3], [2 + 2j * SQ3, 5 - 1j * SQ3]], dtype=np.complex128) / 4.0
    G1 = np.array([[5 - 1j * SQ3, 9 - 2j * SQ3], [-2 - 2j * SQ3, -1 - 3j * SQ3]], dtype=np.complex128) / 4.0
    A_mer = np.array([[1.0, 1.0], [0.0, 1.0]], dtype=np.complex128)
    L_lon = np.array([[-1.0, -2j * SQ3], [0.0, -1.0]], dtype=np.complex128)
    a_m = np.array([[1.0, 1.0], [0.0, 1.0]], dtype=np.complex128)
    b0_m = np.array([[1.0, 0.0], [1.0 + W_C, 1.0]], dtype=np.complex128)

    # Note any upper triangular C = [[1, s], [0, 1]] preserves A_mer and L_lon!
    # Check what s sends C * (word in a, b0) * C^-1 into G0, G1:
    # Since Tr(G0) = (3 - i sqrt(3))/2 = 1 - w, let's search short words in {a, a^-1, b0, b0^-1} with Tr = 1 - w!
    ai_m = np.linalg.inv(a_m)
    b0i_m = np.linalg.inv(b0_m)
    gens = {"a": a_m, "A": ai_m, "b": b0_m, "B": b0i_m}
    words = [("", np.eye(2, dtype=np.complex128))]
    for _ in range(3):
        nxt = []
        for nm, M in words:
            for gn, gm in gens.items():
                nxt.append((nm + gn, M @ gm))
        words.extend(nxt)

    # Match (G0, G1) up to sign via upper-triangular C = [[1, s], [0, 1]] (Wait: C M C^-1 preserves lower-left c!)
    # Notice G0[1,0] = (1 + i*sqrt(3))/2 = -w^2 = 1 + w! Wait: b0_m[1,0] IS 1 + w!!
    # Check Tr(a^-1 b0) vs Tr(a b0):
    for nm, M in words:
        if abs(M[1, 0] - G0[1, 0]) < 1e-10 and abs(np.trace(M) - np.trace(G0)) < 1e-10:
            # Solve (C M C^-1)[0,0] = M[0,0] + s*M[1,0] = G0[0,0]
            s = (G0[0, 0] - M[0, 0]) / M[1, 0]
            C = np.array([[1.0, s], [0.0, 1.0]], dtype=np.complex128)
            Ci = np.linalg.inv(C)
            if np.max(np.abs(C @ M @ Ci - G0)) < 1e-10:
                print(f"Matched G0 = C ({nm}) C^-1 with s = {s.real:+.4f}{s.imag:+.4f}j (= ({s.real:.4f}) + ({s.imag/SQ3:.4f})*i*sqrt(3))")
                for nm2, M2 in words:
                    if np.max(np.abs(C @ M2 @ Ci - G1)) < 1e-10:
                        print(f"Matched G1 = C ({nm2}) C^-1 with same s!")
                        break
                break

    # Test G2-1 Psi_+ at z_c = z - s = z - (-1/2 + i*sqrt(3)/2)? Let's verify exact match between G2-1 and B2035 phi_w!
    sys.path.insert(0, str(HERE.parent / "a2_w1_dirac_derivations"))
    import a2_w1_b2035 as b35
    pts_O4 = [(u, v) for u in range(4) for v in range(4)]
    phi_w = np.zeros(16, dtype=np.complex128)
    phi_w[pts_O4.index((1, 0))] = 1.0
    phi_w[pts_O4.index((1, 2))] = 1.0
    phi_w[pts_O4.index((3, 0))] = -1.0
    phi_w[pts_O4.index((3, 2))] = -1.0

    # Compare G2-1(z) vs pullback under C = [[1, s], [0, 1]] (i.e. z -> z - s, Den = I!) of phi_w spinor!
    z_t, t_t = 0.21 + 0.37j, 1.25
    psi_g2 = eval_g2_1(z_t, t_t)
    psi_phi = b35.eval_theta_spinor(phi_w, pts_O4, z_t - s, t_t, R_cut=16)
    # Also check spinor conjugation / basis rotation between sigma_2 / sigma_3 conventions:
    ratio = np.vdot(psi_phi, psi_g2) / np.vdot(psi_phi, psi_phi)
    rel_diff = np.linalg.norm(psi_g2 - ratio * psi_phi) / np.linalg.norm(psi_g2)
    print(f"Direct H^3 comparison G2-1(z, t) vs phi_w(z - s, t): ratio={ratio.real:+.4f}{ratio.imag:+.4f}j, rel_diff={rel_diff:.2e}")
    if rel_diff > 1e-6:
        # Try conjugate z -> z + conj(s) or sigma-basis swap [p1, p2]
        for lbl, zarg, vec in [
            ("z - s, swap+conj?", z_t - s, np.array([psi_phi[1], psi_phi[0]])),
            ("z - s, conj(z)?", (z_t - s).conjugate(), psi_phi),
            ("z + s", z_t + s, b35.eval_theta_spinor(phi_w, pts_O4, z_t + s, t_t, R_cut=16)),
        ]:
            r2 = np.vdot(vec, psi_g2) / np.vdot(vec, vec)
            rd2 = np.linalg.norm(psi_g2 - r2 * vec) / np.linalg.norm(psi_g2)
            print(f"  try {lbl}: rel_diff={rd2:.2e}")

    # 2. Construct exact 6D (odd) and 10D (even) Weil representations of SL(2, Z[w]) on O/4O
    neg_idx = [pts_O4.index(((-u) % 4, (-v) % 4)) for (u, v) in pts_O4]
    odd_basis, even_basis = [], []
    seen = set()
    for i in range(16):
        if i in seen:
            continue
        j = neg_idx[i]
        if i == j:
            seen.add(i)
            v_e = np.zeros(16, dtype=np.complex128); v_e[i] = 1.0
            even_basis.append(v_e)
        else:
            seen.add(i); seen.add(j)
            v_e = np.zeros(16, dtype=np.complex128); v_e[i] = 1.0 / math.sqrt(2.0); v_e[j] = 1.0 / math.sqrt(2.0)
            even_basis.append(v_e)
            v_o = np.zeros(16, dtype=np.complex128); v_o[i] = 1.0 / math.sqrt(2.0); v_o[j] = -1.0 / math.sqrt(2.0)
            odd_basis.append(v_o)
    P_odd = np.column_stack(odd_basis)
    P_even = np.column_stack(even_basis)
    T1, Tw, _ = b35.derive_weil_matrices_exact(pts_O4)
    # Exact analytical S matrix from B2035 (conj_y=True, phase=-1 on odd; let's also extract exact S_10 on even)
    S_anal_odd = np.zeros((16, 16), dtype=np.complex128)
    for iy, (uy, vy) in enumerate(pts_O4):
        cy = b35.e_conj((uy, vy))
        for ix, (ux, vx) in enumerate(pts_O4):
            ph = (vx * cy[0] - ux * cy[1]) % 4
            S_anal_odd[iy, ix] = -0.25 * cmath.exp(2j * math.pi * ph / 4.0)
    S_6 = P_odd.conj().T @ S_anal_odd @ P_odd
    T1_6 = P_odd.conj().T @ T1 @ P_odd
    Tw_6 = P_odd.conj().T @ Tw @ P_odd
    b0_6 = S_6.conj().T @ np.linalg.inv(T1_6 @ Tw_6) @ S_6

    # Even S_10 directly from H^3 scalar theta sum
    def eval_theta_even(phi_vec, z_c, t, R_cut=14):
        idx_map = {p: i for i, p in enumerate(pts_O4)}
        tot = 0j
        for u in range(-R_cut, R_cut + 1):
            for v in range(-R_cut, R_cut + 1):
                norm2 = u * u - u * v + v * v
                if norm2 > R_cut * R_cut:
                    continue
                amp = phi_vec[idx_map[(u % 4, v % 4)]]
                if abs(amp) < 1e-14:
                    continue
                x = u + v * W_C
                phase = 1j * math.pi * ((x * x) * z_c).imag / (2.0 * SQ3)
                decay = -math.pi * norm2 * t / (2.0 * SQ3)
                tot += amp * cmath.exp(decay + phase)
        return math.sqrt(t) * tot

    pts_12 = [(0.17 + 0.23j, 1.35), (-0.31 + 0.19j, 1.15), (0.05 - 0.28j, 1.6), (-0.11 - 0.07j, 0.95),
              (0.41 + 0.12j, 1.05), (-0.22 - 0.33j, 1.25), (0.09 + 0.37j, 1.45), (-0.43 + 0.04j, 0.85),
              (0.28 - 0.16j, 1.10), (-0.15 + 0.29j, 1.50), (0.33 + 0.31j, 0.90), (-0.07 - 0.41j, 1.20)]
    S_c = (0j, -1+0j, 1+0j, 0j)
    A10, B10 = [], []
    for z_p, t_p in pts_12:
        zi, ti, _ = b35.act_sl2_h3_spinor(S_c, z_p, t_p, None)
        A10.append([eval_theta_even(even_basis[k], z_p, t_p) for k in range(10)])
        B10.append([eval_theta_even(even_basis[k], zi, ti) for k in range(10)])
    S_10, _, _, _ = np.linalg.lstsq(np.array(A10), np.array(B10), rcond=None)
    T1_10 = P_even.conj().T @ T1 @ P_even
    Tw_10 = P_even.conj().T @ Tw @ P_even
    b0_10 = S_10.conj().T @ np.linalg.inv(T1_10 @ Tw_10) @ S_10

    def mat_key(M):
        return (np.round(M.real * 100000).astype(np.int64).tobytes(),
                np.round(M.imag * 100000).astype(np.int64).tobytes())
    def vec_key(v):
        return (np.round(v.real * 100000).astype(np.int64).tobytes(),
                np.round(v.imag * 100000).astype(np.int64).tobytes())
    def canon_proj_key(v):
        idx0 = next(i for i, x in enumerate(v) if abs(x) > 0.1)
        ph = v[idx0] / abs(v[idx0])
        return vec_key(v / ph), v / ph

    def enum_group(gens_l):
        I = np.eye(gens_l[0].shape[0], dtype=np.complex128)
        seen_m = {mat_key(I): I}
        q = [I]
        h = 0
        while h < len(q):
            M = q[h]; h += 1
            for G in gens_l:
                nM = M @ G
                k = mat_key(nM)
                if k not in seen_m:
                    seen_m[k] = nM
                    q.append(nM)
        return np.stack(list(seen_m.values()), axis=0)

    def enum_orbits(G_arr, H_gens, v0):
        # Full G-orbit of v0 (both signed and projective mod roots of unity)
        signed_reps = {}
        proj_reps = {}
        for M in G_arr:
            img = M @ v0
            vk = vec_key(img)
            if vk not in signed_reps:
                signed_reps[vk] = img
            pk, img_p = canon_proj_key(img)
            if pk not in proj_reps:
                proj_reps[pk] = img_p

        def split_by_H(reps_dict, is_proj):
            # BFS under H_gens on the finite set reps_dict
            H_arr = enum_group(H_gens)
            unvisited = set(reps_dict.keys())
            orbits = []
            while unvisited:
                seed_k = next(iter(unvisited))
                orb_ks = set()
                for H in H_arr:
                    w = H @ reps_dict[seed_k]
                    k = canon_proj_key(w)[0] if is_proj else vec_key(w)
                    orb_ks.add(k)
                unvisited -= orb_ks
                orbits.append(len(orb_ks))
            return sorted(orbits)

        H_all = H_gens + [g.conj().T for g in H_gens]
        return len(signed_reps), len(proj_reps), split_by_H(signed_reps, False), split_by_H(proj_reps, True)

    G6 = enum_group([S_6, S_6.conj().T, T1_6, T1_6.conj().T, Tw_6, Tw_6.conj().T])
    G10 = enum_group([S_10, S_10.conj().T, T1_10, T1_10.conj().T, Tw_10, Tw_10.conj().T])

    v_odd = P_odd.conj().T @ (phi_w / np.linalg.norm(phi_w))
    # For even parity: 1_{2O/4O} = (0,0)+(0,2)+(2,0)+(2,2) (the level-2 symmetric even theta characteristic!)
    phi_e0 = np.zeros(16, dtype=np.complex128)
    for pt in [(0,0), (0,2), (2,0), (2,2)]:
        phi_e0[pts_O4.index(pt)] = 0.5
    v_even = P_even.conj().T @ phi_e0

    s_o, p_o, sp_so, sp_po = enum_orbits(G6, [T1_6, b0_6], v_odd)
    s_e, p_e, sp_se, sp_pe = enum_orbits(G10, [T1_10, b0_10], v_even)
    print(f"\nODD family (from phi_w / G2-1):")
    print(f"  Projective (mod roots of unity): count={p_o}, H=pi_1(m004) orbit split = {sp_po}")
    print(f"  Signed+phase (mod 1):            count={s_o}, H=pi_1(m004) orbit split = {sp_so}")
    print(f"EVEN family (from 1_{{2O/4O}}):")
    print(f"  Projective (mod roots of unity): count={p_e}, H=pi_1(m004) orbit split = {sp_pe}")
    print(f"  Signed+phase (mod 1):            count={s_e}, H=pi_1(m004) orbit split = {sp_se}")
    print(f"TOTAL theta characteristics (projective lines): {p_o} odd + {p_e} even = {p_o + p_e}")


if __name__ == "__main__":
    main()
