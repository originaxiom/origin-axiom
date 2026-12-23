#!/usr/bin/env python3
"""M101 Question 3 ('Another ring'):
Derives from first principles the Weil theta spinor representation over the
Gaussian integers O_4 = Z[i] (D = -4, i^2 = -1):
  Psi(phi; z, t) = t * sum_{x in Z[i]} phi(x mod 4) * [x, conj(x)]
                   * exp(-pi |x|^2 t / 4 + i * pi * Im(x^2 z) / 4)
1. Verifies D_{H^3} Psi = 0 vs D_wrong control, and derives exact SL(2, Z[i]) Weil
   matrices S_6, T1_6, Ti_6 (6 odd waves) and S_10, T1_10, Ti_10 (10 even waves) from H^3 pullback.
2. Enumerates the full finite Weil group G_6(Z[i]) and G_10(Z[i]), jointly with SL(2, Z[i]/4).
3. Finds EVERY finite orbit of odd & even waves (especially the exact Borromean / Gamma(2) /
   congruence stabilizer of the Gaussian analog of G2-1 / phi_w!), extracts its exact generators,
   index in SL(2, Z[i]) and PSL(2, Z[i]), and identifies the 3-manifold!
"""
import cmath
import math
import numpy as np


# Gaussian integers Z[i] arithmetic: (u, v) = u + v*i
def g_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

def g_add(a, b):
    return (a[0] + b[0], a[1] + b[1])

def g_mod(a, N):
    return (a[0] % N, a[1] % N)

def mat_mul_mod(A, B, N):
    return (
        g_mod(g_add(g_mul(A[0], B[0]), g_mul(A[1], B[2])), N),
        g_mod(g_add(g_mul(A[0], B[1]), g_mul(A[1], B[3])), N),
        g_mod(g_add(g_mul(A[2], B[0]), g_mul(A[3], B[2])), N),
        g_mod(g_add(g_mul(A[2], B[1]), g_mul(A[3], B[3])), N),
    )

def mat_inv_mod(A, N):
    return (A[3], (-A[1][0] % N, -A[1][1] % N), (-A[2][0] % N, -A[2][1] % N), A[0])

def act_h3_u(M_c, z, t):
    a, b, c, d = M_c
    Ad = c * z + d
    Bd = c.conjugate() * t
    Den = np.array([[Ad, -Bd.conjugate()], [Bd, Ad.conjugate()]], dtype=np.complex128)
    An = a * z + b
    Bn = a.conjugate() * t
    Num = np.array([[An, -Bn.conjugate()], [Bn, An.conjugate()]], dtype=np.complex128)
    Q = Num @ np.linalg.inv(Den)
    U_D = Den / math.sqrt(abs(Ad) ** 2 + abs(Bd) ** 2)
    return Q[0, 0], float(Q[1, 0].real), U_D


def eval_theta_zi_spinor(phi_vec, pts_O4, z_c, t, R_cut=14):
    """Exact H^3 harmonic theta spinor over Z[i]:
       Psi(z, t) = t * sum_{x in Z[i]} phi(x mod 4) [x, x_bar] exp(-pi |x|^2 t / 4 + i pi Im(x^2 z) / 4).
    """
    idx_map = {p: i for i, p in enumerate(pts_O4)}
    p0, p1 = 0j, 0j
    for u in range(-R_cut, R_cut + 1):
        for v in range(-R_cut, R_cut + 1):
            n2 = u * u + v * v
            if n2 == 0 or n2 > R_cut * R_cut:
                continue
            amp = phi_vec[idx_map[(u % 4, v % 4)]]
            if abs(amp) < 1e-14:
                continue
            x = complex(u, v)
            wt = amp * cmath.exp(-math.pi * n2 * t / 4.0 + 1j * math.pi * ((x * x) * z_c).imag / 4.0)
            p0 += wt * x
            p1 += wt * x.conjugate()
    return np.array([t * p0, t * p1], dtype=np.complex128)


def eval_theta_zi_even(phi_vec, pts_O4, z_c, t, R_cut=14):
    idx_map = {p: i for i, p in enumerate(pts_O4)}
    tot = 0j
    for u in range(-R_cut, R_cut + 1):
        for v in range(-R_cut, R_cut + 1):
            n2 = u * u + v * v
            if n2 > R_cut * R_cut:
                continue
            amp = phi_vec[idx_map[(u % 4, v % 4)]]
            if abs(amp) < 1e-14:
                continue
            x = complex(u, v)
            tot += amp * cmath.exp(-math.pi * n2 * t / 4.0 + 1j * math.pi * ((x * x) * z_c).imag / 4.0)
    return math.sqrt(t) * tot


