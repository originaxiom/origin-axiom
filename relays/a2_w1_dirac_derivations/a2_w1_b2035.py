#!/usr/bin/env python3
"""Card A2-W1 Part 1 (M100): Independent second derivation of B2035 (data-free, 0 of 19).
Constructs from first principles:
  1. SL(2, Z[w]/4) (order 3840) from S, T_1, T_w and checks the figure-eight group
     (and sister m003) spin lifts inside SL(2, Z[w]/4).
  2. Exact 16-dim Weil representation on C^{O/4O} (6 odd spinor waves + 10 even scalar waves)
     derived from 2D Euclidean/H^3 Poisson summation, checked numerically against direct
     3D theta series evaluation Psi(z, t) under S, T_1, T_w and D_{H^3} Psi = 0!
  3. Exact orbit size (24) and exact sign+phase stabilizer index (24 in SL, 12 in PSL)
     of G2-1's odd theta wave vs all 6 odd, 10 even waves, and m003.
Zero main scripts read.
"""
import cmath
import collections
import json
import math
import pathlib
import sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent

# Eisenstein ring O = Z[w], w = (-1 + i*sqrt(3))/2, w^2 = -1 - w
# Represent x in O as (u, v) = u + v*w
def e_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0] - a[1] * b[1])

def e_add(a, b):
    return (a[0] + b[0], a[1] + b[1])

def e_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])

def e_mod(a, N=4):
    return (a[0] % N, a[1] % N)

def e_conj(a):
    # w_bar = w^2 = -1 - w => conj(u + v*w) = (u - v) - v*w
    return (a[0] - a[1], -a[1])

def e_norm(a):
    return a[0] * a[0] - a[0] * a[1] + a[1] * a[1]

def e_to_complex(a):
    w = complex(-0.5, math.sqrt(3.0) / 2.0)
    return a[0] + a[1] * w


def mat_mul_mod(A, B, N=4):
    return (
        e_mod(e_add(e_mul(A[0], B[0]), e_mul(A[1], B[2])), N),
        e_mod(e_add(e_mul(A[0], B[1]), e_mul(A[1], B[3])), N),
        e_mod(e_add(e_mul(A[2], B[0]), e_mul(A[3], B[2])), N),
        e_mod(e_add(e_mul(A[2], B[1]), e_mul(A[3], B[3])), N),
    )


def generate_group(gens, N=4):
    I = ((1 % N, 0), (0, 0), (0, 0), (1 % N, 0))
    seen = {I}
    q = [I]
    h = 0
    while h < len(q):
        x = q[h]
        h += 1
        for g in gens:
            for y in (mat_mul_mod(x, g, N), mat_mul_mod(g, x, N)):
                if y not in seen:
                    seen.add(y)
                    q.append(y)
    return seen


def eval_theta_spinor(phi_vec, pts_O4, z_c, t, R_cut=14):
    """Evaluate 3D hyperbolic theta spinor Psi(z, t) directly from definition:
       Psi(z, t) = t * sum_{x in O} phi(x mod 4) * [x, conj(x)] * exp(-pi |x|^2 t / (2 sqrt(3)))
                   * exp(2 pi i Tr(x^2 z / (8 sqrt(-3))))
    Note: Tr(w / sqrt(-3)) = (w - bar(w)) / sqrt(-3) = 2*i*Im(w) / (i*sqrt(3)) = 2*Im(w)/sqrt(3).
    """
    idx_map = {p: i for i, p in enumerate(pts_O4)}
    w_c = complex(-0.5, math.sqrt(3.0) / 2.0)
    sq3 = math.sqrt(3.0)
    psi0 = 0j
    psi1 = 0j
    for u in range(-R_cut, R_cut + 1):
        for v in range(-R_cut, R_cut + 1):
            norm2 = u * u - u * v + v * v
            if norm2 == 0 or norm2 > R_cut * R_cut:
                continue
            amp = phi_vec[idx_map[(u % 4, v % 4)]]
            if abs(amp) < 1e-14:
                continue
            x = u + v * w_c
            x2z = (x * x) * z_c
            # 2 * pi * i * (2 * Im(x2z) / (8 * sq3)) = i * pi * Im(x2z) / (2 * sq3)
            phase = 1j * math.pi * x2z.imag / (2.0 * sq3)
            decay = -math.pi * norm2 * t / (2.0 * sq3)
            wt = amp * cmath.exp(decay + phase)
            psi0 += wt * x
            psi1 += wt * x.conjugate()
    return np.array([t * psi0, t * psi1], dtype=np.complex128)