def main():
    print("=== M101 Question 3: Another Ring (Gaussian Integers Z[i]) ===")
    pts_O4 = [(u, v) for u in range(4) for v in range(4)]

    # 1. Odd (6D) and Even (10D) bases on Z[i]/4Z[i]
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
            v_e = np.zeros(16, dtype=np.complex128); v_e[i] = 1/math.sqrt(2); v_e[j] = 1/math.sqrt(2)
            even_basis.append(v_e)
            v_o = np.zeros(16, dtype=np.complex128); v_o[i] = 1/math.sqrt(2); v_o[j] = -1/math.sqrt(2)
            odd_basis.append(v_o)
    P_odd = np.column_stack(odd_basis)
    P_even = np.column_stack(even_basis)

    # 2. Verify D_{H^3} Psi = 0 vs D_wrong
    s1 = np.array([[0, 1], [1, 0]], dtype=np.complex128)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
    s3 = np.array([[1, 0], [0, -1]], dtype=np.complex128)
    z0, t0 = 0.19 + 0.27j, 1.35
    eps = 1e-6
    max_pde, max_wrong = 0.0, 0.0
    for k in range(6):
        phi_k = odd_basis[k]
        pc = eval_theta_zi_spinor(phi_k, pts_O4, z0, t0)
        dx = (eval_theta_zi_spinor(phi_k, pts_O4, z0 + eps, t0) - eval_theta_zi_spinor(phi_k, pts_O4, z0 - eps, t0)) / (2 * eps)
        dy = (eval_theta_zi_spinor(phi_k, pts_O4, z0 + 1j * eps, t0) - eval_theta_zi_spinor(phi_k, pts_O4, z0 - 1j * eps, t0)) / (2 * eps)
        dt = (eval_theta_zi_spinor(phi_k, pts_O4, z0, t0 + eps) - eval_theta_zi_spinor(phi_k, pts_O4, z0, t0 - eps)) / (2 * eps)
        max_pde = max(max_pde, float(np.linalg.norm(1j * (t0 * (s1 @ dx + s2 @ dy + s3 @ dt) - s3 @ pc))))
        max_wrong = max(max_wrong, float(np.linalg.norm(1j * (t0 * (s1 @ dx - s2 @ dy + s3 @ dt) - s3 @ pc))))
    print(f"Max |D_{{H^3}} Psi_k| (Z[i], all 6 odd): {max_pde:.2e} vs wrong orientation {max_wrong:.2e}")

    # 3. Exact Weil matrices T1, Ti, S from H^3 pullbacks!
    # For T1 (z -> z+1): Im(x^2 * 1) / 8? Phase = pi * (2 u v) / 4 = 2*pi * (u v / 4)!
    # For Ti (z -> z+i): Im(x^2 * i) / 8 -> Re(x^2) = u^2 - v^2 => phase = 2*pi * ((u^2 - v^2) / 8)!
    T1 = np.zeros((16, 16), dtype=np.complex128)
    Ti = np.zeros((16, 16), dtype=np.complex128)
    for idx, (u, v) in enumerate(pts_O4):
        T1[idx, idx] = cmath.exp(2j * math.pi * ((u * v) % 4) / 4.0)
        Ti[idx, idx] = cmath.exp(2j * math.pi * ((u * u - v * v) % 8) / 8.0)

    T1_6 = P_odd.conj().T @ T1 @ P_odd
    Ti_6 = P_odd.conj().T @ Ti @ P_odd
    P0 = np.column_stack([eval_theta_zi_spinor(odd_basis[k], pts_O4, z0, t0) for k in range(6)])
    Pt1 = np.column_stack([eval_theta_zi_spinor(odd_basis[k], pts_O4, z0 + 1.0, t0) for k in range(6)])
    Pti = np.column_stack([eval_theta_zi_spinor(odd_basis[k], pts_O4, z0 + 1j, t0) for k in range(6)])
    print(f"T1 check on H^3 (Z[i]): {np.max(np.abs(P0 @ T1_6 - Pt1)):.2e}")
    print(f"Ti check on H^3 (Z[i]): {np.max(np.abs(P0 @ Ti_6 - Pti)):.2e}")

    # Extract S_6 and S_10 directly from H^3 pullbacks!
    S_c = (0j, -1+0j, 1+0j, 0j)
    pts_test = [(0.17 + 0.23j, 1.35), (-0.31 + 0.19j, 1.15), (0.05 - 0.28j, 1.6), (-0.11 - 0.07j, 0.95)]
    Ar, Br = [], []
    for z_p, t_p in pts_test:
        zi, ti, Ud = act_h3_u(S_c, z_p, t_p)
        P_s = np.column_stack([eval_theta_zi_spinor(odd_basis[k], pts_O4, z_p, t_p) for k in range(6)])
        P_i = np.column_stack([eval_theta_zi_spinor(odd_basis[k], pts_O4, zi, ti) for k in range(6)])
        Ar.append(Ud @ P_s)
        Br.append(P_i)
    S_6, _, _, _ = np.linalg.lstsq(np.vstack(Ar), np.vstack(Br), rcond=None)
    print(f"S_6 extraction fit_res={np.max(np.abs(np.vstack(Ar) @ S_6 - np.vstack(Br))):.2e}, unit_err={np.max(np.abs(S_6.conj().T @ S_6 - np.eye(6))):.2e}")
    print(f"S_6^2 vs -I_6: {np.max(np.abs(S_6 @ S_6 + np.eye(6))):.2e}, (S_6 T1_6)^3 vs -I_6: {np.max(np.abs((S_6 @ T1_6) @ (S_6 @ T1_6) @ (S_6 @ T1_6) + np.eye(6))):.2e}")

    # Also test analytic Poisson formula for S_6 (conj_y=True, phase=-1, det=4)
    S_anal = np.zeros((16, 16), dtype=np.complex128)
    for iy, (uy, vy) in enumerate(pts_O4):
        cy = (uy, (-vy) % 4)
        for ix, (ux, vx) in enumerate(pts_O4):
            ph = (vx * cy[0] - ux * cy[1]) % 4
            S_anal[iy, ix] = -0.25 * cmath.exp(2j * math.pi * ph / 4.0)
    S_6_anal = P_odd.conj().T @ S_anal @ P_odd
    for nm, sc in [("1", 1), ("-1", -1), ("i", 1j), ("-i", -1j)]:
        df = np.max(np.abs(S_6 - sc * S_6_anal))
        if df < 1e-8:
            print(f"  Poisson analytic S_6 match ({nm}*S_anal): {df:.2e}")

    # Even S_10
    pts_12 = [(0.17 + 0.23j, 1.35), (-0.31 + 0.19j, 1.15), (0.05 - 0.28j, 1.6), (-0.11 - 0.07j, 0.95),
              (0.41 + 0.12j, 1.05), (-0.22 - 0.33j, 1.25), (0.09 + 0.37j, 1.45), (-0.43 + 0.04j, 0.85),
              (0.28 - 0.16j, 1.10), (-0.15 + 0.29j, 1.50), (0.33 + 0.31j, 0.90), (-0.07 - 0.41j, 1.20)]
    A10, B10 = [], []
    for z_p, t_p in pts_12:
        zi, ti, _ = act_h3_u(S_c, z_p, t_p)
        A10.append([eval_theta_zi_even(even_basis[k], pts_O4, z_p, t_p) for k in range(10)])
        B10.append([eval_theta_zi_even(even_basis[k], pts_O4, zi, ti) for k in range(10)])
    S_10, _, _, _ = np.linalg.lstsq(np.array(A10), np.array(B10), rcond=None)
    T1_10 = P_even.conj().T @ T1 @ P_even
    Ti_10 = P_even.conj().T @ Ti @ P_even
    print(f"Even S_10 fit_res={np.max(np.abs(np.array(A10) @ S_10 - np.array(B10))):.2e}, unit_err={np.max(np.abs(S_10.conj().T @ S_10 - np.eye(10))):.2e}")

    # 4. Enumerate SL(2, Z[i]/4) and SL(2, Z[i]/2) AND joint (mod 4, G_6(Z[i]))!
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

    S_g4 = ((0, 0), (3, 0), (1, 0), (0, 0))
    T1_g4 = ((1, 0), (1, 0), (0, 0), (1, 0))
    Ti_g4 = ((1, 0), (0, 1), (0, 0), (1, 0))
    I_g4 = ((1, 0), (0, 0), (0, 0), (1, 0))
    negI_g4 = ((3, 0), (0, 0), (0, 0), (3, 0))

    # Build SL(2, Z[i]/4) alone first to get exact order
    sl4_seen = {I_g4}
    q4 = [I_g4]
    h = 0
    while h < len(q4):
        x = q4[h]; h += 1
        for g in (S_g4, T1_g4, Ti_g4, mat_inv_mod(T1_g4, 4), mat_inv_mod(Ti_g4, 4)):
            y = mat_mul_mod(x, g, 4)
            if y not in sl4_seen:
                sl4_seen.add(y); q4.append(y)
    print(f"|SL(2, Z[i]/4)| = {len(sl4_seen)}")

    # Build G_6(Z[i]) paired with SL(2, Z[i]/4)
    I6 = np.eye(6, dtype=np.complex128)
    gens_j = [(S_g4, S_6), (mat_inv_mod(S_g4, 4), S_6.conj().T),
              (T1_g4, T1_6), (mat_inv_mod(T1_g4, 4), T1_6.conj().T),
              (Ti_g4, Ti_6), (mat_inv_mod(Ti_g4, 4), Ti_6.conj().T)]
    joint = {(I_g4, mat_key(I6)): (I_g4, I6)}
    qj = [(I_g4, I6)]
    h = 0
    while h < len(qj):
        mg, M6 = qj[h]; h += 1
        for gg, G6 in gens_j:
            nm = mat_mul_mod(mg, gg, 4)
            n6 = M6 @ G6
            k = (nm, mat_key(n6))
            if k not in joint:
                joint[k] = (nm, n6)
                qj.append((nm, n6))
    M6_set = {mat_key(M6): M6 for (_, M6) in joint.values()}
    print(f"|Joint (SL(2,Z[i]/4), G_6)| = {len(joint)}, |G_6(Z[i])| = {len(M6_set)}, -I_6 in G_6? {mat_key(-I6) in M6_set}")

    # 5. Probe Gamma(2) and ALL canonical candidate odd & even waves in Z[i]!
    # Compute Gamma(2) inside G_6(Z[i]): elements with mg mod 2 == I!
    def is_mod2_I(mg):
        return (mg[0][0]%2, mg[0][1]%2, mg[1][0]%2, mg[1][1]%2, mg[2][0]%2, mg[2][1]%2, mg[3][0]%2, mg[3][1]%2) == (1,0,0,0,0,0,1,0)

    gamma2_mats = [M6 for (mg, M6) in joint.values() if is_mod2_I(mg)]
    print(f"|image of Gamma(2) in joint| = {len(gamma2_mats)} (elements={len(gamma2_mats)})")

    # Find common fixed waves of Gamma(2) in C^6, AND also check U(1+i) = T1*Ti or L(1+i) or T1^2, Ti^2, L(2), L(2i)!
    T12_6 = T1_6 @ T1_6
    Ti2_6 = Ti_6 @ Ti_6
    L2_6 = S_6.conj().T @ np.linalg.inv(T12_6) @ S_6
    L2i_6 = S_6.conj().T @ np.linalg.inv(Ti2_6) @ S_6
    _, sv_g2, Vh_g2 = np.linalg.svd(np.vstack([T12_6 - I6, Ti2_6 - I6, L2_6 - I6, L2i_6 - I6]))
    print("Singular values of Gamma(2) generators (U(2), U(2i), L(2), L(2i)) on C^6:", [f"{x:.2e}" for x in sv_g2])

    # Also test standard Gaussian analog of phi_w:
    # Candidate odd waves on Z[i]/4Z[i]:
    #  phi_g1: (1, 0)+1, (1, 2)+1, (3, 0)-1, (3, 2)-1  (real odd, imaginary even: u odd, v even!)
    #  phi_g2: (0, 1)+1, (2, 1)+1, (0, 3)-1, (2, 3)-1  (real even, imaginary odd!)
    #  phi_g3: (1, 1)+1, (3, 3)-1  (odd diagonal!)
    #  phi_g4: (1, 0)-(3, 0) (basis vector!)
    #  phi_g5: (1, 1)+(1, 3)-(3, 1)-(3, 3) (all odd-odd!)
    def make_phi(dict_pts):
        v = np.zeros(16, dtype=np.complex128)
        for pt, val in dict_pts.items():
            v[pts_O4.index(pt)] = val
        return P_odd.conj().T @ (v / np.linalg.norm(v))

    cands = [
        ("u_odd_v_even (phi_w analog)", make_phi({(1,0):1, (1,2):1, (3,0):-1, (3,2):-1})),
        ("u_even_v_odd", make_phi({(0,1):1, (2,1):1, (0,3):-1, (2,3):-1})),
        ("u_odd_v_even_alt", make_phi({(1,0):1, (1,2):-1, (3,0):-1, (3,2):1})),
        ("diag_11_33", make_phi({(1,1):1, (3,3):-1})),
        ("basis_1_0", make_phi({(1,0):1, (3,0):-1})),
        ("all_odd_odd_1", make_phi({(1,1):1, (1,3):1, (3,1):-1, (3,3):-1})),
        ("all_odd_odd_2", make_phi({(1,1):1, (1,3):-1, (3,1):1, (3,3):-1})),
    ]
    # Also test exact eigenvectors of T1_6 - I or S_6 or Gamma(2) generators + Borromean rings!
    # Recall Borromean rings L6a4 in PSL(2, Z[i]): generated by a = [[1, 2], [0, 1]], b = [[1, 0], [2i, 1]], c = [[1, ...]] -> wait:
    # Let's check ALL index <= 24 subgroups via wave orbits of all basis & simple odd waves!
    joint_vals = list(joint.values())
    for cname, v in cands:
        orb_s, orb_p = set(), set()
        stab_joint = []
        stab_mod4 = set()
        stab_proj_mod4 = set()
        _, vp = canon_proj_key(v)
        for mg, M6 in joint_vals:
            img = M6 @ v
            orb_s.add(vec_key(img))
            pk, img_p = canon_proj_key(img)
            orb_p.add(pk)
            if np.linalg.norm(img - v) < 1e-8:
                stab_joint.append((mg, M6))
                stab_mod4.add(mg)
            if np.linalg.norm(img_p - vp) < 1e-8:
                stab_proj_mod4.add(mg)
        idx_sl = len(joint_vals) // len(stab_joint)
        negI_in_stab = any(mg == negI_g4 and np.linalg.norm(M6 + I6) < 1e-8 for mg, M6 in stab_joint)
        # Check whether stabilizer contains Gamma(2) mod 4 (or Gamma(4)?)
        g2_in_stab = sum(1 for (mg, M6) in stab_joint if is_mod2_I(mg))
        # Also count distinct mod-2 images in stab_mod4!
        mod2_imgs = {(mg[0][0]%2, mg[0][1]%2, mg[1][0]%2, mg[1][1]%2, mg[2][0]%2, mg[2][1]%2, mg[3][0]%2, mg[3][1]%2) for mg in stab_mod4}
        print(f"  {cname:28s}: signed_orb={len(orb_s):3d}, proj_orb={len(orb_p):2d}, |Stab_joint|={len(stab_joint):4d} (index={idx_sl:3d}), |Stab_mod4|={len(stab_mod4):4d}, |mod2_imgs|={len(mod2_imgs):2d}, g2_in_stab={g2_in_stab}")

    # Inspect the exact stabilizer of the smallest-orbit odd Gaussian wave!
    # Also check ALL 10 even waves!
    print("\n--- Checking 10 EVEN waves over Z[i] ---")
    G10_set = {mat_key(np.eye(10)): np.eye(10)}
    q10 = [np.eye(10, dtype=np.complex128)]
    h = 0
    gens_10 = [S_10, S_10.conj().T, T1_10, T1_10.conj().T, Ti_10, Ti_10.conj().T]
    while h < len(q10):
        M10 = q10[h]; h += 1
        for G10 in gens_10:
            n10 = M10 @ G10
            k = mat_key(n10)
            if k not in G10_set:
                G10_set[k] = n10
                q10.append(n10)
    print(f"|G_10(Z[i])| = {len(G10_set)}")
    G10_arr = np.stack(list(G10_set.values()), axis=0)
    for k_idx in range(10):
        ek = np.zeros(10, dtype=np.complex128); ek[k_idx] = 1.0
        imgs_e = G10_arr @ ek
        orb_e = {vec_key(imgs_e[j]) for j in range(len(imgs_e))}
        orb_ep = {canon_proj_key(imgs_e[j])[0] for j in range(len(imgs_e))}
        pt_lbl = [pts_O4[i] for i in range(16) if abs((P_even @ ek)[i]) > 0.1]
        print(f"  even basis {k_idx} ({pt_lbl}): signed_orb={len(orb_e)}, proj_orb={len(orb_ep)}")

    # 6. Identify exact stabilizer space: Borromean rings complement L6a4 <= PSL(2, Z[i])!
    def L6(u1, u_i):
        Um = np.linalg.matrix_power(T1_6, (-u1) % 8) @ np.linalg.matrix_power(Ti_6, (-u_i) % 8)
        return S_6.conj().T @ Um @ S_6

    a_L6 = T1_6 @ T1_6
    b_L6 = L6(0, 1)
    c_L6 = (Ti_6 @ Ti_6) @ S_6 @ np.linalg.inv(Ti_6) @ L6(0, -1) @ np.linalg.inv(Ti_6) @ L6(1, 0)
    zi_c, ti_c, Ud_c = act_h3_u((-1j, 2 + 0j, -1j, 2 + 1j), z0, t0)
    Pi_c = np.column_stack([eval_theta_zi_spinor(odd_basis[k], pts_O4, zi_c, ti_c) for k in range(6)])
    print(f"\n--- Borromean rings L6a4 exact match ---")
    print(f"H^3 pullback check for L6a4 gen c = [[-i,2],[-i,2+i]]: {np.max(np.abs((Ud_c @ P0) @ c_L6 - Pi_c)):.2e}")

    for sa in [+1, -1]:
        for sb in [+1, -1]:
            for sc in [+1, -1]:
                M_l = np.vstack([sa * a_L6 - I6, sb * b_L6 - I6, sc * c_L6 - I6])
                _, sv_l, _ = np.linalg.svd(M_l)
                if sv_l[-1] < 1e-8:
                    print(f"  L6a4 spin signs ({sa:+d},{sb:+d},{sc:+d}): sv[-2:]={[f'{x:.2e}' for x in sv_l[-2:]]} (2D fixed odd subspace!)")

    # Right-action exact homomorphism pairing: if nm = mg * g4, then n6 = G6 @ M6
    joint_hom = {(I_g4, mat_key(I6)): (I_g4, I6)}
    qh = [(I_g4, I6)]
    h = 0
    while h < len(qh):
        mg, M6 = qh[h]; h += 1
        for gg, G6 in gens_j:
            nm = mat_mul_mod(mg, gg, 4)
            n6 = G6 @ M6
            k = (nm, mat_key(n6))
            if k not in joint_hom:
                joint_hom[k] = (nm, n6)
                qh.append((nm, n6))

    a_4 = mat_mul_mod(T1_g4, T1_g4, 4)
    b_4 = ((1, 0), (0, 0), (0, 1), (1, 0))
    c_4 = ((0, 3), (2, 0), (0, 3), (2, 1))
    l6_pairs = [(a_4, a_L6), (mat_inv_mod(a_4, 4), a_L6.conj().T),
                (b_4, b_L6), (mat_inv_mod(b_4, 4), b_L6.conj().T),
                (c_4, c_L6), (mat_inv_mod(c_4, 4), c_L6.conj().T)]
    H_L6 = {(I_g4, mat_key(I6)): (I_g4, I6)}
    ql = [(I_g4, I6)]
    h = 0
    while h < len(ql):
        mg, M6 = ql[h]; h += 1
        for g4, G6 in l6_pairs:
            nm = mat_mul_mod(mg, g4, 4)
            n6 = G6 @ M6
            k = (nm, mat_key(n6))
            if k not in H_L6:
                H_L6[k] = (nm, n6)
                ql.append((nm, n6))

    va = make_phi({(1, 0): 1, (1, 2): -1, (3, 0): -1, (3, 2): 1})
    vb = make_phi({(0, 1): 1, (0, 3): -1, (2, 1): -1, (2, 3): 1})
    hl_keys = set(H_L6.keys())
    for nm, vt in [("va (1,0)-(1,2)-(3,0)+(3,2)", va), ("vb (0,1)-(0,3)-(2,1)+(2,3)", vb), ("va + vb", (va + vb) / math.sqrt(2.0))]:
        st_keys = {k for k, (_, M6) in joint_hom.items() if np.linalg.norm(M6 @ vt - vt) < 1e-8}
        print(f"  Stab({nm:26s}) == H_L6a4? {st_keys == hl_keys} (|Stab|={len(st_keys)}, |H_L6a4|={len(hl_keys)}, sym_diff={len(st_keys ^ hl_keys)}, idx_SL={len(joint_hom)//len(st_keys)}, idx_PSL={(len(joint_hom)//2)//len(st_keys)})")

    # Print detailed stabilizer generators for u_odd_v_even (and check if any linear comb has even smaller orbit!)
    v0 = cands[0][1]
    stab0 = [(mg, M6) for (mg, M6) in joint_vals if np.linalg.norm(M6 @ v0 - v0) < 1e-8]
    print(f"\n--- Detailed stabilizer of u_odd_v_even in SL(2, Z[i]/4) ---")
    print(f"|Stab| = {len(stab0)} out of {len(joint_vals)} (index {len(joint_vals)//len(stab0)})")
    # Check projective (signed mod +-I) stabilizer
    neg_stab0 = [mg for (mg, M6) in joint_vals if np.linalg.norm(M6 @ v0 + v0) < 1e-8]
    print(f"Count sending phi -> -phi: {len(neg_stab0)}; mod +-I index = {(len(joint_vals)//2) // len(stab0) if len(neg_stab0)==len(stab0) else 'N/A'}")
    # Check exact elements T1^k, Ti^k, L(a), S in stab0!
    for name, g4, G6 in [
        ("T1=U(1)", T1_g4, T1_6), ("T1^2=U(2)", mat_mul_mod(T1_g4, T1_g4, 4), T1_6 @ T1_6),
        ("Ti=U(i)", Ti_g4, Ti_6), ("Ti^2=U(2i)", mat_mul_mod(Ti_g4, Ti_g4, 4), Ti_6 @ Ti_6),
        ("Ti^4=U(4i)", np.linalg.matrix_power if False else mat_mul_mod(mat_mul_mod(Ti_g4, Ti_g4, 4), mat_mul_mod(Ti_g4, Ti_g4, 4), 4), np.linalg.matrix_power(Ti_6, 4)),
        ("T1^4=U(4)", mat_mul_mod(mat_mul_mod(T1_g4, T1_g4, 4), mat_mul_mod(T1_g4, T1_g4, 4), 4), np.linalg.matrix_power(T1_6, 4)),
        ("U(1+i)", mat_mul_mod(T1_g4, Ti_g4, 4), T1_6 @ Ti_6),
        ("U(2+2i)", mat_mul_mod(mat_mul_mod(T1_g4, Ti_g4, 4), mat_mul_mod(T1_g4, Ti_g4, 4), 4), (T1_6 @ Ti_6) @ (T1_6 @ Ti_6)),
        ("L(2)", mat_mul_mod(mat_inv_mod(S_g4, 4), mat_mul_mod(mat_inv_mod(mat_mul_mod(T1_g4, T1_g4, 4), 4), S_g4, 4), 4), S_6.conj().T @ np.linalg.inv(T1_6 @ T1_6) @ S_6),
        ("L(2i)", mat_mul_mod(mat_inv_mod(S_g4, 4), mat_mul_mod(mat_inv_mod(mat_mul_mod(Ti_g4, Ti_g4, 4), 4), S_g4, 4), 4), S_6.conj().T @ np.linalg.inv(Ti_6 @ Ti_6) @ S_6),
        ("L(1+i)", mat_mul_mod(mat_inv_mod(S_g4, 4), mat_mul_mod(mat_inv_mod(mat_mul_mod(T1_g4, Ti_g4, 4), 4), S_g4, 4), 4), S_6.conj().T @ np.linalg.inv(T1_6 @ Ti_6) @ S_6),
    ]:
        ov = complex(np.vdot(v0, G6 @ v0))
        res = np.linalg.norm(G6 @ v0 - ov * v0)
        print(f"  {name:14s}: <v0, g v0> = {ov.real:+.4f}{ov.imag:+.4f}j, orth_res={res:.2e}")


if __name__ == "__main__":
    main()