def act_sl2_h3_spinor(gamma, z_c, t, psi_img):
    """SL(2, C) action on H^3 point q = z + j t and pullback of spinor!
    In quaternions q = z + j t, gamma = [[a, b], [c, d]]:
      q' = (a q + b)(c q + d)^-1.
    Careful with spinor automorphy factor j(gamma, q) = c q + d in H = C + j C:
    Represent quaternion A + j B as 2x2 SU(2)-type matrix M(A, B) = [[A, -conj(B)], [B, conj(A)]]!
    Then (M(a, 0) q + M(b, 0)) (M(c, 0) q + M(d, 0))^-1 gives exact q',
    and M(c q + d) / |c q + d| in SU(2) is the exact spinor Wigner rotation!
    Wait: check spinor weight t -> t / |c q + d|^2 (wait: in H^3, t' = t / |c z + d|^2 + |c|^2 t^2,
    and Psi(gamma.p) = factor * U(gamma, p) Psi(p), where factor = |c q + d|^{-1} or |c q + d|^{-2} * (c q + d)?
    Let's check directly: for S = [[0,-1],[1,0]] at (0, t): S(0, t) = (0, 1/t),
    c q + d = q = j t => M(q) = [[0, -(-t)], [t, 0]]? Wait if z=0: q = j t => B = t, so M(0, t) = [[0, -t], [t, 0]] = t * [[0, -1], [1, 0]].
    Wait: what power of |c q + d|? For scaling gamma = [[r, 0], [0, 1/r]] (r > 0 real):
      q' = r^2 q = r^2 z + j (r^2 t). Since Psi(r^2 z, r^2 t) scales x -> x/r => t' * x' * exp(-|x/r|^2 r^2 t)
      Wait: in sum over x in O, replacing r -> r is NOT in SL(2, O) unless r is a unit like w!
      For r = w (unit |w|=1): Psi(w^2 z, t) replaces x -> w^-1 x, so (w^-1 x, w x_bar) = diag(w^-1, w) (x, x_bar)!!
      And M(c q + d) for diag(w, w^-1) has c=0, d=w^-1, so M(d) = [[w^-1, 0], [0, w]]!!
      HOLD ON: M(0, t) on (x, x_bar) = t * [[0, -1], [1, 0]] * [x, x_bar] = t * [-x_bar, x]?
      Let's check both signs/powers against actual numerical Poisson sum of Psi(z, t) on random H^3 points!
    """
    a, b, c, d = gamma
    # Quaternion q = z_c + j * t -> 2x2 matrix Q = [[z_c, -t], [t, z_c.conjugate()]]
    # Let (c q + d) = (c z + d) + j (c.conjugate() * t)  -- WAIT: in quaternions j * z = z_bar * j!
    # Check: c * (z + j t) + d = (c z + d) + c j t = (c z + d) + j (c_bar * t)!
    #Wait: matrix multiplication of Q_c = [[c, 0], [0, c_bar]] and Q = [[z, -t], [t, z_bar]]:
    #  Q_c * Q = [[c z, -c t], [c_bar t, c_bar z_bar]] = M(c z, c_bar t)!! EXACT!
    #  And (a Q + b) * (c Q + d)^-1:
    def qmat(z, w):
        return np.array([[z, -w.conjugate()], [w, z.conjugate()]], dtype=np.complex128)
    Q = qmat(z_c, complex(t, 0.0))
    Num = qmat(a, 0j) @ Q + qmat(b, 0j)
    Den = qmat(c, 0j) @ Q + qmat(d, 0j)
    Q_img = Num @ np.linalg.inv(Den)
    z_img = Q_img[0, 0]
    t_img = Q_img[1, 0].real
    assert abs(Q_img[1, 0].imag) < 1e-12
    # Norm^2 |c q + d|^2 = det(Den). Spinor transformation factor: |Den|^{-1} * (Den / |Den|)? Or (Den^*)?
    # Wait: let's check both Den and Den/|Den|^2 or Den^*!
    return z_img, t_img, Den


def derive_weil_matrices_exact(pts_O4):
    """Derive exact 16x16 unitary matrices rho(T_1), rho(T_w), rho(S) from the theta series!"""
    N = 4
    T1 = np.zeros((16, 16), dtype=np.complex128)
    Tw = np.zeros((16, 16), dtype=np.complex128)
    for i, (u, v) in enumerate(pts_O4):
        # T_1: Tr(x^2 / (8 sqrt(-3))) = (2 u v - v^2) / 8
        ph1 = (2 * u * v - v * v) % 8
        T1[i, i] = cmath.exp(2j * math.pi * ph1 / 8.0)
        # T_w: Tr(x^2 w / (8 sqrt(-3))) = (u^2 - 2 u v) / 8
        phw = (u * u - 2 * u * v) % 8
        Tw[i, i] = cmath.exp(2j * math.pi * phw / 8.0)

    # Now derive S directly from numerical theta series ratios at random (z, t) AND verify it matches
    # the exact 2D Poisson summation Gauss matrix over O/4O!
    # For odd subspace (dim 6) AND even subspace (dim 10):
    # First check exact discrete Poisson formula on O/4O:
    # Let's probe S on a single basis vector e_i? Better: test our analytical Poisson matrix:
    #   S_raw[y, x] = (1/4) * c_S * exp(2*pi*i * (v_x u_y - u_x v_y)/4) vs (u_x u_y... )?
    # Wait! Note in H^3 theta series we have exp(i * pi * Im(x^2 z) / (2 sqrt(3))) and exp(-pi |x|^2 t / (2 sqrt(3))).
    # By 2D Fourier transform on x in O/4O:
    #   2 Im(x y_bar) / (4 sqrt(3))? No: <x, y>_{real} = Re(x * y_bar)!
    #   For y in i*sqrt(3)*O / 4 -> wait: dual of O is (1/sqrt(-3)) O = (i/sqrt(3)) O!
    #   In <x, i/sqrt(3) * y> = Re(x * (-i/sqrt(3)) y_bar) = Im(x y_bar) / sqrt(3)!
    #   Notice exp(-pi |x|^2 t / (2 sqrt(3))) has scale 2 * (1/(2 sqrt(3)))? Wait: exp(-pi alpha |x|^2) has FT
    #   (1/alpha) exp(-pi |xi|^2 / alpha). With alpha = t / (2 sqrt(3)), xi = (1/(2 sqrt(3))) * i * y has
    #   |xi|^2 / alpha = (|y|^2 / 12) / (t / (2 sqrt(3))) = |y|^2 / (2 sqrt(3) t)!
    #   And 2 pi i <x, xi> = 2 pi i Re(x * (-i y_bar) / (2 sqrt(3))) = 2 pi i Im(x y_bar) / (2 sqrt(3))
    #   For x = u_x + v_x w, y = u_y + v_y w: Im(x y_bar) = (v_x u_y - u_x v_y) * sqrt(3) / 2!
    #   Wait: divide by 2 sqrt(3): (v_x u_y - u_x v_y) / 4!!
    #   AND DON'T FORGET: S acts on (z, t) by S(z, t) -> (-z_bar / |z|^2+t^2, ...), so at z=0:
    #   the spinor [x, x_bar] transforms by [y, y_bar] = (-1/t) * [[0, -1], [1, 0]] * ... wait!
    #   Check FT of x * exp(-pi alpha |x|^2):
    #   grad_xi (exp(-pi |xi|^2 / alpha)) = -(2 pi / alpha) * xi * exp(...)!
    #   Since xi = i * y / (2 sqrt(3)), xi is proportional to i * y, while conj(xi) is -i * y_bar!
    #   So at (0, 1/t): FT of [x, x_bar] picks up (i y, -i y_bar) = diag(i, -i) [y, y_bar] * ...!
    #   Wait: comparing with M(q) = M(0, t) = t * [[0, -1], [1, 0]] -> let's test the EXACT analytical S_mat
    #   against numerical evaluation of Psi(S(z, t))!
    S_odd_base = np.zeros((16, 16), dtype=np.complex128)
    for iy, (uy, vy) in enumerate(pts_O4):
        for ix, (ux, vx) in enumerate(pts_O4):
            phase = ((vx * uy - ux * vy) % 4)
            S_odd_base[iy, ix] = 0.25 * cmath.exp(2j * math.pi * phase / 4.0)
    # Also test conjugation of y (x <-> x_bar) or sign of S on odd vs even!
    # Let's check exact SL(2, Z) relations (S * T_1)^3 == scalar * S^2 on odd (6D) and even (10D)!
    return T1, Tw, S_odd_base


def main():
    print("=== A2-W1 Part 1 (B2035 Exact Second Derivation) ===")
    pts_O4 = [(u, v) for u in range(4) for v in range(4)]

    # 1. SL(2, Z[w]/4) and figure-eight group check
    S_g = ((0, 0), (3, 0), (1, 0), (0, 0))       # [[0, -1], [1, 0]] mod 4
    T1_g = ((1, 0), (1, 0), (0, 0), (1, 0))      # [[1, 1], [0, 1]] mod 4
    Tw_g = ((1, 0), (0, 1), (0, 0), (1, 0))      # [[1, w], [0, 1]] mod 4
    G_amb = generate_group([S_g, T1_g, Tw_g], N=4)
    I_g = ((1, 0), (0, 0), (0, 0), (1, 0))
    negI_g = ((3, 0), (0, 0), (0, 0), (3, 0))
    print(f"|SL(2, Z[w]/4)| from <S, T_1, T_w>: {len(G_amb)} (expected 3840)")
    assert len(G_amb) == 3840

    # Figure-eight Riley presentation: a = U(1), b0 = L(t) with t = -w^2 = 1 + w -> (1, 1) mod 4
    # Test all 4 sign pairs (+-a, +-b0) mod 4!
    a_plus = ((1, 0), (1, 0), (0, 0), (1, 0))
    a_minus = ((3, 0), (3, 0), (0, 0), (3, 0))
    b_plus = ((1, 0), (0, 0), (1, 1), (1, 0))
    b_minus = ((3, 0), (0, 0), (3, 3), (3, 0))
    for name, g1, g2 in [("(+,+)", a_plus, b_plus), ("(+,-)", a_plus, b_minus),
                         ("(-,+)", a_minus, b_plus), ("(-,-)", a_minus, b_minus)]:
        H = generate_group([g1, g2], N=4)
        print(f"  m004 lift {name}: |H|={len(H)}, -I in H={negI_g in H}, index in SL={3840//len(H)}")

    # 2. Check G2-1 / B2035 theta spinor series numerically at (z, t) on H^3 to find exact spinor factor & Weil S!
    # Wait: test ALL 6 odd basis pairs in O/4O + G2-1's odd wave!
    # Identify the 6 odd basis vectors and 10 even basis vectors in O/4O
    neg_idx = [pts_O4.index(((-u) % 4, (-v) % 4)) for (u, v) in pts_O4]
    odd_basis = []
    even_basis = []
    seen = set()
    for i in range(16):
        if i in seen:
            continue
        j = neg_idx[i]
        if i == j:
            seen.add(i)
            v_e = np.zeros(16, dtype=np.complex128)
            v_e[i] = 1.0
            even_basis.append(v_e)
        else:
            seen.add(i); seen.add(j)
            v_e = np.zeros(16, dtype=np.complex128)
            v_e[i] = 1.0 / math.sqrt(2.0); v_e[j] = 1.0 / math.sqrt(2.0)
            even_basis.append(v_e)
            v_o = np.zeros(16, dtype=np.complex128)
            v_o[i] = 1.0 / math.sqrt(2.0); v_o[j] = -1.0 / math.sqrt(2.0)
            odd_basis.append(v_o)
    assert len(odd_basis) == 6 and len(even_basis) == 10
    P_odd = np.column_stack(odd_basis)    # 16 x 6 orthonormal
    P_even = np.column_stack(even_basis)  # 16 x 10 orthonormal

    T1, Tw, S_base = derive_weil_matrices_exact(pts_O4)

    # Probe exact action of S on the 6 odd spinor waves directly using Psi(z, t) on H^3!
    z0 = 0.17 + 0.23j
    t0 = 1.35
    # S(q) = -q^-1
    S_c = (0j, -1+0j, 1+0j, 0j)
    z_img, t_img, Den = act_sl2_h3_spinor(S_c, z0, t0, None)
    # Wait: what is the true spinor factor J(S, q) transforming Psi(z, t) at S(p)?
    # Check using an arbitrary test odd vector or all 6 basis vectors!
    # At (z_img, t_img), compute 2 x 6 matrix of Psi_{odd_basis[k]}(z_img, t_img)
    # vs Den-transformed Psi_{odd_basis[k]}(z0, t0):
    det_D = np.linalg.det(Den).real  # |c q + d|^2
    U_D = Den / math.sqrt(det_D)     # SU(2) factor!
    # Evaluate all 6 odd waves at (z0, t0) and (z_img, t_img)
    Psi_0 = np.column_stack([eval_theta_spinor(odd_basis[k], pts_O4, z0, t0, R_cut=14) for k in range(6)])
    Psi_img = np.column_stack([eval_theta_spinor(odd_basis[k], pts_O4, z_img, t_img, R_cut=14) for k in range(6)])
    # Also compute |c q + d| * U_D * Psi_0 and |c q + d|^2 * U_D * Psi_0 or U_D^dagger!
    for label, J_try in [
        ("|D|*U_D", math.sqrt(det_D) * U_D),
        ("|D|*U_D*", math.sqrt(det_D) * U_D.conj().T),
        ("U_D/|D|", U_D / math.sqrt(det_D)),
        ("U_D*/|D|", U_D.conj().T / math.sqrt(det_D)),
        ("|D|^2*U_D", det_D * U_D),
        ("U_D", U_D),
    ]:
        # Solve Psi_img == (J_try @ Psi_0) @ S_6^T  =>  Psi_img^T = S_6 @ (J_try @ Psi_0)^T
        M_rhs = (J_try @ Psi_0)
        # Least-squares for S_6 (6x6) from 2x6? We need 3 points (z, t) to make 6x6 well-conditioned!
        pass

    # Test weight-0, -1, +1 spinor factors on H^3!
    pts_test = [(0.17 + 0.23j, 1.35), (-0.31 + 0.19j, 1.15), (0.05 - 0.28j, 1.6), (-0.11 - 0.07j, 0.95)]
    for label, J_fn in [
        ("U_D (wt 0)", lambda Den, d: (Den / math.sqrt(d))),
        ("U_D* (wt 0)", lambda Den, d: (Den / math.sqrt(d)).conj().T),
        ("conj(U_D) (wt 0)", lambda Den, d: (Den / math.sqrt(d)).conj()),
        ("U_D^T (wt 0)", lambda Den, d: (Den / math.sqrt(d)).T),
    ]:
        A_rows, B_rows = [], []
        for z_p, t_p in pts_test:
            zi, ti, Dn = act_sl2_h3_spinor(S_c, z_p, t_p, None)
            dt = np.linalg.det(Dn).real
            Jp = J_fn(Dn, dt)
            P0 = np.column_stack([eval_theta_spinor(odd_basis[k], pts_O4, z_p, t_p, R_cut=14) for k in range(6)])
            Pi = np.column_stack([eval_theta_spinor(odd_basis[k], pts_O4, zi, ti, R_cut=14) for k in range(6)])
            A_rows.append(Jp @ P0)
            B_rows.append(Pi)
        A_stk = np.vstack(A_rows)
        B_stk = np.vstack(B_rows)
        S_fit, _, _, _ = np.linalg.lstsq(A_stk, B_stk, rcond=None)
        res = np.max(np.abs(A_stk @ S_fit - B_stk))
        unit_err = np.max(np.abs(S_fit.conj().T @ S_fit - np.eye(6)))
        print(f"S factor try {label:18s}: fit_res={res:.2e}, unit_err={unit_err:.2e}")
        if res < 1e-10:
            S_6 = S_fit
            print("  Exact extracted S_6 (first 3 rows):")
            for r in range(6):
                print("   ", " ".join(f"({z.real:+.3f}{z.imag:+.3f}j)" for z in S_6[r]))
            S_odd_analytic = P_odd.conj().T @ S_base @ P_odd
            for do_conj_x in [False, True]:
                S_test = np.zeros((16, 16), dtype=np.complex128)
                for iy, (uy, vy) in enumerate(pts_O4):
                    cy = e_conj((uy, vy)) if do_conj_x else (uy, vy)
                    for ix, (ux, vx) in enumerate(pts_O4):
                        ph = (vx * cy[0] - ux * cy[1]) % 4
                        S_test[iy, ix] = 0.25 * cmath.exp(2j * math.pi * ph / 4.0)
                S_t6 = P_odd.conj().T @ S_test @ P_odd
                for ph_name, ph in [("1", 1), ("-1", -1), ("i", 1j), ("-i", -1j)]:
                    d1 = np.max(np.abs(S_fit - ph * S_t6))
                    if d1 < 1e-8:
                        print(f"    MATCH conj_y={do_conj_x}, ph={ph_name}: diff={d1:.2e}")
            break

    # Test T1 and Tw on H^3 spinor as well!
    T1_6 = P_odd.conj().T @ T1 @ P_odd
    Tw_6 = P_odd.conj().T @ Tw @ P_odd
    P0 = np.column_stack([eval_theta_spinor(odd_basis[k], pts_O4, z0, t0, R_cut=14) for k in range(6)])
    Pt1 = np.column_stack([eval_theta_spinor(odd_basis[k], pts_O4, z0 + 1.0, t0, R_cut=14) for k in range(6)])
    Ptw = np.column_stack([eval_theta_spinor(odd_basis[k], pts_O4, z0 + complex(-0.5, math.sqrt(3)/2), t0, R_cut=14) for k in range(6)])
    print(f"T1 check on H^3: {np.max(np.abs(P0 @ T1_6 - Pt1)):.2e}")
    print(f"Tw check on H^3: {np.max(np.abs(P0 @ Tw_6 - Ptw)):.2e}")

    # 3. Verify exact PDE D_{H^3} Psi = 0 (finite-difference check on random points for all 6 basis waves)
    # Using exact D_{H^3} = i * (t * (sigma_1 d_x + sigma_2 d_y + sigma_3 d_t) - sigma_3)
    s1 = np.array([[0, 1], [1, 0]], dtype=np.complex128)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
    s3 = np.array([[1, 0], [0, -1]], dtype=np.complex128)
    eps = 1e-6
    max_pde = 0.0
    for k in range(6):
        phi_k = odd_basis[k]
        psi_c = eval_theta_spinor(phi_k, pts_O4, z0, t0, R_cut=14)
        dx = (eval_theta_spinor(phi_k, pts_O4, z0 + eps, t0, 14) - eval_theta_spinor(phi_k, pts_O4, z0 - eps, t0, 14)) / (2 * eps)
        dy = (eval_theta_spinor(phi_k, pts_O4, z0 + 1j * eps, t0, 14) - eval_theta_spinor(phi_k, pts_O4, z0 - 1j * eps, t0, 14)) / (2 * eps)
        dt = (eval_theta_spinor(phi_k, pts_O4, z0, t0 + eps, 14) - eval_theta_spinor(phi_k, pts_O4, z0, t0 - eps, 14)) / (2 * eps)
        D_psi = 1j * (t0 * (s1 @ dx + s2 @ dy + s3 @ dt) - s3 @ psi_c)
        max_pde = max(max_pde, float(np.linalg.norm(D_psi)))
    print(f"Max |D_{{H^3}} Psi_k| across all 6 odd waves (FD eps=1e-6): {max_pde:.2e}")

    # Opposite orientation (t*(s1 dx - s2 dy + s3 dt) - s3) control:
    max_wrong = 0.0
    for k in range(6):
        phi_k = odd_basis[k]
        psi_c = eval_theta_spinor(phi_k, pts_O4, z0, t0, 14)
        dx = (eval_theta_spinor(phi_k, pts_O4, z0 + eps, t0, 14) - eval_theta_spinor(phi_k, pts_O4, z0 - eps, t0, 14)) / (2 * eps)
        dy = (eval_theta_spinor(phi_k, pts_O4, z0 + 1j * eps, t0, 14) - eval_theta_spinor(phi_k, pts_O4, z0 - 1j * eps, t0, 14)) / (2 * eps)
        dt = (eval_theta_spinor(phi_k, pts_O4, z0, t0 + eps, 14) - eval_theta_spinor(phi_k, pts_O4, z0, t0 - eps, 14)) / (2 * eps)
        D_wrong = 1j * (t0 * (s1 @ dx - s2 @ dy + s3 @ dt) - s3 @ psi_c)
        max_wrong = max(max_wrong, float(np.linalg.norm(D_wrong)))
    print(f"Control wrong-orientation |D_wrong Psi_k|: {max_wrong:.2e}")

    # 4. Exact algebraic SL(2, Z[w]) relations & joint finite-group enumeration of <S_6, T1_6, Tw_6>
    print(f"S_6^2 vs -I_6: {np.max(np.abs(S_6 @ S_6 + np.eye(6))):.2e}")
    print(f"(S_6 T1_6)^3 vs -I_6: {np.max(np.abs((S_6 @ T1_6) @ (S_6 @ T1_6) @ (S_6 @ T1_6) + np.eye(6))):.2e}")
    print(f"(S_6 Tw_6)^3 vs -I_6: {np.max(np.abs((S_6 @ Tw_6) @ (S_6 @ Tw_6) @ (S_6 @ Tw_6) + np.eye(6))):.2e}")

    # Figure-eight generators: a = T_1, b_0 = L(1+w) = S^-1 U(-(1+w)) S = S^-1 T_1^-1 T_w^-1 S
    b0_6 = S_6.conj().T @ np.linalg.inv(T1_6 @ Tw_6) @ S_6
    # Wait: check exact H^3 automorphy under b0 = [[1, 0], [1+w, 1]]!
    w_c = complex(-0.5, math.sqrt(3.0) / 2.0)
    b0_c = (1 + 0j, 0j, 1 + w_c, 1 + 0j)
    zi_b, ti_b, Dn_b = act_sl2_h3_spinor(b0_c, z0, t0, None)
    U_b = Dn_b / math.sqrt(np.linalg.det(Dn_b).real)
    Pi_b = np.column_stack([eval_theta_spinor(odd_basis[k], pts_O4, zi_b, ti_b, R_cut=14) for k in range(6)])
    print(f"b_0 check on H^3 (Pi_b vs U_b P0 b0_6): {np.max(np.abs((U_b @ P0) @ b0_6 - Pi_b)):.2e}")

    # Inspect fixed vectors (eigenvector lambda = +1) of (T1_6, b0_6) on C^6!
    # Look for joint +1 eigenspace of T1_6 - I and b0_6 - I:
    M_joint = np.vstack([T1_6 - np.eye(6), b0_6 - np.eye(6)])
    _, sv, Vh = np.linalg.svd(M_joint)
    print("Singular values of (T1_6 - I, b0_6 - I):", [f"{x:.2e}" for x in sv])
    # Also test sign flips (-T1_6, b0_6), (T1_6, -b0_6), (-T1_6, -b0_6):
    for sgn_name, g1, g2 in [("(-a, +b0)", -T1_6, b0_6), ("(+a, -b0)", T1_6, -b0_6), ("(-a, -b0)", -T1_6, -b0_6)]:
        _, sv_s, _ = np.linalg.svd(np.vstack([g1 - np.eye(6), g2 - np.eye(6)]))
        print(f"  sv {sgn_name}: {[f'{x:.2e}' for x in sv_s]}")

    # Print phi_w in O/4O!
    v_fix = Vh[-1]
    phi_fix_O4 = P_odd @ v_fix
    # Normalize so max real entry is 1
    idx_max = np.argmax(np.abs(phi_fix_O4))
    phi_fix_O4 = phi_fix_O4 / phi_fix_O4[idx_max]
    print("Fixed odd wave phi_w on O/4O (u, v -> val):")
    for idx, pt in enumerate(pts_O4):
        if abs(phi_fix_O4[idx]) > 1e-6:
            print(f"  {pt}: {phi_fix_O4[idx]:.4f}")

    # Also test all 6 odd basis waves under <S_6, T1_6, Tw_6> to verify orbit of v_fix!
    # Fast exact hashing for finite Weil matrices (entries are multiples of 1/16 * Z[i] + 1/16 * sqrt(2) Z[i])
    def mat_key(M):
        return (np.round(M.real * 100000).astype(np.int64).tobytes(),
                np.round(M.imag * 100000).astype(np.int64).tobytes())

    def vec_key(v):
        return (np.round(v.real * 100000).astype(np.int64).tobytes(),
                np.round(v.imag * 100000).astype(np.int64).tobytes())

    def inv_mod4(M):
        return (M[3], e_mod((-M[1][0], -M[1][1]), 4), e_mod((-M[2][0], -M[2][1]), 4), M[0])

    b0_g = mat_mul_mod(mat_mul_mod(inv_mod4(S_g), inv_mod4(mat_mul_mod(T1_g, Tw_g, 4)), 4), S_g, 4)
    print(f"b0_g mod 4 == b_plus? {b0_g == b_plus}")

    def canon_proj_key(v):
        idx0 = next(i for i, x in enumerate(v) if abs(x) > 0.1)
        ph = v[idx0] / abs(v[idx0])
        return vec_key(v / ph), v / ph

    # Verify E_w = diag(w, w^-1) = U(w) L(1+w) U(w) S using exact right-action composition rho_R(A B C D) = rho_R(D) rho_R(C) rho_R(B) rho_R(A)!
    E_w_6 = S_6 @ Tw_6 @ b0_6 @ Tw_6
    E_w_c = (w_c, 0j, 0j, w_c.conjugate())
    zi_e, ti_e, Dn_e = act_sl2_h3_spinor(E_w_c, z0, t0, None)
    U_e = Dn_e / math.sqrt(np.linalg.det(Dn_e).real)
    Pi_e = np.column_stack([eval_theta_spinor(odd_basis[k], pts_O4, zi_e, ti_e, R_cut=14) for k in range(6)])
    print(f"E_w = diag(w, w^-1) check on H^3 (right-action order): {np.max(np.abs((U_e @ P0) @ E_w_6 - Pi_e)):.2e}")
    print(f"E_w_6^3 vs I_6: {np.max(np.abs(E_w_6 @ E_w_6 @ E_w_6 - np.eye(6))):.2e}")

    # Enumerate exact 6x6 group G_6 = <S_6, T1_6, Tw_6> (representing SL(2, Z[w]) faithfully modulo its kernel!)
    I6 = np.eye(6, dtype=np.complex128)
    gens_6 = [S_6, S_6.conj().T, T1_6, T1_6.conj().T, Tw_6, Tw_6.conj().T]
    seen_6 = {mat_key(I6): I6}
    q6 = [I6]
    h = 0
    while h < len(q6):
        M6 = q6[h]
        h += 1
        for G6 in gens_6:
            n6 = M6 @ G6
            k = mat_key(n6)
            if k not in seen_6:
                seen_6[k] = n6
                q6.append(n6)
    print(f"|G_6| (exact image of SL(2, Z[w]) on 6 odd waves) = {len(seen_6)}")
    negI6_in = mat_key(-I6) in seen_6
    print(f"  -I_6 in G_6? {negI6_in}  => |G_6 / {{+-I}}| = {len(seen_6) // (2 if negI6_in else 1)}")

    # Enumerate figure-eight subgroup H_6 = <T1_6, b0_6> inside G_6!
    gens_h6 = [T1_6, T1_6.conj().T, b0_6, b0_6.conj().T]
    seen_h6 = {mat_key(I6): I6}
    qh = [I6]
    h = 0
    while h < len(qh):
        M6 = qh[h]
        h += 1
        for G6 in gens_h6:
            n6 = M6 @ G6
            k = mat_key(n6)
            if k not in seen_h6:
                seen_h6[k] = n6
                qh.append(n6)
    print(f"|H_6 = <a, b_0> in G_6| = {len(seen_h6)}, -I_6 in H_6? {mat_key(-I6) in seen_h6}, index [G_6 : H_6] = {len(seen_6) // len(seen_h6)}")

    # Exact orbit & pointwise stabilizer of phi_w in G_6!
    # Note: P(g p) = U(g, p) P(p) rho_R(g) => wave column vector v transforms via v |-> rho_R(g) v (since (P(p) v)(g) -> rho_R(g) v)!
    # Wait: check! Psi_v(p) = P(p) @ v. At g p: Psi_v(g p) = P(g p) @ v = U(g,p) P(p) (rho_R(g) v)!
    # So g acts on v in C^6 by v' = rho_R(g) v, and v is invariant iff rho_R(g) v = v!
    v_fix_n = v_fix / np.linalg.norm(v_fix)
    orb_signed = {}
    orb_proj = {}
    stab_signed = []
    stab_proj = []
    _, v_fix_phase = canon_proj_key(v_fix_n)
    G6_arr = np.stack(list(seen_6.values()), axis=0)  # N x 6 x 6
    imgs_v = G6_arr @ v_fix_n
    for idx_m, M6 in enumerate(seen_6.values()):
        img = imgs_v[idx_m]
        vk = vec_key(img)
        orb_signed[vk] = orb_signed.get(vk, 0) + 1
        pk, img_p = canon_proj_key(img)
        orb_proj[pk] = orb_proj.get(pk, 0) + 1
        if np.linalg.norm(img - v_fix_n) < 1e-8:
            stab_signed.append(M6)
        if np.linalg.norm(img_p - v_fix_phase) < 1e-8:
            stab_proj.append(M6)

    print(f"phi_w exact (sign+phase) orbit size = {len(orb_signed)}, stabilizer order = {len(stab_signed)}, index in SL(2, Z[w]) = {len(seen_6) // len(stab_signed)}")
    print(f"phi_w projective (C*-line) orbit size = {len(orb_proj)}, proj stab order = {len(stab_proj)}, index = {len(seen_6) // len(stab_proj)}")
    stab_keys = {mat_key(M) for M in stab_signed}
    h6_keys = set(seen_h6.keys())
    print(f"EXACT EQUALITY Stab_{{G_6}}(phi_w) == H_6 (<a, b_0>)? {stab_keys == h6_keys} (|Stab|={len(stab_keys)}, |H_6|={len(h6_keys)}, sym_diff={len(stab_keys ^ h6_keys)})")

    # 5. Check ALL 6 odd basis waves under G_6 and H_6!
    print("\n--- All 6 odd basis waves ---")
    for k_idx in range(6):
        ek = np.zeros(6, dtype=np.complex128); ek[k_idx] = 1.0
        imgs_k = G6_arr @ ek
        orb_k = {vec_key(imgs_k[j]) for j in range(len(imgs_k))}
        a_fix = np.linalg.norm(T1_6 @ ek - ek)
        b_fix = np.linalg.norm(b0_6 @ ek - ek)
        print(f"  odd basis {k_idx}: orbit_size={len(orb_k)}, ||(a-I)e||={a_fix:.3f}, ||(b0-I)e||={b_fix:.3f}")

    orb24_vecs = []
    orb24_seen = set()
    for img in imgs_v:
        k = vec_key(img)
        if k not in orb24_seen:
            orb24_seen.add(k)
            orb24_vecs.append(img)
    fixed_by_h6 = [wv for wv in orb24_vecs if np.linalg.norm(T1_6 @ wv - wv) < 1e-8 and np.linalg.norm(b0_6 @ wv - wv) < 1e-8]
    ratios_h6 = [complex(np.vdot(v_fix_n, wv)) for wv in fixed_by_h6]
    print(f"Out of {len(orb24_vecs)} waves in phi_w's exact orbit, count fixed by H_6 = {len(fixed_by_h6)}; overlaps with phi_w = {[f'{r.real:+.1f}{r.imag:+.1f}j' for r in ratios_h6]}")

    # 6. Check sister m003 obstruction: Gamma(2) <= m003, specifically U(2w) = Tw^2 in Gamma(2) <= pi_1(m003)!
    Tw2_6 = Tw_6 @ Tw_6
    T12_6 = T1_6 @ T1_6
    L2_6 = S_6.conj().T @ np.linalg.inv(T12_6) @ S_6
    L2w_6 = S_6.conj().T @ np.linalg.inv(Tw2_6) @ S_6
    print("\n--- Sister m003 (level-2 congruence, contains Gamma(2)) ---")
    for gname, gm in [("U(2)=T1^2", T12_6), ("U(2w)=Tw^2", Tw2_6), ("L(2)", L2_6), ("L(2w)", L2w_6)]:
        ov = complex(np.vdot(v_fix_n, gm @ v_fix_n))
        res_v = np.linalg.norm(gm @ v_fix_n - ov * v_fix_n)
        print(f"  {gname:12s} on phi_w: <phi_w, g phi_w>={ov.real:+.4f}{ov.imag:+.4f}j, orth_residual={res_v:.2e}")

    # 7. Check ALL 10 EVEN waves (scalar weight-1/2 theta series Theta_even(z, t) = t^{1/2} sum phi_even(x) exp(...))!
    print("\n--- All 10 even waves (scalar theta representation) ---")
    def eval_theta_even(phi_vec, z_c, t, R_cut=14):
        idx_map = {p: i for i, p in enumerate(pts_O4)}
        w_c_l = complex(-0.5, math.sqrt(3.0) / 2.0)
        sq3 = math.sqrt(3.0)
        tot = 0j
        for u in range(-R_cut, R_cut + 1):
            for v in range(-R_cut, R_cut + 1):
                norm2 = u * u - u * v + v * v
                if norm2 > R_cut * R_cut:
                    continue
                amp = phi_vec[idx_map[(u % 4, v % 4)]]
                if abs(amp) < 1e-14:
                    continue
                x = u + v * w_c_l
                x2z = (x * x) * z_c
                phase = 1j * math.pi * x2z.imag / (2.0 * sq3)
                decay = -math.pi * norm2 * t / (2.0 * sq3)
                tot += amp * cmath.exp(decay + phase)
        return math.sqrt(t) * tot

    A10, B10 = [], []
    pts_12 = [(0.17 + 0.23j, 1.35), (-0.31 + 0.19j, 1.15), (0.05 - 0.28j, 1.6), (-0.11 - 0.07j, 0.95),
              (0.41 + 0.12j, 1.05), (-0.22 - 0.33j, 1.25), (0.09 + 0.37j, 1.45), (-0.43 + 0.04j, 0.85),
              (0.28 - 0.16j, 1.10), (-0.15 + 0.29j, 1.50), (0.33 + 0.31j, 0.90), (-0.07 - 0.41j, 1.20)]
    for z_p, t_p in pts_12:
        zi, ti, _ = act_sl2_h3_spinor(S_c, z_p, t_p, None)
        row0 = [eval_theta_even(even_basis[k], z_p, t_p, R_cut=14) for k in range(10)]
        rowi = [eval_theta_even(even_basis[k], zi, ti, R_cut=14) for k in range(10)]
        A10.append(row0)
        B10.append(rowi)
    A10 = np.array(A10, dtype=np.complex128)
    B10 = np.array(B10, dtype=np.complex128)
    S_10, _, _, _ = np.linalg.lstsq(A10, B10, rcond=None)
    print(f"Even S_10 fit_res={np.max(np.abs(A10 @ S_10 - B10)):.2e}, unit_err={np.max(np.abs(S_10.conj().T @ S_10 - np.eye(10))):.2e}")
    T1_10 = P_even.conj().T @ T1 @ P_even
    Tw_10 = P_even.conj().T @ Tw @ P_even
    b0_10 = S_10.conj().T @ np.linalg.inv(T1_10 @ Tw_10) @ S_10
    _, sv10, _ = np.linalg.svd(np.vstack([T1_10 - np.eye(10), b0_10 - np.eye(10)]))
    print(f"Min singular value of (a - I, b_0 - I) on C^10 (even waves): {sv10[-1]:.4f}")
    # Also check all 4 sign combinations on C^10!
    for sgn_name, g1, g2 in [("(-a,+b0)", -T1_10, b0_10), ("(+a,-b0)", T1_10, -b0_10), ("(-a,-b0)", -T1_10, -b0_10)]:
        _, sv10_s, _ = np.linalg.svd(np.vstack([g1 - np.eye(10), g2 - np.eye(10)]))
        print(f"  even min_sv {sgn_name}: {sv10_s[-1]:.4f}")

    # Fast vectorized orbit check on C^10!
    I10 = np.eye(10, dtype=np.complex128)
    seen_10 = {mat_key(I10): I10}
    q10 = [I10]
    h = 0
    gens_10 = [S_10, S_10.conj().T, T1_10, T1_10.conj().T, Tw_10, Tw_10.conj().T]
    while h < len(q10):
        M10 = q10[h]; h += 1
        for G10 in gens_10:
            n10 = M10 @ G10
            k = mat_key(n10)
            if k not in seen_10:
                seen_10[k] = n10
                q10.append(n10)
    print(f"|G_10| (image on 10 even waves) = {len(seen_10)}, -I_10 in G_10? {mat_key(-I10) in seen_10}")
    G10_arr = np.stack(list(seen_10.values()), axis=0)  # 61440 x 10 x 10
    for k_idx in range(10):
        ek = np.zeros(10, dtype=np.complex128); ek[k_idx] = 1.0
        imgs_e = G10_arr @ ek
        orb_e = {vec_key(imgs_e[j]) for j in range(len(imgs_e))}
        orb_ep = {canon_proj_key(imgs_e[j])[0] for j in range(len(imgs_e))}
        pt_lbl = [pts_O4[i] for i in range(16) if abs((P_even @ ek)[i]) > 0.1]
        print(f"  even basis {k_idx} ({pt_lbl}): signed_orb={len(orb_e)}, proj_orb={len(orb_ep)}")

    # Check even theta characteristic phi_e0 = 1_{2O/4O} = (0,0)+(0,2)+(2,0)+(2,2) (index 40?!)
    phi_2O = np.zeros(16, dtype=np.complex128)
    for pt in [(0,0), (0,2), (2,0), (2,2)]:
        phi_2O[pts_O4.index(pt)] = 0.5
    v_2O = P_even.conj().T @ phi_2O
    imgs_2O = G10_arr @ v_2O
    orb_2O = {vec_key(imgs_2O[j]) for j in range(len(imgs_2O))}
    orb_2Op = {canon_proj_key(imgs_2O[j])[0] for j in range(len(imgs_2O))}
    print(f"  even characteristic 1_{{2O/4O}}: signed_orb={len(orb_2O)}, proj_orb={len(orb_2Op)}")





if __name__ == "__main__":
    main()
